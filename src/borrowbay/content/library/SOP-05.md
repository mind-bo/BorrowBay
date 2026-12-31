# SOP-05 High-current setups

Version 1, effective 2026-09-15. This procedure applies to high-current setups with PSU-01, ELD-01 or SMU-01 at benches 6 and 7. The duty technician owns it, and the safety coordinator approves changes of its safety rules.

## 1 Purpose and scope

### 1.1 Why current has its own procedure

A supply with 5 V feels harmless. At 40 A, the same supply heats a loose screw until the insulation beside it melts, and a ring that bridges two terminals burns the finger inside it. The dangers of a high current are heat, arcs and flying metal.

A bad joint makes no noise, and the display still shows the right current. This procedure therefore puts checks before and during the run.

### 1.2 What counts as a high-current setup

A setup with PSU-01, ELD-01 or SMU-01 is a high-current setup if a current of 10 A or more can flow in any part of it. "Can flow" includes three cases:

- the planned current, continuous or as a pulse;
- the current that a source gives into a short circuit, for example from a cell pack or a large capacitor;
- the current that flows if a setting is wrong, up to the limit that you have set at the source.

A setup with a planned current of 3 A is thus a high-current setup if its source is a pack of cells without a fuse. It is not one if PSU-01 feeds it with a current limit of 4 A and nothing else stores energy.

### 1.3 What applies in addition

| Topic | Document |
|---|---|
| Limits of the instruments | Chapter 3 of each manual |
| Any voltage above the limit for live work | P12, chapters 3, 5 and 6 |
| Cells and batteries | P10, chapter 6; for a test with ELD-01 also MAN-ELD-01, chapter 2 |
| Emergency | SOP-10 |

If two rules differ, P12, chapter 1 says which one to follow. For a high-current setup, several rules in this procedure are stricter than the common ones. Each of them says so.

### 1.4 Course of a session

| Phase | Chapter | Usual time |
|---|---|---|
| Plan, fill in the first half of F-08 | 3 | Before the session |
| Build the setup with everything off | 4 | 15 min |
| Start in steps, joint and warm check | 5 | 20 min |
| Measurement | 5 | As planned |
| Shut-down and dismantling | 6 | 8 min |

A first setup needs 43 minutes without any measurement. Plan the wiring on paper before you come, and cut and crimp nothing at the bench.

## 2 People and roles

### 2.1 Who may work

Leading a high-current setup needs Level 3 with every source, PSU-01 included. This is stricter than the general rule in P6, chapter 3 and than the current limit in MAN-ELD-01, chapter 2.

| Role | Task |
|---|---|
| Operator | Plans, builds, fills in F-08, operates the instruments |
| Second person | Checks the setup before the start, watches, presses the stop button if needed |
| Duty technician | Hands out fuses for the setup, resets breakers, helps with unusual plans |
| Safety coordinator | Agrees to an exception from section 7.6 before the setup is built |

### 2.2 Visitors

> **Warning:** A visitor never operates a high-current setup, not even under direct supervision. This rule is stricter than the general permission in P11, chapter 5, and it applies to every setup of section 1.2.

A visitor may watch from a distance of 2 m while the setup is on. A visitor may help with the cables on paper, read values aloud and write them down. A visitor is never the second person, because the second person must act without asking.

While the setup is on, a supervisor who meets P11, chapter 3 looks after the visitor, not the operator.

### 2.3 Clothing and tools

1. Take off rings, bracelets, watches with metal and long necklaces before you touch the setup. A ring between two terminals becomes hot faster than you can pull the hand away.
2. Tie back long hair.
3. Wear safety glasses during the start and whenever a cell is part of the setup.
4. Use tools with insulated handles. Keep only the tool that you need on the bench.
5. Put loose screws and washers into a dish.

## 3 Planning and second person

### 3.1 Four questions

Answer these questions on paper before you choose a cable:

1. What is the largest current that can flow, in normal use and in a fault?
2. Which part limits it: a setting, a fuse, or nothing?
3. What stores energy: a cell, a capacitor, a motor, a coil?
4. How do I switch off if the display does not react?

The answer to question 1 also decides whether section 1.2 makes it a high-current setup. If the answer to question 2 is "nothing", the plan needs a fuse. Section 4.5 explains it. If the answer to question 4 is "I pull out the cable", the plan is wrong, because an opened connection draws an arc.

### 3.2 Second person

> **Warning:** For every high-current setup, a second person must be present above 25 A, whatever the voltage is. P12, chapter 5 asks for a second person only above a voltage limit. This rule is stricter and applies in addition.

The second person must meet these conditions:

- a member with a valid level, at least the lowest one that allows work at a bench;
- knows the red button at the bench and has touched its cover before the start;
- the second person stands or sits within 3 m of the setup, with a free way to the button;
- does no other work and carries no headphones.

The second person stays from the first switching-on until the voltage check in section 6.3 at the end of the session is done. If this person must go, switch off first. The name goes into F-08.

Up to 25 A, this procedure does not require a second person. P12 may still ask for one because of the voltage.

### 3.3 The high-current check F-08

F-08 is a form with two halves. Fill in the first half while you plan and the second half at the bench. Each high-current setup needs a new one.

| First half: plan | Second half: at the bench |
|---|---|
| Largest current, planned and in a fault | Joints tightened, by whom |
| Voltage | Voltage drop of each joint |
| Cross-section and length of each lead | Temperatures of the warm check |
| Calculated voltage drop | Name of the second person, if needed |
| Fuse: place and rating | Voltage after the shut-down |
| Stored energy and how it is removed | Events and changes |

Keep the form at the bench during the run. Afterwards, put it into the F-08 folder at bench 6 and a scan into your project folder.

If you change a cable, the source or the largest current, the form is no longer valid. Start a new one. A change of the voltage at the same current needs only a new line, as long as it stays below the limit in P12, chapter 3.

### 3.4 Example of a plan: a 5 V supply at 40 A

A member wants to load a supply of the own project with ELD-01, up to 40 A.

| Question | Answer |
|---|---|
| Largest current | 40 A planned. The supply limits itself at 48 A |
| Power | 5 V x 40 A = 200 W; compare with MAN-ELD-01, chapter 3 |
| Second person | Needed, since 40 A is above the limit in section 3.2 |
| Lead | 10 mm², 1.2 m for each direction |
| Voltage drop in the leads | 2.4 m x 1.8 mΩ x 40 A = 0.17 V |
| Voltage drop in four good joints | 4 x 0.5 mΩ x 40 A = 0.08 V |
| Voltage at the load | About 4.75 V |
| Fuse | Not needed: the supply limits below the value for this lead in section 4.5 |

The plan shows one more point. The display of the load will read 4.75 V, although the supply gives 5.00 V. For the regulation of the supply, the sense wires must go to its own terminals.

## 4 Cables and terminals

### 4.1 Cross-section

This table is for a single flexible copper lead in free air at up to 30 °C in every high-current setup of the lab. The values are chosen for cool terminals and a small voltage drop, so they are more careful than those in many tables for fixed wiring.

| Largest continuous current | Smallest cross-section | Resistance of 1 m | Heat in 1 m at this current |
|---|---|---|---|
| 10 A | 2.5 mm² | 7.2 mΩ | 0.7 W |
| 16 A | 4 mm² | 4.5 mΩ | 1.2 W |
| 25 A | 6 mm² | 3.0 mΩ | 1.9 W |
| 40 A | 10 mm² | 1.8 mΩ | 2.9 W |

- Take the next row if your current lies between two rows. For 18 A, use 6 mm².
- The insulation must be made for at least 90 °C. The lab leads with a silicone cover fulfil this.
- Do not run the lead under a mat, through foam or in a tight coil. The values are for free air only.
- A cable without a printed cross-section is not used in these setups.

### 4.2 Length

In a high-current setup, each lead is at most 2 m long. For both directions together, this is 4 m of copper. With the cross-sections of section 4.1, the voltage drop in the leads then stays at or below about 0.3 V.

Calculate the drop for your own case: resistance of 1 m, times the length of both leads, times the current.

**Example.** PSU-01 feeds a converter with 12 V and 20 A over leads of 1.5 m. The table asks for 6 mm². The drop is 3 m x 3.0 mΩ x 20 A = 0.18 V, and the leads give off 3.6 W. With thin test leads of 1.5 mm², the resistance is 12 mΩ for each metre. The drop would be 0.72 V and the heat 14.4 W, enough to make the leads soft in a bundle.

If the voltage at the object must be exact, use the sense wires of PSU-01. They correct the voltage and not the heat. MAN-PSU-01, chapter 3 has the limit for the drop that they can correct.

### 4.3 Path of the leads

1. Lay the two leads of a circuit side by side, and twist them loosely with about five turns for each metre. A wide loop has more inductance and disturbs other instruments.
2. Fix them at the bench edge with a strap, so that no weight hangs on a terminal.
3. Keep them away from hot heat sinks and from the outlet of ELD-01. The air there can soften ordinary insulation.
4. Do not cross a walkway.
5. Mark plus and minus at both ends, also if the colours are clear.

### 4.4 Terminals and joints

| Connection | Highest continuous current in a high-current setup |
|---|---|
| Crocodile clip, spring hook, needle probe | Never used to carry the current |
| 4 mm plug, fully pushed in, not stacked | 10 A |
| Crimped ring lug under a bolt | The value of the lead |
| Rear clamp of PSU-01, with a lug or a ferrule | The value of the lead |
| Bare wire under a screw or clamp | Not used |

> **Warning:** Put a tool on a terminal of a high-current setup only after the shut-down and the voltage check in chapter 6. A spanner that slips can join two terminals and weld itself to them.

1. Choose a ring lug that fits the bolt and the cross-section. Do not cut strands off to make a lead fit.
2. Look at the crimp. The copper must end just behind the barrel, and no strand may stand out. Pull hard at it by hand.
3. Wipe both contact surfaces with a dry lint-free cloth. Remove dull oxide from your own lug with a fine abrasive pad, away from the instrument.
4. Put the lug directly on the contact surface. The washer goes between the lug and the nut and never between the two current paths.
5. Tighten the bolt with the torque wrench from bench 6. Hold the terminal still, so that it does not turn in the instrument.
6. Mark the bolt and the lug with a line of paint pen. A shifted line shows a loose bolt.
7. Put the insulating cap on. No metal under voltage may be open where a tool can fall on it.

| Bolt | Torque |
|---|---|
| M5 on the distribution bar of bench 6 | 3 N·m |
| M8 on the distribution bar of bench 6 | 10 N·m |
| Bolts of ELD-01 | See MAN-ELD-01, chapter 4 |

### 4.5 Fuse for a source without a limit

A cell, a pack or a charged capacitor bank has no setting that limits its current. A fuse must do this work. The rule applies to every such source in a high-current setup.

1. Place the fuse in the plus lead, at most 20 cm from the source. The lead before the fuse has no protection, so it must be short and insulated.
2. Choose a fuse for direct current with a voltage rating above the highest voltage of the source.
3. Choose the current from the table. The fuse protects the lead and not your circuit.

| Lead | Largest fuse | Heat in 1 m at this value |
|---|---|---|
| 2.5 mm² | Fuse of at most 15 A | 1.6 W |
| 4 mm² | Fuse of at most 20 A | 1.8 W |
| 6 mm² | Fuse of at most 30 A | 2.7 W |
| 10 mm² | Fuse of at most 50 A | 4.5 W |

These values lie above those in section 4.1, which are chosen for cool terminals. The lead can carry more than the fuse value: its insulation stays below its 90 °C. The planned current still follows section 4.1.

The duty technician hands out the fuse with its holder and also replaces a blown one. An ordinary fuse for alternating current can fail to put out the arc of a direct current. Do not use one from another box.

### 4.6 Two leads in parallel

Two leads in parallel share the current only if they are equal. In a high-current setup, both must have the same type, length and lugs, and each must be good for 60 % of the full current by section 4.1. For 40 A, each lead then needs a cross-section for 24 A, thus 6 mm². Three or more leads in parallel are not used.

### 4.7 Pulses with SMU-01

SMU-01 reaches the range of this procedure only with short pulses. Its average current stays small, so heat in the leads is not the problem. Three points are different from the rest of this chapter:

- A cross-section of 2.5 mm² is enough for each pulse of SMU-01, and the warm check of section 5.5 is not needed.
- For pulses of SMU-01, the leads are at most 1 m long and twisted tightly. Their inductance rounds the edge of the pulse.
- Connect four wires. The two sense wires meet the part between the current contacts and the part itself.

The people, the clothing and the shut-down follow this procedure without a change. The interlock and the pulse limits are in MAN-SMU-01, chapters 2 and 3.

## 5 Start and run

### 5.1 Check before the first switching-on

Do this check with all outputs off. If a second person is needed, this person reads the lines aloud and the operator points at the place.

1. Polarity: follow each lead with your finger from end to end.
2. Joints: try to turn each lug by hand. It must not move.
3. Caps on, tools and loose metal away.
4. Fuse in place, with the right number on it, if the source needs one.
5. Free space behind the instruments as in chapter 4 of their manuals. High power needs more air.
6. Nothing that burns easily within 50 cm: no paper, no alcohol, no foam.
7. Red button free, and everyone knows where it is.
8. No other large load on the circuit of the bench. P12, chapter 8 describes it.

> **Warning:** The red button cuts the mains of the benches. It does not switch off a cell, a pack or a charged capacitor. For such a source, the plug or the isolator beside the fuse must be within reach.

### 5.2 Start with PSU-01 and a load

This order makes a mistake visible while the current is still small.

1. Switch the load off, or set ELD-01 to zero current with its input off.
2. Set the voltage at PSU-01. Set the current limit to 1 A. Set the overvoltage protection by MAN-PSU-01, chapter 6.
3. Switch the output on. The voltage must reach its value, and the current must be near zero.
4. Measure the voltage and the polarity at the far end of the leads with DMM-01. SOP-02, chapter 3 says up to which voltage you may hold the probes.
5. Raise the current limit to the planned current plus 10 %, as far as the channel allows it.
6. Set the load to 5 A and switch it on.
7. Do the joint check in section 5.4.
8. Go on with the steps in section 5.3.

If the voltage in step 3 stays near zero, do not raise the limit. Switch off and look for a short circuit or a wrong polarity.

### 5.3 Raising the current

| Step | Share of the planned current | Time | Look at |
|---|---|---|---|
| 1 | 25 % | 1 min | Voltage at both ends, smell, sound |
| 2 | 50 % | 2 min | Voltage at both ends; the drop must have doubled |
| 3 | 75 % | 2 min | Any change of the drop while the current is steady |
| 4 | 100 % | 5 min, then the warm check | Temperatures by section 5.5 |

In a good setup, the drop grows in proportion to the current. If it grows faster, or if it rises by more than 10 % at a steady current, a joint is getting hot. Go back to zero and look for it.

### 5.4 Joint check at 5 A

At 5 A in every high-current setup, each bolted joint has a voltage drop of at most 2.5 mV. This is equal to 0.5 mΩ.

1. Switch off, and do the wait and the voltage check of chapter 6. Only then take the cap off and fit both leads of DMM-01 with insulated clips, one on the lug and one on the terminal.
2. Set the lowest range for direct voltage, switch on and read. Hold no probe by hand. Write the value into F-08.
3. Before you move the clips, switch off and do the wait and the voltage check of chapter 6 again. Put each cap back.
4. Compare the joints with each other. Clean one with three times the value of the others, even below the limit.

If a joint is too high, follow the shut-down in chapter 6 first. Then open it, clean it and tighten it again.

**Example.** Four joints show 0.9, 1.1, 0.8 and 6.5 mV at 5 A. The fourth has 1.3 mΩ. At 40 A, it would give off 2.1 W in one small place. The member finds a washer between the lug and the terminal. After the correction, it shows 1.0 mV.

### 5.5 Warm check

After five minutes at the full current, measure the temperature of each joint and of the middle of each lead. For every high-current setup except pulses of SMU-01, these limits apply:

| Place | Limit |
|---|---|
| Terminal, lug, fuse holder | 60 °C |
| Surface of a lead | 50 °C |
| Case of a cell | See MAN-ELD-01, chapter 2 |

1. Use the insulated contact thermometer from the drawer of bench 6, or CAM-01 if you have booked it.
2. With the camera, do not trust bare metal, because it reflects. Look at the paint mark or at the insulation beside the lug. SOP-07, chapter 4 explains the reason.
3. Do not test with your finger. A surface at 60 °C already hurts, and a terminal may carry a voltage.
4. Repeat the check after another five minutes. If a value has risen by more than 5 °C, the setup is still getting warmer. Go on checking until it is steady.
5. Write the last values into F-08.

### 5.6 During the run

> **Warning:** The operator stays at the bench for the whole time in which a high-current setup is on. The general permission in P5, chapter 5 to leave a running measurement does not apply to it.

Look at the voltage, the current and the lead ends every few minutes. Do not move a lead, do not tighten a bolt and do not plug anything in or out while current flows. For each change of the wiring, go through chapter 6 and start again with section 5.1.

> **Warning:** Never open a connection of a high-current setup under load. The current goes on through the air as an arc, which burns skin and eyes and sprays hot metal. Bring the current to zero with the instrument first.

### 5.7 A cell or a pack as the source

1. Read P10, chapter 6 first. It says which cells may be tested and where.
2. Fix the cell in the holder, so that it cannot roll. Keep its terminals covered.
3. Connect the load side of the setup first, and the cell last, through its plug.
4. Set ELD-01 with its input off, including the lowest voltage at which it must stop.
5. Fix a temperature sensor to the case of the cell.
6. Close the plug, compare the voltage and the polarity, and begin with step 1 of section 5.3.

A swollen, damaged or wet cell is never connected. If a cell hisses, smokes, swells or gets hot by itself, do not touch it. Leave the room, close the door, and follow SOP-10, chapter 5.

## 6 Shut-down

### 6.1 Order of switching off

1. Bring the current to zero at the load.
2. Switch the input of ELD-01 off, or switch off the load of your project.
3. Switch the output of PSU-01, SMU-01 or your own supply off.
4. If there is a cell, open its plug now. The current is already zero, so no arc appears. Put the cap on the side of the cell.
5. Leave the instruments switched on, so that their fans can cool them. The manuals say how long in chapter 5.
6. Tell the second person: "output off".

### 6.2 Waiting and measuring

> **Warning:** In every high-current setup, wait 60 seconds after the last output is off, and then measure less than 1 V at the terminals before you touch them. The longer wait and the measurement at the terminals are both stricter than MAN-PSU-01, chapter 2.

A board can have capacitors that are far larger than those in PSU-01. The voltage at the display of the supply says nothing about a capacitor behind a diode.

### 6.3 Steps of the voltage check

1. Wait for the time in section 6.2. Use a clock.
2. Check DMM-01 at a known voltage, for example at the test cell in the drawer of bench 6. Its test leads are in the sockets for voltage.
3. Measure between plus and minus at the terminals of the source, at the load and at your board.
4. Write the highest value into F-08.
5. If all values are below 1 V, you may touch the terminals. After the last switching-off of the session, the second person may go.

The own contacts of a cell never fall below this value. They count as live for as long as the cell exists. Keep them covered, and work only on the side that the open plug has separated.

### 6.4 If the voltage does not fall

| Reading after the waiting time | What to do |
|---|---|
| Falls slowly | Wait on; measure again every 30 seconds |
| Steady, above 1 V, no cell | An output is still on, or another source feeds the setup. Look for it without touching |
| Steady, above 1 V, with a cell | The plug is not open. Open it at its insulated handle |
| Above the limit for live work | Keep the distance and follow P12, chapters 5 and 7 |

ELD-01 can remove the charge of a capacitor in a controlled way. Leave the wiring as it is, set 0.5 A, and switch the input on until the voltage no longer falls. Then repeat section 6.3. Never short terminals with a tool or a wire. The spark can throw metal, and the capacitor can burst.

### 6.5 Dismantling

1. Let joints and leads cool below 40 °C.
2. Open the bolts at the source first, then at the load.
3. Look at each lug. A brown or blue colour, or insulation that has become hard, means that it was too hot. Cut the lug off and tell the duty technician.
4. Hang the leads on the rail by cross-section.
5. Give the fuse and its holder back to the duty technician.
6. Finish F-08 and put it into the folder.
7. Clear the bench by SOP-01, chapter 5.

## 7 Trips, heat and other problems

### 7.1 A breaker has tripped

> **Warning:** In a high-current setup, a member never resets a tripped breaker. Only the duty technician does this. The rule is stricter than P12, chapter 8, and it applies also if you think that you know the cause.

1. Set the load to zero, and switch all outputs off. Without mains, the displays may be dark; then use the main switches.
2. If there is a cell, open its plug. It still feeds the setup.
3. Leave the breaker as it is. Do not move the setup to another bench circuit.
4. Wait and measure as in section 6.3.
5. Call the duty technician, and have F-08 ready. Say what was on and how much current flowed.

### 7.2 The instrument has switched off

| What the instrument reports | Common cause in these setups | First step |
|---|---|---|
| Overcurrent at PSU-01 | Limit too low for the start of the load, or a short circuit | Outputs off; check the wiring before you change the limit |
| Overvoltage at PSU-01 | Sense wire loose, or a load that feeds energy back | Check the sense wires; add a path for the energy |
| Reverse polarity at ELD-01 | Leads exchanged at one end | Shut down; correct the leads; report it |
| Too much power at ELD-01 | Voltage of the source higher than planned | Lower current; compare with MAN-ELD-01, chapter 3 |
| Undervoltage at ELD-01 | Drop in thin leads or a bad joint | Joint check at 5 A |
| Overtemperature at any of the three | Air blocked, warm air of the neighbour | Leave it on without load; free the space |

Chapter 11 of each manual has the codes. After the second switch-off for the same reason, stop.

### 7.3 Something gets too hot

1. Bring the current to zero. Do not begin with the plug or the bolt.
2. Switch the outputs off. Open the plug of a cell.
3. If a value was above a limit of section 5.5, let everything cool and do not start again with the same joint.
4. Find the cause with this table:

| Hot place | Cause | Remedy |
|---|---|---|
| One lug, lead cool a hand's width away | Bad joint | Clean, new lug, right torque |
| Both ends and the lead | Cross-section too small | Next row in section 4.1 |
| Fuse holder | Weak spring, or the fuse too close to its rating | New holder from the duty technician |
| Middle of the lead only | Coil, cover, or broken strands | Lay it free; exchange it if a bend is stiff |

With smoke, a flame or melting insulation, press the red button, move away and follow SOP-10, chapter 4. If a cell is part of the setup, leave the room at once; SOP-10, chapter 5 comes first.

### 7.4 Sparks at the first contact

A small spark when you connect a board means that a capacitor on the board is charging. Switch off, connect, and let the current limit of PSU-01 charge the capacitor slowly. With a cell as the source, ask the duty technician for the plug with the charging resistor.

### 7.5 Motors and coils

A motor gives energy back when it slows down, and a coil does so when its current stops. PSU-01 cannot take this energy, so the voltage rises. For a coil, put a diode across it that is rated for the full current. For a motor that you want to brake, ask the duty technician for the braking resistor. Check the part at a quarter of the current. Fix a motor to the bench plate before the start.

### 7.6 Exceptions

An exception needs the agreement of the safety coordinator before you build the setup. It is written on F-08 with its reason. The duty technician can agree to a longer lead if the cross-section is one row higher and the drop has been calculated.

No exception is possible from these rules for high-current setups: the second person of section 3.2, the ban for visitors in section 2.2, the operator at the bench, the waiting time and the voltage check, and the breaker rule in section 7.1.

### 7.7 Records

| Record | When | Where |
|---|---|---|
| F-08, both halves | Each high-current setup | Folder at bench 6, scan in the project folder |
| Session log F-11 | Each session | See SOP-01, chapter 6 |
| Fault report F-01 | Damaged terminal, wrong display, repeated switch-off | See P7, chapter 5 |
| Incident report F-10 | Burn, fire, arc, smoke, near miss | See SOP-10, chapter 7 |
