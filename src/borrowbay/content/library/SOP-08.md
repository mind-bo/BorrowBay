# SOP-08 Firmware and software changes

Version 1, effective 2026-09-15. This procedure applies to the firmware of every instrument in the lab and to the software on the lab computers. The duty technician owns it.

## 1 Purpose and scope

### 1.1 Why a change needs a procedure

New firmware can correct a fault, and it can also change a default value, a file format, a filter or a correction without a word on the screen. A member who measures before and after such a change compares two different instruments. This procedure makes sure that everybody knows which version is in use, that the instrument still measures correctly after a change, and that the lab can go back.

### 1.2 What counts as a change

| Action | A change under this procedure? |
|---|---|
| New or older firmware in an instrument | Yes |
| New version of a capture program or viewer on a lab computer | Yes |
| New driver, library or operating system update on a lab computer | Yes |
| New definition of a calibration kit or of a correction table | Yes |
| Option or licence that opens a function | Yes |
| Setup file of a member, stored in a setup memory | No |
| Own script in the project folder that sends commands to an instrument | No, if it installs nothing |
| Date and clock of an instrument | No, but write it into the session log |
| New battery, lens, probe or cable | No |

If you are not sure, treat it as a change and ask the duty technician.

### 1.3 The approved version

Each instrument has one approved firmware version. It is in chapter 9 of its manual. Only this version is used for measurements. A newer version is not better until the lab has checked it, and an older one is not "good enough" because it still starts.

Before a measurement that goes into a report, compare the version on the screen with the manual. If they differ, do not measure. Tell the duty technician, who finds out if the manual or the instrument is wrong.

### 1.4 Words used here

| Word | Meaning |
|---|---|
| Firmware | The program inside an instrument |
| Release | The written decision that members may use the instrument again |
| Backup | A copy of settings, correction data and the installed version, made before the change |
| Reference reading | The same measurement on the same object before and after the change |
| Installer | The person who carries out the change |

## 2 Who may change what

### 2.1 The rule for members

> **Warning:** Members never install, accept or start an update on an instrument or a lab computer, also if the screen offers it. Choose **Not now**. An update that stops in the middle can leave an instrument without a working protection.

The training level makes no difference. A Level 3 member may run high-energy setups, and still does not update a power supply.

### 2.2 Roles

| Role | Task |
|---|---|
| Member | Finds a need, writes the request F-05, tells about odd behaviour after a change |
| Duty technician | Checks the request, makes the backup, installs, does the function check, releases the instrument |
| Calibration coordinator | Decides if a change touches the calibration; does the verification that a manual asks for |
| Safety coordinator | Agrees to each change of PSU-01, SMU-01, ELD-01 and ENV-01 before it starts |
| Data steward | Agrees to new software on a lab computer, checks file formats and access to the lab share |

The four instruments in the fourth row have protection functions in their firmware: an interlock, a voltage or current limit, a cut-off or a door lock. A mistake there can hurt a person and not only a result.

### 2.3 Two people for one release

The installer and the person who repeats the reference reading are two different people. The second person can be a member who knows the instrument. Somebody who has worked for an hour on an installation wants it to be right, and does not see a small deviation as clearly.

### 2.4 Software on lab computers

A lab computer that belongs to an instrument is a part of this instrument; P5, chapter 2 describes its use. On these computers:

- Members run the installed programs and their own scripts from the project folder.
- Members do not install programs, drivers, browser extensions or fonts, and do not change the network settings.
- Automatic updates of the operating system are switched off. The duty technician installs them in a planned change.
- If a script needs a library that is missing, ask for it with F-05. Do not copy it into a system folder.

A script that needs a password must not contain it. The data steward can explain another way.

### 2.5 Software of members on their own computers

This procedure does not control a member's own computer. But a program there that sends commands to an instrument can still do harm. It must not send firmware files, change network settings of the instrument, or switch off a limit. Ask the duty technician for the list of commands that are blocked by agreement.

## 3 Request and preparation

### 3.1 Write the request F-05

Every change starts with form F-05, also if the duty technician has the idea. Fill in these fields:

1. Instrument or computer, with its ID.
2. Installed version and wanted version.
3. Reason: which fault, which missing function, which warning.
4. What you expect to be different after the change.
5. Who uses the instrument in a running project, if you know it.
6. An example file or a picture that shows the problem.

A good reason describes a problem: "The CSV file of a long record loses its last line." A weak reason describes a wish: "A new version is out." The second one is refused in most cases.

Send the form to the duty technician. The answer comes within 7 days and is one of four: accepted with a planned date, accepted together with a later change, more information needed, or refused with a reason.

### 3.2 Decide if the change is worth it

The duty technician reads the notes for the new version completely and answers these questions on F-05:

| Question | If the answer is yes |
|---|---|
| Does it correct a fault that touches safety? | High priority; the safety coordinator is told at once |
| Does it change a measured value, a filter, a default or a correction? | The calibration coordinator decides about the check |
| Does it change a file format or a command? | The data steward tests old files and scripts |
| Can the instrument go back to the present version? | Note the way. If the answer is no, all owners must agree |
| Is a long series of measurements running in a project? | Wait for its end, if safety allows it |

A version that the lab cannot take back needs the written agreement of the safety coordinator, the calibration coordinator and the data steward.

### 3.3 One change at a time

Change one instrument at a time, and only one thing in it. If the firmware of an analyzer and the driver on its computer change on one day, nobody can say which of them caused a new error.

If two changes depend on each other, as with LOG-01 and its capture program, plan them as one change with one backup and one check. Write the correct order on F-05.

### 3.4 Get and check the file

1. Get the file only from the source that is recorded in the maintenance folder of the instrument. A file from a forum, a colleague or a search result is not used.
2. Compare the checksum of the file with the published one. If there is none, load the file two times in two different ways and compare the two copies.
3. Scan the file at the scan station.
4. Store it in the maintenance folder with its version number and date.
5. Put it on a stick that has no other files. For VNA-01, use only the stick that MAN-VNA-01, chapter 9 names.
6. Read the installation notes until the end, also the part about errors.

> **Warning:** Do not install a file with a wrong checksum, and do not try it "to see if it works". Delete it from the stick and tell the data steward.

### 3.5 Make the backup

1. Write down or photograph the version screen and all option numbers.
2. Copy the setup memories to the maintenance folder. Do not forget setups with names of projects.
3. Export the correction data and the calibration constants, if the instrument allows it.
4. Note the network settings.
5. Copy all files of members from the internal storage into the project folders. Some updates erase the storage.
6. Check that a copy can be read: open one setup file and one data file from the share.
7. Store the backup in two places: in the maintenance folder on the lab share and on the backup stick of the duty technician.

A backup that nobody has opened is a hope and not a backup. The lab keeps the installation files and backups of the last two approved versions for each instrument.

### 3.6 Take the reference reading before the change

Choose a measurement that is easy to repeat and that touches the main function. Use a check standard of P9, chapter 5 if there is one. Warm up the instrument as its manual says, take five readings, and write down the mean value, the spread, the settings and the cables.

| Instrument | Suitable reference reading |
|---|---|
| OSC-01 | Amplitude and frequency of the compensation signal |
| CAM-01 | Tape on a metal block at room temperature, and the ice cup |
| LOG-01 | Frequency and duty cycle of a known clock |
| SPA-01, SIG-01 | A known level at one frequency through one cable |
| VNA-01 | A known attenuator after a full correction |
| PSU-01 | Two voltages without a load, measured with DMM-01 |
| DMM-01, LCR-01 | One check standard in two ranges |
| SMU-01 | Current through a known resistor at a low voltage |
| ELD-01 | Current at a small power, measured with a shunt |
| ENV-01 | Air at 25 °C beside an independent sensor |

Without this reading, a later statement such as "it has always shown that" has no value.

## 4 Installation

### 4.1 Before you start

1. Check that F-05 is accepted and has all signatures of section 3.2.
2. Put the sign "Update in progress - do not touch" on the instrument.
3. Remove all probes, cables, loads and test objects. Discharge what has to be discharged.
4. Switch all outputs off. ENV-01 must be empty, at room temperature, and in the state **Idle**.
5. Check the power. The plug must sit firmly, and nobody works on the bench circuit. The battery of CAM-01 must be charged to at least 80 %, and the camera must also be connected to its charger.
6. Read the time for the installation in the notes, and plan twice this time.
7. Close programs that talk to the instrument over the network.

### 4.2 Install

1. Insert the stick or open the update page, as the installation notes describe.
2. Compare the version that the instrument offers with the version on F-05. If they differ, stop here.
3. Start the installation, and write down the time.
4. Stay with the instrument. Do not press keys, do not pull the stick, and do not switch the bench off.
5. When the instrument starts again, wait until its self-test has ended.
6. Read the version screen. Take a picture of it for F-05.
7. Remove the stick.

> **Warning:** During an installation, never switch the instrument off, not even with a dark screen; wait at least 30 minutes after the last visible progress. The exception is danger: with smoke, heat or a smell, follow SOP-10 at once.

### 4.3 If the installation stops

| What you see | Action |
|---|---|
| Message "file not valid" | Remove the stick; the old version is still there. Compare the checksum again |
| Progress stands still | Wait as the warning in section 4.2 says. Then call the support address in the maintenance folder before you do anything else |
| The instrument starts again and again | Wait as the warning in section 4.2 says. If it goes on, the duty technician switches it off and tags it as SOP-09, chapter 3 describes |
| Version is right, but settings are gone | Load the backup; go on with chapter 5 |
| Self-test fails after the installation | Repeat it one time. If it fails again, go to chapter 6 |

Do not try a second installation "over the first one" without the agreement of the duty technician. The second try destroys the traces that show what went wrong.

### 4.4 Restore the settings

1. Set the date, the clock and the network address.
2. Load the setup memories from the backup.
3. Compare three setups with the notes in the backup. New firmware can read an old file and set one field to a new default.
4. Load the correction data only if the notes for the new version allow it. Otherwise the calibration coordinator makes new data.
5. Check that all options are active.
6. Check that every protection function is on, and that its limits have the values from before.

### 4.5 Changes on a lab computer

The steps are the same, with four additions. Close all programs and copy open files. Make a restore point or a copy of the disk. Install with the administrator account, and sign out of this account afterwards. Then open the program with an ordinary member account, because a program that works only for the administrator is not finished.

### 4.6 Worked schedule

The table is the record of a change of DMM-01. The instrument was in standby before, so it was ready for the first reading.

| Step | Time used |
|---|---|
| Backup, copy of files, version picture | 15 minutes |
| Reference reading before the change, instrument already warm | 10 minutes |
| Installation | 12 minutes |
| Settings restored, network checked | 8 minutes |
| Warm-up after the restart, as MAN-DMM-01, chapter 4 asks | In addition; not counted here |
| Function check | 10 minutes |
| Reference reading by the second person, release, label | 15 minutes |

The sum is 70 minutes without the warm-up, although the installation itself took 12. The first plan had only counted the installation. For an instrument with a long warm-up, the restart decides the plan.

## 5 Check after the change

### 5.1 The general rule

After a firmware change, every instrument whose manual gives no other check gets a function check of 10 minutes before a member uses it. The duty technician does it. The time starts when the self-test has ended. The result goes on F-05.

A manual can ask for more. For SMU-01, MAN-SMU-01, chapter 9 has a special rule, and this rule replaces the function check. A stricter rule in a manual always comes first.

### 5.2 The function check, step by step

| Step | What to do | Time | Passed if |
|---|---|---|---|
| 1 | Compare version, options, clock and network address with F-05 | 1 minute | All agree |
| 2 | Load one setup and change three settings by hand | 1 minute | The screen follows |
| 3 | Measure or produce one known signal in two ranges | 4 minutes | Both values are plausible |
| 4 | Trigger one harmless protection or warning, as section 5.3 describes | 2 minutes | It reacts |
| 5 | Store a file, send it to the share, open it on a computer | 1 minute | The file is complete |
| 6 | Send one command from a computer, if the instrument has remote control | 1 minute | The answer is right |

If one step fails, the check has failed. Do not repeat only the failed step until it passes. Find the reason, and then do all six steps again.

### 5.3 Harmless ways to test a protection

> **Warning:** Test a protection only at low voltage and low energy, with no person and no test object connected. Never create a real overload, a short circuit of a strong source or a door opening during a run to see if the protection works.

| Instrument | Harmless test |
|---|---|
| PSU-01 | Set the overvoltage limit to 5 V, no load, and raise the output slowly to 6 V. The output must switch off |
| SMU-01 | The calibration coordinator tests the interlock during the verification |
| ELD-01 | Set the lowest voltage limit above the voltage of a small source of 5 V and 0.5 A. The load must switch off |
| ENV-01 | Empty chamber at 25 °C, upper limiter at 30 °C, set point 38 °C. Heating must stop with a message when the air reaches the limiter |
| OSC-01, LOG-01 | No protection to test; check a warning, such as a full memory or a missing signal |
| All others | Remove the reference or the signal, and look for the warning |

After the test, set each limit back and write its value down.

### 5.4 Compare the reference reading

The function check shows that the instrument works. The reference reading shows that it still measures as before. Both are needed before a member reports a value; P9, chapter 2 says how the calibration label counts until then.

1. The second person warms up the instrument as its manual says.
2. The setup, the cable, the object and the settings are those of section 3.6.
3. Take five readings and calculate the mean value.
4. Compare the two mean values.

| Difference between before and after | Decision |
|---|---|
| Within the spread of the readings | Release |
| Larger than the spread, but within half of the accuracy in the manual | Release, with a note on F-05 and in the manual |
| More than half of the accuracy | No release; the calibration coordinator decides |

**Example.** A multimeter showed 9.99992 V before the change and 9.99997 V after it, with a spread of 0.00003 V. The difference is 50 µV. The accuracy that follows from MAN-DMM-01, chapter 7 at this point is ±400 µV. Half of it is 200 µV, so the instrument is released with a note.

### 5.5 Update the documents

The instrument is not released before the documents fit:

1. The approved version in chapter 9 of the manual is changed, with a new version number of the manual.
2. Each value of the manual that the change touches is changed too: default values, codes, menus, durations.
3. The label on the instrument shows the version and the date of the change.
4. The change history in the maintenance folder has a new line.
5. The old printed copies are removed from the bench.

If the manual cannot be ready, an orange note on the instrument with the differences is enough for up to 14 days. After that, the instrument stops until the manual is right.

### 5.6 Release

The duty technician signs F-05, removes the sign and informs the members who were named on the form. The message says three things: the new version, what is different, and what to do if something looks odd.

For the first 10 sessions after the change, each member writes one line about the behaviour of the instrument in the session log F-11, also if all was normal. The duty technician reads these lines and closes F-05 after the tenth.

## 6 Return to the earlier version

### 6.1 When to go back

Go back to the earlier version in each of these cases:

- Go back to the earlier version if the self-test or the function check has failed twice.
- A protection function does not react, or reacts at another value.
- The reference reading is outside the accuracy of the manual, and the calibration coordinator finds no other reason.
- Files or scripts that a running project needs cannot be used, and no simple conversion exists.
- The instrument stops or restarts by itself during the first 10 sessions.

A protection that does not react is not a matter for a discussion. The instrument goes out of use at once by SOP-09, chapter 3, and nobody uses it "for low voltages only".

### 6.2 Steps

1. Write on F-05 why the change is taken back.
2. Copy the files that were made with the new version. Mark them, because the old version may not open them.
3. Read the notes of the earlier version. Some instruments need a special key or an intermediate version.
4. Install the earlier version with all steps of chapter 4.
5. Load the backup from before the change, not the settings of the new version.
6. Do the check of chapter 5 completely, with the reference reading. The way back is a firmware change like every other one.
7. Set the approved version in the manual and on the label back.
8. Tell the members, and say which data are affected.

### 6.3 If there is no way back

Some instruments refuse an older version. Then the instrument has only three ways: a corrected newer version, a repair by a specialist, or a limited release. A limited release names in writing what the instrument may be used for. It is possible only if every protection works and the calibration coordinator agrees.

### 6.4 Results from the time between

Data that were measured with a version that is taken back are not worthless, but they are under suspicion. The duty technician lists the sessions from the log. The owners of the data are told, and each one compares at least one important value with a repeated measurement. P9, chapter 7 describes what happens with results that are out of tolerance.

### 6.5 Case: averages that were too smooth

After an update of an analyzer, the noise floor looked 2.5 dB lower than before. Two members were pleased. The third compared it with the reference reading and asked why.

The notes for the version had a line about "improved averaging". The analyzer now took the mean of the levels in dB and no longer the mean of the powers. For noise, the mean of dB values lies about 2.5 dB below the true mean power. The hardware was the same. The lab had a choice between going back and a new default setting. It chose the setting for power averages, corrected the manual, and marked the reports of four sessions. The check after the change had passed, because its test signal was strong. Since then, the reference reading for SPA-01 also has one value of the noise floor.

## 7 Problems and exceptions

### 7.1 An instrument has updated itself

This can happen after a wrong key or by an automatic function.

1. Do not measure any more. Save nothing over older files.
2. Write down the version, and what you saw and pressed. Nobody is blamed for a report.
3. Tell the duty technician.
4. The duty technician makes F-05 afterwards, and does the full check of chapter 5 or goes back by chapter 6.
5. The function that started the update is switched off.

### 7.2 Urgent change for safety

If a fault in a version can hurt a person, the instrument stops first. It gets a tag by SOP-09, chapter 3. The update may then follow without a written request, if the safety coordinator agrees by telephone. F-05 is written before the instrument is released. The backup, the function check and the reference reading are never left out, also for an urgent change.

### 7.3 An update by a specialist

If a specialist changes the firmware during a repair or a calibration, the instrument comes back with a version that nobody asked for. For this reason, the duty technician reads the version on every instrument that was in service. If it has changed, chapters 5 and 6 apply as for a change by the lab.

### 7.4 Trying a new version

A test version, a beta version or modified firmware is not installed on an instrument that members use. No exception exists for a member who wrote it. If a project develops its own firmware for its own board, this procedure does not apply to that board.

### 7.5 Troubleshooting after a change

| Symptom | Likely cause | Help |
|---|---|---|
| A script gets no answer | Network address or port has changed | Compare with the backup and with chapter 9 of the manual |
| A script gets an answer, but the numbers are in the wrong place | Order of values or decimal sign changed | Read the notes; correct the script and tell its owner |
| Old setups open with odd settings | New field with a default value | Set it by hand and store the setup under a new name |
| Program on the computer does not start | Version of the program and the instrument do not fit | Install the pair as one change (section 3.3) |
| Values are right, the graph looks different | New colours, scale or smoothing | Compare the raw data and not the picture |
| Function has disappeared | Option not active | Compare the option numbers with the backup |

### 7.6 Records

| Record | Content | Kept |
|---|---|---|
| F-05 | Request, answers of section 3.2, signatures, pictures, results of chapter 5 | In the maintenance folder, for as long as the lab has the instrument |
| Change history | Date, old and new version, installer, second person, number of F-05 | In the maintenance folder, one line for each change |
| Backup | Settings, constants, installation file | As section 3.5 says |
| Session log F-11 | Behaviour in the first sessions | As SOP-01, chapter 6 describes |

In a report, name the firmware version if you compare results from before and after a change. One line saves the reader a long search.
