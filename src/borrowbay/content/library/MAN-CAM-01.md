# MAN-CAM-01 Thermal camera manual

Version 2, effective 2026-11-02. It replaces MAN-CAM-01-V1. This manual applies to the thermal camera CAM-01. The duty technician maintains it. The camera measures the heat radiation of a surface and shows it as a picture with a temperature for each point.

## 1 About this manual

### 1.1 What this manual covers

This manual describes the camera itself: its limits, buttons, measuring functions, files, care and messages. The method for a good measurement on an electronic board or a machine is in SOP-07. Read both before your first measurement. The camera is easy to switch on, and it is just as easy to get a clear picture with a temperature that is wrong by 40 °C.

Three things are in other documents. P3 says how to collect the camera. M1 lists the accessories. P2 gives the rules for the length of a booking.

### 1.2 How to find what you need

| Your question | Go to |
|---|---|
| How near can I go? | Section 3.3 |
| Which range do I choose? | Section 6.2 |
| Why does shiny metal look cold? | Section 6.4 |
| How large must a part be for a correct value? | Section 7.3 |
| How do I get the pictures onto a computer? | Section 9.2 |
| The picture freezes and clicks | Section 5.6 |
| A code is on the screen | Section 11.1 |

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Emissivity | A number from 0 to 1: how well a surface sends out heat radiation compared with an ideal black surface |
| Reflected temperature | The temperature of the surroundings that the object mirrors into the camera |
| Range | The temperatures that the detector can handle with one setting |
| Span | The part of the range that the colours show |
| Spot | A point on the screen with its own temperature value |
| Shutter correction | The camera closes a small plate for a moment and uses it to make all detector points equal |
| Field of view | The angle that the lens covers |

### 1.4 What changed in this version

This version contains new values for the warm-up, the battery, the automatic switch-off, the smallest focus distance and the default emissivity. They result from the current firmware and a new battery type. Do not use a printed copy of the earlier version.

## 2 Safety

### 2.1 The object is the danger

The camera touches nothing and gives out no heat. The dangers come from the object: live parts, hot surfaces and moving machines. People who look at a screen forget their feet and elbows. Decide where you will stand before you raise the camera.

> **Warning:** A thermal picture never proves that a part is safe to touch. Shiny metal at 90 °C can look like 30 °C. Measure with a contact sensor or wait before you touch it.

The smallest distance of the camera and your hands from open live parts is in SOP-07, chapter 3. That distance is larger than the general one in P12, chapter 4, so it applies to every measurement with CAM-01.

### 2.2 Laser pointer

The camera has a laser pointer of class 2. It shows the middle of the picture as a red point. The eye protects itself from a class 2 laser by closing, but only if nobody stares into the beam on purpose.

> **Warning:** Do not point the laser at a face or at a mirror surface. Do not look into the opening. Switch the pointer off when a person is in the direction of the beam.

The pointer is 32 mm above the lens. At a distance of less than 1 m, the red point therefore lies clearly above the measured point. Use the cross on the screen at short distance.

### 2.3 Battery

The battery is a lithium-ion pack of 26 Wh. Charge it only in its own charger or in the camera, and only at 5 to 40 °C. If the camera comes from a cold place, let it warm to room temperature first.

> **Warning:** Stop using a battery that is swollen, wet, dented or smells sweet. Do not charge it or put it in a pocket. Keep people away and follow SOP-10, chapter 5.

### 2.4 Sun, lasers and very hot objects

Direct sun, a welding arc or the beam of a laser cutter can burn marks into the detector. The marks stay for days or for ever. Keep the lens cap on when the camera is not measuring, and do not walk under bright lamps with the lens pointing upwards. An object above 600 °C is outside both ranges. The camera then shows the largest value with the sign **>**, and the detector gets hotter than it should. Turn away.

### 2.5 Who may use the camera

The general rule for the training level in P6, chapter 3 applies. A visitor can look at the screen and hold the camera under the conditions of P11, chapter 5.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Detector | 320 x 240 points, uncooled |
| Spectral range | 8 to 14 µm |
| Smallest visible temperature difference | 0.05 °C at 30 °C |
| Images | 9 for each second |
| Lens, standard | Field of view 24° x 18° |
| Accuracy | ±2 °C or ±2 % of the reading, the larger value applies |
| Mass | 0.9 kg with battery |
| Protection of the case | Dust and splashes; not for use under water |
| Laser pointer | Class 2, red |

Nine images for each second are enough for warming and cooling. They are too few for a fast event such as a short current pulse. The detector points also need about 10 ms to react, so a hot part on a moving belt looks smeared and too cool.

### 3.2 Temperature limits

| What | Limit |
|---|---|
| Low range | -20 to 150 °C |
| High range | 100 to 600 °C |
| Camera in use | -10 to 50 °C |
| Camera in storage | -20 to 60 °C, battery at half charge |
| Charging | 5 to 40 °C |
| Humidity | Below 95 %, without condensation |

These limits are for the camera body. An object at 400 °C also heats the camera by radiation if you stay close. If the case feels warm in your hand, step back.

### 3.3 Distance limits

The smallest focus distance with the standard lens is 0.3 m. Below this distance, the picture stays blurred, and a blurred picture shows a small hot part too cool. The close-up lens changes the working distance to a fixed 100 mm and the field to 34 x 25 mm. It has no focus ring; move the camera until the edges are sharp.

At the far end, no fixed limit exists. The object only gets smaller in the picture. Section 7.3 gives the largest distance for a correct value.

### 3.4 Power

A full battery runs the camera for 4 hours at room temperature with the screen at half brightness. At -10 °C, expect about half of this. The charge from empty takes 2.5 hours. The battery sign turns red at 10 %, which leaves about 20 minutes. The camera can run from its charging socket, but the heat of charging moves the readings by up to 0.5 °C. For the most exact values, use the battery alone.

### 3.5 Standard lens or close-up lens

The lens decides how much you see and how small a part can be. Choose it before you plan where you will stand.

| Question | Standard lens | Close-up lens |
|---|---|---|
| What fits into the picture at the nearest distance? | About 128 x 95 mm | 34 x 25 mm |
| Smallest part with a correct value | 2 mm at the nearest distance | 0.6 mm |
| Can you move back? | Yes, focus again | No, one distance only |
| Is the depth sharp? | About 40 mm at 0.3 m | About 2 mm |
| Suitable for a circuit above the voltage limit? | Yes, from the distance in SOP-07 | No |

The small depth of the close-up lens has a practical effect. On a board with a tall capacitor beside a flat chip, only one of the two is sharp. Take two pictures and move the camera by the difference in height.

## 4 Setting up

### 4.1 Check the camera

Do this check when you get the camera, and report each defect that you find:

1. Look at the lens against a lamp from the side. Report a scratch, a finger mark or a crack. Do not wipe the lens.
2. Check that the lens cap closes and the battery door locks.
3. Look at the battery level. For a long measurement, start with at least 60 %.
4. Check that the memory card is in its slot.
5. Compare the number on the case with the number in your booking.

### 4.2 Switching on

1. Take off the lens cap.
2. Hold the power button for two seconds.
3. Wait for the self-test of 15 seconds. The screen first shows the version number and then the picture.
4. Turn the focus ring until an edge is sharp.
5. Check the date and the clock in the top line, because each file name contains them.

The warm-up time of CAM-01 from cold is 10 minutes. In this time, the camera shows a useful picture, but the values drift by up to 3 °C. Use it to find the hot area and to write down the conditions. Do not store the values that you will report.

A camera that came from another temperature needs longer. After a change of temperature of more than 10 °C, for example from a cold corridor, wait 20 minutes with the camera switched on. If water forms on the lens, leave it alone until it has dried.

### 4.3 Prepare the settings

Go through the **Object** menu each time. The camera keeps the last values, and they come from another person and another object.

| Setting | First value | When to change it |
|---|---|---|
| Emissivity | 0.95 | For every surface that is not matt paint, plastic, tape or skin |
| Reflected temperature | 20 °C | Always; measure it as SOP-07, chapter 4 describes |
| Distance | 1 m | When you are more than 0.5 m from this value |
| Humidity | 50 % | Only for distances above 10 m |
| Range | Low | When the object can be above 150 °C |
| Colours | Iron | As you like; the colours do not change the values |

### 4.4 Holding or fixing the camera

Hold the camera with both hands and your elbows against your body. For a series of pictures over time, a fixed position is much better: you can compare the same spot in each picture. Turn the camera so that it looks at the object from an angle of 10° to 30° beside the straight line. In a straight view, the shiny parts show you yourself.

Fix the camera first and put it in the right position after that. Check that the fixed camera cannot fall onto the circuit. Its metal thread and its cable are conductors.

### 4.5 Using the close-up lens

1. Switch the laser pointer off. It is of no use at this distance.
2. Push the lens over the ring until it clicks. Do not touch the glass.
3. Open the **Lens** menu and choose **Close-up**. The camera then uses the right calibration table.
4. Move to 100 mm from the object. The lens and your hands are now near the circuit, so switch it off before you come close.
5. Fix the camera, step back, and switch the circuit on.

If the wrong lens is set in the menu, the values are up to 6 °C wrong and no message appears. The name of the lens is in the lower right corner of the picture. Check it before you store.

At 100 mm the distance rule for live parts leaves no room for a circuit above the voltage limit. Use the close-up lens only on circuits below the limit of P12, chapter 3.

### 4.6 Planning a measurement that fits your booking

Warm-up, setting and the object itself all take time. A plan on paper avoids a result that breaks off in the middle. A simple case looks like this:

| Step | Time | Can run beside |
|---|---|---|
| Check of the camera, start | 5 minutes | - |
| Warm-up of the camera | See section 4.2 | Preparing the object, tape, reflected temperature |
| Fixing the camera, focus, span | 5 minutes | Warm-up of the camera |
| Object reaches its final temperature | Three time constants | Notes and first pictures |
| Pictures from two angles | 5 minutes | - |
| Copy, delete, pack | 5 minutes | Cooling of the object |

A small chip has a time constant of seconds to one minute. A board has about 5 minutes, a heat sink 10 to 20 minutes, and a closed case with a transformer more than an hour. If three time constants do not fit, measure the rise at several times and draw the curve. State the last value as "still rising by 2 °C in five minutes". Do not call it the final temperature.

## 5 Controls and basic operation

### 5.1 Buttons and rings

| Control | Short press | Long press |
|---|---|---|
| Trigger at the handle | Freeze the picture; press again to store it | Store without freezing |
| Four-way button | Move the active spot | Move faster |
| **OK** | Open the menu | Lock and unlock the span |
| **Back** | Leave the menu | Go to the live picture |
| **L** | Laser on while pressed | - |
| **C** | Start a shutter correction | Set the time between corrections |
| Focus ring | Turn for a sharp picture | - |

### 5.2 First measurement

1. Point at the object and focus on an edge, such as the outline of a chip.
2. Choose the range. Start with the high range if you do not know the temperature.
3. Move the spot to the place that you want to know.
4. Check the emissivity for this surface.
5. Wait for the next shutter correction or press **C**.
6. Press the trigger one time, look at the frozen picture, and press again to store it.
7. Write down what the camera cannot know: load of the circuit, time since switch-on, room temperature and air flow.

### 5.3 Span and colours

In automatic mode, the camera gives the coldest point the darkest colour and the hottest point the brightest. This makes a dramatic picture of an object that is the same temperature everywhere within 1 °C. Look at the scale at the right side before you call something hot.

To compare several pictures, lock the span. Point at the warmest scene, hold **OK**, and set the lower and upper end by hand. All pictures then use the same colour for the same temperature. A report that compares two boards needs a locked span.

| Palette | Useful for | Weakness |
|---|---|---|
| Iron | General work, printing in colour | Small differences near the middle are hard to see |
| Grey | Fine outlines, printing in black and white | No quick sense of the hottest point |
| Rainbow | Small differences over a wide area | Creates edges that are not in the object |
| Alarm | All points above a set value in red | Hides everything else |

### 5.4 Automatic switch-off

The camera switches itself off after 10 minutes without a key press. Pictures that are already stored are safe. During a timed series (section 6.8) the function is off by itself. For a long look at one object, press any key from time to time, or set **Setup**, **Power**, **Stay on**. The setting goes back to normal at the next start.

After an unplanned switch-off, the detector cools. If the pause was shorter than 5 minutes, wait 3 minutes after the restart. After a longer pause, the full time in section 4.2 applies.

### 5.5 Focus

Focus is the setting that people forget. A blurred picture cannot be repaired afterwards, while the emissivity can still be changed in the file. A blurred hot part of 3 mm can read 20 °C too low, because its heat is spread over the neighbouring points. Turn the ring past the sharp position and back. Use an edge with a strong temperature difference. If you find none, hold a warm finger beside the object and focus on its outline.

### 5.6 The click

About every three minutes, the camera clicks and the picture stands still for half a second. This is the shutter correction and not a fault. The detector points drift apart, and the shutter makes them equal again. Start a correction by hand directly before an important picture. In a timed series, the camera makes a correction before each picture.

If the picture has a fixed pattern, such as a bright corner that moves with the camera, press **C** two times. If the pattern stays, see section 11.4.

### 5.7 Notes in the file

The camera can store a text note with each picture. Hold the trigger until the list opens, then choose a line. The list has twelve lines, and you can change them on the computer. Useful lines are the name of the board, the load, "with tape", "cover removed" and "view from the left".

Give the note before you take the next picture. Ten pictures of the same board without a note look equal a week later. If you use the numbers of the pictures in your session log, write the full file name, because the counter starts again after the card has been emptied.

## 6 Measurement functions

### 6.1 Spots, areas and lines

| Tool | Number | Shows | Use |
|---|---|---|---|
| Spot | 5 | Mean of 3 x 3 points | One part |
| Area | 3 | Highest, lowest and mean value | Hottest place of a board |
| Line | 1 | Curve of the temperature along the line | Heat flow along a heat sink |
| Difference | 2 | One tool minus another, or minus a fixed value | Rise above the room temperature |

An area with **Highest** is safer than a spot when you search. The hottest point is seldom where you expect it. Draw the area around the part and not around the full board, because a shiny lamp reflection elsewhere may win.

### 6.2 Choosing the range

The low range is more exact below 150 °C. The high range starts at 100 °C, and the two overlap from 100 to 150 °C. If an object passes through this zone while it warms up, choose one range for the full series and stay with it. A change of the range makes a step of up to 3 °C in the curve.

| Object | Range | Reason |
|---|---|---|
| Logic board, supply, cable | Low | Rarely above 120 °C |
| Power resistor, heater, motor brake | High | Can pass 150 °C without a warning |
| Soldering iron tip | High | 300 to 400 °C |
| Unknown | High, then low | An object above the range gives no value and strains the detector |

### 6.3 Emissivity setting

After a reset of the **Object** menu, the default emissivity is 0.95; without a reset, the camera keeps the last value. It suits matt surfaces that are not metal. The menu accepts 0.10 to 1.00 in steps of 0.01. Below 0.50, treat the result as an estimate and do not report it (SOP-07, chapter 4). The practical values for lab surfaces and the way to find one are in SOP-07, chapter 4.

You can give each spot its own emissivity. This is useful for a board with a black chip, a white label and a tinned pad in one picture. The value stands beside the spot. In the file, all emissivities can be changed later, because the radiation of each point is stored and not only the temperature.

What a wrong setting does, for an object that is really at 80 °C in a room of 20 °C:

| Real emissivity | Setting | The camera shows about |
|---|---|---|
| 0.95 | 0.95 | 80 °C |
| 0.85 | 0.95 | 75 °C |
| 0.60 | 0.95 | 61 °C |
| 0.10 | 0.95 | 28 °C |

The last row is bare, polished metal. No setting turns it into a reliable value. Cover it with tape or paint, if the task and the owner of the object allow it.

### 6.4 Reflected temperature

A surface with an emissivity of 0.6 mirrors 40 % of the radiation of its surroundings. The camera subtracts this part, if it knows the temperature of the surroundings. The value to enter is not the air temperature. It is the mean temperature of what the surface can see: the wall, the lamp above the bench, the hot transformer beside it and you.

You can recognise a reflection by moving. Go one step to the side. A hot point that stays on the part is real. A hot point that moves over the part is a mirror image.

### 6.5 Glass, plastic film and windows

Glass is not transparent for this camera. A picture through a window shows the window. Clear plastic boxes and covers block most of the heat radiation as well. Thin foil lets a part through and gives a value that nobody can correct. Measure without a cover only if the circuit stays below the voltage limit in P12, chapter 3, and nothing can fly off. Above the limit, measure without a cover only under P12, chapter 5 and SOP-07, chapter 3. Otherwise measure the outside of the cover and report it as such.

### 6.6 Measuring a difference

For most questions, the rise above the room temperature says more than the absolute value. Set a difference between a spot on the part and the fixed room temperature. Many errors of the camera are the same in both values and cancel each other. Two equal parts under the same load are an even better comparison. If one of three equal transistors is 12 °C warmer, you have a finding, also if the camera is 2 °C wrong.

### 6.7 Alarm

The alarm marks all points above or below a value with a colour and a short sound. Use it to watch a part during a test. It does not switch anything off, and it reacts only while the camera points at the part. It is no replacement for a thermal cut-off in your setup.

### 6.8 Timed series

The camera can store a picture every 5 seconds to 60 minutes, up to 999 pictures. This shows how an object warms up.

1. Fix the camera and lock the span.
2. Choose **Series**, then the interval and the number.
3. Check the battery and the free space. A picture needs about 0.6 MB.
4. Start the series and switch the object on with the first picture.
5. Keep people and warm devices out of the scene.

An object that follows a simple warm-up curve reaches 63 % of its final rise after one time constant and 95 % after three. If the value rises by less than 1 °C in five minutes, call it stable and note the time.

A series does not free you from the rule for a measurement that runs alone. See P5, chapter 5.

### 6.9 Picture in picture

The camera has a normal lens for visible light as well. **Mix** puts the outlines of the visible picture on the thermal one. The two lenses are 40 mm apart, so the pictures fit at one distance only. Turn the **Align** value until they do. Below 0.5 m they cannot fit completely. Store both pictures and name the part in the text of the report instead.

### 6.10 Lines of equal temperature

**Isotherm** colours all points within a chosen band, for example 60 to 65 °C, in one bright colour. The shape of the band shows how heat flows. Around a part that heats a board evenly, the lines are circles. An oval that is stretched to one side follows a copper area or a wire. A line with a sharp corner shows an edge between two materials, and then the emissivity changes at this edge as well. Do not read a temperature step there without a check with tape.

### 6.11 Finding a short circuit on a board

A short circuit between supply and ground heats up by the current that flows through it. The camera can find the place without probing. It works on an unpowered board that you feed from a limited source:

1. Remove the normal supply and all cables. Check that no cell remains on the board.
2. Set PSU-01 to 1 V or less and to a current of 0.5 A. A low voltage keeps the good parts from switching on.
3. Lock the span to 5 °C around the board temperature.
4. Connect the source to the shorted rail and watch the first 10 seconds.
5. If nothing shows, raise the current in steps of 0.5 A up to the current that the copper can carry.

The first point that gets warm is the short circuit or the thinnest copper on the way to it. If two points appear, feed the current from another place. The point that stays in both pictures is the fault. MAN-PSU-01, chapter 5 describes how to set the current limit before you connect.

### 6.12 Objects with several surfaces

A real board has paint, plastic, bare metal, paper labels and ceramic side by side. One emissivity for the full picture gives a correct value for one of them. Work in this order:

1. Mark on a sketch the places that you want to know, and the surface of each.
2. Look for a place with a good surface near each bad one: the plastic body beside the metal tab, the painted board beside the pad.
3. If there is none, put on a tape of at least five detector points in each direction. The tape must lie flat, because air below it makes it cooler.
4. Give each spot its own emissivity.
5. Add the sketch to the report.

Tape has limits. It is good up to about 100 °C, it can leave glue, and it covers part of the cooling surface. On a part smaller than the tape, it changes the temperature that you want to measure. Ask the owner of the object before you put tape or paint on it, and remove it only after the object has cooled and is switched off.

## 7 Accuracy and calibration

### 7.1 What the accuracy means

The accuracy is ±2 °C or ±2 % of the reading, and the larger value applies. Up to 100 °C the first value applies, above it the second. At 300 °C the error is thus ±6 °C. The accuracy of CAM-01 holds with these conditions: warm-up finished, room at 15 to 35 °C, emissivity 0.90 or higher, sharp picture, and an object that is large enough.

The camera sees differences of 0.05 °C, but it does not know the absolute temperature that well. A difference of 0.3 °C between two neighbouring points of the same surface is real. A value of 41.3 °C is only known to be between 39.3 and 43.3 °C.

### 7.2 The errors in order of size

| Source | Typical size at 80 °C | What helps |
|---|---|---|
| Emissivity wrong on metal | 20 to 50 °C | Tape or paint |
| Object too small in the picture | 5 to 30 °C | Go closer, use the close-up lens |
| Out of focus | 2 to 20 °C | Focus on an edge |
| Reflection | 1 to 15 °C | Change the angle, use a screen of cardboard |
| Emissivity wrong on plastic, 0.90 or 0.95 | 2 to 3 °C | Table in SOP-07 |
| Camera itself | 2 °C | Calibration |
| Air between camera and object, at 1 m | Below 0.1 °C | Nothing needed |

The table shows why a better camera would seldom give a better result. The first four rows are in your hands.

### 7.3 Size of the object

One detector point covers 1.3 mm at a distance of 1 m with the standard lens. For a correct value, the object must cover at least 5 x 5 points. This gives a simple rule: the smallest side of the object must be at least the distance divided by 150.

| Distance | One point covers | Smallest object for a correct value |
|---|---|---|
| 0.3 m | 0.4 mm | 2 mm |
| 1 m | 1.3 mm | 7 mm |
| 3 m | 3.9 mm | 20 mm |
| 5 m | 6.5 mm | 33 mm |
| 100 mm with the close-up lens | 0.11 mm | 0.6 mm |

A smaller object is still visible, but its value is mixed with its surroundings. Report it as "at least" for a part that is hotter than the area around it.

### 7.4 Quick check with two known temperatures

Do this check before a measurement that matters, and after a fall:

1. Fill a cup with crushed ice and a little water, stir it, and wait five minutes. Measure the surface at an emissivity of 0.96. The value must be 0 °C ±2 °C.
2. Put a piece of matt black tape on a metal block that has been in the room for an hour. Measure the tape and the block's temperature with a contact sensor. The values must agree within 2.5 °C.

If one value fails, repeat it after a shutter correction. If it fails again, report the camera as P7, chapter 5 describes. Do not try to hide the error with the emissivity.

### 7.5 Calibration interval

CAM-01 is calibrated every 12 months. The calibration compares both ranges and both lenses with black reference surfaces. The label is below the handle. P9, chapter 2 explains its colours. A lens change does not need a new calibration as long as the right lens is set in the menu.

### 7.6 Reporting a temperature

Write the value with its conditions: "Case of the converter chip 74 °C ±2 °C, emissivity 0.93, reflected temperature 23 °C, 0.4 m, room 22 °C, after 25 minutes at 2 A". Leave out the decimal place. Name the part, the place and the time, because a board has many temperatures. SOP-07, chapter 6 shows the full form of the report and the sentence for a value that is only a lower limit.

### 7.7 Comparison with a contact sensor

A contact sensor and the camera should agree, but both change the result in their own way. The sensor touches the surface and takes heat away. On a chip of 5 mm, a thick wire can cool the surface by several degrees. The camera needs the right emissivity.

Use this method for a surface with an unknown finish:

1. Choose a large, flat place of the object that has the same temperature over at least 20 mm.
2. With the circuit off, fix a thin sensor with a small piece of matt tape. The tape holds it and is also your measuring surface.
3. Bring the object to a steady temperature that is at least 30 °C above the room.
4. Measure the tape beside the sensor with the camera at 0.95. The two values should agree within 3 °C.
5. Measure the bare surface beside the tape. Change the emissivity until it shows the same value as the tape. Write this emissivity down for the material.

A test at 5 °C above the room gives no useful emissivity, because nearly all radiation is then a reflection of the same room. If camera and sensor differ by more than 3 °C on the tape, look for poor contact of the sensor first. It always reads low on a hot part.

### 7.8 Wind, sun and air conditioning

Air that moves over the object cools it. At a wind of 1 m/s, the rise of a small part can be a third lower than in still air. The camera then measures correctly, but the result does not describe the object in its closed case. Turn the bench fan off, keep away from an air outlet, and write down if a cover was open. Sunlight on the object warms it and is also reflected. A cardboard screen between the lamp or the window and the object removes most of this.

## 8 Worked examples

### 8.1 A chip that gets too hot

**Task.** A converter chip on a 12 V board switches off after some minutes. Its case is black plastic of 5 x 5 mm. Its data sheet allows 105 °C at the case.

1. The board is below the voltage limit of P12, so a close view is possible. The object rule asks for a distance below 0.75 m. Choose 0.4 m.
2. Set the low range, an emissivity of 0.93 for the plastic, and a reflected temperature of 23 °C.
3. Fix the camera at an angle of 20°. Lock the span from 20 to 120 °C.
4. Start a series with one picture each 30 seconds, then switch the board on with its full load of 2 A.
5. Watch the area tool on **Highest**.

**Result of a sample run.** After 6 minutes, the case reaches 108 °C, and the chip switches off. The coil beside it stays at 61 °C. The chip and not the coil is the problem. A second run at 1.5 A ends at 79 °C and runs without a stop.

**What the camera cannot tell.** The silicon inside is hotter than the case. The data sheet of the chip gives the thermal resistance from the inside to the case. The camera shows the case only.

### 8.2 A loose terminal in a cabinet

**Task.** A supply cabinet of a test machine has six equal terminals for a 24 V circuit with 12 A. One may be loose.

1. Let the machine run at its usual load for at least 20 minutes. Without current, a loose terminal has the same temperature as the others.
2. Ask the person who is responsible for the machine to open the cabinet, and check for other circuits inside. If mains parts are open, stop: P12, chapters 3 and 5 and SOP-07, chapter 3 apply, with a signed plan, a barrier, a second person and the distance.
3. If only the 24 V circuit is open, stand 0.5 m away. The wires are 4 mm thick, and the object rule asks for 3.3 mm at this distance.
4. Measure the insulation of each wire beside the screw, not the shiny screw.
5. Compare the six values.

**Result of a sample run.** Five wires are at 31 to 33 °C, and one is at 58 °C near the terminal. The temperature falls along the wire: 58 °C, 45 °C after 5 cm, 36 °C after 15 cm. This shape shows that the heat comes from the terminal. A wire with too much current would be equally warm along its length.

**Next step.** Switch the machine off, isolate it and tighten the terminal, or have it done. Never tighten a terminal under load. Take a second picture under the same load for the report.

### 8.3 Heat sink over time

**Task.** You need the time constant and the final temperature of an aluminium heat sink with a black coating.

1. Check that the surface is really coated. Bare aluminium would need tape at three places.
2. Put the line tool along the heat sink from the transistor to the far end.
3. Start a series with one picture each minute for 45 minutes, and note the power in the transistor: 15 W.
4. Close doors and keep away from the scene. Moving air changes the result more than the camera does.

**Result of a sample run.** The room is at 22 °C. The heat sink ends at 67 °C, a rise of 45 °C. The thermal resistance is 45 °C divided by 15 W, which is 3.0 °C/W. After 11 minutes, the rise is 28 °C, or 63 % of the end value. The time constant is thus 11 minutes, and the heat sink is stable after three time constants, about 33 minutes. The line shows 3 °C between the two ends, so the metal spreads the heat well.

**Planning hint.** With a time constant of 11 minutes, warm-up of the camera and of the object take a long time together. Let both warm up at the same time.

### 8.4 Two resistors under the close-up lens

**Task.** Two resistors of 1.6 x 0.8 mm share a current. One should take twice the power of the other.

At 0.3 m with the standard lens, the short side of 0.8 mm covers only two points, and both values would be too low. With the close-up lens it covers seven points. The board runs at 5 V. Switch it off, place the camera, step back and switch it on.

**Result of a sample run.** The values are 71 °C and 47 °C in a room of 23 °C. The rises are 48 °C and 24 °C, which fits a ratio of two to one. With the standard lens, the same parts showed 52 °C and 37 °C. The ratio was about the same, but the absolute values were 19 °C and 10 °C too low.

### 8.5 Is the air path of an instrument free?

**Task.** The electronic load switches off with an overtemperature code during a long test, although the power is below its limit. You want to know if warm air returns to its inlet.

1. Air itself is invisible for the camera. Hang a strip of paper at the inlet and one at the outlet. The paper takes the temperature of the air.
2. Set the emissivity to 0.90 for paper, stand 1.5 m away and lock the span from 20 to 80 °C.
3. Let the load run at 200 W for 15 minutes.
4. Measure both strips and the wall behind the instrument.

**Result of a sample run.** The strip at the outlet is at 62 °C, the wall at 48 °C and the strip at the inlet at 37 °C. The room has 23 °C. The inlet air is thus 14 °C warmer than the room, because the wall sends the warm air back. After the instrument has moved forward to the free space that MAN-ELD-01, chapter 4 asks for, the inlet strip shows 25 °C and the code does not come back.

**What you learn.** A strip of paper turns the camera into a tool for air. It must be thin and light and must not reach the fan. Fix it with tape at the edge of the case, not on the grille.

### 8.6 Comparing a board before and after a repair

**Task.** A regulator was replaced. The report must show that the new one runs cooler.

The difference of two pictures is only useful if everything else is the same. Before the repair, note the position of the camera with two marks on the bench, the load, the room temperature, the time since switch-on and the span. After the repair, use the same marks, wait the same time and measure at the same load.

**Result of a sample run.** Before: 88 °C in a room of 21 °C, rise 67 °C. After: 72 °C in a room of 25 °C, rise 47 °C. The simple difference is 16 °C, but the room was 4 °C warmer the second time. The rise fell by 20 °C, and this is the value for the report. Both rises have the same emissivity error, so the comparison is better than each single value. Put the two pictures with the same colour scale side by side.

### 8.7 Comparing three cooling pads

**Task.** A power stage can use one of three pads between the transistor and the heat sink. Which one is the best?

1. Build one setup and change only the pad. Use the same screw torque, the same power of 10 W and the same fan setting.
2. Put a piece of matt tape on the transistor and one on the heat sink, 10 mm beside it.
3. Use the difference tool between the two tapes. It removes the room temperature and most of the camera error.
4. Wait until the difference changes by less than 0.5 °C in three minutes. The heat sink itself may still warm up; the difference settles earlier.
5. Repeat each pad two times with a new pad, because pressure changes a used one.

| Pad | First run | Second run | Mean difference | Resistance |
|---|---|---|---|---|
| A | 14.2 °C | 15.0 °C | 14.6 °C | 1.46 °C/W |
| B | 8.9 °C | 9.3 °C | 9.1 °C | 0.91 °C/W |
| C | 8.4 °C | 10.2 °C | 9.3 °C | 0.93 °C/W |

**Result of the sample run.** Pad A is clearly worse. B and C cannot be told apart, because the two runs of C differ by more than the two means. The honest result is "B or C, no difference shown". If the choice matters, make more runs with C and look at how it is fitted.

## 9 Data, remote control and firmware

### 9.1 Files

| Kind | Format | Content |
|---|---|---|
| Thermal picture | JPG with temperature data | The picture on the screen, all temperatures, and the settings |
| Table | CSV | 320 x 240 temperatures as text |
| Visible picture | JPG | Photograph without temperatures |
| Series | One folder with numbered JPG files | A text file with the times |

The file name contains the date and the time, for example `CAM_20261210_143205.jpg`. Do not open a thermal picture in a photo program and save it again. The program keeps the colours and removes the temperature data without a message.

### 9.2 Moving pictures to a computer

The internal storage is a memory card of 16 GB, which holds about 25,000 pictures. It is shared, and P8, chapter 5 says when files on it are deleted.

1. Switch the camera on and connect it to a lab computer with the cable that M1 names.
2. Choose **Files** on the camera screen. The camera appears as a drive.
3. Copy the pictures into your project folder on the lab share, with the names that P8, chapter 3 asks for.
4. Open one file from the share and check that a temperature appears when you move the pointer over it.
5. Delete your pictures from the camera and disconnect the drive before you pull the cable.

Leave the memory card in the camera. A photograph can show faces, screens and labels. P8, chapter 7 has rules for such pictures.

### 9.3 Evaluation on the computer

The viewer on the lab computers can change the emissivity, the reflected temperature, the span and the tools of a stored picture. It cannot repair a blurred picture, a wrong range or an object that was too small. Save the changed copy under a new name and keep the original.

### 9.4 Remote control

The camera has no network connection and no command language. A series with a fixed interval replaces remote control in most cases. For a signal that starts another device, use a contact sensor with DMM-01 and a program; see MAN-DMM-01, chapter 9.

### 9.5 Firmware

The approved firmware version of CAM-01 is 2.8.0. The camera shows it at each start and under **Setup**, **Info**. An older version uses other default values, so the values of this manual do not fit. If you see another number, do not measure, and tell the duty technician. SOP-08 describes the way of a change.

## 10 Care and maintenance

### 10.1 The lens

The lens is made of a coated crystal that is softer than glass. A scratch cannot be polished out, and it makes a warm shadow in every later picture.

> **Warning:** Clean the lens of CAM-01 only with the hand blower and dry lens tissue. On the lens, use no liquid, no cloth and no compressed air from a can. The spray is cold enough to crack the coating.

This rule is for the lenses of the camera, and it replaces the general rule in P7, chapter 4 at this place only. The case and the handle are cleaned by the general rule.

1. Hold the camera with the lens downwards.
2. Blow the dust off with the hand blower, five or six times.
3. Look at the lens from the side. If it is clean, stop here.
4. Fold a fresh piece of lens tissue, do not breathe on the lens, and draw the tissue once over the lens without pressure.
5. If a mark remains, leave it and report it. The duty technician has the means to remove it.

### 10.2 Battery care

- Charge the battery when the sign shows less than 30 %. A lithium-ion battery does not need to be emptied first.
- Remove the charger when the light turns green.
- Do not leave the camera in the charger on a warm instrument.
- A battery that lasts less than 2.5 hours after a full charge has reached its end. Report it. P10, chapter 6 deals with old cells.

### 10.3 Before you put the camera into its case

1. Copy and delete your files.
2. Set the emissivity back to 0.95 and the span to automatic.
3. Take off the close-up lens, and put its two caps on.
4. Switch the camera off and wait until the screen is dark.
5. Close the lens cap. Put the camera into the foam with the lens upwards.
6. Count the parts against the list in the lid.

### 10.4 Falls, water and heat

After a fall, switch the camera off and look for cracks and a rattle. If you see none, do the quick check in section 7.4. Report the fall also if the check passes. A lens that has moved by a tenth of a millimetre can still give a nice picture. After contact with water, remove the battery, do not switch on again, and report it.

### 10.5 What members do not do

Members do not open the case, change the memory card, unscrew the standard lens or adjust the calibration. The screws below the rubber cover hold the detector in line with the lens.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| C-02 | Battery hot: charging has stopped | Take the camera out of the sun or away from the hot object, wait until it is below 40 °C |
| C-04 | Overtemperature: the inside of the camera is above its limit | Store, switch off, let it cool for 15 minutes away from the object |
| C-07 | Shutter fault: the plate does not close or open | Switch off and on one time; if it returns, report it |
| C-09 | Card full | Copy and delete your own files |

If C-02 appears and the battery is swollen or smells, do not wait at the camera. Section 2.3 applies.

### 11.2 The temperature looks wrong

Go through the list in this order. It starts with the most frequent cause.

1. Is the surface metal? Put a piece of matt tape on it with the circuit off, wait until it has the same temperature, and measure the tape.
2. Is the picture sharp?
3. Is the object large enough for the distance?
4. Does the hot point move when you move? Then it is a reflection.
5. Are emissivity, reflected temperature and lens set for this object and not for the last one?
6. Is the warm-up finished?
7. Does the scale show **>** or **<**? Then the object is outside the range.
8. Does the quick check in section 7.4 pass?

### 11.3 The picture is empty or all one colour

| What you see | Cause | Help |
|---|---|---|
| One colour, one temperature near that of the room | Lens cap closed | Remove it |
| One colour after a change of the range | Span locked for the other range | Hold **OK** to unlock it |
| Large noise like sand | Everything has the same temperature, and the automatic span is very narrow | Lock the span to 10 °C or more |
| Outlines, but no hot part | High range with a cool object | Choose the low range |
| Black screen, light on | Screen brightness at zero, or switch-off | Press any key |

### 11.4 Patterns and ghosts

A pattern that stays at the same place of the screen belongs to the camera. Causes are an old shutter correction, a dirty lens or a burnt detector point. After two corrections, point the camera at a wall of even temperature. A dark ring in the middle after a cold start disappears with the warm-up. A bright dot that never moves is a damaged point; note its position, and do not put a spot there. Report a group of more than four.

A ghost of a very hot object can stay for some minutes after you turn away. Wait, make a correction, and check with a cool wall before you go on.

### 11.5 Problems with files

| Problem | Cause | Help |
|---|---|---|
| Computer does not find the camera | Camera in charge mode | Choose **Files** on the camera |
| File opens without temperatures | Saved again by a photo program | Copy the original again, if it still exists |
| Times are wrong | Clock not set after an empty battery | Set the clock; correct the times in the report and say so |
| Series has gaps | A shutter correction took longer than the interval | Use an interval of 10 seconds or more |

### 11.6 Typical pictures and what they mean

| Picture | Likely meaning | Check |
|---|---|---|
| All legs of a chip look cold, the body warm | Shiny metal legs mirror the room | Measure the body only |
| Hot rectangle on a dark screen or a glass plate | Your own reflection or a lamp | Move to the side |
| Bright line along a cable | Current in the cable, or a cable that lies on something warm | Lift the cable with the circuit off and compare again |
| Two of three equal parts warm, the third cold | The third carries no current | Measure its current or its voltage; the cold one may be the fault |
| Warm spot beside a part, not on it | Heat spreads through a copper area below the paint | Use the isotherm |
| Object colder than the room | Evaporation, a cold supply line, or a mirror image of the ceiling | Check with tape |
| Edge of a part looks hotter than its middle | Different material or paint at the edge | One emissivity for each material |

The third column matters more than the second. A thermal picture gives an idea, and a second method proves it. In a report, write which second method you used.

### 11.7 When to stop

Stop and report the camera if C-07 returns, if the quick check fails two times, if the lens is damaged, if the camera was wet, or if the laser does not switch off. For a battery with smoke or heat, SOP-10 comes first.

## 12 Quick reference

### 12.1 Before each picture

1. Safe position chosen, distance to live parts kept.
2. Warm-up finished.
3. Right lens in the menu.
4. Range fits the object.
5. Emissivity and reflected temperature set for this surface.
6. Object at least as large as the distance divided by 150.
7. Focus sharp.
8. Shutter correction made.
9. Span locked, if you compare.
10. Conditions written down.

### 12.2 Values at a glance

| Item | See |
|---|---|
| Ranges and temperatures of use | Section 3.2 |
| Focus distance and close-up field | Section 3.3 |
| Battery and charge time | Section 3.4 |
| Warm-up | Section 4.2 |
| Accuracy | Section 7.1 |
| Distance to live parts | SOP-07, chapter 3 |
| Emissivity of lab surfaces | SOP-07, chapter 4 |

### 12.3 Five typical mistakes

- Believing the colour and not the scale. Red means "hottest in this picture", not "hot".
- Measuring the shiny leg of a part and not its body.
- Taking the picture too soon after switch-on of the object.
- Leaning over the object: your own warmth is in the reflection.
- Storing only a screen picture without temperature data. You cannot evaluate it later.
