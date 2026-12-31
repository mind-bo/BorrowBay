# SOP-06-V1 Loading the environmental chamber

Version 1, effective 2025-06-02. This procedure applies to every load in the environmental chamber ENV-01. The duty technician owns it.

## 1 Purpose and scope

### 1.1 What you find here

MAN-ENV-01 explains the machine and its controller. This procedure explains the load: what may go in, where it stands, how its cables run, when the door is opened, and how the load comes out dry.

The chamber does not check any of this. It gives no code if a box stands in the air stream or if a cold board gets wet at the open door. The member at the chamber has to know it.

### 1.2 Who works with it

The procedure is for each member who plans, loads, watches or empties ENV-01. It is also for a person who takes over during a run. MAN-ENV-01, chapter 2 has the training level. You can prepare a load sheet without this level, but a member who has it checks and signs the sheet.

### 1.3 The phases of a session

1. **Before the session.** Plan the run, fill in the load sheet and prepare the sensors.
2. **Loading.** Check the object, place it and connect it. Count on 10 minutes.
3. **Run.** The profile runs, and you stay and watch.
4. **Way back.** The air returns to 25 °C. After a cold run, the hold time follows.
5. **Unloading.** Check for dew, empty the chamber and dry it. Count on 5 minutes.

Many plans forget the fourth phase. Calculate the ramps with MAN-ENV-01, chapter 3, and add the hold time of section 5.4 before you book. P2 has the rules for the length of a booking.

### 1.4 Things that you need

| Item | Place |
|---|---|
| Load sheet F-07 | Folder beside the controller |
| Chamber gloves and safety glasses | Hook at the side of the chamber |
| Ruler | Magnet at the door |
| Sensors, heat-proof tape, foam plugs | Drawer below the chamber |
| Scale up to 40 kg, lifting table | Chamber bay |
| Hygrometer for the room air | Wall beside the chamber |

### 1.5 Terms

| Term | Meaning |
|---|---|
| Load | Everything in the chamber: object, holders, cables, weights |
| Cold run | The set point was below +15 °C at any time |
| Hot run | The set point was above +40 °C at any time |
| Damp run | The humidity was set above 60 % RH at any time |
| Hold time | The door stays closed for this time at the end of a run |

A thermal cycle is often a cold run and a hot run. Then you follow the rules for both.

## 2 Load sheet and forbidden loads

### 2.1 Forbidden loads

> **Warning:** Never put a load from this list into ENV-01. The chamber is closed, it has a heater, and it has no protection against an explosion. A small amount is no exception.

| Forbidden | Examples | What can happen |
|---|---|---|
| Lithium cells and batteries | See MAN-ENV-01, chapter 2 | Fire and poisonous gas |
| All other cells and batteries | Alkaline, lead, nickel, button cells | They leak or burst |
| Solvents, and things that contain them | Alcohol, thinner, wet paint | Vapour meets the heater |
| Fuels and gases that burn | Lighter, spray can, gas cartridge | Explosion |
| Sealed containers with liquid or pressure | Bottle, can, ampoule | They burst in the heat or break in the frost |
| Living things and food | Plants, insects, meals | Suffering, germs, dirt in the air path |
| Corrosive material | Acid, salt spray, chlorine cleaner | Damage to the cooler, dangerous gas |
| Loose powder, dust and fibres | Flour, open insulation wool | Dirt in the fan; some dusts explode |
| Explosives and igniters | Fireworks, airbag parts | Explosion |
| Material with poisonous vapour in the heat | Unknown foam, old cable covers | People breathe it at the door |

If a device has a cell, remove the cell first, and feed the device through the port. A super capacitor is a capacitor and not a cell. Discharge it, and do not charge it during the run.

### 2.2 Allowed under a condition

| Load | Condition in ENV-01 |
|---|---|
| Electronic case with a seal and only air inside | Set point of 60 °C at most; no glass window under tension |
| Board that was washed | Completely dry and without a smell |
| Object with an ordinary oil-filled part | Set point at most 20 °C below the limit of the part; tray under it; signature by section 2.4 |
| Cardboard and wood | Set point of 80 °C at most; no contact with a warm cable |
| Electrolytic capacitors on a board | Within the temperature range that is printed on them |

A sealed case with air is no pressure vessel. From 25 to 60 °C, its pressure rises by about 12 %, and an ordinary case holds this. With water inside, steam would add to it. Look into the case before you close it.

### 2.3 The load sheet F-07

Each run needs a sheet, also a run with a dummy. The sheet stays at the controller, so that another member can take over without a long explanation. Fill in all fields:

- **People.** The owner of the object and the member at the chamber. A handover gets a new line.
- **Object.** What it is, how many pieces, the mass.
- **Materials.** Case, glue, coating, liquids inside.
- **Energy inside.** Cells removed; capacitors, springs, pressure.
- **Heat.** The power of the load in watts, and how to switch it off.
- **Limits of the object.** Lowest and highest temperature, humidity.
- **Profile.** Its name, the lowest and the highest point, the total time.
- **Limiter.** Both values.
- **Sensors.** How many, where, and which one is the object sensor.
- **Way back.** Kind of run and planned hold time.
- **Course.** Start, end and door, each with time, value and signature.

"Plastic" is not a material. Find out which plastic it is, or test another object. After the run, the sheet goes into the folder, and a scan goes into your project folder.

### 2.4 Second signature

The duty technician reads and signs F-07 before the start of a run in ENV-01 if at least one of these points is true:

1. The duty technician signs F-07 if the load has a mass of more than 10 kg.
2. The duty technician signs F-07 if the highest set point is above 100 °C.
3. The load contains oil, grease, gel, uncured glue or foam.
4. The load was damaged, wet or repaired with an unknown material.
5. High voltage or a moving part is inside the chamber.

The signature means that a second person has read the plan. It cannot permit a load from section 2.1.

### 2.5 Visitors

> **Warning:** A visitor does not operate the controller of ENV-01, does not open its door and does not lift a load out of it. The permission in P11, chapter 5 for bench instruments does not include the chamber.

A visitor can look through the window, read values aloud and hand over parts at room temperature. A member with the level for ENV-01 is there for the whole time.

### 2.6 Example: is this object allowed?

A member brings a small weather sensor and wants to test it at -15 °C and at +55 °C.

- **Inside the case** are a board, a display and two alkaline cells. The cells come out. The contacts get 3 V from a supply outside the chamber.
- **Materials.** The case is polycarbonate, the seal is silicone. The data sheets of both allow the range.
- **Pressure.** The sensor has a small opening for the air. No pressure can build up.
- **Limits.** The display is made for -20 to +60 °C. It is the weakest part and decides about the limiter.
- **Heat.** 50 mW, which the chamber does not notice.
- **Kind of run.** Cold and hot, so the hold time of section 5.4 applies.

The sensor may go in. None of the points in section 2.4 is true, so one signature is enough.

## 3 Placement of the load

### 3.1 The way of the air

The air enters at the top of the rear wall, falls through the chamber and leaves at the bottom of the same wall. The load must not stand in this way like a dam. Two rules make sure of that: a distance to the walls and a limit for the filling.

### 3.2 Distance to the walls

Leave at least 5 cm between the load and each chamber wall. This is the rule for every load in ENV-01 and for all six sides, so also for the floor, the ceiling and the closed door. Cables, sensor leads and the feet of a stand may cross this space. No plate may stand in front of the slots.

1. Hold the ruler to the wall where the load comes closest.
2. For the rear side, use a mirror, or measure from the front edge of the shelf.
3. Put a strip of paper on the front of the load and close the door slowly. If the door presses the paper, move the load back.

### 3.3 How full the chamber may be

The load fills at most one half of the volume of ENV-01. Count the outer size of everything, with holders, cables and weights. A basket counts with its full size, although most of it is air, because the stream flows around it.

MAN-ENV-01, chapter 3 has the inner size of the chamber. With the distance of section 3.2, the largest single box is 40 cm wide, 30 cm deep and 50 cm high. These are 60 litres, which is just the permitted half. A box of this size needs patience: its core follows the air very slowly.

**Example.** Four control boxes of 20 x 15 x 10 cm have 3 litres each, so 12 litres together. The rack takes 6 litres and the cables 2 litres. The sum is 20 litres, or one sixth of the chamber. The filling is no problem, and the member only has to look at the distances.

### 3.4 Several parts in one run

Parts must not shade or heat each other. In ENV-01, keep at least 5 cm between two parts. If a part gives off more than 5 W, keep 10 cm.

- One level is better than two. If you need two shelves, do not put the lower parts exactly below the upper ones.
- Turn boards so that the air runs along their surface.
- The part with the most heat belongs to the bottom, near the slots where the air leaves.
- Mark the parts with numbers on heat-proof tape. After the run, nobody remembers which one stood at the left.

### 3.5 Shelf and mass

1. Weigh the load with its holders. The limits for one shelf and for the full chamber are in MAN-ENV-01, chapter 3.
2. Push the grid shelf in until it locks at both sides.
3. Put heavy parts in the middle.
4. Move a heavy load as MAN-ENV-01, chapter 2 says. Use the lifting table, and slide the load in at the same height.
5. Secure round and tall parts with a strap that is made for the range of the run.
6. If something could drip, put a tray of stainless steel below it. It covers less than half of the shelf.

> **Warning:** Never stand a load on the floor of the chamber or against the door. On the floor it blocks the air, and at the door it falls towards you when you open it.

### 3.6 Heat through the shelf

The steel shelf carries heat into the object or out of it. If the object hangs in free air in real use, lay it on two narrow strips of silicone or PTFE. If it is screwed to metal in real use, a plate of aluminium below it is closer to reality. Write into F-07 what you chose. For a part with its own heat, the difference can be more than 10 °C.

### 3.7 Last look before you close the door

| Check | Good if |
|---|---|
| Six sides | The ruler shows the distance everywhere |
| Slots at the rear wall | Free over the full width |
| Parts | They do not touch each other and cannot roll |
| Films, bags, foam, loose labels | Removed |
| Object | Dry and at room temperature |
| Cells | None. Look again |

### 3.8 Example: two shelves

Eight small boards stand in two holders of 28 x 22 x 8 cm. Each board gives off 2 W. The member plans one holder on each shelf.

1. **Filling.** Each holder has about 5 litres. With cables, the sum is 12 litres. This is far below the limit of section 3.3.
2. **Walls.** The chamber is 40 cm deep. A holder of 22 cm in the middle leaves 9 cm in front and behind, which is more than section 3.2 asks for. At the sides there is even more space.
3. **Shade.** The lower holder would stand exactly below the upper one. The member moves the upper one to the left and the lower one to the right, as far as the distance to the walls allows.
4. **Direction.** The boards stand upright and run from the rear wall to the door. The air passes between them.
5. **Sensors.** One goes to the board nearest to the rear wall, and one to the board nearest to the door.

In the run at 60 °C, the two sensors show 61.0 and 60.2 °C. In an earlier trial, both holders had been exactly one above the other, and the difference had been 3 °C. The machine was the same. Only the place of the holders had changed.

## 4 Sensors, cables and ports

### 4.1 Number of sensors

The controller shows the air. Only a sensor at the load tells you about the load.

| Load in ENV-01 | At least |
|---|---|
| One object below 5 kg | 1 sensor |
| One object of 5 kg or more | 2 sensors: surface, and core or thickest place |
| Several equal objects | 2 sensors: at the object nearest to the rear wall and at the one nearest to the door |
| Object with more than 5 W of its own heat | 2 sensors: hottest place, and the air 5 cm beside the object |

Choose one of them as the object sensor of the controller. It should sit where the temperature changes most slowly, because the soak and the unloading depend on it. A sensor on a thin edge shows nearly the same as the air.

### 4.2 Fixing a sensor

1. Wipe the place with a dry cloth. Alcohol is not allowed in the chamber.
2. Lay the tip flat on the surface. On metal, use a little of the white paste from the drawer.
3. Press the heat-proof tape on for ten seconds.
4. Lead the first 5 cm of the wire along the surface, and tape it again. Without this, the wire brings the temperature of the air to the tip.
5. Pull at it gently. Tape that does not hold now will not hold in the frost.
6. Read all sensors with the chamber at rest. They should agree within 1 °C.

### 4.3 Cables

> **Warning:** Use only cables with silicone or PTFE insulation in ENV-01. PVC breaks in the cold and gets soft in the heat, and the bare wire can then touch the shelf.

A PVC cable that is fixed to your object is the only exception. It may stay on for a run between 0 and 60 °C, if it does not move and does not touch a hot part.

P12, chapter 3 has the voltage limits, and MAN-ENV-01, chapter 2 has the advice for damp air. Use the switched socket at the chamber for each supply of the load. A limiter then switches the load off as well. Put a fuse outside that fits the thinnest cable inside, and label both ends of every cable.

### 4.4 Through the port

1. Lead the cables through the port first and connect them to the load afterwards.
2. Keep the bundle at a diameter of 30 mm or less, so that the plug of foam still fits.
3. Put the sensor wires at one side of the plug and the supply wires at the other side.
4. Press the slotted plug in until it is flush.
5. Make the loop outside as MAN-ENV-01, chapter 4 describes. It keeps water away from your equipment.

Cables never go through the gap of the door. The seal would stay open there, and ice would grow on it. Tubes with gas or liquid are not allowed at all.

### 4.5 Example: two sensors on a heavy part

A pump body of cast iron has 7 kg. By section 4.1 it needs two sensors. One is taped to a thin flange, and the other sits at the bottom of a screw hole, in the thickest place, held by a plug of silicone.

At the start both show 22 °C. When the air has reached 60 °C, the flange shows 55 °C and the hole 34 °C. The member chose the hole as object sensor, so the guaranteed soak waits until the iron is really warm. With the flange as object sensor, the soak would have ended before the core was at its temperature, and the report would have been wrong without anybody knowing.

## 5 Run and door

### 5.1 Start

1. Compare the profile on the display with F-07.
2. Set the limiter. MAN-ENV-01, chapter 6 explains how to choose the values.
3. Push the door until both latches click.
4. Switch your object on for one minute and check its signals.
5. Let the profile end at 25 °C with hold, and not with **Off**.
6. Write the time into F-07 and press **Run**.
7. Stay close for the first five minutes and listen for loose parts.

A member with the right level is at the chamber for the whole run. The rule and the way of a handover are in MAN-ENV-01, chapter 2.

### 5.2 During the run

Look at the air, the object sensor, the lamp column and the window every 5 minutes. Look more carefully at these moments:

| Moment | Question |
|---|---|
| The profile changes its direction | Do both curves follow? |
| A soak begins | How far is the object behind the air? |
| The humidity is above 80 % RH | Are there drops on the load or at the port? |
| The air is below 0 °C | Is there ice at the port or at the door seal? |

Write a short line into F-07 for each thing that surprises you. The curve shows when it happened, and your line shows what it was.

### 5.3 The door

> **Warning:** Open the door of ENV-01 only when the air inside is in the range of 15 to 45 °C and the controller shows **Idle**. The lock of the machine allows a wider range. This rule is stricter, and it applies to every opening by a member.

Hot air from the chamber meets your face first, and after a damp run it carries a lot of water. Cold air does the opposite: the damp air of the room flows in, and frost grows on the load and on the cooler.

Read the actual value and not the set point. After **Stop**, the set point changes to 25 °C at once, but the air does not. During a profile, the door stays closed, even if the air passes through the range.

### 5.4 After a cold run

> **Warning:** After a cold run in ENV-01, hold the load for 15 minutes at 25 °C with the door closed before you open it. The time begins when the air has reached 25 °C.

The load warms up later than the air. If you open the door when the display shows 25 °C, the inside of a case can still be cold, and water from the room air settles there.

1. Let the profile return to 25 °C, with the humidity control off or low.
2. Write down when the air has reached 25 °C.
3. Leave the load without a supply during the hold time, unless your test needs it.
4. When the time is over, read the object sensor. The rule in section 6.2 must be met as well.
5. Is the object still too cold? Then keep the door closed and wait on.

**Example.** An aluminium block of 6 kg comes back from -10 °C. At the end of the hold time, its surface shows 21 °C and its core 16 °C. The hold time is over, but section 6.2 is not met. The member waits another 10 minutes. The core now shows 20 °C, and the door may be opened.

### 5.5 After a hot or damp run

- **Hot run.** The air must be inside the range of section 5.3. There is no fixed hold time. The load can be much hotter than the air, so read its sensors and follow section 6.3.
- **Damp run.** Lower the humidity first and the temperature second. Then hold 10 minutes at 25 °C and 40 % RH.
- **Damp and cold run.** The hold time of section 5.4 applies, and the 10 minutes are a part of it.

### 5.6 Example: end of a hot run

A power supply was tested at 70 °C. The profile goes back to 25 °C with 2 °C for each minute. The member stands ready with the gloves.

| Air | Heat sink of the supply | What the member does |
|---|---|---|
| 60 °C | 68 °C | Waits. The air is above the door range, and the lamp shows that the door is locked |
| 44 °C | 61 °C | Waits. The air is inside the range, but the profile still runs and the controller does not show **Idle** |
| 25 °C | 52 °C | The profile is over. Switches the supply off at the socket and opens the door |

The heat sink is below 60 °C, so the supply may come out, but only with the gloves and onto the heat-proof mat. The member writes "door at 25 °C, heat sink 52 °C" into F-07.

### 5.7 Opening the door

1. Check the air temperature and the lamp.
2. Switch the supply of the load off at the socket. If the load stores energy, discharge it by P12, chapter 7.
3. Put on the gloves and the glasses.
4. Stand at the side of the hinge and open the door by a hand's width. Wait ten seconds.
5. If you see smoke or notice a sharp smell, close the door, press the red button and leave the bay. Continue with SOP-10, chapter 5.
6. Open the door fully. Write the time and the temperature into F-07.

## 6 Condensation and unloading

### 6.1 Where the water comes from

The air of the room contains water. On a surface below its dew point, this water turns into drops. The table is for the air in the room; MAN-ENV-01, chapter 6 has one for the air in the chamber.

| Room air | Dew point | Lowest temperature of the load, with 3 °C of reserve |
|---|---|---|
| 21 °C, 40 % RH | 7 °C | 10 °C |
| 23 °C, 50 % RH | 12 °C | 15 °C |
| 25 °C, 60 % RH | 17 °C | 20 °C |
| 27 °C, 65 % RH | 20 °C | 23 °C |

Read the hygrometer at the wall before you plan the way back. After a rainy day, the last row is not unusual.

### 6.2 When a load may come out

Take a load with electronics out of ENV-01 only when its coldest measured point is at 20 °C or more. In a room that is warmer or damper than the third row above, use the value of the table for your room.

After a cold run, this rule and the hold time must both be met. The sensor covers the place where it sits. The hold time covers the places where no sensor is.

A plain metal part without electronics may come out from 15 °C upwards after the hold time. Wipe it dry.

### 6.3 Hot loads

> **Warning:** Do not take a load out of ENV-01 while its hottest measured point is above 60 °C. Between 40 and 60 °C, use the chamber gloves and a heat-proof mat. Bare hands are allowed only below 40 °C.

Gloves help for a short grip. They do not help if you carry a hot block through the room. Leave the door closed, let the chamber blow at 25 °C, and use the time for your notes.

### 6.4 Taking the load out

1. Read all sensors again with the door open.
2. Compare the coldest point with section 6.2 and the hottest one with section 6.3.
3. Free the cables at the port first. A bundle that hangs on the load pulls it from the shelf.
4. Lift the load with both hands, or slide a heavy one onto the lifting table.
5. Set it down on a dry mat. For the first 30 minutes, do not put it into a bag or a box. Water inside must be able to leave.
6. Look at it with a lamp from the side: drops, cracks, soft plastic, white traces.
7. Take pictures before you clean anything.

### 6.5 Power for the object after the run

| Object | Waiting time in room air |
|---|---|
| Dry run without a cold part, no drops | None |
| Cold run, all rules met, no drops | Wait 10 minutes before the supply is on |
| Damp run, no drops | Wait 30 minutes before the supply is on |
| Drops at any place | No supply. Ask the duty technician how to dry it, and inspect it afterwards |

The table is for objects with electronics from ENV-01. If the object works with a voltage above the limit in P12, chapter 3, ask the safety coordinator for a check of its insulation before you switch it on.

### 6.6 Leaving the chamber

1. Collect holders, tape and screws. Count the screws of your object.
2. Do the work after a run from MAN-ENV-01, chapter 10.
3. Put sensors, straps and gloves back. A broken sensor goes to the duty technician.
4. Complete F-07 with the end of the run, the door temperature and your findings.
5. Write the session into the log F-11.

### 6.7 Example: a cold run in damp room air

Three display units come back from a run at -10 °C. The hygrometer in the room shows 27 °C and 65 % RH. The member writes the steps on the sheet:

| Step | Reading | Decision |
|---|---|---|
| Air reaches 25 °C | Object sensor 9 °C | Hold time begins |
| End of the hold time | Object sensor 21 °C | Section 6.2: the room is damper than the third row, so 23 °C is needed. Wait on |
| Some minutes later | Object sensor 23 °C | Door may be opened |
| Units on the mat | No drops | 10 minutes in room air, then supply on |

With the usual 20 °C, the glass of the displays would have been just at the dew point. The look at the hygrometer took ten seconds and saved three units.

## 7 Problems and exceptions

### 7.1 If something goes wrong

| Problem | What to do |
|---|---|
| You find out during the run that a cell is in the load | Door closed. Press **Stop**, step back, keep others away and tell the duty technician. With smoke, swelling or a hiss: red button, leave the bay, SOP-10, chapter 5 |
| Something has fallen down in the chamber | Press **Stop**. The rules for the door stay in force. Listen to the fan |
| The object sensor suddenly shows the air temperature | It has come off. Use the second sensor and the hold time |
| The door sticks to its seal | Do not pull. Leave the chamber at 25 °C for 20 minutes |
| Water runs out below the door | Red button. Stay where the floor is dry, and follow SOP-10, chapter 5 |
| The load has melted or leaked | Leave it inside; see MAN-ENV-01, chapter 10 |
| There is an unusual smell, not of burning | Door closed, **Stop**, and tell the duty technician before you open |
| There is a smell of burning | Red button of the chamber, door closed, leave, SOP-10, chapter 4 |

### 7.2 A run that stops early

**Stop** or a limiter ends the profile, but it does not end the rules. If the set point was below the border for a cold run at any time, the run is a cold run and needs its hold time.

If the chamber cannot heat because of a fault, you cannot hold the load at 25 °C. Leave the door closed, switch the load off at the socket and put a note on the door: "cold load, do not open". The duty technician takes over the chamber. The door is opened when the coldest sensor has been at 20 °C or more for 30 minutes, or at the higher value of section 6.2.

### 7.3 No hands inside

A test in which somebody has to reach into the chamber is badly planned. Lead a cable to a switch outside, or pull a string through the port. If this is not possible, make two runs, and change the object between them. The room air that comes in through an open door would freeze on the cooler and spoil the rest of the profile.

### 7.4 Exceptions

| Rule for ENV-01 | Exception | Agreement |
|---|---|---|
| Distance to the walls | A single long part may come closer at both ends, with a sensor at each end | Duty technician, on F-07 |
| Number of sensors | One sensor for a dry run with a dummy | Not needed |
| Unloading temperature | Metal part without electronics; see section 6.2 | Not needed |
| Forbidden loads, door range, hold time | None | - |

If your plan does not fit the rules, change the plan. A warmer cold point or a second session is always possible.

### 7.5 Questions that members ask

| Question | Answer |
|---|---|
| My part weighs 50 g. Do I need the hold time after a cold run? | Yes. The rule does not depend on the mass |
| May I open the door when the lamp is green but the air is outside the range? | No. Both conditions of section 5.3 must be met |
| The object is allowed up to 85 °C. May I set the limiter to 85 °C? | Look at MAN-ENV-01, chapter 6 first. The limiter needs some space above the set point |
| Can I put a phone into the chamber to film the test? | No. It has a lithium cell. Film through the window |
| May I test a device that is still wet from cleaning? | No. Dry it first |

### 7.6 Records

| Record | What it contains | Who |
|---|---|---|
| F-07 | Load, plan, course, door, findings | Member at the chamber |
| File of the controller | Curves and events | Member; see MAN-ENV-01, chapter 9 |
| Session log F-11 | Session, broken sensors | Member |
| Fault report F-01 | Fault of the chamber, door that does not lock | Member; see P7, chapter 5 |
| Incident report F-10 | Smoke, burn, burst part, forbidden load found | Member with the safety coordinator; see SOP-10, chapter 7 |

Keep F-07 and the curve in one place. The curve says what the air did, and the sheet says what was in it.
