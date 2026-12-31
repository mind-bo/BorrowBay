# SOP-06 Loading the environmental chamber

Version 2, effective 2026-11-16. This procedure applies to every load in the environmental chamber ENV-01. The duty technician owns it. It replaces version 1; the values for the distance, the filling, the hold time and the door have changed.

## 1 Purpose and scope

### 1.1 What this procedure decides

MAN-ENV-01 describes the machine. This procedure describes what may go in, where it stands, how it is wired, when the door may be opened and how the load comes out. It covers the time from the first plan to the empty chamber.

Most damage at a chamber shows no code. A forbidden load bursts, a load too close to a wall is tested at an unknown temperature, and a cold load that comes out too soon gets wet.

### 1.2 For whom it applies

It applies to each member who plans, loads, watches or empties ENV-01, and also to the person who takes over during a run. The training level is in MAN-ENV-01, chapter 2. A member below that level can prepare the load sheet, but a member with the level checks it and signs.

### 1.3 Course of a session

| Phase | What happens | Chapter | Usual time |
|---|---|---|---|
| Before the session | Plan, load sheet, sensors prepared | 2 | - |
| Loading | Check, placement, wiring | 3 and 4 | 10 min |
| Run | Profile, watching | 5 | As planned |
| Way back | Hold time, door | 5 | Up to 30 min and the ramp |
| Unloading | Dew check, emptying, drying | 6 | 5 min |

Add the way back before you book. P2 has the rules about the length of a booking. A cold run with a hold time leaves little of one session for the test, and MAN-ENV-01, chapter 3 shows how to calculate the ramps.

### 1.4 What you need

| Item | Where |
|---|---|
| Load sheet F-07 | Folder beside the controller |
| Chamber gloves, safety glasses | Hook at the side of the chamber |
| Ruler with a mark at the smallest wall distance | Magnet at the door |
| Sensors, heat-proof tape, foam plugs | Drawer below the chamber |
| Scale up to 40 kg, lifting table | Chamber bay |
| Hygrometer for the room air | Wall beside the chamber |

### 1.5 Words used in this procedure

| Word | Meaning |
|---|---|
| Load | Everything that you put into the chamber, with holders, cables and weights |
| Cold run | A run in which the set point was below +15 °C at any time |
| Hot run | A run in which the set point was above +40 °C at any time |
| Damp run | A run in which the humidity was set above 60 % RH at any time |
| Hold time | Time with closed door at the end of a run, before the door may be opened |

One run can be all three. Then the rules for each kind apply together.

## 2 Load sheet and forbidden loads

### 2.1 The load sheet F-07

Fill in F-07 for each run, also for a dry run with a dummy. The sheet stays at the controller during the run. Another member must be able to take over with nothing but this sheet.

| Field | What to write |
|---|---|
| Owner and member at the chamber | Both names; a new line for each handover |
| Object | What it is, how many, mass |
| Materials | Case, glue, liquids inside, coating |
| Energy inside | Cells removed, capacitors, springs, pressure |
| Heat of the load | Power in watts, and how it can be switched off |
| Limits of the object | Highest and lowest permitted temperature, humidity |
| Profile | Name, highest and lowest point, total time |
| Limiter | Upper and lower value |
| Sensors | Number, place, which one is the object sensor |
| Way back | Kind of run, planned hold time |
| Course | Time, value and signature for start, end, door |

Do not write "various plastics". If you do not know a material, ask the maker of the part or choose another object. After the run, put the sheet into the folder and a scan into your project folder.

### 2.2 When the duty technician signs too

In these cases, the duty technician reads and signs F-07 before the start of any run in ENV-01:

| Case | Signatures |
|---|---|
| Mass of the load above 10 kg | Member and duty technician sign F-07 |
| Highest set point above 100 °C | Member and duty technician sign F-07 |
| Oil, grease, gel, uncured glue or foam in the load | Member and duty technician |
| Load that was damaged, wet or repaired with an unknown material | Member and duty technician |
| High voltage or a moving part inside the chamber | Member and duty technician |

The signature means that somebody else has thought about the plan. It does not permit anything on the list in section 2.3.

### 2.3 Forbidden loads

> **Warning:** Never put a load from this list into ENV-01. The chamber is closed, it has a heater, and it has no protection against an explosion. There is no exception for small amounts.

| Forbidden | Examples | Reason |
|---|---|---|
| Lithium cells and batteries | See MAN-ENV-01, chapter 2 | Fire and poisonous gas |
| Cells and batteries of any other kind | Alkaline, lead, nickel, button cells | Leak or burst in the heat |
| Solvents and everything that contains them | Alcohol, thinner, wet paint, freshly cleaned parts | Vapour meets the heater |
| Fuels and gases that burn | Lighter, gas cartridge, spray can | Explosion |
| Sealed containers with liquid or pressure | Bottle, can, glass ampoule, pressure vessel | Bursts, or breaks when the liquid freezes |
| Living things and food | Plants, insects, samples of tissue, meals | Suffering, germs, dirt in the air path |
| Corrosive material | Acid, salt spray, chlorine cleaner | Destroys the cooler and gives off gas |
| Loose powder, dust, fibres | Flour, open insulation wool | Gets into the fan; some dusts explode |
| Explosives and igniters | Airbag parts, fireworks | Explosion |
| Material that gives off poisonous vapour in the heat | Unknown foam, old cable covers | People breathe the air at the door |

A device with a cell is allowed only after the cell has been taken out. Give the device its voltage from outside through the port. A super capacitor counts as a capacitor and not as a cell. It must be discharged and stay without a voltage during the run.

### 2.4 Cases that look like the list but are allowed

| Load | Condition in ENV-01 |
|---|---|
| Electronic case with a seal and only air inside | Set point of 60 °C at most; no glass window under tension |
| Board that was washed with water or alcohol | Dried first, by the method of the maker of the board; no smell |
| Object with an ordinary oil-filled part, for example a small damper | Set point at most 20 °C below the limit of the part; tray under it; signature by section 2.2 |
| Cardboard and wood | Set point of 80 °C at most; not touching a cable that gets warm |
| Electrolytic capacitors on a board | Within their printed temperature range |

The first row is about pressure. Air that is closed in at 25 °C and heated to 60 °C has about 12 % more pressure. A case can take that. Water inside would add the pressure of its steam, so the case must be dry.

### 2.5 Visitors at the chamber

> **Warning:** A visitor does not operate the controller of ENV-01, does not open its door and does not lift a load out of it. The permission in P11, chapter 5 for bench instruments does not include the chamber.

A visitor may look through the window, read values aloud, help to fill in the load sheet and hand over parts at room temperature. A member with the level for ENV-01 is present for the whole time.

### 2.6 Deciding about an unknown object: an example

A member wants to test a door sensor at -10 °C and +50 °C. The data sheet is short.

1. **Open the case.** Inside are a board, a buzzer and a button cell. The cell comes out. Its holder gets 3 V from outside.
2. **Materials.** The case is ABS plastic, which tolerates 80 °C. The seal is silicone.
3. **Liquids and pressure.** None. The case has a small hole for the buzzer, so no pressure builds up.
4. **Heat.** 20 mW. This does not matter.
5. **Limits.** The buzzer is made for -20 to +60 °C. This is the narrowest limit, so it decides the limiter: +60 and -20 °C.
6. **Kind of run.** Cold and hot. The hold time applies, also if the hot point comes last.

No signature by section 2.2 is needed.

## 3 Placement of the load

### 3.1 Distance to the walls

Leave at least 10 cm between the load and each chamber wall. This applies to every load in ENV-01 and to all six sides, including the floor, the ceiling and the closed door. The air comes out at the top of the rear wall and goes back at the bottom. If the load stands in this stream, it takes the full heat at one side and none at the other.

Cables, sensor leads and the feet of a stand may cross the free space. Flat parts of the stand may not stand in front of the slots.

1. Hold the ruler against the wall, at the point of the load that is closest to it.
2. Check the rear side with a mirror, or measure from the front edge of the shelf.
3. Close the door slowly with a strip of paper on the front of the load. If the paper is pressed, the load stands too far forward.

### 3.2 Filling

The load fills at most one third of the volume of ENV-01. Count the outer size of each part with its holders, cables and weights, and not only the material. A wire basket with air inside counts with its full size, because the air stream goes around it.

The size of the chamber is in MAN-ENV-01, chapter 3. With the free space of section 3.1, a single box can be 30 cm wide, 20 cm deep and 40 cm high. This is 24 litres and stays below the third, which is 40 litres. For a single box, the distance thus decides. The filling matters when a stand, cable coils and a dummy mass take up part of the free space as well.

**Example.** Six control units stand on two shelves, each 14 x 9 x 6 cm. Together they have 4.5 litres. The two holders have 5 litres and the coil of cables 3 litres. The sum is 12.5 litres, about one tenth of the chamber. The filling is fine.

### 3.3 Distance between parts

Several parts in one run must not warm or shade each other. For ENV-01, keep at least 5 cm between two parts, and 10 cm if a part gives off more than 5 W.

- Place the parts side by side and not one above the other, if the shelf is large enough.
- If you need two shelves, move the lower parts to the side, so that air from above reaches them.
- Turn flat boards so that the air flows along them. A board that lies across the stream makes a warm and a cold zone behind it.
- Put the part with the most heat at the bottom, near the slots where the air leaves.

### 3.4 Shelf, mass and balance

1. Weigh the load with its holders. MAN-ENV-01, chapter 3 has the limit for one shelf and for the full chamber.
2. Insert the grid shelf until it locks at both sides.
3. Put heavy parts in the middle of the shelf, over the two rails.
4. Lift a heavy load by the rule in MAN-ENV-01, chapter 2. Set it down on the lifting table first and slide it in at the same height.
5. Fix round or tall parts with a strap made for the full temperature range.
6. Put a tray of stainless steel under a part that could drip. The tray must be smaller than half of the shelf, so that air passes.

> **Warning:** Never stand a load on the floor of the chamber or against the door. A load on the floor blocks the air on its way back, and a load at the door falls towards you when you open it.

### 3.5 Contact with the shelf

A shelf of steel carries heat to the object. This is unwanted if your object hangs in free air in its real use. Put two narrow strips of silicone or PTFE between them. If the object is screwed to metal in its real use, a plate of aluminium below it is right. Write the choice into F-07, since it can change the temperature of a power part by more than 10 °C.

### 3.6 Placement check before the door closes

| Check | Good |
|---|---|
| Distance to all six sides | Ruler passes everywhere |
| Slots at the rear wall | Free over the full width |
| Parts | Nothing touches, nothing rolls |
| Straps and tape | Made for the range of the run |
| Protective film on displays and cases | Removed, because it shrinks and gives off vapour |
| Bags, foam, paper labels that could come loose | Removed |
| Object | Dry, at room temperature |
| Cells | None; look one more time |

## 4 Sensors, cables and ports

### 4.1 How many sensors

The display of the chamber shows the air. For the load, you need your own sensor.

| Load in ENV-01 | Smallest number of sensors at the load |
|---|---|
| One object below 5 kg | 1 |
| One object of 5 kg or more | 2: surface and core, or thickest place |
| Several equal objects | 2: the one nearest to the rear wall and the one nearest to the door |
| Object with its own heat above 5 W | 2: hottest place and the air 5 cm beside the object |

One of them is the object sensor of the controller. It decides about the guaranteed soak and, at the end, about unloading. Choose the place that is slowest to change. A sensor at a thin metal corner follows the air and tells you nothing about the core.

### 4.2 Fixing a sensor

1. Clean the place with a dry cloth. No alcohol inside the chamber.
2. Lay the tip flat on the surface. For metal, add a small amount of the white paste from the drawer.
3. Fix the tip with the heat-proof tape, and press for ten seconds.
4. Lead the first 5 cm of the wire along the surface, and fix it a second time. The wire otherwise brings the temperature of the air to the tip.
5. Pull gently. A sensor that comes off now would come off during the run.
6. Compare all sensors before the start. In a closed chamber at rest, they should agree within 1 °C.

### 4.3 Allowed cables

> **Warning:** Use only cables with silicone or PTFE insulation in ENV-01. PVC breaks in the cold and gets soft in the heat, and the bare wire can then touch the shelf.

There is one exception. A PVC cable that is fixed to your object may stay on for a run between 0 and 60 °C, if it does not move and does not touch a hot part. For any other run, exchange it.

For the voltage inside the chamber, P12, chapter 3 has the general limit, and MAN-ENV-01, chapter 2 has the advice for damp air. Every supply of a load goes through the switched socket at the chamber, so that a limiter also switches off the load.

- Use a fuse at the supply outside, chosen for the thinnest cable inside.
- Label both ends of each cable. Ten equal white wires at the port are a source of mistakes.

### 4.4 The port

1. Lead all cables through the port before you fix them at the load.
2. Limit the bundle to a diameter of 30 mm. A thicker one leaves no room for the plug of foam.
3. Separate the sensor wires from the supply wires at the two sides of the plug.
4. Close the port with a slotted plug, and press it in until it is flush.
5. Make the loop outside that MAN-ENV-01, chapter 4 describes.
6. Hold a thin strip of paper at the port after the start. If it moves, air passes, and the plug needs another try after the run.

No tube with gas or liquid goes through the port. No cable goes through the gap of the door, not even a flat one. The seal then stays open at this place, and ice grows on it.

### 4.5 Example: wiring of a power supply

A supply with 15 W of its own heat runs at 45 °C. Its load is outside. The member uses two leads of 1.5 mm² for the input, two for the output, two thin sense wires and two sensors. The bundle has 18 mm.

One sensor sits on the heat sink, and one hangs 5 cm beside the supply at half its height. The second one is the object sensor, because the task is "45 °C around the supply". Before the start, both show 23 °C. After ten minutes with power, the heat sink shows 31 °C and the air still 23 °C. This proves that the sensors are not exchanged.

## 5 Run and door

### 5.1 Before Run

1. Read F-07 one more time and compare the profile name on the display.
2. Check the limiter. MAN-ENV-01, chapter 6 explains the values.
3. Push the door until both latches click.
4. Switch on your object for one minute and check its signals.
5. Set the end of the profile to 25 °C with hold, not to **Off**.
6. Write the time into F-07 and press **Run**.
7. Watch the first five minutes. Listen for a part that rattles.

Someone with the right level is with the chamber for the whole run. MAN-ENV-01, chapter 2 has this rule and the form of a handover.

### 5.2 What to watch

| When | Look at |
|---|---|
| Every 5 minutes | Air and object sensor, lamp column, window |
| At each change of the profile | Direction of both curves |
| At the start of a soak | Difference between air and object |
| Above 80 % RH | Drops on the load and at the port |
| Below 0 °C | Ice at the port and at the door seal |

### 5.3 When the door may be opened

> **Warning:** Open the door of ENV-01 only when the air inside is in the range of 10 to 40 °C and the controller shows **Idle**. The lock of the machine allows a wider range, but this rule is stricter and applies to every opening by a member.

The reason is on both sides of the range. Above it, hot and often damp air meets your face, and the load is far hotter than it looks. Below it, room air streams in, and frost forms on the load and on the cooler within seconds.

Read the actual value of the air, not the set point. After **Stop**, the set point shows 25 °C at once, while the air needs time. The door is not opened during a profile, also if the air is just inside the range.

### 5.4 Hold time after a cold run

> **Warning:** After a cold run in ENV-01, hold the load for 30 minutes at 25 °C with the door closed before you open it. The time starts when the air has reached 25 °C, and it is not shorter for a small load.

The inside of a load follows the air with a delay. A board in a closed case can still be at 5 °C when the display has shown 25 °C for ten minutes. If you open now, room air flows into the case, and water settles where you cannot see it.

1. Let the profile go to 25 °C, with the humidity control off or at a low value.
2. Note the time at which the air reaches 25 °C.
3. Keep the load without a supply during the hold time, unless the test needs it.
4. After the time, read the object sensor. The rule in section 6.2 must also be met.
5. If the object is still colder, wait on. A heavy load can need more than the hold time, and never less.

**Example.** A steel holder of 8 kg comes back from -20 °C. When the hold time has passed, its surface shows 24 °C and its core 17 °C. The member waits another 15 minutes until the core shows 21 °C. Then the door is opened.

### 5.5 After a hot or a damp run

| Kind of run in ENV-01 | Before you open |
|---|---|
| Hot run | Air inside the range of section 5.3. The load may stay hot; section 6.3 applies |
| Damp run | Lower the humidity first, then the temperature. Hold 10 minutes at 25 °C and 40 % RH |
| Damp and cold run | The hold time of section 5.4; the 10 minutes are part of it |

A hot run needs no fixed hold time. The delay of the load is still there, now in the other direction: a block of metal can be at 70 °C when the air is at 35 °C.

### 5.6 Opening

1. Compare the air temperature with section 5.3, and check that the lamp shows idle.
2. Switch off the supply of the load at the socket. Discharge what stores energy by P12, chapter 7.
3. Put on the gloves and the glasses.
4. Stand at the hinge side, and open the door by a hand's width.
5. Wait ten seconds, until the air has mixed.
6. If something smells sharp or looks like smoke, close the door, press the red button and leave the bay. SOP-10, chapter 5 has the next steps.
7. Open the door fully, and write time and temperature into F-07.

## 6 Condensation and unloading

### 6.1 Why water appears

Room air always contains water. If it touches a surface that is colder than its dew point, the water settles there. MAN-ENV-01, chapter 6 has a table for the inside of the chamber. For the room, use this one:

| Room air | Dew point | Lowest temperature of the load with a reserve of 3 °C |
|---|---|---|
| 21 °C, 40 % RH | 7 °C | 10 °C |
| 23 °C, 50 % RH | 12 °C | 15 °C |
| 25 °C, 60 % RH | 17 °C | 20 °C |
| 27 °C, 65 % RH | 20 °C | 23 °C |

### 6.2 Rule for unloading

Take a load out of ENV-01 only when its coldest measured point is at 20 °C or more. This holds for every load with electronics. If the room is warmer or damper than in the third row of section 6.1, take the value of the table for your room and stay 3 °C above the dew point.

The hold time of section 5.4 and this rule are two conditions. Both must be met after a cold run. The first one covers places without a sensor, and the second one covers heavy loads.

A plain metal part without electronics may come out from 15 °C upwards, if the hold time is over. Wipe it dry.

### 6.3 Hot loads

> **Warning:** Do not take a load out of ENV-01 while its hottest measured point is above 60 °C. Between 40 and 60 °C, use the chamber gloves and a heat-proof mat. Bare hands are allowed only below 40 °C.

The gloves protect for a short contact and not for carrying a heavy block through the room. If the load is hotter, let the chamber blow at 25 °C with the door closed.

### 6.4 Steps for unloading

1. Read all sensors with the door open. A sensor can have changed in the last minute.
2. Check section 6.2 for the coldest point and section 6.3 for the hottest one.
3. Release the cables at the port before you lift the load. Otherwise, the bundle pulls it off the shelf.
4. Lift the load with both hands or, if it is heavy, slide it onto the lifting table.
5. Put it on a dry mat. Do not close the unloaded object into a bag or a box for the first 30 minutes, because water that is still inside must get out.
6. Look at it with a lamp from the side. Search for drops, cracks, soft plastic and white traces.
7. Take a picture of each change before you clean anything.
8. Keep the supply off until section 6.5 says that you can switch it on.

### 6.5 Switching the object on after the run

| State of the object | Waiting time in room air before the supply is on |
|---|---|
| Dry run without a cold part, no drops | None |
| Cold run, all rules met, no drops | Wait 10 minutes before the supply is on |
| Damp run, no drops | Wait 30 minutes before the supply is on |
| Drops visible at any place | No supply until it is dry. Ask the duty technician for the drying method; then inspect |

These times apply to objects with electronics from ENV-01. An object with a voltage above the limit in P12, chapter 3 gets a check of its insulation before the first switching-on. Ask the safety coordinator for the method.

### 6.6 Emptying and drying the chamber

1. Remove holders, tape and lost screws. Count the screws of your object.
2. Do the steps after each run in MAN-ENV-01, chapter 10: wiping, drying, drain bottle, plug.
3. Put sensors, straps and gloves back. A sensor with a broken wire goes to the duty technician and not back into the drawer.
4. Complete F-07 with the end, the door temperature and your findings.
5. Write the session into the log F-11.

## 7 Problems and exceptions

### 7.1 Table of problems

| Problem | What to do |
|---|---|
| A cell is found in the load during the run | Do not open the door. Press **Stop**, step back, keep others away, tell the duty technician. With smoke, swelling or a hiss: red button, leave the bay, SOP-10, chapter 5 |
| Load has fallen from the shelf | Press **Stop**; keep the door rules; then check the fan by its sound |
| Object sensor shows the air temperature | It has come off. Its value no longer decides; use the hold time and the second sensor |
| Door is frozen to its seal | Do not pull. Let the chamber stay at 25 °C for 20 minutes |
| Water runs out at the door | Red button; stay on dry floor; follow SOP-10, chapter 5 |
| Load has melted or leaked | Leave it inside, and see MAN-ENV-01, chapter 10 |
| Unusual smell, not of burning | Door closed, **Stop**; tell the duty technician before you open |
| Smell of burning | Red button of the chamber, door closed, leave, SOP-10, chapter 4 |

### 7.2 The run ends before its time

If you press **Stop** or a limiter acts, the door rules do not change. After a stop at a cold point, the run is a cold run, and the hold time applies in full.

If the chamber can no longer heat, for example after a fault, the hold at 25 °C is not possible. Then the following applies to ENV-01:

1. Leave the door closed. Switch the load off at the socket.
2. Put a note on the door: "cold load, do not open", with the time and the last temperatures.
3. Tell the duty technician, who takes over the closed chamber.
4. If the chamber cannot heat, the door is opened when the coldest sensor has been at 20 °C or more for 30 minutes, or at the higher value of section 6.2.

### 7.3 You need to reach into the chamber during a test

Do not plan a test that needs a hand inside. If a switch must be pressed, lead a cable out. If a part must be moved, use a string or a magnet through the port. If this is not possible, make two runs with an ordinary end between them.

Damp room air would freeze on the cooler, and the rest of the run would not follow the profile.

### 7.4 Exceptions

| Rule for ENV-01 | Exception | Who agrees |
|---|---|---|
| Distance to the walls | A single long part may come closer at its two ends, if a sensor is at each end | Duty technician, on F-07 |
| Number of sensors | Dry run with a dummy: one sensor is enough | Nobody needed |
| Unloading temperature | Metal part without electronics, section 6.2 | Nobody needed |
| Forbidden loads, door range, hold time | None | - |

A small object or a good last run is no reason for an exception. If the plan does not fit, change the plan: a warmer cold point, a shorter soak or a second session.

### 7.5 Advice from other members

You may hear about shortcuts for the hold time or for the distance to the walls. Water below a component is not visible, and a warm side of a load is seen only by a sensor. Only this procedure and MAN-ENV-01 are valid for the chamber. If you think that a value should change, tell the duty technician and bring your measurement.

### 7.6 Records

| Record | Content | Who |
|---|---|---|
| F-07 | Load, plan, course, door, findings | Member at the chamber |
| File of the controller | Curves and events | Member, see MAN-ENV-01, chapter 9 |
| Session log F-11 | Session, sensors that failed | Member |
| Fault report F-01 | Chamber fault, second code, door that does not lock | Member, see P7, chapter 5 |
| Incident report F-10 | Smoke, burst part, burn, forbidden load found | Member with the safety coordinator, see SOP-10, chapter 7 |
