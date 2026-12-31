# MAN-CAM-01-V1 Thermal camera manual

Version 1, effective 2025-06-02. This manual applies to the thermal camera CAM-01. The duty technician maintains it. The camera receives the heat radiation of a surface and turns it into a picture in which each point has a temperature.

## 1 About this manual

### 1.1 What you find here

The manual covers the limits of the camera, its buttons, its measuring functions, its files and its care. It does not teach the method of a thermal measurement on a board or a machine; that is the subject of SOP-07. A clear picture is easy to get. A correct temperature needs both documents.

Some rules are elsewhere: P3 for the collection of the camera, M1 for its accessories, and P2 for the length of a booking.

### 1.2 Terms

| Term | Meaning |
|---|---|
| Emissivity | How well a surface sends out heat radiation, from 0 to 1. An ideal black surface has 1 |
| Reflected temperature | Temperature of the surroundings that the surface mirrors into the camera |
| Range | Temperatures that the detector can handle with one setting |
| Span | Part of the range that is shown by the colours |
| Spot | Point on the screen with its own temperature value |
| Shutter correction | A small plate closes for a moment, and the camera makes all detector points equal |

### 1.3 How to read the values

A limit in chapter 3 protects the camera and must not be passed. A typical value in the examples comes from a sample run in this lab. Your object will give another one.

## 2 Safety

### 2.1 Look at the object first

The camera itself is harmless. The object is not: it can be live, hot or moving. While you look at the screen, you do not see your elbow. Choose your place and look at the floor before you lift the camera.

> **Warning:** Never use a thermal picture as proof that a part is safe to touch. Bare metal at 90 °C can look like 30 °C. Measure with a contact sensor, or wait.

SOP-07, chapter 3 gives the smallest distance of the camera and your hands from open live parts. It applies to every measurement with CAM-01. The general distance in P12, chapter 4 is smaller, so do not use it here.

### 2.2 Laser pointer

A laser pointer of class 2 marks the middle of the picture with a red point. The reflex of the eyelid protects the eye, unless somebody looks into the beam on purpose.

> **Warning:** Do not point the laser at a face or at a mirror surface, and do not look into its opening. Switch it off when a person is in the direction of the beam.

The laser sits 32 mm above the lens. Closer than 1 m, the red point is therefore clearly above the place that you measure. Trust the cross on the screen.

### 2.3 Battery

The camera has a lithium-ion battery. Charge it in its own charger or in the camera, and only at 5 to 40 °C. Let a cold camera reach room temperature first.

> **Warning:** Do not use or charge a battery that is swollen, wet, dented or smells sweet. Do not put it in a pocket. Keep people away and follow SOP-10, chapter 5.

### 2.4 What can blind the detector

Direct sun, a welding arc and the beam of a laser cutter burn marks into the detector. Some fade after days, and some stay for ever. Close the lens cap when you do not measure. Turn away from an object above 600 °C: it is outside both ranges, the screen shows the sign **>**, and the detector gets too hot.

### 2.5 Users

For the training level, the general rule in P6, chapter 3 applies. P11, chapter 5 says under which conditions a visitor can hold the camera.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Detector | 320 x 240 points, uncooled |
| Spectral range | 8 to 14 µm |
| Smallest visible difference | 0.05 °C at 30 °C |
| Images | 9 for each second |
| Standard lens | Field of view 24° x 18° |
| Accuracy | ±2 °C or ±2 % of the reading, the larger value applies |
| Mass | 0.9 kg with battery |
| Laser pointer | Class 2, red |
| Case | Protected against dust and splashes, not for use under water |

The camera is made for things that warm up and cool down. It is too slow for a short current pulse. A hot part on a moving belt looks smeared, and its temperature is shown too low.

### 3.2 Temperatures

| What | Limit |
|---|---|
| Low range | -20 to 150 °C |
| High range | 100 to 600 °C |
| Use of the camera | -10 to 50 °C |
| Storage | -20 to 60 °C, battery at half charge |
| Charging | 5 to 40 °C |
| Humidity | Below 95 %, without condensation |

A very hot object also heats the camera body. Step back when the case gets warm in your hand.

### 3.3 Distance

With the standard lens, the smallest focus distance is 0.5 m. If you go nearer, no position of the focus ring gives a sharp picture, and a small hot part looks cooler than it is. At this distance the picture covers about 213 x 158 mm, which is a little more than a board of the size of a sheet of paper folded once.

For smaller things there is the close-up lens. It works at a fixed distance of 100 mm and shows a field of 34 x 25 mm. It has no focus ring. Move the camera slowly until the edges are sharp. The sharp zone is only about 2 mm deep, so two parts of different height need two pictures.

There is no largest distance. An object just gets smaller in the picture; section 7.2 says when it is too small.

### 3.4 Battery and charging

A full battery runs the camera for 3 hours at room temperature with half brightness of the screen. Count on about half of this at -10 °C. An empty battery needs 2.5 hours of charging. The battery sign turns red at 10 %, and you then have about 20 minutes left.

You can also run the camera while it charges. The heat of the charging moves the readings by up to 0.5 °C, so use the battery alone for your best values.

## 4 Setting up

### 4.1 When you receive the camera

1. Hold the lens against a lamp and look from the side. Do you see a scratch, a crack or a finger mark? Report it, and do not wipe.
2. Close the lens cap and the battery door once. Both must hold.
3. Read the battery level. For a long measurement, begin with 60 % or more.
4. Check that the memory card is in place.
5. Compare the number on the case with your booking.

Report each defect that you find at once. You then know that it was there before you.

### 4.2 Start and warm-up

1. Remove the lens cap.
2. Hold the power button for two seconds. The self-test of CAM-01 takes 15 seconds; then the picture appears.
3. Turn the focus ring until an edge is sharp.
4. Read the date and the time in the top line. They become part of each file name.

From cold, the warm-up time of the camera is 5 minutes. During this time the values can drift by up to 3 °C. Search for the hot area, choose the angle and write down the conditions, but store no value that you want to report.

If the camera has changed its surroundings by more than 10 °C, for example after a cold corridor, leave it switched on for 20 minutes. Water on the lens dries by itself. Do not wipe it.

### 4.3 Settings for a new object

The camera remembers the settings of the last person. Open the **Object** menu for each new object and go through this list:

| Setting | Start with | Change it |
|---|---|---|
| Emissivity | 0.90 | If the surface has another value in SOP-07, chapter 4 |
| Reflected temperature | 20 °C | Always; SOP-07, chapter 4 shows how to measure it |
| Distance | 1 m | If you stand more than 0.5 m from this value |
| Humidity | 50 % | Only for more than 10 m |
| Range | Low | If the object can go above 150 °C |

### 4.4 Holding the camera

Use both hands, and rest your elbows against your body. Look at the object from 10° to 30° beside the straight line, because in a straight view a shiny part shows you yourself. For pictures over time, fix the camera. Fix it first and point it after that. Make sure that it cannot fall onto the circuit: metal thread and cable conduct.

### 4.5 Fitting the close-up lens

1. Switch the circuit off. At 100 mm, your hands are nearly in it.
2. Switch the laser off. It does not help at this distance.
3. Push the lens over the ring until it clicks, without touching the glass.
4. Choose **Close-up** in the **Lens** menu.
5. Fix the camera at 100 mm from the object, step back and switch the circuit on.

A wrong lens in the menu makes the values wrong by up to 6 °C, and no message tells you. Look at the name of the lens in the lower right corner of the picture.

The close-up lens is only for circuits below the voltage limit of P12, chapter 3. Its working distance is much shorter than the distance to open live parts that SOP-07 asks for.

### 4.6 A plan for one session

Warm-up of the camera, warm-up of the object and copying of the files add up. Write the steps with their times before you begin, and do things side by side:

- While the camera warms up, prepare the object, put on the tape and measure the reflected temperature.
- While the object warms up, choose the angle, lock the span and take a first picture for your notes.
- While the object cools, copy the files.

The object is often the slowest part. A small chip needs a minute, a board some minutes and a heat sink half an hour or more. If you cannot wait until the temperature is stable, store the rise at several times and say in the report that the last value was still rising.

## 5 Controls and basic operation

### 5.1 Buttons

| Control | Short press | Long press |
|---|---|---|
| Trigger | Freeze the picture; a second press stores it | Store without freezing |
| Four-way button | Move the active spot | Move it faster |
| **OK** | Open the menu | Lock or unlock the span |
| **Back** | Leave the menu | Go to the live picture |
| **L** | Laser on while you press | - |
| **C** | Start a shutter correction | Set the time between corrections |

The focus ring is around the lens. It has no key and no motor.

### 5.2 The first picture

1. Choose the high range if you do not know how hot the object is. Change to the low range when you see that it stays below 150 °C.
2. Focus on an edge.
3. Move the spot to the place of interest.
4. Set the emissivity for this surface.
5. Press **C** and wait for the click.
6. Press the trigger, look at the frozen picture, and press again to store it.
7. Write down the load of the circuit, the time since switch-on, the room temperature and any moving air. The file does not know these things.

### 5.3 Colours and span

The camera gives the darkest colour to the coldest point of the picture and the brightest colour to the hottest one. An object with the same temperature everywhere thus looks dramatic. Read the scale at the right side before you talk about a hot spot.

If you want to compare pictures, lock the span. Point at the warmest scene, hold **OK** and set both ends. Then the same colour means the same temperature in every picture.

Four palettes exist. **Iron** is good for general work and for print. **Grey** shows fine outlines. **Rainbow** makes small differences visible, but it draws edges that are not in the object. **Alarm** turns everything above a set value red.

### 5.4 Automatic switch-off

To save the battery, the camera switches itself off after 5 minutes without a key press. Stored pictures are not lost. If you watch an object for a long time, press a key now and then, or choose **Setup**, **Power**, **Stay on**. The next start brings the normal setting back. A timed series (section 6.6) keeps the camera on.

The detector cools while the camera is off. After a pause shorter than 5 minutes, wait 3 minutes. After a longer pause, wait for the full time in section 4.2.

### 5.5 Focus

An error in the emissivity can be corrected in the file. A blurred picture is lost. A hot part of 3 mm that is out of focus can read 20 °C too low, because its heat is spread over its neighbours. Turn the ring past the sharp position and back again. If the object has no clear edge, hold a finger beside it, with the circuit off, and focus on its outline.

### 5.6 The click every few minutes

About every three minutes you hear a click, and the picture stops for half a second. This is the shutter correction. It is not a fault. Press **C** before an important picture, so that the correction is fresh.

### 5.7 Text notes

Hold the trigger until a list opens. Choose a line such as "with tape" or "cover removed", and the camera stores it with the picture. There are twelve lines, and you can change them on the computer. Ten pictures of one board without notes look the same after a week.

## 6 Measurement functions

### 6.1 Tools on the screen

| Tool | Number | Shows |
|---|---|---|
| Spot | 5 | Mean of 3 x 3 points |
| Area | 3 | Highest, lowest and mean value |
| Line | 1 | Temperature along the line |
| Difference | 2 | One tool minus another one, or minus a fixed value |

Search with an area and its **Highest** value, and not with a spot. The hottest place is seldom where you look first. Keep the area small, so that the reflection of a lamp at the edge of the board does not win.

### 6.2 Range

Below 150 °C, the low range is more exact. Between 100 and 150 °C, both ranges work. Do not change the range in the middle of a series: the curve then gets a step of up to 3 °C.

| Object | Range |
|---|---|
| Logic board, supply, cable | Low |
| Power resistor, heater, motor brake | High |
| Tip of a soldering iron | High |
| Unknown object | High first, then low |

### 6.3 Emissivity

After a reset of the **Object** menu, the default emissivity is 0.90; without a reset, the camera keeps the last value. This is a useful first value for boards, plastic cases and paper labels. The menu goes from 0.10 to 1.00 in steps of 0.01. Results with a setting below 0.50 are estimates and are not reported. SOP-07, chapter 4 has a table for the surfaces of the lab and a method for an unknown one.

Each spot can have its own emissivity. The file stores the radiation of each point, so you can still change the emissivity later on the computer.

This table shows the effect of a setting that does not fit. The object is really at 80 °C, the room is at 20 °C, and the setting is 0.90.

| Real emissivity | The camera shows about |
|---|---|
| 0.95 | 83 °C |
| 0.90 | 80 °C |
| 0.85 | 77 °C |
| 0.60 | 63 °C |
| 0.10 | 28 °C |

The last row is polished metal. Do not try to repair such a value with the setting. Put matt tape on the metal while the circuit is off, and measure the tape.

### 6.4 Reflections

A surface with an emissivity of 0.6 mirrors 40 % of what is around it. The camera can subtract this part if it knows the temperature of the surroundings. Enter the mean temperature of the things that the surface "sees", which is not always the temperature of the air.

There is a simple test. Take one step to the side. If the hot point stays on the part, it is real. If it moves over the part, you have found a mirror image.

### 6.5 Differences and alarm

The rise above the room temperature is often more useful than the temperature itself. Set a difference between a spot and the room temperature. Many errors are the same in both values and disappear. The comparison of two equal parts under the same load is better still.

The alarm marks points above or below a set value and gives a short sound. It works only as long as the camera points at the part, and it switches nothing off. Your setup needs its own thermal cut-off.

### 6.6 Timed series

The camera can store a picture every 5 seconds to 60 minutes, up to 999 pictures.

1. Fix the camera and lock the span.
2. Choose **Series**, the interval and the number.
3. Check the battery and the space on the card. One picture needs about 0.6 MB.
4. Start the series, and switch the object on with the first picture.
5. Keep people and warm devices out of the scene.

After one time constant, an object has made 63 % of its final rise, and after three it has made 95 %. Call a value stable when it rises by less than 1 °C in five minutes. A running series is still a running measurement; P5, chapter 5 says for how long you can leave it.

### 6.7 Windows and covers

Glass is a wall for this camera. A picture through a window shows the temperature of the window. Clear plastic covers also block most of the radiation. Measure without the cover only if the circuit is below the voltage limit of P12, chapter 3 and nothing can fly off. Above this limit, P12, chapter 5 and SOP-07, chapter 3 apply to open parts. If the cover must stay, measure its outside and say so in the report.

### 6.8 Thermal and visible picture together

**Mix** draws the outlines of the visible picture over the thermal one. Use **Align** to bring them together. The two lenses are 40 mm apart, so the pictures fit at one distance only. Below 0.5 m, they never fit completely.

## 7 Accuracy and calibration

### 7.1 Accuracy

The accuracy of the camera is ±2 °C or ±2 % of the reading, and the larger value applies. The change is at 100 °C: at 60 °C you count with ±2 °C, and at 250 °C with ±5 °C. The conditions are a finished warm-up, a room at 15 to 35 °C, a surface with an emissivity of 0.90 or higher, a sharp picture and an object that is large enough.

The camera can show a difference of 0.05 °C between two neighbouring points. This does not make the temperature itself so exact. A display of 52.6 °C means "between 50.6 and 54.6 °C".

### 7.2 Size of the object

At 1 m, one detector point covers 1.3 mm with the standard lens. The object must cover at least 5 x 5 points. As a rule, the smallest side of the object must be at least the distance divided by 150.

| Distance | One point covers | Smallest object |
|---|---|---|
| 0.5 m | 0.65 mm | 3.3 mm |
| 1 m | 1.3 mm | 7 mm |
| 3 m | 3.9 mm | 20 mm |
| 5 m | 6.5 mm | 33 mm |
| 100 mm, close-up lens | 0.11 mm | 0.6 mm |

You can see a smaller part, but you cannot measure it. Its value is mixed with that of its surroundings. For a hot part, write "at least" before the number.

### 7.3 Where errors come from

| Source | Typical size at 80 °C | Remedy |
|---|---|---|
| Wrong emissivity on metal | 20 to 50 °C | Tape |
| Object too small | 5 to 30 °C | Shorter distance, close-up lens |
| Picture not sharp | 2 to 20 °C | Focus on an edge |
| Reflection | 1 to 15 °C | Other angle, screen of cardboard |
| Camera | 2 °C | Calibration |

The camera is in the last row. The work of the person behind it fills the other four.

### 7.4 Quick check

Check the camera before an important measurement and after a fall.

1. **Ice.** Stir crushed ice with a little water and wait five minutes. Set the emissivity to 0.96 and measure the surface. You must read 0 °C ±2 °C.
2. **Block.** Put matt black tape on a metal block that has stood in the room for an hour. Set 0.95, measure the tape, and compare it with a contact sensor. The two must agree within 2.5 °C.

If a value is wrong, press **C** and repeat it. If it is wrong again, report the camera as P7, chapter 5 describes. Do not "correct" it with the emissivity.

### 7.5 Calibration

CAM-01 is calibrated every 12 months, with both ranges and both lenses. The label is below the handle. P9, chapter 2 explains what its colours mean.

### 7.6 A complete result

"54 °C" alone is not a result. Write what you measured and how: "Case of the regulator 54 °C ±2 °C, emissivity 0.93, reflected temperature 22 °C, distance 0.6 m, room 21 °C, after 20 minutes at 1 A." Leave out the decimal place. SOP-07, chapter 6 shows the full report.

### 7.7 Moving air and sunlight

Moving air cools a small part. The camera then shows a true temperature, but not the one that the part will have in its closed case. Switch the bench fan off, and note if a cover was open. Sunlight warms the object and is mirrored as well. A sheet of cardboard between the window and the object helps against both.

## 8 Worked examples

### 8.1 A regulator that switches off

**Task.** A regulator on a 5 V board stops after some minutes. Its plastic case measures 8 x 8 mm, and the data sheet allows 100 °C at the case.

1. The object rule gives a largest distance of 8 mm x 150, so 1.2 m. Choose 0.6 m, which the lens can focus.
2. Set the low range, an emissivity of 0.93 for black plastic and the reflected temperature of 22 °C.
3. Fix the camera at an angle of 20°, and lock the span from 20 to 120 °C.
4. Start a series with one picture each 30 seconds, and switch the board on.

**Result of a sample run.** The case reaches 103 °C after 7 minutes, and the regulator stops. The diode beside it is at 58 °C. A second run with a smaller load ends at 76 °C and does not stop. The regulator needs a larger copper area or a lower load.

**Limit of the method.** The chip inside is hotter than its case. The data sheet gives the thermal resistance between the two.

### 8.2 One warm fuse holder out of three

**Task.** A 24 V distribution box has three equal fuse holders of 10 mm width with about 8 A each. One of them may have a poor contact.

1. The person responsible for the box opens it and checks that no mains part is open inside. If one is, stop: P12, chapters 3 and 5 and SOP-07, chapter 3 ask for a signed plan, a barrier, a second person and a distance.
2. Let the machine run at its usual load for 20 minutes. A poor contact without current is not warm.
3. Stand 0.5 m away. The wires are only about 4 mm thick and need this short distance.
4. Measure the plastic of each holder, not the metal clip.

**Result of a sample run.** Two holders are at 34 °C, and the third is at 56 °C. The wire at the third one is at 47 °C near the clip and at 33 °C after 10 cm. The heat comes from the contact and flows into the wire.

**Next step.** The machine is switched off and isolated before anybody touches the holder. After the repair, a second picture under the same load belongs to the report.

### 8.3 How long does a heat sink need?

**Task.** Find the thermal resistance and the time constant of a heat sink with black coating. The transistor on it takes 12 W.

1. Look at the coating. Bare aluminium would need tape.
2. Lay the line tool from the transistor to the far end.
3. Take one picture each minute for 40 minutes. The series keeps the camera on.
4. Close the door, and stay away from the scene.

**Result of a sample run.** The room is at 21 °C, and the heat sink ends at 57 °C. The rise is 36 °C, and 36 °C divided by 12 W gives 3.0 °C/W. A rise of 23 °C, which is about 63 % of 36 °C, is reached after 9 minutes. This is the time constant. After three time constants, or 27 minutes, the heat sink is stable.

### 8.4 A small diode under the close-up lens

**Task.** A diode of 2.0 x 1.2 mm on a 5 V board should stay below 90 °C.

At 0.5 m, the short side of 1.2 mm covers less than two points. The object rule asks for five, so the standard lens can only give a lower limit. With the close-up lens, the same side covers about eleven points.

Switch the board off, fit the lens, choose it in the menu, fix the camera at 100 mm, step back and switch the board on.

**Result of a sample run.** The standard lens shows 63 °C, and the close-up lens shows 84 °C. The first value would have given a false feeling of safety. The report contains the second one: "84 °C ±2 °C, close-up lens". Only 6 °C are left to the limit, so the board gets a second test in its closed case with a sensor.

### 8.5 Two equal motors

**Task.** Two small 24 V motors with painted cases run in one machine. One is louder than the other. Is it also warmer?

1. Leave all guards closed. You need no view of moving parts, since the painted case shows the heat.
2. Set 0.94 for matt paint, and use the same distance and the same angle for both.
3. Set a difference tool from one case to the other.
4. Take a picture after 10, 20 and 30 minutes.

**Result of a sample run.** The differences are 3 °C, 6 °C and 7 °C. The loud motor ends at 51 °C and the quiet one at 44 °C. Both values can be wrong by 2 °C, but the difference is much better than that, because the errors are nearly equal. The finding is clear enough to look at the bearing with the machine isolated.

### 8.6 A measurement that did not work

**Task.** A member wants the temperature of a bare aluminium cooler on a board and reads 31 °C after half an hour of full load. The room has 23 °C.

The value looks good, but a chip on the same cooler shows 68 °C at its plastic edge. Metal in good contact with such a chip cannot stay that cold. The member steps to the side, and a bright spot moves over the cooler: it is the reflection of a lamp. The camera sees the room and not the metal.

With the board off and cool, a piece of matt tape is put on the cooler, larger than five detector points in each direction. In the second run, the tape shows 61 °C. The first number was wrong by 30 °C, and no code or sign had told the member.

## 9 Data, remote control and firmware

### 9.1 Kinds of files

| Kind | Format | Content |
|---|---|---|
| Thermal picture | JPG with temperature data | Screen picture, all temperatures, settings |
| Table | CSV | 320 x 240 temperatures as text |
| Visible picture | JPG | Photograph |
| Series | Folder with numbered JPG files | Pictures and a text file with the times |

A photo program that saves a thermal picture again removes the temperatures without a message. Open the files only with the viewer of the lab.

### 9.2 Copying the pictures

The internal storage is a memory card of 16 GB. All members share it. P8, chapter 5 has the rules for deleting.

1. Switch the camera on, and connect it to a lab computer with the cable that M1 names.
2. Choose **Files** on the camera. It appears as a drive.
3. Copy your files into your project folder, with names as in P8, chapter 3.
4. Open one of the copies and check that it still shows temperatures.
5. Delete your files on the camera. Disconnect the drive, and then pull the cable.

The card stays in the camera. If a picture shows a face or a screen with data, read P8, chapter 7.

### 9.3 Later evaluation

On the computer you can change the emissivity, the reflected temperature, the span and the tools. You cannot repair the focus, the range or an object that was too small. Keep the original, and give the changed copy a new name.

### 9.4 No remote control

The camera has no network connection and no command language. For repeated pictures, use a timed series.

### 9.5 Firmware

The camera shows the number of its firmware during the start and under **Setup**, **Info**. Write it into your report if you compare results over a long time. The duty technician knows which version is approved and is the only person who installs one; SOP-08 describes the way. Do not accept an update that a computer offers you.

## 10 Care and maintenance

### 10.1 Cleaning the lens

The coating of the lens is softer than glass, and a scratch stays in every later picture.

> **Warning:** Clean the lens of CAM-01 only with the hand blower and dry lens tissue. Use no liquid, no cloth and no compressed air from a can. The cold spray can crack the coating.

1. Hold the lens downwards and blow the dust off.
2. Look at it from the side. Is it clean? Then stop.
3. Otherwise, draw a fresh lens tissue once over the lens, without pressure.
4. Is there still a mark? Leave it and report it.

For the case and the handle, use the general rule in P7, chapter 4.

### 10.2 Battery

Charge the battery when the sign is below 30 %. You do not have to empty it first. Take the camera off the charger when the light turns green, and do not charge it on a warm instrument. Report a battery that gets weak much sooner than section 3.4 says. P10, chapter 6 describes what happens to old cells.

### 10.3 Packing the camera

1. Copy and delete your files.
2. Set the emissivity to 0.90 and the span to automatic.
3. Take the close-up lens off and close it with its two caps.
4. Switch the camera off. Wait until the screen is dark.
5. Close the lens cap, and put the camera into the foam with the lens upwards.
6. Compare the parts with the list in the lid.

### 10.4 After a fall or contact with water

Switch the camera off after a fall, and look for cracks. Listen for loose parts. If you find nothing, do the quick check of section 7.4. Report the fall in every case, since a lens that has moved a little still gives a nice picture. If the camera got wet, take the battery out, leave the camera off and report it.

### 10.5 Not for members

Members do not open the case, change the memory card, unscrew the standard lens or adjust the calibration.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| C-02 | Battery hot, charging has stopped | Take the camera away from sun and hot objects; wait until it is below 40 °C |
| C-04 | Overtemperature inside the camera | Store your picture, switch off, let it cool for 15 minutes |
| C-07 | Shutter fault | Switch off and on once; report it if the code returns |
| C-09 | Card full | Copy and delete your own files |

If the battery is swollen or smells, do not wait beside the camera. Follow section 2.3.

### 11.2 Is this temperature possible?

Ask these questions in this order:

1. Is the surface bare metal? Then you see the room and not the part.
2. Is the picture sharp?
3. Is the object large enough for the distance?
4. Does the hot point move when you move?
5. Do emissivity, reflected temperature and lens belong to this object, or to the last one?
6. Was the warm-up over?
7. Is there a sign **>** or **<** at the scale? Then the object is outside the range.
8. Does the camera pass the quick check?

### 11.3 Problems with the picture

| What you see | Cause | Help |
|---|---|---|
| One colour everywhere | Lens cap closed | Open it |
| One colour after a change of range | Span still locked for the other range | Hold **OK** |
| Noise like sand | All points have the same temperature | Lock the span to 10 °C or more |
| Black screen while you watch an object | Automatic switch-off | Switch on again, and wait as in section 5.4 |
| Bright dot that never moves | Damaged detector point | Note its place, put no spot there; report a group of more than four |
| Old picture still visible | Ghost of a very hot object | Wait some minutes and press **C** |

### 11.4 Problems with files

| Problem | Cause | Help |
|---|---|---|
| The computer does not find the camera | The camera only charges | Choose **Files** |
| A file has no temperatures | A photo program saved it again | Copy the original once more |
| The times are wrong | The clock was not set after an empty battery | Set the clock, and mention it in the report |
| A series has gaps | The interval was shorter than a correction | Choose 10 seconds or more |

### 11.5 When to stop

Stop and report the camera if C-07 returns, if the quick check fails two times, if the lens is damaged or if the laser stays on. With smoke or a hot battery, SOP-10 comes before everything else.

## 12 Quick reference

### 12.1 Check before you store

1. Distance to live parts is right.
2. Warm-up is over.
3. The lens in the menu is the lens on the camera.
4. The range fits.
5. Emissivity and reflected temperature are set for this surface.
6. The object is large enough.
7. The picture is sharp, and the shutter correction is fresh.
8. The conditions are on paper.

### 12.2 Where to find a value

| Value | Section |
|---|---|
| Ranges | 3.2 |
| Focus distance and close-up lens | 3.3 |
| Battery | 3.4 |
| Warm-up | 4.2 |
| Switch-off | 5.4 |
| Default emissivity | 6.3 |
| Accuracy | 7.1 |
| Smallest object | 7.2 |
