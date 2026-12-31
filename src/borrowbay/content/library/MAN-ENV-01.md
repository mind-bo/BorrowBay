# MAN-ENV-01 Environmental chamber manual

Version 1, effective 2026-08-15. This manual applies to the environmental chamber ENV-01 in the chamber bay. The duty technician maintains it. The chamber keeps a test object at a chosen temperature and humidity, or moves it through a planned profile.

## 1 About this manual

### 1.1 What this manual covers

This manual describes the chamber: its limits, its controller, the way to write a profile, its messages and its care. The loading, the wiring of sensors, the opening of the door and the unloading are in SOP-06. The two documents belong together. This manual tells you what the machine can do, and SOP-06 tells you what you may do with it.

ENV-01 is the largest machine in the lab. It moves heat, water, air and 3 kW of electrical power, and a mistake shows itself slowly. A chip on a bench burns in a second. A wrong profile spoils a test object after forty quiet minutes.

### 1.2 How to find what you need

| Your question | Go to |
|---|---|
| Can the chamber reach my temperature and humidity? | Sections 3.2 and 3.3 |
| May I put this object in? | SOP-06, chapter 2 |
| How long does a change take? | Section 3.4 |
| How do I write a profile? | Section 6.3 |
| What do the two limiters do? | Section 6.6 |
| The chamber has stopped with a code | Section 11.1 |

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Set point | The value that the controller tries to reach |
| Actual value | The value at the sensor of the chamber, in the air behind the shelf |
| Load | Your test object together with its holders, sensors and cables |
| Ramp | A part of the profile in which the set point changes evenly |
| Soak | A part of the profile in which the set point stays |
| Relative humidity, RH | Water in the air compared with the most that the air can hold at this temperature |
| Dew point | The temperature at which water from the air settles on a surface |
| Limiter | A device that switches off heating and cooling at a fixed temperature |

### 1.4 Related documents

SOP-06 for loading and door, F-07 as its load sheet, SOP-10 for the emergency stop, P9 for the meaning of a calibration, and P8 for the files. If you want to look at a warm object with the camera, read section 6.8 first.

## 2 Safety

### 2.1 Who may use the chamber

> **Warning:** Only a member with Level 2 or higher runs ENV-01 alone. For this chamber, the general statement about Level 1 in P6, chapter 3 is not enough.

A member with Level 1 can take part as the second person of someone with the higher level. P11 and SOP-06, chapter 2 describe what a visitor may do.

### 2.2 Stay with the chamber

> **Warning:** A member with the right level stays in the chamber bay for the whole run of ENV-01. The general permission to leave a running measurement for a short time, in P5, chapter 5, does not apply here.

You must be able to see the display and to reach the stop button. If you have to go, press **Stop** and wait until the controller shows **Idle**, or hand over to another member with the right level. Tell this person the profile, the load and the next step. Both names go into the load sheet.

### 2.3 Loads that never go in

> **Warning:** Never put a lithium cell or battery into ENV-01, not even inside a device and not even switched off. A heated cell can burn and give off poisonous gas in the closed chamber. This rule is stricter than P10, chapter 6.

A device with a built-in battery goes in only after the battery has been removed and its contacts are covered. If the battery cannot be removed, the device cannot be tested here. SOP-06, chapter 2 has the full list of forbidden loads, among them solvents, living things, and sealed containers with liquid or pressure. The same chapter says when a dry, sealed case with only air inside is allowed.

### 2.4 The door

The controller locks the door when the air inside is too cold or too hot. The lock of the machine opens from 5 to 50 °C, which is not a permission. The range in which a member opens the door is narrower. It is in SOP-06, chapter 5, and it applies to every opening.

> **Warning:** Metal parts of the load stay hot or cold much longer than the air. Wear the chamber gloves for every contact with the load, the shelf or the inner wall until you have measured their temperature.

Open the door slowly and stand to its side. Warm, damp air leaves at the top edge first. Never put your head into the chamber.

### 2.5 Electrical supply

ENV-01 has its own circuit with 208 V. The covers at the rear and at the right side are screwed on. Members never open them. Behind them are the mains connection, the compressor and hot pipes. The wall isolator of the chamber is described in SOP-10, chapter 3, and P12, chapter 8 explains the supply.

Cables through the port carry your own circuit. The voltage limits of P12, chapter 3 apply to them. In a damp test, stay much lower if your task allows it, because water makes a path over every surface. For a run above 80 % RH, plan your circuit for 24 V DC or less.

### 2.6 Refrigerant and water

The cooling circuit is closed. If you hear a loud hiss or see oil under the chamber, press the stop button of the chamber and leave the bay. Do not look for the leak. Follow SOP-10, chapter 5.

The steam generator contains water at 100 °C and stays hot for about 30 minutes after a damp run. Fill water only into the tank at the front, never into the steam generator.

### 2.7 Weight

The chamber has a mass of 165 kg and four locked wheels. Members do not unlock them. A shelf slides out only halfway; pull it with both hands. P5, chapter 6 says what one person may lift without help. A load of more than 10 kg needs two people and the lifting table.

### 2.8 What to do if you feel unsure

A chamber test has many quiet minutes, and doubt grows in them. These rules make the decision easy:

- If you do not know what the load is made of, do not start.
- If the load does something that you did not plan, press **Stop**. A lost run is cheap.
- If you think about opening the door "only for a second", the answer is no. Look through the window, or read the object sensor.
- If a number on the display surprises you, compare it with a second sensor before you change a setting.
- If another member asks you to watch the chamber, take over only with the load sheet in your hand and with the right level.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Temperature range | -40 to +130 °C |
| Humidity range | 10 to 95 % RH, only in the area of section 3.3 |
| Inner volume | 120 litres: 50 cm wide, 60 cm high, 40 cm deep |
| Steadiness in time | ±0.3 °C and ±2 % RH after settling |
| Evenness in space | ±1.5 °C between the centre and any point 5 cm from a wall, empty chamber |
| Cable port | 50 mm, on the left side, with a foam plug |
| Maximum power consumption | 3200 W |
| Mass | 165 kg |
| Supply | 208 V, 20 A, own circuit |

### 3.2 Load limits

| Property | Limit |
|---|---|
| Mass on one shelf | 15 kg, spread over the shelf |
| Mass in the full chamber | 30 kg |
| Heat that the load gives off | 150 W at most, and less at low temperature |
| Size and distance to the walls | See SOP-06, chapter 3 |

The heat of the load decides if the chamber can still cool. Use this table:

| Set point | Highest heat of the load |
|---|---|
| +25 °C and above | 150 W |
| 0 °C | 100 W |
| -20 °C | 50 W |
| -40 °C | 10 W |

At a set point of -20 °C, the load gives off at most 50 W. At a set point of -40 °C, the load gives off at most 10 W. Count the power of everything inside: the test object, its resistors, fans and lamps. If you do not know it, measure the supply current outside.

### 3.3 Humidity

The chamber can control the humidity only when the air is between +10 and +85 °C. Outside this range, the controller switches the humidity off and shows two dashes. Inside the range, the corners are missing:

| Air temperature | Lowest RH | Highest RH |
|---|---|---|
| +10 °C | 45 % | 90 % |
| +25 °C | 20 % | 95 % |
| +40 °C | 12 % | 95 % |
| +60 °C | 10 % | 95 % |
| +85 °C | 10 % | 90 % |

At +10 °C, for example, the humidity can be set from 45 to 90 % RH. If your load gives off heat, the RH near it is lower than on the display, because warm air can hold more water. At 25 °C and 60 % RH, a surface that is 5 °C warmer meets air of only about 45 %.

### 3.4 Speed

| Change | Speed of the empty chamber | With 10 kg of aluminium |
|---|---|---|
| Heating, 25 to 100 °C | Empty: 3 °C for each minute | Loaded: about 2 °C for each minute |
| Cooling, 100 to 25 °C | Empty: 2 °C for each minute | Loaded: about 1 °C for each minute |
| Cooling, 25 to -20 °C | Empty: 2 °C for each minute | Loaded: about 0.6 °C for each minute |
| Cooling, -20 to -40 °C | Empty: 0.7 °C for each minute | Loaded: about 0.2 °C for each minute |

The values are for the air. The inside of the load follows later. A block of 1 kg needs about 15 minutes after the air has arrived, and a closed plastic case with a board inside about 25 minutes.

### 3.5 What fits into a booking

Calculate before you come. The example is an empty chamber at 25 °C with a load that lags by 15 minutes. "Way back" is the time to the door range in SOP-06.

| Test point | Way there | Lag | Test | Way back | Sum |
|---|---|---|---|---|---|
| +60 °C | 12 min | 15 min | 10 min | 10 min | 47 min |
| +85 °C | 20 min | 15 min | 5 min | 23 min | 63 min |
| -20 °C | 23 min | 15 min | 5 min | 15 min and the hold time of SOP-06, chapter 5 | 58 min and the hold time |

A single point near room temperature is easy. A cold point needs the hold time in addition, and a cycle needs many ramps. Loading and unloading come on top. P2 has the rules about the length of a booking, and this manual makes no exception to them. Choose a test that you can finish within your booking, or split it into runs that are complete in themselves. Each cold run needs its own full hold time. A profile that is cut off by a hurried opening of the door is worse than no test.

### 3.6 Calculating the heat of a load

The heat has two parts. The first is the power that the load takes. The second is needed to change its temperature during a ramp. The second part is often the larger one.

The power for a ramp is mass times specific heat times speed. For 10 kg of aluminium with 900 J for each kilogram and degree, and a speed of 1 °C for each minute, this is 10 x 900 / 60 = 150 W. The machine must carry this heat in addition to that of its own walls.

| Material | Specific heat, J for each kg and °C | Power for 1 kg at 1 °C/min |
|---|---|---|
| Aluminium | 900 | 15 W |
| Steel | 480 | 8 W |
| Copper | 390 | 6.5 W |
| Circuit board | 1,100 | 18 W |
| Plastic case | 1,500 | 25 W |

Use the table to choose a realistic ramp. If the calculated heat is above 150 W in cooling, the actual value will fall behind. A slower ramp in the profile gives a straight curve that you can repeat; a ramp that is too fast gives a curve that depends on the load.

## 4 Setting up

### 4.1 Check before each run

1. Read the label and look at the display. A code from the run before must be cleared by the person who had it, or reported.
2. Keep 50 cm free behind the chamber and 30 cm above it. The condenser gives off more than 3 kW of heat there. A box pushed behind the chamber is the usual reason for code H-01.
3. Look at the door seal. It must be clean, dry and without cracks.
4. Check that the drain hose lies downhill and ends in the bottle. Empty the bottle if it is more than half full.
5. For a damp run, look at the water tank. The mark must be above the middle.
6. Open the door and look inside. Remove screws, tape and water from the floor.
7. Fill in the load sheet F-07 as SOP-06, chapter 2 asks.

### 4.2 Switching on

1. Turn the main switch at the right side to **1**.
2. Wait for the self-test. The self-test of ENV-01 takes 180 seconds, because the controller tests both limiters and runs the fan.
3. When **Idle** appears, enter your short name. The controller writes it into the record.
4. Check the date and the free storage under **System**.

The chamber has no warm-up in the sense of P9, chapter 4: its measuring system is ready after the self-test. What needs time is the settling of the air and the load; section 6.4 deals with it.

### 4.3 Placing the load

SOP-06, chapter 3 gives the distances, the filling and the position. From the machine's side, one rule matters: do not close the slots in the rear wall. They keep the air moving in a loop through the chamber. A large plate on the middle shelf divides the chamber into two climates.

Use the grid shelves and not a closed tray. If small parts would fall through, use the steel mesh from the drawer below the chamber.

### 4.4 Cables through the port

1. Take the foam plug out and lead the cables through the port from the inside to the outside.
2. Use cables with silicone or PTFE insulation. Ordinary PVC gets hard and breaks at -20 °C and gets soft above 80 °C.
3. Cut a slot into a plug from the spare box, and close the port with it. A gap lets damp air in, and ice grows around the cables.
4. Lead the cables with a loop that hangs below the port on the outside. Water then drips off and does not run into your instrument.
5. Fix each cable at the shelf, so that the door cannot catch it.

SOP-06, chapter 4 says which cables and sensors are allowed and where they are placed.

### 4.5 Setting the limiter

The chamber has an adjustable limiter with its own sensor. Set it before each run. Section 6.6 explains why. For most runs, use 10 °C above the highest set point for the upper value and 10 °C below the lowest one for the lower value. If your object tolerates less, use the limit of the object.

### 4.6 A dry run without the object

For an important or an unknown object, run the profile one time without it. Put a dummy of similar mass on the shelf, for example an aluminium block. Fix the sensors as you plan them for the real object. The dry run answers these questions:

1. Does the profile end in the planned time?
2. How far does the air overshoot at the end of a ramp?
3. How long does the mass lag behind?
4. Is the limiter far enough from the highest and the lowest air temperature?
5. Do the relay contacts start the measurement at the right moment?

Save the record as a reference. If the run with the real object looks different, the difference belongs to the object: its own heat, its water, or a part that melts.

## 5 Controls and basic operation

### 5.1 Controller

| Element | Use |
|---|---|
| Upper number | Actual temperature |
| Lower number | Set point |
| Humidity field | Actual value and set point, or two dashes |
| **Run**, **Hold**, **Stop** | Start, pause of the profile, end |
| **Profile** | List and editor |
| **Limiter** | Upper and lower value |
| **Record** | Curves and files |
| Red button beside the door | Stop button of the chamber; it cuts heating, cooling, fan and the socket for the load |
| Lamp column | Green: idle or finished. White: run. Amber: door locked by temperature. Red: fault |

**Stop** ends a run in an orderly way: the fan goes on, and the air moves towards 25 °C. The red button stops everything at once and leaves the temperature as it is. Use **Stop** for a change of mind and the red button for danger.

### 5.2 Running at one fixed temperature

1. Load the chamber and close the door. Push until both latches click.
2. Set the limiter.
3. Press **Manual**. Enter the temperature. Enter the humidity, or choose **Off**.
4. Choose what happens at the end: **To 25 °C and hold** is the right choice in nearly every case.
5. Press **Run** and watch the first five minutes. The actual value must move in the right direction.
6. Wait for the settling, as section 6.4 describes. Then do your measurement.
7. Press **Stop**, and wait until the door may be opened by SOP-06, chapter 5.

### 5.3 Holding and ending a profile

**Hold** stops the clock of the profile. The set point stays where it is. Use it if your measurement at a step is not finished. **Continue** goes on from the same place. If you press **Stop**, the profile ends, and you cannot continue it later in the same record.

A change of a set point during a run is possible, and the record marks it with a triangle. Add a note with the reason. A curve with an unexplained triangle is of no use in a report.

### 5.4 The light and the window

The window has five panes and a heater against mist. Switch the light on only for a look. The lamp gives 15 W of heat into the chamber, which matters below -20 °C. If the window has ice on the inside, the air was damp at the start. Do not scrape; the coating is soft.

### 5.5 The socket for the load

A socket at the left side of the chamber gives 120 V, 3 A for a power supply outside. The controller switches it off when a limiter reacts, when the red button is pressed, or when a profile says so. Connect the supply of your object to this socket. Otherwise, your object goes on heating in a chamber that no longer cools.

### 5.6 Reading the curve during a run

The curve on the display tells you early if a run goes well. Compare these shapes:

| Shape | Meaning | Action |
|---|---|---|
| Actual value lies parallel to the ramp, about 1 °C behind | Normal | None |
| Distance to the ramp grows | Speed not possible with this load | Let it run; the guaranteed soak waits. Correct the profile later |
| Overshoot of up to 2 °C at the end of a ramp | Normal for a fast ramp | Set a slower ramp for the last 5 °C if your object is sensitive |
| Regular waves of more than 1 °C | Control by a loose object sensor | Change to **Air**, then find the sensor |
| Flat line at the start | Door contact open, or **Hold** active | Check the lamp column |
| Humidity rises while its control is off | Water in the load or on the floor | Expect drops on cold parts; lengthen the dry phase |

## 6 Operating functions

### 6.1 How the control works

The controller compares the actual value with the set point and changes heating and cooling in small steps. At low temperature, the compressor runs all the time and the heater works against it. This is normal and not a waste that you could prevent.

The sensor for this control sits in the air stream. A second sensor, which you can plug into the socket inside the chamber, measures at your object. Under **Control by**, choose **Air** for sensitive objects and **Object** for heavy ones. With **Object**, the air may go up to 15 °C beyond the set point to push the heat into the load. Set the largest permitted difference under **Air limit**.

### 6.2 Humidity control

The chamber makes the air damp with steam and dries it on a cold surface. Four rules keep a damp run under control:

1. Heat first, then raise the humidity. If the air gets damp while the load is still cold, water settles on the load.
2. At the end, lower the humidity first, then the temperature.
3. Give each step time. A change by 30 % RH takes about 10 minutes.
4. Use only demineralised water. Ordinary water leaves lime in the steam generator and salt on your object.

The function **Dew guard** helps with rule 1. It needs the sensor at the object. It keeps the dew point of the air at least 3 °C below the temperature of the object. The ramp takes longer, and the object stays dry.

### 6.3 Writing a profile

A profile is a list of up to 100 steps. Each step has a kind, a target and a time. Write it on paper first and add up the times.

| Step | Kind | Target | Time or speed | Note |
|---|---|---|---|---|
| 1 | Ramp | 25 °C | - | Common start |
| 2 | Soak | 25 °C | 5 min | Reference measurement |
| 3 | Ramp | 60 °C | 2 °C/min | 17.5 min |
| 4 | Soak, guaranteed | 60 °C | 10 min | Counts from ±1 °C at the object |
| 5 | Ramp | 25 °C | 1.5 °C/min | 23 min |
| 6 | End | Hold 25 °C | - | Socket for the load off |

1. Press **Profile**, **New**, and enter a name with your project.
2. Enter the steps. The controller draws the curve.
3. Press **Check**. It compares the ramps with section 3.4 and the humidity with section 3.3.
4. Correct the steps marked in red. A ramp that is too fast is not a fault of the machine; it simply arrives late.
5. Save, and enter the total time into the load sheet.

A loop repeats a group of steps up to 999 times. Test one round without a loop before you use it.

### 6.4 Guaranteed soak

An ordinary soak starts to count when the set point is reached. The air may still be on its way, and the object certainly is. A guaranteed soak starts to count only when the actual value is within a band around the target. Choose the object sensor and a band of ±1 °C.

If the band is never reached, the profile waits for ever. Set a longest waiting time, for example 40 minutes. The chamber then ends the profile and shows a note. Common reasons are too much heat from the load, a sensor that has fallen off, and a target at the edge of the range.

### 6.5 Relay outputs

Two relay contacts at the rear can start a measurement or switch a load. In a profile, each step has a field for relay 1 and relay 2. They switch up to 30 V DC and 1 A. Use them to give a trigger to DMM-01 or a computer at the start of each soak. Do not switch the supply of a power circuit with them.

### 6.6 The two limiters

ENV-01 has two independent protections. Both are needed, because the controller itself can fail.

| Protection | Set by | Acts at | What happens |
|---|---|---|---|
| Adjustable limiter | You, before each run | Your upper or lower value | Heating, cooling and load socket off; code H-12 |
| Fixed limiter of the machine | Nobody can change it | 145 °C | Everything off; the duty technician must reset it |

The adjustable limiter protects your object, and the fixed one protects the building. Do not use the limiter as a normal end of a run. It is a sign that something went wrong.

> **Warning:** Never raise the limiter of ENV-01 during a run to make a message disappear. Stop the run, wait until the door may be opened, and look for the reason first.

### 6.7 Defrosting

In long cold runs, ice grows on the cooling surface. The chamber then needs more time for each degree. **Defrost** warms the surface for 12 minutes, and the air rises to about +15 °C meanwhile. Start it by hand between two tests, never within a soak. Dry air at the start prevents most of the ice: close the port well, and begin a cold run with a soak of 5 minutes at 40 °C and 15 % RH, if your object allows it.

### 6.8 Measuring from outside

The window blocks heat radiation. The thermal camera sees only the glass; MAN-CAM-01, chapter 6 explains this. Measure the temperature of your object with sensors. For electrical values, lead four wires for each resistance through the port, because the resistance of the cable changes with the temperature. MAN-DMM-01, chapter 6 describes the measurement with four wires.

### 6.9 Dew point: a small table for planning

Water settles on each surface that is colder than the dew point of the air around it. Look up the air, and compare it with your coldest part.

| Air temperature | Dew point at 30 % RH | Dew point at 60 % RH | Dew point at 90 % RH |
|---|---|---|---|
| 25 °C | 6 °C | 17 °C | 23 °C |
| 40 °C | 19 °C | 31 °C | 38 °C |
| 60 °C | 36 °C | 49 °C | 58 °C |
| 85 °C | 57 °C | 73 °C | 82 °C |

Example: the air has reached 60 °C with 60 % RH, and the core of a heavy object is still at 45 °C. The dew point is 49 °C, so water settles on the object, although nobody planned it. Keep the humidity below 45 % until the object is above 50 °C.

The table also works for the way out of the chamber. Room air at 23 °C and 50 % RH has a dew point of about 12 °C. A load at 10 °C gets wet in it. SOP-06, chapter 6 turns this into a rule for unloading.

### 6.10 Choosing between a step and a ramp

A step tells the controller to go to the target at full speed. A ramp limits the speed. Use a step for a robust object when only the end value matters. Use a ramp if the object contains glass, ceramic, thick solder joints or glued parts, or if you want to compare two runs. Full speed changes with the load, the room and the ice on the cooling surface, so two runs with steps are never equal.

For a first test of a new object, choose 1 °C for each minute. If the difference between the surface and the core stays below 5 °C, you can go faster in the next run.

## 7 Accuracy and calibration

### 7.1 What the display says

The display shows the temperature of the air at one place. The display of ENV-01 has an error of ±0.5 °C and ±3 % RH, if the room is at 15 to 30 °C. Your object can differ from it for three reasons: the evenness in space, its own heat and its lag.

| Part | Typical size | Reduce it by |
|---|---|---|
| Display | ±0.5 °C | Calibration |
| Place in the chamber | ±1.5 °C | Object in the centre |
| Own heat of the object | Up to 15 °C at 10 W without a heat sink | Sensor at the object |
| Lag after a ramp | Up to 20 °C at the start of a soak | Guaranteed soak |

For a result with an error of ±1 °C, a sensor at the object is always needed. Say in the report where it was.

### 7.2 Measuring the evenness for your load

The value in section 3.1 is for an empty chamber. For an important test, measure your own setup one time:

1. Fix nine sensors: one in each corner of the space that your object takes, and one in the centre.
2. Run at the highest and at the lowest temperature of your test.
3. Wait 30 minutes after settling, then read all sensors for 10 minutes.
4. Note the largest difference. If it is above 3 °C, change the position of the load or use fewer parts.

### 7.3 Calibration interval

ENV-01 is calibrated every 6 months. This is shorter than the general interval in P9, chapter 3, because the humidity sensor ages in damp and hot air. The label is beside the controller. It covers temperature and humidity separately. If the date for humidity has passed, a run without humidity control is still possible under P9, chapter 2.

### 7.4 Quick check

Once in a while, compare the display with an independent sensor. Hang a calibrated sensor beside the sensor of the chamber, run at 25 °C and 50 % RH for 30 minutes, and compare. A difference of up to 1 °C and 5 % RH is normal. Report a larger one. Do not correct your set points by the difference, because nobody would know about it later.

### 7.5 What to write in a report

Give the set points, the profile name, the actual values at the object, the place of the sensors, the mass and the heat of the load, and the time after settling. "Tested at 60 °C" can mean many things. "Object sensor 60.4 °C ±0.8 °C, 10 minutes after settling, load 1.2 kg with 4 W" means one.

## 8 Worked examples

### 8.1 Does an oscillator start at a low temperature?

**Task.** A sensor board for a cold cellar must start at +10 °C. It uses 0.3 W and weighs 80 g. The board has a small lithium cell for its clock.

1. Remove the cell. Without this step, the test cannot take place. Give the clock 3 V from outside through the port.
2. Fix one sensor at the crystal of the oscillator and choose it as the object sensor.
3. Set the limiter to +35 and 0 °C.
4. Write the profile: ramp from 25 to 10 °C at 2 °C/min, guaranteed soak of 3 minutes, then to 25 °C at 3 °C/min and hold.
5. Keep the board without its supply until the last minute of the soak. Then switch it on and watch the clock signal outside with OSC-01.

**Result of a sample run.** The way down takes 8 minutes, and the object follows 3 minutes later. The oscillator starts after 0.9 seconds and not after the usual 0.4 seconds. The start is slower in the cold, but it is safe at the temperature of the task. The test says nothing about lower temperatures.

**End of the run.** SOP-06, chapter 5 gives the time that the load must stay at room temperature before the door is opened. With it, the run takes about 49 minutes. Fix the sensor and prepare all wires before the start, because loading and unloading come on top. A cold board in room air gets wet within seconds, and the next start would test the water and not the oscillator.

### 8.2 Temperature drift of a voltage reference

**Task.** A reference with 2.5 V should drift by less than 10 ppm for each degree between 15 and 55 °C.

1. Calculate the size. 10 ppm of 2.5 V are 25 µV for each degree. Over 40 °C this is 1 mV, which DMM-01 resolves easily.
2. Lead two twisted copper wires for the voltage and two for the supply through the port. Use the same metal for both wires of a pair, because different metals make a voltage of their own.
3. Write a profile with soaks at 15, 25, 35, 45 and 55 °C, 6 minutes each, and ramps of 1.5 °C/min.
4. Give relay 1 to the start of the last minute of each soak. DMM-01 then takes the mean over this minute.

| Object | Voltage | Change from 35 °C |
|---|---|---|
| 15.2 °C | 2.499 71 V | -290 µV |
| 25.1 °C | 2.499 88 V | -120 µV |
| 35.0 °C | 2.500 00 V | 0 |
| 44.9 °C | 2.500 05 V | +50 µV |
| 54.8 °C | 2.500 03 V | +30 µV |

**Result of the sample run.** The full change is 340 µV over 39.6 °C, or 3.4 ppm for each degree. The curve bends, so the straight-line value hides the steepest part: from 15 to 25 °C, it is 6.9 ppm for each degree. The part passes in both views.

**Trap.** In one piece, the profile would take about 63 minutes without loading and the way back. It was therefore split into two runs: 15, 25 and 35 °C in the first one, and 35, 45 and 55 °C in the second one. Neither is a cold run, so no hold time is added. The two values at 35 °C agree within 8 µV, which shows that the split did no harm.

### 8.3 A damp test for a case

**Task.** A plastic case must keep damp air out at 35 °C and 65 % RH for 8 minutes after settling.

1. Put a strip of humidity paper and a small sensor with a battery-free data line inside the case. No recorder with a cell is allowed. The case is dry and holds only air, so SOP-06, chapter 2 allows it at this set point.
2. Check the area: at 35 °C, up to 95 % RH is possible. Fill the tank. Put a second case without its seal beside the first one.
3. Write the profile: ramp from 25 to 35 °C with humidity off, soak of 2 minutes, then raise to 65 % RH and hold it for the 8 minutes. After the test, go down to 40 % RH first and then to 25 °C.
4. Switch on **Dew guard** with the sensor at the outside of the case.

**Result of a sample run.** Inside the case, the humidity rises from 24 to 25 % in 8 minutes. In the case without its seal, it rises to 47 %. The seal does its work, and the test can tell a good case from a bad one.

**Time.** With the slow changes of the humidity and the end of a damp run by SOP-06, chapter 5, the run takes about 50 minutes. The first plan with 40 °C, 90 % RH and 15 minutes was too long for one run, so the values were lowered and the report names them.

**Why two cases?** A test in which nothing happens proves little. The bad case shows that water would have been noticed.

### 8.4 A short thermal cycle

**Task.** A solder joint is under suspicion. You want ten cycles between 0 and 60 °C to see if the contact opens.

1. Calculate. One cycle with 2 °C/min has 30 minutes up and 30 minutes down, without soaks. Ten cycles need ten hours. This is not possible with a member at the chamber for the whole run.
2. Change the question. What opens the joint is the change and not the number. Two slow changes with a sensitive measurement can show an intermittent contact.
3. Lead four wires to the joint, feed 100 mA and record the voltage with DMM-01 ten times in a second.
4. Run from 25 to 60 °C at 2 °C/min and back.

**Result of a sample run.** At 47 °C, the resistance jumps from 12 mΩ to more than 10 Ω for some seconds, and again on the way back at 44 °C. The joint is cracked.

**Lesson.** The time at the chamber is short. A better measurement replaces a longer test in many cases. Long series of cycles are work for a chamber that is built for unattended runs.

### 8.5 A power supply that heats itself

**Task.** A supply for 20 W with an efficiency of 85 % must run at 50 °C around it.

1. Calculate the heat inside. If the load resistor is outside the chamber, only the loss of 3.5 W stays inside. If the resistor is inside, 23.5 W heat the chamber. Put it outside.
2. Place the supply in the centre on two narrow strips, so that air reaches the bottom.
3. "Around it" needs a definition. Fix a sensor 5 cm beside the supply, at its height, and use it as the object sensor. Fix a second one at the hottest part.
4. Run to 50 °C, wait until the hottest part changes by less than 1 °C in 5 minutes, and read all values.

**Result of a sample run.** The air sensor shows 50.3 °C and the transformer 91 °C. In still air at a bench, the rise was 48 °C, and here it is 41 °C. The fan of the chamber moves the air and cools better than a closed cabinet. The report must say this, because the supply will run hotter in the real device.

### 8.6 Tuning a profile from the first record

**Task.** A colleague's profile for a control unit of 2 kg gives different results each time. You look at the record.

1. Put set point, air and object into one picture.
2. Mark the start of the soak and the moment when the object is within 1 °C.
3. Measure the time that is really left at the target.

**What the record shows.** The profile has an ordinary soak of 15 minutes at 50 °C. The air arrives 4 minutes after the set point, because the ramp of 3 °C/min is too fast for this load. The object arrives 13 minutes after the set point. Only 2 of the 15 minutes are a real test. On a day with a colder start, there would be none.

**New profile.** The ramp has 2 °C/min, the last 4 °C have 0.8 °C/min, and the soak is guaranteed, with the object sensor and a band of ±1 °C, for 8 minutes. The longest waiting time is 15 minutes.

**Result of the sample run.** The air follows within 1 °C. The object arrives 7 minutes after the air, and the 8 minutes of the test are real. The way to the end of the soak takes 31 minutes in place of 23, and the way back to the door range takes 5 minutes more. Three runs agree within 0.4 °C at the object.

**Lesson.** The long soak looked safe on paper. The object sensor showed that it was mostly empty time.

### 8.7 Leakage current in damp air

**Task.** A board for outdoor use must have less than 1 µA of leakage between two traces at 24 V, 35 °C and 70 % RH.

1. Wash and dry the board as in production. A finger mark alone can cause more than 1 µA.
2. Lead the two wires through the port in separate silicone sleeves. Damp air also wets the insulation of cables, so measure a pair of open wires of the same length as a reference.
3. Measure the current outside with DMM-01. MAN-DMM-01, chapter 8 shows how to measure a small leakage current.
4. Heat first, then raise the humidity with **Dew guard**. Switch the 24 V on only after 5 minutes at the target. All three objects are in the chamber at the same time.

| Object | Current at 25 °C, 40 % RH | Current at 35 °C, 70 % RH |
|---|---|---|
| Reference wires | 0.4 nA | 6 nA |
| Washed board | 0.7 nA | 41 nA |
| Board with flux residue | 3 nA | 2,600 nA |

**Result of the sample run.** The washed board is far below the limit, and the reference shows that the cables do not matter. The board with residue fails, although it looked clean and was fine in dry air.

### 8.8 Finding the hottest permitted room

**Task.** A controller has a processor that may reach 95 °C at its case. In which room temperature can the controller work at full load?

1. Fix a sensor at the case of the processor and one in the air 5 cm beside the controller. Use the air sensor as the object sensor.
2. Set the limiter to 75 °C, because the plastic of the case gets soft at 80 °C.
3. Run steps of 25, 40 and 50 °C with full load, each until the processor changes by less than 1 °C in 5 minutes.
4. Stop at once if the processor goes above 95 °C.

| Air beside the controller | Processor | Difference |
|---|---|---|
| 25 °C | 64 °C | 39 °C |
| 40 °C | 78 °C | 38 °C |
| 50 °C | 88 °C | 38 °C |

**Result of the sample run.** The difference is nearly constant, so the processor would reach 95 °C at an air temperature of about 57 °C. The fan of the chamber helps the cooling. Take off 8 °C for still air, as a comparison at the bench had shown, and 2 °C for the sensors. The report gives 47 °C as the highest room temperature.

**Limit.** The straight line is safe between 25 and 50 °C, where values exist. The value of 57 °C is an estimate, and the report must call it one. If the software lowers the speed of the processor in the heat, the line bends, and the estimate is wrong.

## 9 Data, remote control and firmware

### 9.1 Records

The controller writes set point, actual value, object sensor, humidity and events every 10 seconds. A record starts with **Run** and ends with **Stop** or the end of the profile.

| Kind | Format | Content |
|---|---|---|
| Record | CSV | Time and all values |
| Curve | PNG | The picture of the record |
| Profile | PRO | Steps and loops |
| Event list | TXT | Codes, door, limiter, changes by hand |

### 9.2 Storage

The internal storage of ENV-01 has 6 GB. One hour of a run needs less than 100 kB, so the space is never the problem. The order is. Give each record a name with your project before you start; otherwise it gets a number only. ENV-01 has 99 setup memories for profiles. P8, chapter 5 says when files in the controller are deleted.

### 9.3 Moving files

Use **Record**, **Send** to write into your project folder on the lab share, or the USB socket below the controller with a stick by P8, chapter 4. Send the event list together with the record. It is the proof that no limiter acted and that the door stayed closed.

### 9.4 Remote control

The remote control socket port of ENV-01 is 502. The controller does not take text commands. It offers a table of numbered values. A program reads and writes these numbers:

| Number | Value | Access |
|---|---|---|
| 100 | Actual temperature, in tenths of a degree | Read |
| 101 | Actual humidity, in tenths of a percent | Read |
| 102 | Object sensor, in tenths of a degree | Read |
| 200 | Set point of the temperature, in tenths of a degree | Read and write |
| 300 | State: 0 idle, 1 run, 2 hold, 3 fault | Read |

The limiter cannot be changed from a program. That is on purpose. A program that sets 850 means 85.0 °C; a missing factor of ten is the classic mistake. Limit the values in your program before they are sent. Remote control does not replace the member in the chamber bay.

### 9.5 Firmware

The approved firmware version of ENV-01 is 4.0.5. The controller shows it under **System**. Profiles from another version may have other rules for the guaranteed soak. SOP-08 describes changes. Members do not connect the controller to an update stick.

## 10 Care and maintenance

### 10.1 After each run

1. Unload by SOP-06, chapter 6.
2. Wipe water from the floor and the door seal with a clean dry cloth.
3. Leave the door open by a hand's width for ten minutes after a damp run, while you clear up. The seal and the walls must dry.
4. Empty the drain bottle.
5. Put the plug back into the port.
6. Send your files and delete them from the controller.
7. Turn the main switch to **0**, unless the next member is there and takes over.

### 10.2 Cleaning

P7, chapter 4 applies to the case and to the stainless steel inside. Clean only at room temperature and with the main switch at **0**. No solvent goes into the chamber, not even on a cloth. Its vapour stays in the insulation and meets the heater in the next run.

### 10.3 Water

Fill demineralised water from the canister with the blue lid, up to the upper mark. The tank holds 8 litres, enough for about 10 hours at 85 °C and 85 % RH. If the water looks cloudy, tell the duty technician. Do not add anything to it.

### 10.4 Work of the duty technician

The filter of the condenser, the steam generator, the wick of the humidity sensor and the fixed limiter belong to the duty technician. The same applies to the breaker of the 208 V circuit. ENV-01 has no fuse that a member could replace.

### 10.5 Smell and residue

New plastic and flux give off vapour in the heat. If you notice a smell after your run, note it in the log and run the chamber empty at 80 °C for 20 minutes with the port open. If a load has melted or leaked, do not clean it up alone. Stop, wait for room temperature, and report it as P7, chapter 6 describes.

### 10.6 Signs of wear to watch for

Members see the chamber more often than the duty technician. Report these signs early, also if your run was good:

- The door needs more force than usual, or a line of water appears below it.
- The cooling from 25 to -20 °C takes more than 30 minutes with an empty chamber.
- The fan has a new sound, or the sound changes with the temperature.
- The drain bottle stays empty after a damp run. The water is then somewhere else.
- The steam starts later than five minutes after a humidity step.

Write the observation, the set point and the time into the log. A series of small notes finds a weak compressor weeks before code H-01 does.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| H-01 | Overtemperature of the cooling machine | Free the space behind and above the chamber; stay with **Stop** for 20 minutes; try again one time |
| H-04 | Door open or not locked during a run | Do not push the door while the air is outside the door range; press **Stop** first |
| H-07 | Water low: the humidity control has stopped | Fill the tank at the front, confirm |
| H-12 | The independent limiter has acted | See section 11.2 |

A second H-01 on the same day is a fault. Report it by P7, chapter 5.

### 11.2 After H-12

The limiter has switched off heating, cooling and the socket for the load. The temperature now changes by itself, and a hot load can stay hot for a long time.

1. Do not confirm the code yet. Read actual value, object sensor and limiter values, and write them down.
2. Look through the window. If you see smoke or glowing parts, press the red button, leave the door closed and follow SOP-10.
3. If all is quiet, wait until the air is inside the door range of SOP-06, chapter 5.
4. Find the reason. Typical ones are a limiter set too close to the set point, an object that heats itself, and a mistake in the profile.
5. If you find no reason, the controller may be faulty. Do not run it again. Report it.

### 11.3 The temperature is not reached

| Situation | Likely cause | Help |
|---|---|---|
| Heating stops short of the target | Limiter lower than the set point; door not fully closed | Check both |
| Cooling stops at about -25 °C | Too much heat from the load, or ice | Compare with section 3.2; defrost |
| Very slow in both directions | Heavy load, or the shelf blocks the air | Less mass; free the slots |
| Actual value swings by more than 1 °C | Object sensor chosen but not fixed to the object | Fix it, or choose **Air** |
| Good display, wrong object temperature | The object heats itself, or the soak is too short | Guaranteed soak with the object sensor |

### 11.4 Humidity problems

| Situation | Likely cause | Help |
|---|---|---|
| Two dashes in place of a value | Air outside +10 to +85 °C | Choose another temperature |
| Humidity stays too low | Port open, tank low, very dry start | Close the port, wait 15 minutes |
| Humidity stays too high at low temperature | A wet load or water on the floor | Dry it before the run |
| Water drops on the load | Humidity raised before the load was warm | **Dew guard**; change the order of the steps |
| Lime or white dust on the load | Wrong water in the tank | Stop; tell the duty technician |

### 11.5 Problems with sensors and cables

A sensor that shows a jump of 5 °C or more in one step has a bad contact. If all values of your object change when the compressor starts, the sensor cables lie beside the supply cable. Separate them by 10 cm or cross them at a right angle. A sensor that agrees with the air but not with the surface has come loose. Fix sensors with the special tape for high and low temperature; ordinary tape falls off at both ends of the range.

If ice forms around the port, the plug does not close. Warm to room temperature before you change it.

### 11.6 A profile that behaves in an unexpected way

| Situation | Likely cause | Help |
|---|---|---|
| Profile ends at once | Target already reached and soak time zero | Check the time of each step |
| Profile waits for ever at one step | Guaranteed soak never enters its band | Set a longest waiting time; compare with section 3.2 |
| Load socket is off at the start | The switch for the socket is not set in step 1 | Tick **Socket** in each step that needs it |
| Loop runs one time too often | The first pass counts as well | For ten cycles, enter nine repeats |
| Humidity rises only in the second half | Target set in the ramp and not in the soak | Give the humidity its own step |
| Record has no name | **Run** was pressed before the name was entered | Rename the file directly, before the next run |

### 11.7 When to stop

Press the red button and follow SOP-10 if you see smoke, sparks, liquid under the chamber or a load that moves or swells, or if you hear a loud hiss. Report the chamber after each of these events. Report it also if a limiter acts without a reason, if the door does not lock, if the self-test ends with a red lamp, or if the display and an independent sensor differ by more than section 7.4 allows.

## 12 Quick reference

### 12.1 From arrival to start

1. Level and load allowed (section 2.1; SOP-06, chapter 2).
2. Profile written and its time added up.
3. Space behind, seal, drain and tank checked.
4. Load sheet filled in.
5. No lithium cell in any part of the load.
6. Object in the centre, slots free, sensor fixed.
7. Port closed, cable loop below the port.
8. Limiter set for this object.
9. Supply of the object at the switched socket.
10. **Run**, and watch the first five minutes.

### 12.2 Values at a glance

| Item | See |
|---|---|
| Temperature and mass limits | Sections 3.1 and 3.2 |
| Humidity by temperature | Section 3.3 |
| Speed and planning | Sections 3.4 and 3.5 |
| Door range for members | SOP-06, chapter 5 |
| Limiters | Section 6.6 |
| Codes | Section 11.1 |

### 12.3 Five typical mistakes

- Counting the soak from the moment when the display is right.
- Leaving a coin cell on the board because "it is so small".
- Setting the limiter to 130 °C for an object that melts at 90 °C.
- Raising temperature and humidity in the same step.
- Planning the way up and forgetting the way back.
