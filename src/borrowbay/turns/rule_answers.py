"""The reply to a rule question (C-02, C-15)."""

from collections.abc import Sequence

from borrowbay import texts
from borrowbay.llm.port import ComposedAnswer
from borrowbay.replies import AnswerReply, citation_view
from borrowbay.session import Context
from borrowbay.turns.evidence import LibraryResult
from borrowbay.turns.results import Ending


def no_passage(found: LibraryResult, context: Context) -> Ending:
    reply = AnswerReply(texts.NOT_FOUND, found.evidence())
    return Ending(reply, "not_found: no passage found", context)


def rule_answer(
    answer: ComposedAnswer,
    supported: Sequence[bool],
    found: LibraryResult,
    context: Context,
) -> Ending:
    """Join the supported statements and cite their passages in the order of the search.

    `supported` has one value for each statement.
    """
    if answer.status == "not_found":
        reply = AnswerReply(texts.NOT_FOUND, found.evidence())
        return Ending(reply, "not_found: the passages do not answer", context)
    results = zip(answer.statements, supported, strict=True)
    shown = [statement for statement, is_supported in results if is_supported]
    removed = len(answer.statements) - len(shown)
    sentences = [statement.text for statement in shown]
    if not shown or texts.is_not_found(" ".join(sentences)):
        reply = AnswerReply(texts.NOT_FOUND, found.evidence(removed=removed))
        return Ending(reply, "not_found: no statement was confirmed", context)
    if removed:
        sentences.append(texts.REST_NOT_CONFIRMED)
    elif answer.status == "partial":
        sentences.append(texts.REST_NOT_FOUND)
    named = {source for item in shown for source in item.source_ids}
    cited = [passage for passage in found.sent() if passage.passage_id in named]
    return Ending(
        AnswerReply(
            " ".join(sentences),
            found.evidence(shown, removed),
            tuple(map(citation_view, cited)),
        ),
        f"answered: {len(cited)} source{'s' if len(cited) > 1 else ''} cited",
        context,
        source_ids=tuple(passage.passage_id for passage in cited),
    )
