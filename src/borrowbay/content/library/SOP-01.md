# SOP-01 Start and end of a session

Version 1, effective 2026-09-15. This procedure applies to every member who works with an instrument of the lab. The duty technician maintains it. It describes the checks before power, the start check, the work itself, the shut-down and the session log F-11.

## 1 Purpose and scope

### 1.1 When to use this procedure

Use it each time you start and finish work with one of the 12 instruments. It is the frame around the manual: the manual says how the instrument measures, and this procedure says how you take over a bench, how you know that the instrument is fit for use, and in which condition you leave it.

The procedure is the same for a short look at one signal and for a long test. For a short look, most steps take a few seconds, but all of them apply.

A session in this document is one stretch of work of one member with one instrument. If you use a second instrument beside the first one, for example DMM-01 beside PSU-01, do the checks for both.

### 1.2 What you need

- The training level for the instrument. P6, chapter 3 has the general rule, and chapter 2 of the manual names a higher level where one is needed.
- The manual of the instrument, open at chapter 4.
- A plan of the setup: what is connected to what, and the highest voltage and current that you expect.
- The log sheet F-11 from the folder at the bench, and a pen.
- A place for your files on the lab share, as P8, chapter 2 describes.

### 1.3 The procedure at a glance

| Step | Chapter | Usual duration | Done when |
|---|---|---|---|
| Bench check without power | 2 | 3 minutes | All eight points are ticked |
| Switch on and start check | 3 | 5 minutes, plus the warm-up | The instrument shows a known value correctly |
| Work | 4 | As planned | The results are saved |
| Shut-down | 5 | 10 minutes for a simple setup | The bench is empty and safe |
| Log | 6 | 2 minutes, spread over the work | Every field of F-11 has an entry |

Count the warm-up and the shut-down as part of the work when you plan. A plan that has room only for the measurement leads to hurried hands at the terminals. The rule for the length of a booking is in P2, and the rule for a cancellation is in P1.

### 1.4 Documents for special setups

This procedure is the general one. Some setups need more, and the special procedure then applies in addition:

| Setup | Also use |
|---|---|
| Probe or clip on a live circuit | SOP-02 |
| Open board or loose semiconductor | SOP-03 |
| RF cable or adapter | SOP-04 |
| High current with PSU-01, ELD-01 or SMU-01 | SOP-05 |
| Any run of ENV-01 | SOP-06 |
| Thermal picture with CAM-01 | SOP-07 |

If a special procedure asks for another step at the same place, follow the special one. If two safety rules differ, P12, chapter 1 says which one applies.

## 2 Before you switch on

### 2.1 Take over the bench

Stand in front of the bench and look before you touch anything. You want to know if a member left something running, and if the circuit on the bench is yours.

> **Warning:** If a setup of another person is on the bench, treat it as live. Do not touch its leads, clips or terminals, even if all lamps are dark. A charged capacitor or a battery gives no sign.

If you find a foreign setup, read the note beside it and look for the member. P5, chapter 5 describes the note for a measurement that runs alone, and P5, chapter 7 helps if two members need the same bench. If nobody belongs to the setup, ask the duty technician to clear it. Section 7.2 has the steps for a source that is still on.

### 2.2 The eight points of the bench check

Do the bench check with the output of every source off and with your own circuit unplugged.

1. **Label.** Read the calibration label. P9, chapter 2 explains the colours and what an overdue date means for your result.
2. **Tag.** Look for the quarantine tag F-02. An instrument with this tag stays off, whatever the reason was. SOP-09, chapter 3 explains the tag.
3. **Case.** Look for a crack, a dent, a loose foot, a trace of liquid or a smell of burning.
4. **Mains cable.** Follow the cable from the instrument to the socket. The sleeve must be whole, the plug firm, and no part of the cable may run over a sharp edge or a hot part.
5. **Free space.** Check the space behind the instrument and at its air inlets. P7, chapter 3 has the general distance, and chapter 4 of the manual has a larger one where the instrument needs it.
6. **Leads.** Look along each lead and probe that you will use. Take out any lead with a cut, a stiff spot, a bent contact or bare metal that should be covered.
7. **Bench.** Remove liquids, loose metal, wire ends and paper from the area of the circuit. P5, chapter 4 has the rule for drinks.
8. **Way to the stop button.** Find the emergency stop that belongs to your bench, and keep the way to it free. SOP-10, chapter 3 shows the places.

### 2.3 What to do if a point fails

| Point | What to do |
|---|---|
| Label overdue or missing | Report no value before you have followed P9, chapter 2 |
| Tag F-02 present | Do not use the instrument; ask the duty technician |
| Crack, liquid | Leave the instrument off, and report it with F-01 as P7, chapter 5 describes |
| Smell of burning | Press the emergency stop, and follow SOP-10, chapter 4 |
| Mains cable damaged | Do not touch the cable or the plug; press the emergency stop, keep others away and tell the duty technician at once |
| Too little space | Move your own things, not the instrument; P5, chapter 6 has the rules for moving equipment |
| Bad lead | Mark it with a paper strip "defect", put it into the red box for defective leads, and take another one |
| Way to the stop blocked | Clear it before anything else |

A failed point is a reason to pause and not a reason to improvise. Tape around a cut sleeve is not a repair.

### 2.4 Prepare the circuit

Build the circuit while everything is off. The order of the next steps matters, because each one makes the next one safer.

1. Compare the wiring with your plan, one connection after the other. Read the plan aloud if you work with a second person.
2. Compare the highest voltage of the plan with P12, chapter 3 and with the input limits in chapter 3 of the manual. The smaller value counts.
3. Turn all output settings of the sources to zero, and set each current limit to the smallest value that the circuit can work with.
4. Pull lightly at each clip and each plug. A connection that comes off now would have come off later under power.
5. Fix the leads, so that a sleeve or an elbow cannot pull them.
6. Put a cover over any part that can get hot, turn or burst.

If you had to change the plan at the bench, write the change into the log before you go on. The most frequent cause of a wrong result is a small change that nobody remembers.

### 2.5 If two people share one session

Agree on one responsible member before power. Only this member switches outputs on and off. The second person says "clear" when the hands are away from the circuit, and the responsible member repeats it before the switch. Write the short name of the responsible member into the log. If the responsible member of a shared session leaves the bench, all outputs go off first. This is stricter than P5, chapter 5.

For a visitor, P11 applies. A visitor is never the responsible person of a session.

## 3 Start check

### 3.1 Switch on

1. Switch on the instrument first and the test circuit later. Never use the circuit to find out if the instrument works.
2. Keep your hands away from the terminals, and watch the display during the self-test. Its duration is in chapter 4 of the manual.
3. Read each message. A code that the manual calls a warning goes into the log. A code that the manual calls a fault stops the start.
4. Set the instrument to its default state. Settings of the last member are a hidden risk: a 50 Ω input, an open output or a high current limit.
5. Write the time of switch-on into the log. You need it for the warm-up.

LOG-01 needs its box on before the capture program starts. CAM-01 has no bench. P3 describes where you collect it, and MAN-CAM-01, chapter 4 has the check at that moment.

If the self-test fails and the manual gives no other step for the code, switch the instrument off, wait one minute and start it one time again. If the test fails a second time, do not try a third time. Leave the instrument off and use F-01.

### 3.2 Warm-up

A cold instrument shows values that drift. The times differ strongly between the instruments, so look up yours in chapter 4 of the manual. If the manual gives no time, the general rule in P9, chapter 4 applies.

You may use the instrument during the warm-up to look at shapes, to test the setup and to choose ranges. Do not write a value into a report before the warm-up is complete. If you must note an early value, put the word "cold" beside it.

SPA-01, VNA-01, DMM-01 and SMU-01 remain in standby between sessions, because their warm-up from cold is long. Their manuals give the shorter waiting time from standby. If you find one of them without power, use the full time from cold and write "found off" into the log, so that the duty technician can look for the reason.

Use the waiting time well:

- Write the head of the log sheet.
- Compensate probes, clean connectors or prepare the correction kit.
- Create the folder for your files, and save a test file into it.
- Read the limits in chapter 3 of the manual once more.

### 3.3 Check with a known value

After the warm-up, measure something whose value you know. The check takes one or two minutes. It finds a wrong probe factor, a forgotten offset, a broken lead and a damaged input, which are the usual reasons for useless work.

| Instrument | Simple start check | A good result |
|---|---|---|
| OSC-01 | Each probe on the **COMP** contact | Flat top and the height given in MAN-OSC-01, chapter 7 |
| CAM-01 | A surface at a known room temperature | Difference inside the accuracy in MAN-CAM-01, chapter 7 |
| LOG-01 | One line that is certain to change | The arrow beside the channel moves |
| SPA-01 | A known level from SIG-01 | Agrees within the limits in MAN-SPA-01, chapter 7 |
| VNA-01 | The through standard, after the correction | A flat line at 0 dB, as MAN-VNA-01, chapter 4 describes |
| SIG-01 | Frequency and level on SPA-01 | One line at the set frequency |
| PSU-01 | 5 V without a load, read with DMM-01 | Both displays agree within 50 mV |
| DMM-01 | Voltage leads joined together, DC range | Less than 0.1 mV on the 100 mV range |
| LCR-01 | A film capacitor whose value you know | Inside the tolerance of the part |
| SMU-01 | A resistor of 1 kΩ, 1 %, at 1 V | About 1 mA |
| ELD-01 | Input off, then 1 A from PSU-01 | Both current displays agree within 50 mA |
| ENV-01 | Air sensor and object sensor before the run | Both within 3 °C of the room |

This check is no calibration. It has no traceable standard, and it does not extend a date on a label. Check measurements for quality are described in P9, chapter 5.

### 3.4 If the start check is wrong

Work from the cheap reasons to the expensive ones:

1. Is the instrument in its default state, with the right input and the right unit?
2. Does the value change if you take another lead?
3. Does the known source show the same error on a second instrument? Then the source is wrong.
4. Is the warm-up complete?

If the value is still wrong after these four steps, stop. Do not correct your results by the difference that you see. Report the instrument as P7, chapter 5 describes, and write the measured value of the check into the report. This value helps the duty technician more than the sentence "it does not work".

### 3.5 First power for the circuit

Bring up the circuit in steps. At each step, compare the current with your plan.

1. Say "power on" if anybody else is near the bench.
2. Switch on the source at a low voltage, about one tenth of the final value if the circuit allows it.
3. Look at the current. A circuit that takes its full current at one tenth of the voltage has a short circuit.
4. Go up in three or four steps to the final value.
5. Wait one minute at the final value. Look, listen and smell, but do not touch.

Some circuits cannot start slowly, for example a converter that needs a minimum voltage. For these, set the current limit low and go directly to the working voltage. If the source goes into its current limit, switch the output off and look for the reason. Do not raise the limit "to see what happens".

## 4 During the work

### 4.1 Habits that keep a session safe

Look at the whole bench every 15 minutes, not only at the screen. Check for heat, smell, a lead that has moved, a new message on a display and a lamp that has changed its colour. Set a silent timer if you tend to forget it.

Change a connection only with the output off. This rule sounds slow, but switching an output off and on takes five seconds. SOP-02 gives the conditions for moving a probe on a live circuit.

> **Warning:** Stop at once if you smell burning, see smoke, feel a tingle on metal or hear a crackle. Take your hands off the setup and press the emergency stop. Then follow SOP-10.

### 4.2 If you must leave the bench

A setup with an active output needs a person who understands it. The general rule for a measurement that runs without you, with its time limit and its note, is in P5, chapter 5. Some setups may never be alone, and their manual or procedure says so; ENV-01 is one example.

For a short pause of your own, such as a telephone call, use the safe state:

1. Switch off the outputs of all sources.
2. Check on the display that the output voltage has fallen.
3. Leave the instrument itself on, so that the warm-up is not lost.
4. Lock your account on the lab computer.
5. Put a note with your short name on the bench.

After the pause, compare the wiring with the plan again before you switch the output on. Somebody may have moved a lead.

### 4.3 Record while you work

Write values when you see them and not at the end. For every value that may go into a report, note the range, the mode, the setting of the source and the condition of the circuit. Give each file a name by P8, chapter 3, and write the full file name beside the value.

If a value surprises you, repeat the start check from section 3.3 before you change the circuit. If the check is good, the surprise belongs to the circuit. This takes two minutes and prevents a long search in the wrong place.

### 4.4 Save early

Save the first good result directly to your project folder, and open the file on the lab computer. Now you know that the way from the instrument to the share works. Save again after each part of the work. A capture that exists only in the instrument is lost if somebody cuts the power, and some instruments keep nothing at all.

### 4.5 When a different instrument is needed

Sometimes the start check or the first result shows that you chose the wrong tool. As a rule, do not carry an instrument from another bench to yours. Bring your circuit to the station of the right instrument, after a full shut-down of the first one, and begin again with chapter 2. For a move of equipment, P5, chapter 6 applies.

## 5 Shut-down

### 5.1 Order of the shut-down

The order protects you first and the instruments second. Do not change it.

1. **Save.** Finish the measurement, save the file and open it on the lab computer.
2. **Outputs off.** Set the voltage and the current of all sources to zero, then switch the outputs off. Switch the RF output of a generator off.
3. **Circuit off.** Unplug the test circuit from its own supply. Disconnect a battery at its connector, not at a cell.
4. **Wait and measure.** Measure the voltage at the capacitors and terminals. P12, chapter 7 says when a circuit counts as discharged. For high-current setups, SOP-05, chapter 6 has a stricter rule.
5. **Leads off the circuit.** Remove the leads from the circuit first and from the instrument second. In this order, no free end can touch a live part.
6. **Instrument.** Set it to its default state. Leave it as section 5.2 describes.
7. **Bench.** Clear it as section 5.3 describes.
8. **Log.** Complete F-11 as section 6.2 describes.

> **Warning:** Do not pull a lead out of a source while its output is on. An inductive load can draw an arc at the plug, and the free plug stays live in your hand.

### 5.2 State of each instrument when you leave

| Instrument | State | Reason |
|---|---|---|
| SPA-01, VNA-01, DMM-01, SMU-01 | Standby, power switch at the rear untouched | Keeps the references warm |
| OSC-01, LOG-01, SIG-01, LCR-01 | Switched off at the front | Short or moderate warm-up |
| PSU-01, ELD-01 | Outputs off, fan finished, then switched off at the front | The fan removes the heat of the power parts |
| ENV-01 | As SOP-06 and MAN-ENV-01, chapter 5 describe | Needs a controlled way back to room temperature |
| CAM-01 | Switched off, lens cap on, in its case | Protects the lens |

PSU-01, SMU-01 and ELD-01 have a fan that must run after high power. The time is in chapter 5 of each manual. Do not cut the mains while it runs, and do not put anything in front of the grille.

Small parts go to their own place: probes with tip covers into the probe bag, RF adapters with caps into the box, fixtures into the drawer below the bench. If a drawer has a list, count the parts against it.

### 5.3 Clear the bench

1. Remove your circuit, and let a hot part cool below 40 °C before you pack it. Use tongs or wait; do not test it with a finger.
2. Pick up wire ends, screws and solder balls. A wire end of 5 mm is enough to short a board of the next member.
3. Switch off the soldering iron, and check that it is in its stand.
4. Put waste where P10, chapter 7 says. Cells and batteries never go into the normal bin.
5. Put lab leads and adapters on their hooks, sorted by length.
6. Wipe the free surface if you left flux or dust. For the instruments themselves, P7, chapter 4 applies.
7. Take all parts of your project with you. A board that remains on the bench is a riddle for the next person and may count as a foreign setup.

### 5.4 Data and computer

Copy the last files, check them, and delete your copies from the instrument. P8, chapter 5 describes what happens to files that stay there. Remove your USB stick after the instrument says that it is safe. Close the programs on the lab computer and log out.

## 6 Session log

### 6.1 What F-11 is for

The session log is the memory of the bench. The next member sees from it if the instrument worked, the duty technician finds the first sign of a fault, and you can repeat a measurement after months. Every session with an instrument gets one entry in F-11, also a session without a result.

The folder with the sheets is at each bench. The sheets for CAM-01 are in the case of the camera. For ENV-01, the load sheet F-07 comes in addition and does not replace the log. If you use two instruments at different benches, write one entry for each.

### 6.2 The fields

| Field | What to write | When |
|---|---|---|
| 1 Date and time of switch-on | From the display of the lab computer | At switch-on |
| 2 Member | Short name, not the badge number | At switch-on |
| 3 Project | Name of the folder on the lab share | At switch-on |
| 4 Instrument and state found | "On", "standby", "found off", or a defect | At switch-on |
| 5 Bench check | "8 of 8", or the number of the point that failed | Before power |
| 6 Start check | What you measured, the value, and the room temperature | After the warm-up |
| 7 Setup | One line: source, highest voltage, highest current, leads | Before the circuit gets power |
| 8 Special use | Connections of RF connectors, number of segments, runs | During the work |
| 9 Messages and events | Codes, trips, overloads, falls, spilled liquid | At once |
| 10 State left and signature | "Off" or "standby", bench clear, signature | After the shut-down |

Field 8 matters more than it seems. For SPA-01, VNA-01 and SIG-01, write how many times you connected each lab adapter. SOP-04, chapter 6 uses this number to decide when an adapter is worn out. For CAM-01, write the full names of the picture files.

### 6.3 Rules for entries

- Write with a pen. Pencil and correction fluid are not allowed in F-11.
- Correct an error with one straight line through the word, so that it stays readable, and put the date and your short name beside it.
- Write the event, not the blame. "E11 at 7 V on channel 2" helps; "bad setup by somebody" does not.
- Do not write names of visitors. They are in the register F-04 at the front desk.
- Do not write secrets of a project. The folder is open to all members. P8, chapter 7 has the rules for sensitive data.
- Fill in every field. If a field does not apply, draw a short line. An empty field leaves open if you forgot it.

Full sheets go to the duty technician, who takes them from the folder and puts new ones in. If the folder has fewer than three empty sheets, tell the duty technician. If there is no sheet at all, write the ten fields on plain paper, and put it into the folder.

### 6.4 Example of an entry

| Field | Entry |
|---|---|
| 1 Date and time | 2026-10-12, time of switch-on from the computer |
| 2 Member | jt |
| 3 Project | pump-driver |
| 4 Instrument, state found | PSU-01, off, no defect seen |
| 5 Bench check | 8 of 8; one red lead exchanged because of a cut |
| 6 Start check | 5.000 V set, 5.004 V on DMM-01 |
| 7 Setup | Channel 1, 24 V, limit 2.5 A, two leads of 1 m |
| 8 Special use | None |
| 9 Messages and events | P-06 at the first start of the pump; limit was 1.5 A, raised to 2.5 A by the data sheet |
| 10 State left | Fan finished, off, bench clear, signed |

The entry tells the duty technician that P-06 came from the setup and not from a fault of the supply.

### 6.5 Using the log before your session

Read the last three entries of the folder before you start. Look for three things: a message that came more than once, a start check that moves slowly in one direction, and the words "found off". Tell the duty technician about such a pattern, also if the instrument works for you.

## 7 Problems and exceptions

### 7.1 Common problems

| Problem | Likely cause | What to do |
|---|---|---|
| Nothing lights up | Mains switch at the rear, plug loose, bench breaker off | Check switch and plug; for the breaker, see section 7.3 |
| Self-test fails | Cable on an input, or a fault | Remove the cables, use the second start of section 3.1 |
| Instrument starts with strange settings | Setup of the last member | Load the default state |
| Files cannot be saved to the share | Network cable, full folder, wrong account | Save to the instrument or a stick by P8, chapter 4, then tell the data steward |
| A lead or fixture is missing | Not put back | Look at the neighbouring bench, then ask the duty technician; do not build a replacement |
| Source trips when the circuit is connected | Capacitors of the circuit charge, or a short circuit | Output off, check for a short circuit, then start with a low voltage |
| Values differ from those of the last session | Other range, warm-up, lead or room temperature | Compare the two log entries field by field |

### 7.2 You find a source that is still on

1. Do not touch the circuit or the leads.
2. Read the display and the note, if there is one.
3. Look for the member in the lab and ask.
4. If the time on the note has not passed and nothing looks wrong, leave the setup. In all other cases, if nobody answers, call the duty technician, who may stop it.
5. Keep others away from the circuit, because capacitors may be charged.
6. Tell the duty technician what you saw, and write the event into field 9.

If the setup smokes, smells or is hot, skip these steps. Press the emergency stop and follow SOP-10.

### 7.3 A breaker or the residual-current protection trips

Switch off all instruments at the bench and unplug your circuit. Then look for the cause: a damp plug, a damaged cable, a load that is too large. P12, chapter 8 says who may reset a breaker and how often. For high-current setups, a stricter rule applies; it is in SOP-05, chapter 7. Never hold a breaker in the on position, and never move the plug to the next bench to go on there.

### 7.4 The mains supply fails

A short failure is enough to stop a measurement, and some sources come back with their output on after a restart.

1. Switch the output keys and the mains switches of all instruments at your bench off while the bench is dark.
2. Unplug the test circuit. Treat its capacitors as charged.
3. If ENV-01 was running, keep its door closed and follow SOP-06, chapter 7.
4. When the supply is back, wait until the duty technician tells you to start, as SOP-10, chapter 6 describes, and then wait one minute before you switch on the first instrument.
5. Start again with chapter 3. The warm-up begins from zero, also for the instruments that were in standby.
6. Mark all files that were open at the failure as doubtful, and measure these points again.

After an emergency stop, do not use these steps. The restart is then described in SOP-10, chapter 6.

### 7.5 A part of the shut-down cannot be done

Sometimes a step is not possible: a terminal is stuck, a part is still hot, a capacitor cannot be discharged. Do not hide it and do not leave without a word. Switch off what you can, put a note with the hazard on the setup, and get the duty technician before you go away from the bench. Write the open point into field 9. The note must name the hazard in plain words, for example "capacitor may hold 48 V", and not only "do not touch".

### 7.6 Exceptions

| Case | What changes |
|---|---|
| Two sessions of the same member with the same setup, one directly after the other | The setup may stay. Outputs go off, and a new entry in F-11 starts with a new start check |
| Work without an instrument, for example at bench 8 | Points 3 to 8 of the bench check apply; F-11 is not needed |
| Demonstration for visitors | All steps apply. The start check is done before the visitors come to the bench |
| Work after a firmware change or a repair | Read the note of the duty technician first. SOP-08, chapter 5 and SOP-09, chapter 6 say what must be finished before you use the instrument |
| An emergency | Leave everything as it is, and follow SOP-10. Nobody fills in a log during an emergency |

No other exception exists for the shut-down. If you are in a hurry, make the measurement shorter and keep the shut-down complete.

### 7.7 A case from practice

The start check of a member with PSU-01 gave 5.012 V. The two entries before it said 5.004 V and 5.008 V. Each value alone was inside the limit of the check. The three together showed a trend, and the duty technician found the cause: a loose sense link. Without the numbers in field 6, nobody would have seen it.
