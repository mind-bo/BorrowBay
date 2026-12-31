---
name: BorrowBay
description: A research institute poster program for one lab equipment chat pane.
colors:
  ultramarine: "#1d2fb8"
  ultramarine-tint: "#dfe3fb"
  ground: "#f5f6f8"
  surface: "#ffffff"
  ink: "#101014"
  ink-soft: "#474a5c"
  slate-line: "#5a5d70"
  poster-yellow: "#ffd21f"
  vermilion: "#b8300f"
typography:
  display:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 15.5vw, 6rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.035em"
  wordmark:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 800
    lineHeight: 1.25
  body:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.45
    fontFeature: "\"tnum\""
  label:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 700
    lineHeight: 1.45
rounded:
  none: "0px"
spacing:
  xs: "0.375rem"
  sm: "0.75rem"
  turn: "0.875rem"
  md: "1rem"
  lg: "1.5rem"
  gutter: "min(1rem, 5vw)"
components:
  masthead:
    backgroundColor: "{colors.ultramarine}"
    textColor: "{colors.surface}"
    padding: "1rem clamp(min(1rem, 5vw), 3vw, 2.5rem)"
  button:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "0.625rem 2.25rem"
    height: "3rem"
  button-hover:
    backgroundColor: "{colors.surface}"
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "0.625rem 2.25rem"
    height: "3rem"
  button-primary-hover:
    backgroundColor: "{colors.ultramarine}"
  button-on-alert:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.vermilion}"
    rounded: "{rounded.none}"
    padding: "0.625rem 2.25rem"
    height: "3rem"
  button-on-alert-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
  button-reset:
    textColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "0.5rem 1.25rem"
    height: "2.75rem"
  button-reset-hover:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ultramarine}"
  member-select:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0.75rem"
    height: "2.75rem"
  member-message:
    backgroundColor: "{colors.ultramarine-tint}"
    textColor: "{colors.ink}"
    padding: "0.625rem 1.125rem"
  source-id:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
    padding: "0.125rem 0.625rem"
  passage:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    padding: "0.75rem 1.125rem"
  review-block:
    backgroundColor: "{colors.poster-yellow}"
    textColor: "{colors.ink}"
    padding: "1.375rem clamp(1rem, 4vw, 1.875rem) 1.5rem"
  booked-block:
    backgroundColor: "{colors.ultramarine}"
    textColor: "{colors.surface}"
    padding: "1.375rem clamp(1rem, 4vw, 1.875rem) 1.5rem"
  alert-block:
    backgroundColor: "{colors.vermilion}"
    textColor: "{colors.surface}"
    padding: "1.375rem clamp(1rem, 4vw, 1.875rem) 1.5rem"
  record-block:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    padding: "1.375rem clamp(1rem, 4vw, 1.875rem) 1.5rem"
  booking-table:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    padding: "0.625rem 0.875rem"
  notice:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    padding: "0.625rem 1.125rem"
  dialog:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "min(1.5rem, 5vw)"
    width: "min(32rem, calc(100% - 2 * min(1rem, 5vw)))"
  composer-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    height: "3.25rem"
  send:
    textColor: "{colors.ultramarine}"
    padding: "0 1.25rem"
    height: "3rem"
  send-hover:
    backgroundColor: "{colors.ultramarine-tint}"
  send-disabled:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink-soft}"
    padding: "0 1.25rem"
  waiting-mark:
    backgroundColor: "{colors.ultramarine}"
    size: "0.625rem"
---

# Design System: BorrowBay

## Overview

**Creative North Star: "The Institute Poster"**

The interface follows a 1970s research institute poster program. Flat color areas, square corners and one typeface do the work. Borders are few. Nothing casts a shadow.

The chat pane stays quiet until a booking is about to change, has changed or could not change. Then a flat block states the result. The block fill names the state: yellow for pending, blue for booked, white for a closed record, red for a failure. A pending or booked slot shows a very large hour. The empty start screen uses the same display size for the booking date, without a fill. The design rejects a white assistant card with a blue button.

This document records the built screens 1 to 15 in `docs/ui-ux/` (43 HTML files, `screens/01-reservation-review.html` to `screens/15b-answer-evidence-fallback.html`), with `borrowbay.css` and `mockup.js`. `SCREENS.md` lists the files. The data on the screens is sample data. Rules marked "not yet built" have no evidence on a screen.

**Key Characteristics:**
- Flat color areas separate content.
- Corners are square.
- One typeface, Hanken Grotesk.
- Numerals are tabular.
- A block is the strongest item in a conversation that has one, and its fill names the state.

## Colors

The palette is one ultramarine, one poster yellow, one vermilion, near-black ink and cool neutrals.

### Primary
- **Ultramarine** (#1d2fb8): masthead fill, booked block fill, Send text, focus rings on light areas, caret, focused composer border, primary button hover, waiting squares.

### Secondary
- **Poster Yellow** (#ffd21f): the pending review block fill.

### Tertiary
- **Vermilion** (#b8300f): the alert block fill and the text of the button on that block. It reports a conflict at Confirm, a model failure, a storage failure or no answer from the application.

### Neutral
- **Ink** (#101014): text, primary button fill, source ID chip, skip link, text selection, dialog border. The dialog scrim is Ink at 60% opacity.
- **Soft Ink** (#474a5c): placeholder, citation line, rank line and source line in the evidence, demo note, table column labels, disabled Send text.
- **Slate Line** (#5a5d70): composer border and scrollbar thumb.
- **Cool Ground** (#f5f6f8): page background, composer backing, table row rules and disabled Send fill.
- **White Surface** (#ffffff): composer field, expanded passage, open evidence, member selector, booking table, record block, notice, dialog, text on ultramarine, vermilion and ink.
- **Ultramarine Tint** (#dfe3fb): member message fill and Send hover.

### Named Rules

**The Fill Names the State Rule.** Yellow is pending. Ultramarine is booked. White is a closed record. Vermilion is a conflict at Confirm or a failure of the model, the storage or the connection. Do not use one fill for a different state.

**The Yellow Means Pending Rule.** The review block uses Poster Yellow for a change that the member did not confirm. The built screens use yellow for nothing else.

**The Vermilion Reserve Rule.** Use Vermilion only for conflict and error states. Do not set Vermilion text on Poster Yellow. The contrast is below 4.5:1.

## Typography

**Font:** Hanken Grotesk (variable, self-hosted in `docs/ui-ux/fonts/`, fallback system-ui and sans-serif). The files are version 3.013 under the SIL Open Font License 1.1, with the license text in `fonts/OFL.txt`. One family serves every role. Weight and size carry the hierarchy.

### Hierarchy
- **Display** (800, clamp 2.5rem to 6rem, 1.05, -0.035em): the hour range on the review and booked blocks, and the booking date on the start screen.
- **Wordmark** (800, 2.25rem, 1.1, -0.02em): "BorrowBay" in the masthead. It is 1.75rem at 36rem width and below.
- **Headline** (800, 1.375rem, 1.25): block headings, the dialog heading, the start lead line and the start "You can ask" heading. The instrument line and booking ID line on a block use the same size at weight 700.
- **Body** (400, 1.125rem, 1.45): messages, notes, table cells and the message input. Answers have a measure of 68ch or less.
- **Label** (700, 1.125rem): member label, source line (the section on it has weight 400), evidence line, labels and passage IDs in the evidence, Reset, waiting line, table caption, table row header, notice, start equipment list. Buttons and Send use weight 800. A disabled Send and table column labels use weight 400.

### Named Rules

**The Three Sizes Rule.** Below the wordmark, use only three sizes: body, headline and display.

**The Aligned Numbers Rule.** Set tabular numerals on the page. Do not break a time or an instrument ID across lines.

The blocks keep each display time whole. Answers, lists and tables hold an instrument ID or booking ID in a no-wrap span. The same span holds "USB-C".

## Layout

One conversation column holds all content. The column is 57.5rem (920px) with a gutter on each side. The gutter is `min(1rem, 5vw)`, so it shrinks when large text makes 1rem wider than 5% of the window. The masthead spans the full width, with inline padding from the gutter to 2.5rem.

The page is a full-height flex column. The conversation sits at the bottom of the free space. Turns have a 0.875rem gap. On the empty start screen, the start content sits inside the free space, above an empty conversation log. Member messages align right at 85% width or less. Answers align left. Blocks and tables use the column width.

The composer sticks to the bottom of the window. Above 36rem, the input text and Send use 1.75rem inline padding to align with the block content.

Large text must not push content outside the window. These rules apply to all screens:
- The member label, selector and help text wrap.
- The composer field wraps. Send moves to its own row and stays at the right.
- The input grows with its text to 8 lines, then it scrolls.
- Reset stays at the right edge when it wraps to its own row.
- Back and Confirm wrap together.
- Dialog button labels wrap.

At 40rem width and above, the booking table has fixed column widths, so the list table and the lookup table align.

At 36rem width and below:
- The wordmark takes its own row.
- Member messages use the full width.
- Turns have a 0.625rem gap.
- Blocks use less block padding.
- The text beside block buttons takes its own row and the buttons share the width.
- The booking table stacks. Each row shows the instrument, then the booking ID, Start and End, then Date and Status, with a label above each value.
- The composer is static and the input is 4.75rem high or more, with 0.875rem inline padding.

At 22rem width and below, a block uses `min(0.5rem, 2.5vw)` inline padding.

At 32rem window height and below, the composer is also static.

The page keeps a scroll padding at the bottom: the measured height of the sticky composer plus 1rem, or 1rem when the composer is static.

## Elevation & Depth

The system has no shadows and no gradients. Flat fills give the depth order: Cool Ground, then White Surface or Ultramarine Tint, then the saturated blocks. The sticky composer has a solid Cool Ground backing. The Reset dialog sits above a flat scrim (`::backdrop`) with a 2px Ink border.

### Named Rules

**The Flat Area Rule.** Separate content with a flat fill. Do not add a shadow.

## Shapes

All corners are square (0px). The stylesheet sets radius 0 on buttons, inputs and selects. Borders are 2px and solid. They appear on controls (buttons, member selector, Reset, composer field), on the dialog and between table rows (Cool Ground). Message, passage, block and notice areas have no border. In forced-colors mode, blocks, member messages and passages get a system-color border, the source ID chip gets a 1px system-color border, the waiting squares get a system-color fill and a disabled Send uses GrayText.

## Components

### Buttons
Square, heavy, flat.
- **Secondary (Back, Keep bookings):** transparent fill, 2px Ink border, weight 800, 3rem high or more, 7.5rem wide or more. Hover fills with White Surface, or with Ultramarine Tint in the white dialog.
- **Primary (Confirm, Reset and Retry in the dialog):** Ink fill, white text. Hover changes fill and border to Ultramarine.
- **On the alert block (Retry):** White fill and border, Vermilion text. Hover changes fill and border to Ink with white text.
- **Active:** all move down 1px.
- **Order:** the safe choice comes first, then the action, at the lower right. Back comes before Confirm. Keep bookings comes before Reset.
- **Reset (masthead):** transparent with a 2px white border, 2.75rem high or more. Hover inverts to white with Ultramarine text.
- **Disabled:** these buttons have no disabled state. Confirm and Back stay active after the first press. Send has a disabled state (see Composer).

### Focus
The focus ring is 3px solid with a 3px offset. It is Ultramarine on light areas. It is white in the masthead and on the booked and alert blocks. It is Ink on the review block, the record block and the dialog. The composer field uses a 2px offset and an Ultramarine border. A block heading can receive focus from a script (`tabindex="-1"`). The sticky composer never hides the focus.

### Masthead
A solid Ultramarine band. It holds the wordmark at the left, then the member label, selector and help text, then Reset.

### Member Selector
White fill, 2px white border, weight 700, 2.75rem high or more. The help text "Switching clears the chat" is visible beside it.

### Messages
A member message is a Tint block. An answer is plain text on the ground with no container. A member message keeps its line breaks. Each turn has a hidden speaker name for screen readers.

### Citation
A disclosure line (`details` and `summary`) shows an Ink chip with the document ID, the title, the section and a chevron. The section has weight 400. A short document has no section. Hover underlines the title. When open, the chevron turns 180 degrees and a white passage block shows the quoted text and its citation: type, document ID, section and version, for example "Manual MAN-CAM-01, section 3.2 Warm-up, version 2".

An answer has four source lines or fewer. They stack with a 0.25rem gap. On a narrow window, the chip, the title and the section wrap to rows with the same gap. After an open source, the next source line has a 0.75rem gap. Each source opens independently.

A table in an open source looks like the booking table: column labels in Soft Ink at weight 400 and rows with a 2px Cool Ground rule. It stays a table on a narrow window and scrolls inside the white block. A list keeps its numbers. A warning stands in its own paragraph, with "Warning:" at weight 700; it has no fill, because yellow and vermilion belong to reviews and errors.

### Evidence
A disclosure line below the source lines of a rule answer, closed at first: "How this answer was found" and a chevron. It has the look and the behavior of a source line, without a chip. The fixed sentence has it too. No other reply has it.

When open, one white area shows these parts, in this order. A label at weight 700 starts each part. A fallback note at weight 700 has no label.
1. A note for each fallback, only if there was one.
2. The search texts, in quotation marks.
3. The passages found, as a numbered list of 12 or fewer. Each item has the passage ID at weight 700, title and section. A Soft Ink line says "Sent" or "Not sent", then the place by words, the place by meaning and the score. With several searches, a place is the best one over all of them. A sentence above the list then says so. The line says "not found" for a passage that one of the searches did not return. It leaves out a value if that step did not run.
4. Each shown statement with its passage IDs in Soft Ink.
5. The result of the check, with the number of removed statements. Their text is never shown.
6. The time of each step.

### Instrument List
The 12 instruments, one name and ID on each line, with no bullet, chip or fill. The list uses as many columns as fit: two in a wide window, one at 320 px. On the start screen it has weight 700. In an answer it has weight 400 and follows the question or the sentence with a 0.375rem gap. An answer uses it when the instrument is missing or unknown.

### Start Screen
Plain text on the ground, shown when the conversation is empty. Order:
1. A notice, only after a member switch, a Reset or the end of a chat.
2. The booking date at display size.
3. A lead line at headline size.
4. The instrument list at weight 700. The Ink chip stays a source ID.
5. The slot rule and the Confirm statement in body text.
6. A "You can ask" heading and three quoted example questions as plain text. They are not controls.

### Notice
A white band with body text at weight 700. It states what was cleared or restored, or why the chat ended. It sits in one status region (`role="status"`) that is always on the page and is empty without a notice.

### Waiting Indicator
Three square Ultramarine marks (0.625rem, 0.25rem gap) and a line at weight 700, in the answer position. The line is "Working on your request", or "Trying again" after Retry. The marks pulse to 20% opacity for four cycles of 1.1s, with a 0.2s offset between marks. The motion ends within 5s. Under reduced motion, the marks are static. The marks are hidden from screen readers.

### Availability Answer
A plain answer with a bold state lead, then the instrument name and ID, the date, the time range and the time zone in plain text. The three leads are "Free.", "Occupied." and "Occupied by your booking B102." (the ID is the member's own booking). An occupied slot shows no data about another member. When a detail is missing, the answer asks for it in plain text with no bold lead. One question covers a missing instrument and time. The instrument list follows a question about the instrument. A slot outside the rules gets the slot rule in plain text.

### Refusal Answer
A plain answer with no block. It states the reason. "Not booked." leads a request outside the booking rules. "Occupied." leads a request for a taken slot, and the answer says that no review opened. "Already cancelled." leads a cancel request for an inactive booking. "Nothing was done." leads a message with two or more requests. Two broken slot rules give one "Not booked." and the two reasons. An unknown instrument and a message that fits no operation get a plain answer with no bold lead. For an unknown instrument, the instrument list follows.

### Rule Answer
Plain text with its source lines and, after them, the evidence line. If a rule for one instrument applies before a general rule, the answer says so and cites both. If the documents answer only a part, the last sentence is "The rest is not in the lab documents." If the check removed a statement, the last sentence is "I couldn’t confirm the rest in the lab documents." These sentences have the style of the answer. They are not errors, so they have no fill.

### Not-found Answer
A plain answer with no source line: "I couldn’t find that in the lab documents." For a booking lookup: "You have no booking with ID B201." For an own cancelled booking: "You have no active booking with ID B101." For an empty list: "You have no active bookings."

### Blocks (signature)
A flat area with no border, in the answer position. One structure, four fills. Each heading has a hidden "BorrowBay:" prefix.

- **Review (Poster Yellow, pending):** a heading that names the action (reservation or cancellation), the member and the day. The hour range at display size. The instrument name, ID and time zone. A booking ID line for a cancellation. A note that states "Not booked yet." or "Not cancelled yet.", then Back and Confirm.
- **Booked (Ultramarine):** heading "Booked for" the member and the day, the hour range at display size, the instrument line and the booking ID. No buttons. A second Confirm adds "Already booked." and one sentence below the ID.
- **Record (White Surface):** a heading ("Review closed" or "Booking B103 cancelled") and body text. No display time and no buttons. A review closed by Back or by a new message is a record. If the message closed a cancellation, the text is "You sent a new message. Booking B101 is still active." A later Confirm or Back on the closed review adds one sentence below.
- **Alert (Vermilion):** a heading and body text that states that nothing changed. If the application did not answer, the text says how to check. A conflict at Confirm has no button. A model failure and a read failure have Retry. After a Confirm that was not saved or not answered, the yellow review stays above the alert, and the alert has Retry. No answer to a message has no Retry.

A review does not expire. Thus there is no time-expired variant.

### Booking Table
A full-width table for the booking list and for a lookup by ID. The caption names the content and the time zone at weight 700. The header and body are White Surface. Column labels are Soft Ink at weight 400. Rows have a 2px Cool Ground rule. Columns are Booking, Instrument, Date, Start, End and Status. The stacked layout keeps the table roles.

### Reset Dialog
A white box, 32rem wide or less, with a 2px Ink border, over the scrim. It holds a headline, one sentence that states the effect, then Keep bookings (focus on open) and Reset. Buttons share the width and their labels wrap. A script opens it with `showModal()`, so the page behind is inert. Escape does the same as Keep bookings. If the Reset is not saved or not answered, the dialog stays open. A Vermilion area above the buttons (`role="alert"`) gives the error, and Reset becomes Retry.

### Composer
A white field with a 2px Slate Line border. It holds the text area and a borderless Send button in Ultramarine, 3rem high or more. The text area grows to 8 lines, then it scrolls. Enter sends and Shift+Enter adds a line. Send wraps below the text area when the field is too narrow for both. Send hover uses the Tint. While the member waits for a reply, Send is disabled (`aria-disabled`): Soft Ink text at weight 400 on Cool Ground, with a default cursor and no hover fill. A demo note in Soft Ink sits below. A skip link to the message input appears on focus.

## Do's and Don'ts

### Do:
- **Do** separate content with flat fills.
- **Do** keep corners at 0px.
- **Do** keep control heights at 2.75rem or more, and block, dialog and Send buttons at 3rem or more. The source disclosure line is 2rem or more.
- **Do** show the source beside the answer that uses it.
- **Do** keep the evidence closed until the member opens it.
- **Do** name the member and the day in the review and booked headings.
- **Do** pair each instrument name with its ID.
- **Do** state that nothing changed on an alert block, if that is known.
- **Do** remove the buttons from a review that is closed or saved.

### Don't:
- **Don't** add shadows or gradients.
- **Don't** put a review into a white card with a blue button.
- **Don't** use Poster Yellow for decoration.
- **Don't** use Vermilion outside conflict and error states.
- **Don't** use a block for a refusal before a review opens.
- **Don't** add a fourth text size below the wordmark.
- **Don't** add a calendar or a slot picker.
- **Don't** show the text of a removed statement, or a passage of an unapproved or old document.
