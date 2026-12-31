# SOP-07 Thermal measurements

Version 1, effective 2026-09-15. This procedure applies to every measurement with the thermal camera CAM-01 in the lab. The duty technician owns it; the safety coordinator approves chapter 3.

## 1 Purpose and scope

### 1.1 When to use this procedure

Use it each time you want a temperature, or a statement about a temperature, from a picture of CAM-01. This includes a quick look at a board, a search for a loose contact in a cabinet and a series over time. It takes you from an unprepared object to a report that another person can check.

The camera itself is described in MAN-CAM-01: its buttons, ranges, functions, messages and care. This procedure does not repeat those values. It tells you what to do with the object, where to stand, how to find the emissivity, and what a result must say.

### 1.2 Who may do what

| Person | May do | Condition |
|---|---|---|
| Member with the level that P6, chapter 3 asks for | All steps on circuits below the limit of P12, chapter 3 | - |
| Member, circuit above that limit | Pictures from the distance in section 3.1 | The conditions of P12, chapter 5 are met (second person and signed plan F-12), with the level that P6, chapter 3 asks for |
| Person responsible for the machine | Opens a cabinet or removes a guard | Machine isolated first |
| Visitor | Looks at the screen and holds the camera | Only as P11, chapter 5 permits, and only on circuits below the limit |

A person who has never made a thermal measurement does the first one with an experienced member. The mistakes in chapter 7 are easy to show and hard to see alone.

### 1.3 What you need

- CAM-01, collected as P3 describes, with a charged battery.
- Matt black tape from the drawer of bench 3.
- A piece of aluminium foil on cardboard, as section 4.3 describes.
- A room thermometer and a tape measure of plastic or wood.
- A contact sensor with DMM-01, if the result decides about safety or a purchase.
- A sketch of the object, or a normal photograph on which you can write.
- Barrier posts, if parts above the voltage limit will be open.

## 2 Preparation of the object

### 2.1 Write the question first

"Take some thermal pictures of the board" has no end and no answer. A useful question names a part, a condition and a limit. Three examples:

- Does the case of regulator U3 stay below 90 °C at 1.5 A in a room of 25 °C?
- Is one of the six terminals warmer than the others at the usual load?
- How long does the heat sink take to become stable?

The question also decides what you need. A comparison of equal parts needs no exact emissivity. A limit in degrees does.

### 2.2 Look at the object with the power off

1. Switch the object off and isolate it. For a machine, the person responsible for it does this.
2. Discharge its capacitors as P12, chapter 7 describes.
3. List the places that you want to measure, and write the surface beside each: plastic, paint, bare metal, ceramic, paper.
4. Mark each bare metal place. It needs tape, or a painted neighbour that has the same temperature.
5. Look for parts that can hide others, such as a cable in front of a fuse. Move them now and not later.
6. Decide if a cover must be off. Read section 2.4 before you remove it.

### 2.3 Put on the tape

Tape gives a bad surface a known emissivity. It works only if it has the same temperature as the part.

> **Warning:** Put tape on an object, move it or remove it only when the object is switched off, isolated, discharged and cool. Never lean into a live circuit to press down a loose edge.

1. Clean the place with a dry lint-free cloth. Oil and dust keep the tape off the surface.
2. Cut a piece that is large enough for the distance. MAN-CAM-01, chapter 7 gives the smallest size.
3. Press it flat with a plastic stick. A bubble of air makes the tape cooler than the part.
4. Do not bridge two conductors, and do not cover a ventilation opening.
5. After the object has reached a steady load, wait at least 3 minutes before you read the tape. The tape needs this time to follow the surface.
6. Write the number of each tape on your sketch.

Do not use tape on a part that can get hotter than the tape permits; MAN-CAM-01, chapter 6 gives that limit. On such a part, use the oxidised or painted area beside it. Ask the owner of the object before you put anything on a finished product.

### 2.4 Covers and guards

Most covers block heat radiation. The camera then shows the cover. You have three choices, and the first is the best one:

| Choice | When it is right | What the report says |
|---|---|---|
| Measure the outer face of the closed cover | The question is about the outer temperature, or a second picture can compare it with an equal cabinet | "Cover closed, outer face measured" |
| Remove the cover on a circuit below the voltage limit | The parts inside are the question | "Cover open", with the time since it was opened |
| Open the cabinet of a circuit above the limit | No other method answers the question | The names of the people present and the distance |

> **Warning:** Never bridge the switch of an interlocked cover to take a thermal picture. If the circuit works only with a closed cover, measure the outer face or use sensors that were fitted with the power off.

An open cover changes the result. Air moves better, and parts run cooler than in the closed case. For a value that must hold for the closed case, fit contact sensors, close the cover, and use the camera only to find the place for the sensors.

### 2.5 Calm surroundings

1. Switch off lamps above the object 5 minutes before the first picture. A lamp heats the surface and is also visible as a reflection.
2. Turn off the fan of the bench and close the door of the room.
3. Remove hot things from the scene: a soldering iron, a cup, a power supply that blows warm air.
4. Put a sheet of cardboard between the object and a window with sun.
5. Read the room thermometer beside the object, not at the wall.

### 2.6 Plan the load

A fault that depends on current is only visible with current. Run the object at the load that the question names. For a search for a bad contact, the current must be at least 40 % of the rated current. Below this value, a picture without a finding proves nothing, and the report must say so.

The heat in a contact grows with the square of the current. A contact with a rise of 8 °C at 40 % of the rated current could reach about 50 °C at full current, because 8 °C x (1 / 0.4)² is 50 °C. Use this only as a warning sign. The resistance of a bad contact changes with heat and movement, so the real value can be higher.

## 3 Safe distance

### 3.1 The rule for open live parts

> **Warning:** For every measurement with CAM-01, the camera and your hands stay at least 1 m from open live parts above the voltage limit of P12, chapter 3. The camera is a conductor in your hand, and you look at its screen and not at the parts.

This rule for thermal measurements is stricter than the general distance in P12, chapter 4, and replaces it. It counts for each person who holds the camera, points at something or reads the screen beside you. It also counts for everything that is fixed to the camera, such as a holder or a cable.

Measure the distance from the nearest open live part. That is often not the part in your picture. In a cabinet, the open terminal at the door can be much closer to your elbow than the fuse at the back.

### 3.2 Which case do you have?

| Situation | Smallest distance | Further conditions |
|---|---|---|
| Circuit below the voltage limit, standard lens | Set by the focus of the camera; see MAN-CAM-01, chapter 3 | No loose sleeve, chain or cable above the circuit |
| Circuit below the limit, close-up lens | The working distance of the lens | Object off while you place the camera; MAN-CAM-01, chapter 4 |
| Open live parts above the limit | The rule in section 3.1 | Signed plan F-12, barrier, second person, no close-up lens |
| Live parts above the limit behind a closed, fixed cover | No open live part, so no electrical distance | Do not open the cover |
| Voltage not known | The rule in section 3.1 | Treat it as above the limit until it is known |

If a part is too small for a correct value from the distance in section 3.1, do not go closer. Report a lower limit (section 6.4), or fit a sensor with the power off.

### 3.3 Set up the position before the power

1. With the circuit isolated, put up the barrier as P12, chapter 4 describes. Its posts stand further away than the distance in section 3.1.
2. Fix the camera if you can. A fixed camera may stand inside the barrier, but never nearer than section 3.1 allows. Measure this with a tape measure that does not conduct.
3. Hold the camera only from a place behind the barrier.
4. Look at the floor. Remove cables and boxes between the barrier and the way out.
5. Agree with the second person who switches on and who switches off. This person watches you and not the screen.
6. Check that both of you know the nearest stop button; SOP-10, chapter 3 describes them.
7. Step behind the barrier. Then the circuit may be switched on.

### 3.4 While the power is on

- Do not walk with the camera at your eye. Lower it, walk, stop, lift it.
- Do not change the lens, the battery or the holder inside the barrier.
- Do not point with a finger, a pen or a tool. Use the laser pointer by the rules of MAN-CAM-01, chapter 2.
- If something falls inside the barrier, it stays there until the circuit is isolated.
- If the second person has to go, switch the circuit off first.

### 3.5 Heat and movement

Live parts are not the only reason for a distance. Keep loose clothes and the strap of the camera away from belts, fans and shafts. An open guard means that the machine does not run, unless the person responsible for it has a safe way for this. In front of a surface above 200 °C, stay at least 0.5 m away with your hands and the camera, also if nothing is live.

### 3.6 If you cannot keep the distance

Stop. A smaller distance is not a matter of care or experience. Choose one of these ways:

1. Lower the voltage of the test, so that the circuit is below the limit.
2. Fit contact sensors with the circuit isolated and discharged, lead their cables out safely, and close the cover.
3. Switch the circuit off, isolate it, and take a picture directly after that from the place where you stand. The value is lower than during the run. Take one picture every 10 seconds, and draw the curve back to the moment of switch-off.
4. Ask the safety coordinator for a method.

The third way has limits. A small chip loses most of its heat in some seconds. A cable terminal or a heat sink keeps it for minutes and gives a fair estimate.

## 4 Emissivity and reflection

### 4.1 Why this chapter matters

The camera receives heat radiation and not a temperature. A part of the radiation comes from the surface, and the rest is a mirror image of the surroundings. The emissivity tells the camera how the two are divided. For most errors above 5 °C, the reason is in this chapter.

### 4.2 Practical values for lab surfaces

Use this table as a start. The values are for 8 to 14 µm and for surfaces between 20 and 120 °C.

| Surface | Emissivity | Remark |
|---|---|---|
| Matt black tape of the lab | 0.95 | Reference for all other surfaces |
| Matt paint, any colour | 0.94 | The colour that you see does not matter |
| Circuit board with solder mask | 0.91 | Copper below the mask does not change it |
| Black plastic body of a chip | 0.93 | Shiny printing can be lower |
| White or grey plastic case | 0.92 | - |
| Paper label, cardboard | 0.90 | A label with a metal film: use tape |
| Glass and glazed ceramic | 0.88 | Look at it from an angle, since it mirrors |
| Ceramic capacitor or resistor body | 0.90 | End caps are metal |
| Aluminium, black anodised | 0.80 | Differs between makers; find it by section 4.4 |
| Copper, dark and oxidised | 0.65 | Estimate only; spots differ |
| Stainless steel, dull | 0.30 | No reported value without tape |
| Bare aluminium, tin, solder, gold, bright copper | 0.05 to 0.15 | No reported value without tape |

Never report a temperature from a surface with an emissivity below 0.50. At such a surface the camera sees mostly the surroundings, and a small error in the setting turns into tens of degrees. Put tape on it, or measure a good surface beside it.

### 4.3 Measure the reflected temperature

Do this once for each position of the camera, and again if a warm device comes into the room.

> **Warning:** Aluminium foil conducts. Place the foil and take it away only while the object is switched off, isolated and discharged. It must be gone before the power comes on.

1. Crumple a piece of aluminium foil, flatten it again, and fix it on cardboard with the shiny side to the camera. A size of 10 x 10 cm is enough for the usual distances.
2. Hold it in front of the object, in the same direction as the surface that you want to measure.
3. For the foil, set the emissivity in the camera to 1.00.
4. Put an area tool over the foil and read the mean value. This is the reflected temperature.
5. Enter this value as the reflected temperature. Set the emissivity back to the value of your surface.
6. Write both values down, and remove the foil.

The table shows what a wrong value does. The object is at 60 °C, a warm device beside it gives a true reflected temperature of 40 °C, and the camera is still set to 20 °C.

| Emissivity of the surface | The camera shows | Error |
|---|---|---|
| 0.95 | 60.8 °C | +0.8 °C |
| 0.90 | 61.7 °C | +1.7 °C |
| 0.80 | 63.7 °C | +3.7 °C |
| 0.60 | 69.6 °C | +9.6 °C |

On tape, you can nearly forget the reflection. On an anodised heat sink, you cannot.

### 4.4 Find an unknown emissivity with tape

1. With the object off and cool, put tape on a part of the surface that has the same temperature as the bare area beside it. A thick metal plate is ideal.
2. To find the emissivity, bring the object to a steady temperature at least 30 °C above the room. With a smaller difference, the result is worthless.
3. Set the reflected temperature from section 4.3.
4. Set 0.95 and read the tape. This is the true temperature.
5. Read the bare area directly beside the tape. Change the emissivity until it shows the same value.
6. Repeat it at a second place. If the two results differ by more than 0.05, the surface is uneven; use tape for each measurement.
7. Write the value, the material and the date into the project folder.

**Example.** An anodised heat sink has tape at 62.0 °C, with a reflected temperature of 23 °C. The bare metal beside it shows these values:

| Setting | Bare area shows |
|---|---|
| 0.95 | 56.7 °C |
| 0.90 | 58.3 °C |
| 0.85 | 60.1 °C |
| 0.80 | 62.0 °C |
| 0.75 | 64.2 °C |

The emissivity is 0.80. With the default setting, the heat sink would have looked more than 5 °C cooler than it was, and the test would have passed for the wrong reason.

### 4.5 Direction of view

Look at a surface from 10° to 30° beside the straight line, as MAN-CAM-01, chapter 4 explains. If something is in the way, you can go further, but never beyond 50° from the straight line. At a flat angle, every surface becomes a mirror, and the values fall without a sign on the screen. On a round part, such as a cable or a can, use the middle of the visible side and not its edge.

### 4.6 Recognise a reflection

1. Take a picture. Move the camera by half a step to the side and take another one.
2. Compare the hot spot in both pictures. If it moved over the part, it is a reflection.
3. Hold a sheet of cardboard at different places between possible sources and the object, always from behind the barrier. If the spot disappears, you have found the source.
4. If neither works, switch the object off. A real hot spot fades slowly. A mirror image stays as it is.

## 5 Taking the picture

### 5.1 Start of the camera

Go through the start and the settings as MAN-CAM-01, chapter 4 describes, and let the camera finish its warm-up. Use this time for chapters 2 to 4. Then make a control reading of a known surface: tape on a metal block that has been in the room for a long time. The control reading must agree with the room thermometer within 3 °C. If not, look for the reason before you go on.

### 5.2 Steps

1. Take a picture of the object before the power is on. It shows reflections, warm neighbours and the starting temperature.
2. Go behind the barrier, if there is one. Switch the object on, and note the time.
3. Check the load with an instrument. Do not trust the setting of a knob.
4. Search with an area on **Highest** over the full object. Look also at places that are not on your list.
5. Wait until the temperature is stable. MAN-CAM-01, chapter 6 says when you may call it stable.
6. Focus, wait for the shutter correction, and take the first picture.
7. Take a second picture. Each finding needs at least two pictures from angles that are at least 20° apart.
8. Take a visible photograph from the same place.
9. Write the note into the file: object, load, tape number, cover open or closed.
10. Read the room temperature again.

If one of the ten steps is not possible, go on only if you can say in the report what is missing. A single picture is better than none, but it is not a finding.

### 5.3 Several equal objects

For a comparison, keep everything the same: position, angle, distance, load, time after switch-on and colour scale. Mark the feet of the holder on the bench. Change the order of the objects in a second round, for example A, B, C and then C, B, A. If the room warms up during the work, the second round shows it.

### 5.4 Slow objects

Many objects need longer than you expect. Start the object while the camera warms up, if the first picture without power has been taken. If the object does not become stable, take a picture every five minutes and report the last value with its trend. A running measurement that you leave alone follows P5, chapter 5. A test above the voltage limit is never left alone.

### 5.5 What to check on the frozen picture

| Check | Good | Not good |
|---|---|---|
| Focus | The outline of a chip or wire is a thin line | Soft edges: take it again |
| Range | No sign **>** or **<** beside a value | Change the range, take it again |
| Size | The part fills the spot completely | Go closer if section 3.2 permits, or report a lower limit |
| Colour scale | Locked, if pictures will be compared | Lock it and start the series again |
| Lens name | The lens that is on the camera | Correct the menu, take it again |

A picture that fails a check is deleted or marked. If it stays without a mark, somebody will use it.

### 5.6 End of the work

1. Switch the object off, isolate it and let it cool.
2. Take one more picture during cooling, if the hot spot was not clear. The hottest part stays visible as the centre.
3. Remove the tape after the object is discharged and cool. Remove its glue too, if the owner asks for that.
4. Close covers, and remove the barrier last.
5. Copy the pictures as MAN-CAM-01, chapter 9 describes, and delete them from the camera.

## 6 Evaluation and report

### 6.1 Evaluate the pictures

1. Work on a copy. The original stays as the camera stored it.
2. Set the right emissivity for each spot. This is possible after the measurement.
3. Read the value of each place in both pictures. If the two differ by more than 3 °C, look for a reflection or a poor focus first.
4. Calculate the rise: value minus room temperature.
5. For equal parts under equal load, calculate the difference between them.
6. Compare with the limit in your question, and include the uncertainty.

### 6.2 What a difference between equal parts means

The table is for equal parts with equal load, for example three terminals of one circuit. It is a rule of this lab for deciding what to do next. It does not replace a limit in a data sheet.

| Difference | Meaning | Action |
|---|---|---|
| Less than 5 °C | Normal spread | Note it |
| 5 to 20 °C | Something differs: contact, load or air | Find the reason; measure again after the next change |
| More than 20 °C | Probable fault | Switch off, isolate, and check the part before the next use |

If the current was lower than normal, a small difference can hide a large fault. Go back to section 2.6. If the object belongs to the lab, a probable fault is reported by P7, chapter 5. A defective instrument also needs the steps of SOP-09.

### 6.3 Second method

A thermal picture gives a suspicion. Before you replace a part or stop a machine for a long time, check it with another method:

| Finding | Second method |
|---|---|
| Warm terminal | Resistance or voltage drop over the contact with DMM-01 |
| Hot regulator | Input and output current and voltage, then calculate the loss |
| One cold part in a group | Current through this part |
| Hot capacitor | Ripple with OSC-01, value with LCR-01 after removal |
| Warm surface without a visible source | Contact sensor fixed with the power off |

For work with a probe on a live circuit, SOP-02 applies. If the circuit is above its limits, measure the resistance with the circuit isolated.

### 6.4 A value that is only a lower limit

A part that is too small in the picture, slightly blurred or partly hidden is hotter than its value. It is wrong to report that value as the temperature. Use this sentence:

"The hottest visible point of [part] is at least [value] °C; the true temperature is higher, because the part is smaller than the measuring spot at [distance]."

A lower limit can still answer the question. If the limit is 85 °C and the lower limit is already 92 °C, the part has failed. If the lower limit is 70 °C, nothing is proved, and you need another method.

### 6.5 The report

A report of a thermal measurement has these ten items:

1. The question and the answer in one sentence.
2. Object, serial number and place.
3. Load: voltage, current, time since switch-on.
4. Room temperature at the start and at the end, and air movement.
5. Distance, angle and lens.
6. Emissivity of each measured place, and how you found it.
7. Reflected temperature.
8. Thermal picture with its colour scale, and the visible photograph beside it.
9. Values with uncertainty, or as a lower limit.
10. The second method and its result.

Give the file names of the originals. Store the report with them in the project folder; P8, chapter 3 has the rules for the names. If a picture shows a person or a screen with data, P8, chapter 7 applies before you share it.

### 6.6 Example of a report text

"Question: does the case of regulator U3 stay below 90 °C at 1.5 A in a room of 25 °C? Answer: yes, with a margin of about 14 °C.

Board 7, serial number 0043, bench 6, cover off. Input 12.0 V, output 5.0 V, 1.50 A, 30 minutes after switch-on. Room 23 °C at the start and 24 °C at the end, bench fan off. Distance 0.4 m, 20° from the side, standard lens. Plastic body, emissivity 0.93 from the table; reflected temperature 24 °C. Case of U3: 75 °C ±2 °C in both pictures, a rise of 51 °C. In a room of 25 °C, the case is expected at 76 °C. Check: contact sensor on the body, 74 °C."

The expected value for another room is the rise plus the new room temperature. This holds for small changes of a few degrees only.

## 7 Mistakes and troubleshooting

### 7.1 Table of typical mistakes

| What happened | How you notice it | What to do |
|---|---|---|
| A shiny terminal was measured | Value near the room temperature, although current flows | Tape with the power off, or measure the insulation beside it |
| Tape was not flat | Two tapes on one metal plate differ | Replace it with the power off |
| Foil value still set as emissivity 1.00 | All values too low by some degrees | Correct the setting in the copy of the file |
| Picture taken too early | A second picture is higher | Wait, take both again |
| Your own reflection | A warm shape moves with you | Change the angle; fix the camera and step aside |
| Load was off or low | No warm part at all | Measure the current |
| Wrong part named | Thermal picture without a photograph | Repeat it with the visible photograph and a sketch |
| Air from another device | One side of the object is cooler | Switch it off or place cardboard |

### 7.2 Two values do not agree

If the camera and a contact sensor differ by more than 3 °C on tape, stop and go through this list:

1. Does the sensor have good contact? A loose sensor on a hot part shows too little.
2. Do both look at the same place? On a board, 10 mm can mean 20 °C.
3. Were they read at the same moment?
4. Is the tape setting active for this spot?
5. Does the quick check in MAN-CAM-01, chapter 7 pass?

If the quick check fails twice, the camera is not used any more. Follow SOP-09, chapter 2.

### 7.3 The object changes while you look

A temperature that rises faster and faster under a constant load is a danger sign. The part may be close to its failure. Switch off from a safe place; do not wait for a better picture. If you see smoke, or if a cell in the object gets hot or swells, forget the measurement and follow SOP-10.

### 7.4 Case: the terminal that looked fine

Six terminals carried 4 A in a circuit rated for 16 A. All were within 3 °C, and the first report said "no fault". The load was only 25 % of the rated current, below the smallest value in section 2.6. In the next test, at 12 A, one terminal was 24 °C warmer than its neighbours.

The numbers fit together. From 4 A to 12 A, the heat rises by a factor of nine, so a difference of 24 °C becomes less than 3 °C at the low current. Nobody could have seen it in the first test. The screw was tightened with the machine isolated, and a third picture at 12 A showed a difference of 1 °C.

### 7.5 Exceptions

- **Quick look without a report.** If you only want to know which part gets warm first, and the circuit is below the voltage limit, you may leave out sections 4.3, 4.4 and 6.5. You may not give a temperature to anybody from such a look.
- **Objects in the chamber.** The window of ENV-01 blocks the view of the camera. MAN-ENV-01, chapter 6 says what to use instead. Do not open the door for a picture.

No exception exists for chapter 3.

### 7.6 Records

| Record | Where | Content |
|---|---|---|
| Original pictures | Project folder | Unchanged files of the camera |
| Report | Project folder | The ten items of section 6.5 |
| Emissivity that you found | Project folder, and a note to the duty technician | Material, value, temperature, date |
| Session log F-11 | As SOP-01, chapter 6 describes | Object, file names, problems with the camera |
| Fault report F-01 | As P7, chapter 5 describes | A probable fault of a lab object, or of the camera |

The duty technician adds confirmed emissivity values to the table in section 4.2 at its next revision. Your value counts as confirmed when a second member has found the same number within 0.05.
