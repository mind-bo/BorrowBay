/* No answer to Confirm or Reset. */
export const NO_ANSWER_TO_CHANGE =
  "BorrowBay did not answer. The change may be saved. Select Retry to check.";
const ANSWER_LIMIT_MS = 100_000;

export async function post(path, body) {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(ANSWER_LIMIT_MS),
  });
  if (!response.ok) throw new Error(`Status ${response.status}`);
  return response.json();
}

/* An action of one session. The result is null if the application did not answer. */
export function postAction({ session_id, epoch }, action, fields) {
  const path = `/api/sessions/${session_id}/${action}`;
  return post(path, { epoch, ...fields }).catch(() => null);
}
