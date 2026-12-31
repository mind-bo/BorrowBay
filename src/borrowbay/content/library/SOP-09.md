# SOP-09 Faulty instruments and quarantine

Version 1, effective 2026-09-15. This procedure applies to every instrument, lab computer, probe and power lead in the lab that is faulty or that somebody suspects to be faulty. The duty technician owns it.

## 1 Purpose and scope

### 1.1 What this procedure prevents

A faulty instrument has two victims. The first is the person who finds the fault. The second is the next person, who does not know about it. Quarantine protects the second one: the instrument gets a visible tag, nobody uses it, and it comes back only after a decision that is written down.

This procedure starts when somebody has a doubt and ends when the instrument is released or leaves the inventory. How to write the fault report F-01 is in P7, chapter 5. This document tells you what happens with the instrument itself.

### 1.2 When people are in danger

> **Warning:** With smoke, a smell of burning, fire, an electric shock or tingle, liquid in a live instrument, or a hot or swollen cell, do not start with a tag. Follow SOP-10 first. Tag the instrument only when SOP-10 allows it and the place is safe.

### 1.3 Who does what

| Person | Task |
|---|---|
| Any member | Stops, tags, reports. Every member may tag, also without training for this instrument |
| Supervisor of a visitor | Does the same for the visitor |
| Duty technician | Moves, diagnoses, decides, repairs or orders a repair, releases |
| Calibration coordinator | Decides about every doubt that concerns measured values |
| Safety coordinator | Must sign the release after an event with a danger for people |

Nobody needs permission to tag an instrument. A wrong tag takes some minutes to clear up. A missing tag can ruin a week of measurements, or injure somebody.

### 1.4 Words used here

| Word | Meaning |
|---|---|
| Suspect | Something is odd, but no fault is proved |
| Faulty | A fault has been seen two times, or one time if it concerns safety |
| Tag | The form F-02 on red card, tied to the instrument |
| Quarantine | The state from the tag until the release. It is a state and not only a place |
| Release | The signature of the duty technician on F-02 that ends the quarantine |

## 2 Recognise and stop

### 2.1 Signs that need a stop at once

Stop directly, without a second try, in each of these cases:

1. A smell of burning, a crackling sound, or a case that is too hot to touch.
2. Stop at once after an electric tingle on a metal part, even a light one.
3. A cracked mains socket, a damaged power lead, or a bare conductor.
4. Liquid in or on the instrument.
5. A protection that did not act: an interlock, a limit, a door lock or a fan.
6. Stop at once after a fall from the bench, also if the instrument looks fine. For CAM-01, first follow the steps after a fall in MAN-CAM-01, chapter 10.
7. An input that got more than its limit. If the manual or SOP-04, chapter 7 names a check after an overload, do only this check. Then tag and report, also if the check is good.
8. A battery that is swollen, hot or wet.

> **Warning:** Do not touch the instrument again to test a tingle or a hot case. Take your hands away, cut the bench with its stop button, and warn the people beside you. SOP-10, chapter 4 has the next steps.

### 2.2 Signs that allow one more try

An error code, a frozen screen or an odd value is not always a fault. A small defect of class 3 in P7, chapter 5, such as a loose knob, needs a report but no tag. For every instrument whose manual gives no other number of tries, you may restart it one time and repeat the action one time. If the sign comes back, stop.

1. Write down the code, the settings and what you did before.
2. Save your data, if it is possible.
3. Set outputs to zero and switch them off. Disconnect your circuit.
4. Restart the instrument.
5. Repeat the last action without your circuit, or with a simple known signal.

| Result of the second try | Do this |
|---|---|
| Works, and the reason is clear, for example a wrong setting | Go on. Write a line in the session log F-11 |
| Works, but the reason is not clear | Go on with care, log it, and tell the duty technician |
| Same sign again | Stop. Go to chapter 3 |
| New sign | Stop. Go to chapter 3 |

Three tries do not make an instrument healthier. They often destroy the trace that would have shown the cause.

### 2.3 Is it the instrument or something else?

About half of all suspected faults come from leads, probes, settings and the circuit. Five minutes with this table can save a report:

| Symptom | Test without risk | If it helps |
|---|---|---|
| No signal, zero value | Exchange the lead for a known good one | The lead is faulty; tag the lead |
| Value too high or too low by a factor of 10 | Check the setting of the probe | No fault |
| Value drifts slowly | Check the warm-up in the manual | No fault |
| Noise that comes and goes | Switch off other devices on the bench | The cause is not in the instrument |
| Fuse of an input open | Look at the manual, chapter 10 | P10, chapter 5 says who replaces it |
| No reaction to the mains switch | Look at the lamp of the bench and at a second device on it | The breaker or the bench; P12, chapter 8 |
| Two instruments show different values | Measure one check standard with both, as P9, chapter 5 describes | One of them is suspect |

Do not open anything for these tests. Do not swap mains fuses. Members never remove a cover with screws.

### 2.4 A doubt about values only

An instrument can look perfect and still measure wrongly. A calibration label that is overdue is not a fault; P9, chapter 2 has the rules for it. But if a check measurement fails, treat the instrument as suspect. Repeat the check one time with another lead. If it fails again, tag the instrument and write "values doubtful" as the symptom. The duty technician then brings in the calibration coordinator.

### 2.5 Make it safe before you leave it

1. Switch outputs off and wait for the time that the manual gives for the discharge or the cool-down.
2. Switch the instrument off.
3. Pull the mains plug out of the socket, if you can reach it without touching anything that is damaged.
4. Remove your circuit, your probes and your adapters. Put a cap on each open RF connector.
5. If a lead cannot be removed without force, leave it, and write it on the tag.
6. Do not clean, tighten or bend anything. The position of a loose part can show the cause.

The four instruments in standby are switched off completely as well. A faulty instrument does not stay in standby.

## 3 Tag and report

### 3.1 Fill in the tag F-02

Red tags hang on a hook at each bench. Use a pen that does not wash off. A tag has two halves with the same number. The upper half stays on the instrument, and the lower half goes to the duty technician with the report.

| Field | Example | Why |
|---|---|---|
| Instrument ID | SIG-01 | Two instruments can look alike |
| Date and session | 2026-11-18, second session of the day | To find the results before it |
| Symptom | "Level 6 dB low above 1 GHz, returned after restart" | The start of the diagnosis |
| Code on the screen | None | Points to the manual |
| What was connected | 1 m cable, 10 dB attenuator, mixer | The cause may be there |
| Danger | "None seen", or "tingle", "liquid", "sharp glass" | Protects the person who picks it up |
| Last good use | "Yesterday, level check passed" | Limits the doubt about results |
| Your name | - | For questions |

"Broken" is not a symptom. Write what you saw, and leave the cause to the diagnosis.

### 3.2 Fix the tag

1. Tie the tag to the handle or the power switch, so that nobody can switch the instrument on without moving it.
2. If the plug is out, tie a second red card to the plug.
3. For a lead or a probe, tie a knot into the string and not into the lead.
4. For a lab computer, put the tag across the screen.
5. For a fault of the bench itself, hang the tag beside its stop button, so that the button stays free, and tell the people at the neighbouring benches.

> **Warning:** Never use, switch on or repair an instrument with a red tag, and never remove the tag. The red tag stops every member, also one with a booking for the instrument. Only the duty technician removes a tag.

A booking shows that a time is reserved. It does not show that the instrument works. The tag comes before the booking.

### 3.3 Report it

Fill in the form as P7, chapter 5 describes, and put the number of the tag on it. Write the fault report F-01 before you leave the bench. If a danger is on the tag, speak to the duty technician directly as well, and do not only leave a form.

If a person was hurt or could have been hurt, form F-10 is needed too; SOP-10, chapter 7 describes it. One event can thus have three forms with one number: F-01 for the fault, F-02 for the instrument and F-10 for the people.

### 3.4 Your own data

Do not throw results away, and do not use them without a check. Mark the files of this session with "suspect" and the number of the tag. The decision in chapter 5 tells you if they can be used. If a colleague used the instrument before you, the duty technician tells this person. You do not have to look for names.

### 3.5 Example of a good and a poor tag

| | Poor | Good |
|---|---|---|
| Symptom | "Doesn't work any more" | "Channel 2 shows 0 V with every probe. Channel 1 is right with the same probe" |
| Connected | Empty | "Probe A, compensation signal, nothing else" |
| Tries | "Tried many things" | "One restart, same result" |
| Danger | Empty | "None seen" |

The good tag led to a diagnosis in ten minutes: a broken contact inside the input of channel 2. With the poor one, a full session was lost, because the technician began with the power supply.

## 4 Quarantine shelf

### 4.1 Where it is and who uses it

The quarantine shelf is beside the duty technician's desk. It has a red edge and four boards. Only instruments with a tag stand on it, and every instrument on it counts as faulty, also if its tag has fallen off.

Members may bring a tagged instrument to the shelf if P5, chapter 6 lets them move it. The duty technician brings the others. Only the duty technician takes one away from it.

### 4.2 What goes to the shelf and what stays

| Object | Place |
|---|---|
| Instrument up to 10 kg that is cool, dry and has no danger on its tag | On the shelf |
| Instrument above 10 kg | Stays at its bench with the tag, until the duty technician moves it with a second person or the lifting table |
| ENV-01 | Always stays in the chamber bay; the duty technician locks its wall isolator in the off position |
| Instrument with liquid, sharp glass or residue | Stays where it is; the duty technician collects it and decides where it dries |
| Lead, probe, adapter | In the red box on the lowest board |
| Lab computer | Stays; the network plug is pulled out |
| Anything with a damaged or swollen battery | Never on the shelf; see section 4.4 |

The mass is in chapter 3 of each manual. If you do not want to lift an instrument, do not lift it. The tag alone is enough.

### 4.3 Bring an instrument to the shelf

1. Check that the plug is out, the fan stands still, and the case is no warmer than your hand.
2. Take off all leads. Put them into a bag with the number of the tag, if they may belong to the fault.
3. Carry the instrument with both hands, with the screen towards your body. If it is heavier than the limit for one person in P5, chapter 6, a second person helps. Do not stack two instruments.
4. Put it on a free place with the tag to the front. Heavy ones go on the lower boards.
5. Write the ID, the date and the number of the tag into the list at the shelf.
6. Put the lower half of the tag and F-01 into the tray on the desk.

The camera travels in its closed case. The tag goes on the case and a second one on the camera, because the two are often separated later.

### 4.4 Batteries

> **Warning:** Do not put an instrument with a swollen, leaking, hot or damaged battery on the quarantine shelf, and do not carry it through the lab. Keep people away and follow SOP-10, chapter 5.

If the battery looks normal and only the instrument is faulty, leave the battery inside. The duty technician removes it before the instrument stays on the shelf. A battery that has lost its capacity is not a danger; P10, chapter 6 deals with it.

### 4.5 Rules at the shelf

- Do not take a part from a tagged instrument to repair another one.
- Do not take leads or adapters for your own work.
- Do not switch an instrument on at the shelf, "only to look".
- If you see an instrument without a tag there, tell the duty technician. Do not guess.
- The duty technician compares the shelf with the list one time in each week.

## 5 Diagnosis and decision

### 5.1 Time and order

The duty technician decides within 7 days after the tag what happens with the instrument, and writes the decision on F-02. If the diagnosis needs longer, F-02 gets an entry with the reason and the next step. Instruments with a danger on the tag come first. After them come those that no other instrument can replace.

### 5.2 Diagnosis in six steps

1. Read the tag, F-01, the last lines of the session log and the change history of SOP-08.
2. Look at the instrument without power: feet, sockets, fuse holder, smell, screws, traces of liquid.
3. Test the protective earth and the insulation before the first switch-on, if the tag names a tingle, liquid, a fall or a damaged lead.
4. Repeat the symptom in the simplest setup, with leads that are known to be good.
5. Change one thing at a time, and write down each result.
6. Name the cause, or write honestly that none was found.

> **Warning:** Only the duty technician opens an instrument, and only after it is unplugged and its capacitors are discharged. The rules of P12, chapters 5 and 7 apply at the repair bench as well. A member who watches does not touch anything inside.

### 5.3 The four decisions

| Decision | When | What follows |
|---|---|---|
| A: no fault | The symptom had another cause, and the instrument passes its checks | Return to use, chapter 6 |
| B: repair in the lab | Cause known, part available, no protection function concerned | Repair, then chapter 6 |
| C: repair by a specialist | Protection function, measuring input, high-voltage part, or cause unknown | The tag stays on; the duty technician arranges the repair |
| D: end of use | Repair not possible, not safe or not sensible | Removed from the inventory, section 5.6 |

A fifth way, "we use it with care", does not exist. If an instrument can be used only in part, the limited release of section 6.4 describes it in writing.

### 5.4 Faults that come and go

An intermittent fault is the hardest one. The symptom is absent on the test bench, and everyone hopes that it has healed. The duty technician does this:

1. Repeat the conditions of the tag exactly: same leads, same load, same time since switch-on.
2. Warm the instrument by 120 minutes of normal use, because many contacts open only when they are warm.
3. Move the leads and plugs lightly at low voltage, with nothing connected above the limit of P12, chapter 3.
4. If the symptom does not come in three attempts, choose decision A only if the tag names no danger.
5. Mark the instrument with an orange note "under observation" for its next 5 sessions. Each user writes one line in the log.

If the fault comes back within these sessions, decision A is no longer possible. The instrument goes to C. A tingle, a smell or a failed protection is never closed as "not found". Without a cause, it goes to a specialist.

### 5.5 Results that were made before

If a fault changed measured values, somebody must look back. The calibration coordinator finds the last moment when the instrument was certainly right: the last check measurement, the last calibration or a comparison with another instrument. All sessions after this moment are in doubt. P9, chapter 7 describes how they are assessed.

| Kind of fault | Do older results need a look? |
|---|---|
| Broken display, fan, handle | No |
| Input overloaded or damaged | Yes, from the event |
| Slow drift, failed check | Yes, from the last good check |
| Firmware fault | Yes, from the installation; see SOP-08, chapter 6 |
| Faulty lead or probe | Yes, for all results with this lead |

### 5.6 End of use

1. The data steward saves files that a project still needs. Then the duty technician deletes all stored data and settings.
2. Batteries are removed and handled by P10, chapter 6.
3. The mains lead is cut off after it has been unplugged, so that nobody can switch the instrument on again.
4. The instrument gets a label "End of use" and leaves by the waste rules of P10, chapter 7.
5. F-02 is closed with the reason.

Usable knobs, feet and covers may be kept as spare parts. Parts of a protection function are never used again.

### 5.7 Case: two tags for one cause

SIG-01 got a tag for a level that was too low. Two days later, SPA-01 got one for the same symptom. The two diagnoses found no fault. Then the technician compared the tags. Both named the same 1 m cable, which lay again at the bench, because nobody had tagged it.

The cable had a loose centre contact. It lost 6 dB above 1 GHz, and less when it was straight. The two instruments were released by decision A, and the cable went to D. Since then, the field "What was connected" is no longer optional, and a cable that belongs to a doubt goes into the bag with the number of the tag.

## 6 Return to use

### 6.1 The rule

An instrument returns to use only when the duty technician has signed F-02 and has taken off the tag. After an electric shock or tingle, a fire, smoke, liquid inside, or the failure of a protection, the safety coordinator signs as well. Two signatures from one person do not count.

### 6.2 Checks before the signature

| What happened | Check before the release | Who |
|---|---|---|
| Every case | Visual check, self-test, normal function with a known signal | Duty technician |
| Cover opened, fall, liquid, tingle, new mains part | Protective earth and insulation | Duty technician |
| Repair in the measuring path, or values in doubt | Verification or a new calibration | Calibration coordinator |
| Firmware changed or loaded again | The check of SOP-08, chapter 5 | Duty technician |
| Protection function repaired | Test of this function by the harmless way in SOP-08, chapter 5 | Duty technician, with the safety coordinator |
| Decision A | The action of the tag repeated three times without the symptom | Duty technician |

A self-test alone is not enough for a release. It tests the electronics that the maker thought of. It does not see a loose socket or a wrong level at the output.

### 6.3 Steps of the release

1. Do the checks of section 6.2 and write the results on F-02.
2. Compare settings and firmware version with the manual.
3. Sign, and get the second signature if section 6.1 asks for it.
4. Remove the tag and join its two halves.
5. Bring the instrument back to its bench, connect it, and check its free space.
6. Cross out the line in the list at the shelf.
7. Tell the person who wrote the tag what the cause was.

Step 7 looks like a courtesy, and it is more. People who get an answer report the next doubt earlier.

### 6.4 Limited release

Sometimes one part of an instrument is faulty and the rest is certainly good: one of four channels, one range, or the network connection. The duty technician may then release it with a limit. These conditions must all be true:

1. The faulty part has nothing to do with a protection or with the mains supply.
2. The fault cannot change the values of the other parts. The calibration coordinator confirms it.
3. An orange label at the faulty part says what must not be used, for example "Channel 3: do not use".
4. A limited release ends at most 30 days after the release and is not renewed.

An orange label has nothing to do with the colours of the calibration labels in P9, chapter 2. When the date has passed, the red tag comes back.

### 6.5 The first session after a release

Look for the orange note or label before you start. Do the start check of SOP-01, chapter 3 with special care, and measure one value that you know. If the old symptom comes back, tag the instrument at once, without a second try. Write the number of the earlier tag on the new one.

## 7 Exceptions

### 7.1 Leads, probes and small parts

A damaged lead gets a tag or goes directly into the red box, with a piece of paper that names the damage. A new lead is quicker than a diagnosis, so most of them go to D after a short look. P10, chapter 3 describes how you get a new one. Never repair a mains lead or a safety test lead with tape.

### 7.2 Things that belong to a member

This procedure does not take a private board or device into quarantine. But if it was connected to a lab instrument when the fault happened, name it on the tag. It may have caused the fault and could damage the next instrument. Do not connect it to another lab instrument before the diagnosis.

### 7.3 A fault during a measurement that must go on

No measurement is a reason to use a suspect instrument. You have three choices: stop, change to another instrument that can do the task, or wait for the diagnosis. If you change, measure one point with a known value first, and write into the report where the change took place.

### 7.4 Faults of the building

A lamp, a door, a fan of the ventilation or a wall socket is not an instrument. Report it to the duty technician with F-01. If it makes a bench unsafe, hang a red tag at the bench. The bench is then in quarantine like an instrument, and nobody works there.

### 7.5 The duty technician cannot be reached

Tag the instrument, pull the plug if this is safe, leave the form in the tray, and tell the front desk. The front desk passes the message on. If the duty technician cannot be reached, the instrument stays tagged, and nobody else can release it, also not a Level 3 member.

If the fault is a danger for people, do not wait for the duty technician. SOP-10, chapter 2 names the contact points.

### 7.6 Questions that often come up

| Question | Answer |
|---|---|
| The tag has gone, and the instrument works. May I use it? | Look into the list at the shelf or ask the duty technician. Without a release, it is still in quarantine |
| I tagged it by mistake. May I take the tag off? | No. Tell the duty technician, who can release it in some minutes |
| May I finish my series and tag it then? | No. Values after a doubt are worth nothing |
| Do I get into trouble if I caused the fault? | The form asks what happened and not who is guilty. A fault that is hidden is the real problem |
| May I watch the diagnosis? | Yes, if the duty technician agrees. It is a good way to learn |

### 7.7 Records

| Record | Kept where | How long |
|---|---|---|
| F-02, both halves | Maintenance folder of the instrument | As long as the lab has the instrument |
| F-01 | As P7, chapter 7 describes | As P7 describes |
| List at the shelf | At the shelf; full pages in the maintenance folder | As long as F-02 |
| Suspect data | Project folder, with the number of the tag in the name | Until the decision, then by P8, chapter 5 |

Twice a year, the duty technician reads all closed tags together. Three tags with the same cause within one year are a reason to change a procedure, a cable type or the training.
