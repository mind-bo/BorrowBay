# MAN-ELD-01 Electronic load manual

Version 1, effective 2026-08-15. This manual applies to the electronic load ELD-01 at the power bench, bench 6. The duty technician maintains it. The load takes current from a power supply, a cell or a solar panel in a controlled way, measures what happens, and turns the energy into heat.

## 1 About this manual

### 1.1 What an electronic load is for

To test a source, you must take something from it. A resistor can do this, but it has one value, it gets hot, and it changes while it does. ELD-01 is a resistor that you can program. It holds a current, a voltage, a resistance or a power, changes it within microseconds, and writes down the result.

Its place in a setup is unusual. Nearly all instruments in the lab either send energy or only look. This one swallows it. The energy comes from your source, so the danger is also in your source, and the switch on the load does not remove it. Chapter 2 is built around this thought.

### 1.2 Questions that this manual answers

- Which mode suits my source? Section 6.1.
- Can the load take my voltage and my current at the same time? Section 3.2.
- How do I test a cell without hurting it, the bench or me? Sections 2.4, 6.8 and 8.3.
- Why is the voltage on the display lower than at my supply? Section 6.10.
- Why does my supply refuse to start with the load? Section 6.7.
- What does a code that begins with D mean? Section 11.1.

### 1.3 Words

| Word | Meaning here |
|---|---|
| Source | The thing under test: a supply, a converter, a cell, a panel |
| Input | The two power terminals of the load |
| Input on, input off | The load takes current, or takes nearly none |
| CC, CV, CR, CP | Constant current, voltage, resistance or power |
| Regulation | How much the voltage of a source changes between no load and full load |
| Slew rate | The speed of a change of current, in amperes for each microsecond |
| Start voltage | The voltage at which the load begins to take current |
| Stop voltage | The voltage at which the load ends a test |
| Derating | Less permitted power because the air is warm |

### 1.4 Read together with

SOP-05 for all setups with high current. P10, chapter 6 for the kinds of cells that may be tested in the lab. P12 for voltage limits and covers. MAN-PSU-01 for the supply on the same bench, which is a source for many tests with this load. Where two rules differ, P12, chapter 1 tells you which one applies.

## 2 Safety

### 2.1 Who may work with ELD-01

> **Warning:** Work alone with ELD-01 needs Level 2; Level 3 above 20 A is required in addition. These levels replace the general statement of P6, chapter 3 for the load, since a source at its terminals can release much energy in a moment.

The level belongs to the highest current of the test, not to its mean. A test at 10 A with pulses of 25 A is a Level 3 test. A high-current setup needs the level of SOP-05, chapter 2 for its leader, also below 20 A. The number of people is a second question. SOP-05, chapter 3 says when a second person must be present in a high-current setup, and P12, chapter 5 when the voltage makes one necessary.

### 2.2 Input off is not safe

> **Warning:** **Input off** only stops the current. The terminals of ELD-01 and all leads still carry the full voltage of the source. Switch off or disconnect the source itself before you touch a terminal.

The display helps, because it shows the voltage at the input also with the input off. A reading that does not fall after you have switched off the source means that a capacitor or a second source is still there. In a high-current setup, SOP-05, chapter 6 states how long you wait and what you measure before you touch anything. P12, chapter 7 has the rule for stored charge in general.

### 2.3 Voltages above the live-work limit

ELD-01 accepts far more than the live-work limit of P12, chapter 3. The value in section 3.1 tells you what the load survives. It says nothing about what a person survives. For a source above the limit, build the test under a cover as P12, chapter 6 describes, and make all connections while the source is off. The plastic flap over the terminals protects against a falling tool. It is not such a cover.

### 2.4 Cells and batteries

A cell is a source without a switch. It can give a very large current into a short circuit, and it can burn some minutes after the mistake. Test only cells that P10, chapter 6 permits.

> **Warning:** Stop the discharge of a cell with ELD-01 as soon as its case reaches 45 °C. This limit applies to every discharge with this load. It is stricter than the general limit for cells in P10, chapter 6.

The reason for the lower value is time. The inside of the cell is hotter than its case, and the case goes on warming after the current has stopped. The battery function can stop by itself with its sensor, but you also look at the cell. These rules complete the limit:

1. Fix the temperature sensor of the load to the middle of the case with tape for heat. A sensor that hangs in the air protects nothing.
2. Put the cell on the ceramic tray, never on paper, wood or the instrument.
3. Fit a fuse in the plus lead, close to the cell. Its value lies above the test current and is at most the largest fuse that SOP-05, chapter 4 allows for the lead.
4. Set the stop voltage from the data sheet of the cell before you connect it.
5. Never discharge a swollen, dented or wet cell. P10, chapters 6 and 7 say what happens to it.
6. Remain at the bench. P10, chapter 6 does not allow a test of a lithium cell without a member present.

> **Warning:** A cell that hisses, smells, swells or gets hot by itself is an emergency. Everybody leaves the room at once, without a detour to the keys of the load. Then SOP-10, chapter 5 applies.

### 2.5 Hot air and hot metal

The load blows air of up to 70 °C out of its rear panel. A plastic bag, a cable or a bottle behind it gets soft. Hold no hand there to "feel if it works". The terminals and lugs can be hot after a long test at high current, even though the case is cool. Give them the time that the fan needs, or measure them with a sensor.

### 2.6 Wrong polarity

> **Warning:** With crossed leads, ELD-01 conducts like a diode, even with **Input off**. Only the source and the leads then limit the current. Check the polarity with the display or with DMM-01 before the last connection.

The load shows D-01 and gives a tone if the voltage is more than 0.3 V in the wrong direction. It cannot interrupt the current. For a supply, start with a small current limit; a mistake then does little harm. For a cell, the fuse in the lead is your only protection.

### 2.7 Solar panels

A panel in the light is live, and it has no switch. Cover it with a dark cloth before you connect or disconnect it. Several panels in series can go above the live-work limit although each one is harmless. Add up their open-circuit voltages first, and use the value for a cold panel, which is higher.

### 2.8 The red stop button

The stop button of the bench cuts the mains at the bench. ELD-01 then opens its input, and a supply on the same bench stops as well. A cell or a panel keeps its voltage. In an emergency with a cell, the button is therefore only a part of the answer. People go away from the bench first. SOP-10, chapter 3 describes the buttons.

## 3 Limits and specifications

### 3.1 The three limits

| Property | Limit |
|---|---|
| Maximum DC input voltage | 150 V |
| Maximum continuous current | 40 A |
| Maximum continuous power | 300 W |
| Lowest voltage for the full current | 1.0 V at 40 A |

All three apply together, and the first one that you meet decides. The input is for DC only. An alternating voltage would be a wrong polarity for half of each period.

### 3.2 What the load can take at your voltage

| Voltage at the input | Highest current | Which limit decides |
|---|---|---|
| 0.5 V | 20 A | Lowest voltage |
| 1.0 V | 40 A | Current |
| 5 V | 40 A | Current, 200 W |
| 7.5 V | 40 A | Current and power |
| 12 V | 25 A | Power |
| 24 V | 12.5 A | Power |
| 48 V | 6.25 A | Power |
| 60 V | 5 A | Power |
| 100 V | 3 A | Power |
| 150 V | 2 A | Power and voltage |

At 12 V, the load takes at most 25 A, and at 48 V at most 6.25 A. Below 1.0 V, the load is fully open and behaves like a resistor of 25 mΩ. It takes what flows through this resistor and no more. A single cell with 1.2 V in long leads can thus fail to reach 40 A, since the leads leave less than 1.0 V at the input.

### 3.3 Less power in a warm room

Above an air temperature of 35 °C at the inlet, the permitted power falls by 10 W for each degree.

| Air at the inlet | Permitted power |
|---|---|
| Up to 35 °C | 300 W |
| 38 °C | 270 W |
| 40 °C | 250 W |
| 45 °C | 200 W |

With 40 °C at the inlet, 250 W are permitted. It is the air at the inlet that counts and not the air in the room. If the load breathes its own warm air, a room at 23 °C is of no help. The value under **Status**, **Inlet** shows the temperature that the load works with.

### 3.4 Ranges and settings

| Mode | Range | Smallest step |
|---|---|---|
| CC, low range | 0 to 4 A | 0.1 mA |
| CC, high range | 0 to 40 A | 1 mA |
| CV, low range | 0 to 15 V | 1 mV |
| CV, high range | 0 to 150 V | 10 mV |
| CR | 0.05 to 1000 Ω | 0.01 Ω below 10 Ω |
| CP | 1 to 300 W | 0.1 W |

The load never changes the range by itself during a test. A range change would open the input for some milliseconds, and a source under test would answer with a jump.

### 3.5 Dynamic data

| Property | Value |
|---|---|
| Highest slew rate | 2.5 A/µs in the high range, 0.25 A/µs in the low range |
| Lowest slew rate | 0.001 A/µs |
| Frequency of the pulse function | 0.1 Hz to 10 kHz |
| Shortest pulse | 50 µs |
| Input capacitance | 1 µF |
| Resistance with the input off | 500 kΩ |

The last line matters for cells. A cell of 3.7 V that stays connected loses 7.4 µA through the load. This is little. An empty cell must still not stay there, because even a small current takes it below its stop voltage with time.

### 3.6 Terminals

| Terminal | Use |
|---|---|
| Two M6 bolts at the front, under a flap | Full current; cable lugs |
| 4 mm sockets beside them | Tests up to 10 A |
| **S+** and **S-** | Sense, up to 0.5 V of loss in each lead |
| **TEMP** | Sensor for the case of a cell, 0 to 100 °C, ±1.5 °C |
| **MON**, BNC | Current as a voltage, 100 mV for each ampere; the shell is joined to protective earth |
| **TRIG** | Starts a step from another device, 5 V |

The input is insulated from earth for up to 150 V DC. **MON** has its own insulation, so an oscilloscope there does not earth your source.

### 3.7 The instrument itself

| Property | Value |
|---|---|
| Supply | 120 V AC, 60 Hz |
| Maximum power consumption | 120 W, mostly for the fans |
| Mass | 12.4 kg |
| Size | 43 cm wide, 18 cm high, 45 cm deep |
| Overload reserve | None: the limits also apply for short times |

At full load, the bench gets 300 W from your source and 120 W from the mains as heat. In a small room you will notice it.

## 4 Setting up

### 4.1 The place of the load

ELD-01 stands on the upper level of the power bench. Keep 30 cm free behind ELD-01, measured from the rear panel to the wall or to the next object. This load needs more than the general distance in P7, chapter 3, because a wall that is too near sends the hot air back to the inlet at the front.

A simple test shows if the place is good. Run the load for ten minutes at high power and compare **Inlet** with the room. A difference of up to 3 °C is fine. With more, move the instrument forward or remove what stands behind it.

### 4.2 Warm-up and self-test

1. Make sure that nothing is connected to the input.
2. Press the mains switch. The self-test of ELD-01 takes 8 seconds. Both fans start, and the display shows each part with a tick.
3. Look at the reading with an open input. It must be below 20 mV and below 5 mA.
4. Wait 12 minutes from a cold start before you take values of ELD-01 for a report. The warm-up needs no load.

During the warm-up you can prepare the wiring, enter the settings and measure the source with DMM-01. If the self-test stops, write down the code and go to section 11.1.

### 4.3 Wiring

The leads decide the quality of the result more often than the load does. Three rules cover most cases:

- **Short.** Each additional metre takes voltage, and with fast steps it creates a dip that does not belong to the source.
- **Thick.** SOP-05, chapter 4 has the table of cross-section, length and current. Look into it before every test, not only when a lead feels warm.
- **Together.** Twist the plus and the minus lead, or tie them with straps every 10 cm.

| Connection between source and load, 1 m | Resistance, both leads | Inductance of the loop |
|---|---|---|
| Two loose leads with 4 mm plugs | 40 mΩ | About 1.5 µH |
| The same leads, twisted | 40 mΩ | About 0.7 µH |
| Two thick cables with lugs, tied together | 4 mΩ | About 0.6 µH |

### 4.4 Tightening the bolts

> **Warning:** Before you touch the M6 bolts of ELD-01, disconnect the source and check that the display shows no voltage. A spanner that joins both bolts makes a short circuit of the source.

1. Push the lug on the bolt so that it lies flat on the metal. No washer goes between lug and terminal.
2. Put the washer and the nut on top.
3. Tighten the M6 terminal bolts of ELD-01 to 5 N·m with the torque wrench of bench 6.
4. Pull the cable by hand. The lug must not turn.
5. Close the flap.

A bolt that is only finger-tight has perhaps 5 mΩ in place of 0.1 mΩ. At 40 A, that is 8 W in one small spot. For the bolts and lugs at the other end of the cable, use the values of SOP-05, chapter 4.

### 4.5 Order of connection

The right order depends on the source.

| Source | Order |
|---|---|
| Supply that can be switched off | Supply off, input off, connect both leads, supply on, check the polarity on the display, input on |
| Cell | Input off, leads to the load first, sensor to the case, polarity checked with DMM-01, plus with its fuse last |
| Solar panel | Panel covered, input off, connect, uncover, input on |
| Source on another bench | Not over the floor: bring the source to the power bench by P5, chapter 6 |

Take it apart in the opposite order, with the input off as the first step. An input that is on while a lead leaves its terminal draws an arc, which burns the contact even at 24 V.

### 4.6 A test sheet with six lines

Fill in six lines before the first connection. They take one minute, and they answer the question "what did we do last time?" for the rest of the year.

1. Source, with its type number and its rated voltage and current.
2. Mode, range and set value.
3. Limits: highest current, highest power, start and stop voltage.
4. Leads: length, with or without sense.
5. What ends the test: a time, a charge, a voltage, a temperature.
6. What you expect to see.

The last line is the most useful one. If you write down "output falls by about 30 mV" and the display shows 300 mV, you will look at the leads before you blame the source. High-current setups have the form F-08 of SOP-05 in addition.

## 5 Controls and basic operation

### 5.1 The front

| Element | Function |
|---|---|
| Upper display line | Voltage and current at the input |
| Second line | Power, and the resistance calculated from the two |
| Third line | Set value, mode, range |
| **Mode** | Chooses CC, CV, CR or CP |
| **Limits** | Highest current, highest power, start and stop voltage |
| **Input** | Takes the load on or off; blue ring when on |
| **Step** | Switches between level A and level B |
| **Test** | Battery, sweep, ramp and pulse functions |
| Knob with a click | Changes the set value; hold it for the coarse steps |

The blue ring means that current may flow. A dark ring does not mean that the terminals are free of voltage; see section 2.2.

### 5.2 A first test in constant current

This is the standard use. The example has a supply with 12 V and up to 3 A.

1. Leave the supply off and the input off. Connect the leads, and sense if you need it.
2. Press **Mode**, **CC**. Choose the low range, because 3 A fit into it.
3. Press **Limits**. Enter 4 A as the highest current, 45 W as the highest power, and 10 V as the stop voltage.
4. Set 0.5 A.
5. Switch the supply on. The display shows its open-circuit voltage. A minus sign means that the leads are crossed.
6. Press **Input**. Read voltage and current.
7. Raise the current in steps, and wait at each step until the last digit rests.
8. Go down to 0.5 A, press **Input**, and then switch the supply off.

Why down again before the end? A supply that suddenly loses 3 A answers with a jump of its voltage. A good supply does not mind. A bad one might damage what else is connected to it.

### 5.3 The limits menu

The set value says what you want. The limits say what must not happen. They stay active in every mode.

| Limit | What happens when it is reached | Use it for |
|---|---|---|
| Highest current | The load goes over into CC at this value | CV and CP with a strong source |
| Highest power | Input off, D-03 | Sources that may raise their voltage |
| Start voltage | The load takes no current until the source has reached it one time | Supplies with a soft start |
| Stop voltage | Input off, D-09 | Cells; sources that must not break down |
| Time | Input off, note **Time** | A test with a fixed end |

After switching on, the limits are 1 A, 10 W and no stop voltage. This looks tight, and that is the intention. A value from the last member never applies to your source.

### 5.4 Two levels and a key

Enter a value for level A and one for level B. **Step** changes between them with the chosen slew rate. By hand, this shows quickly whether a supply reacts calmly or swings. For a repeated change, use the pulse function in section 6.6.

### 5.5 The end of a test

1. Press **Input**. The ring goes dark.
2. Switch the source off, or remove the fuse at the cell.
3. Watch the voltage on the display fall.
4. After a test above 150 W, leave ELD-01 on for 5 minutes, so that the rear fan can cool the power stage. The fan stops by itself when it is done.
5. Disconnect the leads when the conditions of section 2.2 are met.
6. Switch off at the mains switch.

Your part at the bench ends with SOP-01, chapter 5. Hang the heavy cables on their hooks and do not coil them tightly. A strand that breaks inside the insulation cannot be seen, only felt as a warm place in the next test.

### 5.6 If you must go away from the bench

A supply test without a cell may run alone within the rule of P5, chapter 5. A high-current setup may not; SOP-05, chapter 5 is stricter. For the others, set three independent ends: a time, a stop voltage and a highest power. A test of a cell is another case. Press **Input off**, remove the fuse, and continue when you are back at the bench. The battery function keeps the counted charge during such a pause.

## 6 Operating functions

### 6.1 Which mode fits which source

A mode is right if the source leaves the other value free. A voltage source fixes the voltage, so the load must fix something else.

| Source | Good mode | Wrong mode, and what happens |
|---|---|---|
| Voltage supply, converter | CC; CP for the behaviour of a device | CV: load and supply fight, the current jumps to its limit |
| Current source, driver for light-emitting diodes | CV | CC: the voltage runs up or breaks down |
| Cell | CC, or CP for a real device | CV without a current limit: a very large current |
| Solar panel | CV, sweep in CV | CC: near the short-circuit current the voltage collapses |
| Supply with a weak start | CR, or CC with a start voltage | CC without a start voltage: the supply never comes up |

### 6.2 Constant current

The load holds the current, whatever the voltage does. The power grows with the voltage: a source that rises from 12 to 30 V at 10 A goes from 120 to 300 W. Set the highest power, so that such a surprise ends in a message.

The control loop has two speeds, **Fast** and **Calm**. Fast reaches the full slew rate. Some supplies with long leads start to swing with it. Then choose **Calm**, which is about ten times slower, or shorten the leads.

### 6.3 Constant voltage

In CV, the load takes as much current as it needs to pull the source down to the set voltage. With a driver that gives 350 mA, you see at once how it behaves with a string of 20 V or of 30 V. With a strong voltage source, the same mode is dangerous for the source.

> **Warning:** Enter the highest current before you use CV with ELD-01. Without a sensible limit, a cell or a large supply gives everything it has as soon as the set voltage is below its own voltage.

Begin with a set voltage above the open-circuit voltage. The load then takes nothing. Go down step by step until the wanted current flows.

### 6.4 Constant resistance

CR imitates a resistor: twice the voltage gives twice the current and four times the power. Use it for a supply that is meant for a heater or a lamp, and for a gentle start. At 0 V a resistor takes no current, so the source can come up freely.

Calculate the power before you use small values. 1 Ω at 12 V is 144 W, and at 20 V it is 400 W, which is too much. The accuracy of CR is lower than that of CC. If the exact current matters, use CC.

### 6.5 Constant power

Most modern devices contain a converter. If their input voltage falls, they take more current. CP shows how a source copes with this. It is the hardest mode for the source, and it can tip over.

A source with an internal resistance R and an open-circuit voltage V can give at most V² / (4 x R). If you ask for more, the voltage breaks down, and the load goes to its highest current. Three settings keep this under control: a highest current a little above the expected one, a stop voltage, and a start voltage above it. Section 8.7 has the numbers of a real case.

### 6.6 Steps and pulses

The pulse function changes between level A and level B by itself.

| Setting | Range | Advice |
|---|---|---|
| Time at A and at B | 50 µs to 5 s each | Long enough for the source to settle |
| Slew rate up and down | Section 3.5 | As fast as your real device, not as fast as possible |
| Number | 1 to 65,000, or endless | Use a number; an endless test is forgotten |
| Trigger output | At each rise | Connect it to OSC-01 |

A current that changes by 2.5 A in each microsecond makes 2.5 V in 1 µH of cable. This voltage appears at the input of the load and not at the source. Two things follow. Measure the answer of the source directly at its output with OSC-01, and do not judge it by the display. And if the source has only 5 V, a loop of 1 µH takes half of it for a moment, so the load cannot reach the full speed.

### 6.7 Start voltage and stop voltage

A supply with a soft start needs some milliseconds to come up. A load in CC asks for the full current at the first tenth of a volt. Many supplies understand this as a short circuit and switch off, again and again. Set the start voltage to about 80 % of the rated voltage. The load then waits until the supply is nearly there.

The stop voltage works in the other direction. When the voltage falls below it for more than 10 ms, the load opens its input and shows D-09. It does not switch on again by itself, even if the voltage recovers. This is important for a cell, whose voltage always climbs after the load is gone. Without this behaviour, the load would switch on and off until the cell is empty.

### 6.8 Battery function

The function discharges a cell, counts charge and energy, and stops when the first of its conditions is met.

1. Read P10, chapter 6 and section 2.4. Check the case of the cell.
2. Choose **Test**, **Battery**. Enter the name of the cell, the mode and the current.
3. Enter the stop voltage from the data sheet. The battery function refuses to start without a stop voltage.
4. Enter the longest time and the largest charge, for example 1.1 times the rated capacity.
5. Connect the sensor. The battery function shows the temperature of the case and will not start above 40 °C. The temperature stop is set to the value of section 2.4. You can enter a lower value but no higher one.
6. Connect the cell as section 4.5 says, use sense at the poles of the cell, and press **Input**.
7. Compare the temperature on the display with your view of the cell every few minutes.

At the end, the display shows charge in ampere hours, energy in watt hours, the time, and the reason for the stop. If the reason is D-07, the case was too warm. The result is then not a capacity. Let the cell cool on the tray, and use a smaller current with a cell that is still undamaged.

The function discharges only. ELD-01 cannot charge a cell. For the time between two tests, P10, chapter 6 says how a cell is kept.

### 6.9 Sweep and ramp

A **sweep** in CV begins at the open-circuit voltage and goes down to a chosen end in up to 200 points. The result is the curve of a solar panel or of a current source. A **ramp** in CC raises the current until the source gives up. It finds the current at which the protection of a supply acts.

| Function | Start | End | Typical time |
|---|---|---|---|
| Sweep | Open-circuit voltage | 5 % of it | 20 ms to 1 s for each point |
| Ramp | A current that the source surely gives | A drop of 20 % in the voltage, or the highest current | 0.1 A in each 200 ms |

Choose the time so that the source can follow, but does not heat up. A panel under a lamp gets warmer from minute to minute, and its voltage falls. A fast sweep freezes this change.

### 6.10 Sense

Without sense, the load measures at its own terminals. All voltage lost in the leads then looks like a weakness of the source. With sense, the voltage is measured where you clip the two thin leads. Connect them directly to the output of the source, inside of the clamps for the current.

The sense correction ends at 0.5 V in each lead. With more loss, or with a sense lead that is open or crossed, the display shows D-11. In CP, sense has a second effect: the load calculates the power with the sensed voltage. The heat in the load is then smaller than the display says, because a part arises in the leads.

### 6.11 The short circuit key

**Short** puts the load fully open, with about 25 mΩ, up to the highest current that you have entered. It is made for supplies whose data sheet promises protection against a short circuit. Never use **Short** with a cell, a panel string or a source without protection. Keep it below 5 seconds, and look at the voltage after it. A source that comes back alone has passed. A source that needs a new start may also be right, if its data sheet says so.

### 6.12 Using MON with the oscilloscope

**MON** gives 100 mV for each ampere, with a bandwidth of 200 kHz. Connect it to a channel of OSC-01 at 1 MΩ. At 4 A you see 400 mV. Together with the voltage at the source, you get the picture of cause and answer. The accuracy of **MON** is ±2 %, so use it for the time and the display for the value.

## 7 Accuracy and calibration

### 7.1 Voltage and current

| Quantity | Range | Error |
|---|---|---|
| Voltage error | 15 V | ±(0.05 % + 5 mV) |
| Voltage error | 150 V | ±(0.05 % + 50 mV) |
| Current error | 4 A | ±(0.05 % + 2 mA) |
| Current error | 40 A | ±(0.05 % + 20 mA) |
| CR setting | All | ±1 % from 0.5 to 100 Ω, else ±3 % |
| Temperature at **TEMP** | 0 to 100 °C | ±1.5 °C |

The percent refers to the reading. The second number does not depend on it, and it rules at small values. 0.3 A in the high range is known to ±20.2 mA, or 7 %. In the low range, it is ±2.2 mA, or 0.7 %. The range is thus the most important accuracy setting on this instrument.

### 7.2 Differences are better than values

Many tests with a load ask for a change and not for a value. If two readings are taken in the same range within a few minutes, the fixed error is nearly the same in both and disappears. ELD-01 repeats a voltage reading in the 15 V range within ±2 mV over ten minutes. A regulation of 25 mV can therefore be measured well, although each single voltage near 12 V is known only to ±11 mV.

This works only if nothing else changes. Keep the range, the leads and the temperature. If you move a clamp between two readings, the advantage is gone.

### 7.3 Conditions

The errors of section 7.1 apply at an ambient temperature of 0 to 35 °C and after the warm-up. Above 35 °C, add one fifth of the stated error for each degree. The reason is the same as for the lower power in section 3.3: the current sensor sits beside the heat sink.

### 7.4 Charge and energy

The battery function adds up current and time. The clock has an error of 0.01 % and can be ignored. The charge is therefore as good as the current. For 5 A in the high range, the error is 2.5 + 20 = 22.5 mA, or 0.45 %. For 2 A in the low range, it is 3 mA, or 0.15 %. If you can choose, a test at 4 A gives a more exact capacity than one at 5 A, only because of the range.

### 7.5 Calibration interval

ELD-01 is calibrated every 24 months. For this load, the longer interval replaces the general one in P9, chapter 3. The label is on the left side of the front. The meaning of its colours is in P9, chapter 2.

### 7.6 A check against another instrument

The load and PSU-01 stand side by side, and it is tempting to compare their displays. This finds a large fault, but it is not a check in the sense of P9, chapter 5, because neither of them is a standard. For a better test, use DMM-01:

1. Connect PSU-01, DMM-01 as an ammeter and ELD-01 in series. Use 2 A, so that the ammeter stays far within its range.
2. Set 2.000 A in the low range and 5 V at the supply.
3. Compare the current of DMM-01 with the load. The difference must be below 3 mA plus the error of the multimeter.
4. Move the multimeter to the voltage at the sense points and repeat at 5 V.
5. Note both values in F-09.

### 7.7 The size of each error in a typical test

You measure a supply of 5 V at 10 A with leads of 40 mΩ.

| Part | Size | Can be removed by |
|---|---|---|
| Loss in the leads | 400 mV | Sense, thick cables |
| Voltage error, 15 V range | 7.5 mV | DMM-01 at the output |
| Ripple of the source | Changes the last digit | A longer mean, up to 1 s |
| Heating of the source | Some mV over ten minutes | Read after a fixed time |

The first line is fifty times larger than the second. Better numbers begin at the cable.

## 8 Worked examples

### 8.1 Is this supply as steady as its data sheet says?

**Task.** A supply with 12 V and 5 A promises a change of less than 0.5 % between no load and full load.

**Plan.** 12 V x 5 A = 60 W, no problem for the load. 5 A need the high range. The current itself does not have to be exact here. The voltage stays in the 15 V range.

1. Connect the supply with leads that have 60 mΩ in total. Clip the sense leads to the output of the supply.
2. Limits: 6 A, 80 W, stop voltage 10 V.
3. Wait until the warm-up is over. Read the voltage at 0, 2.5 and 5 A, each after 30 seconds.
4. Go back to 0 A and read again. It shows if the supply has drifted.

| Current | Voltage with sense | Voltage without sense |
|---|---|---|
| 0 A | 12.042 V | 12.042 V |
| 2.5 A | 12.031 V | 11.881 V |
| 5 A | 12.019 V | 11.719 V |
| 0 A again | 12.041 V | 12.041 V |

**Result of the sample run.** The voltage falls by 23 mV, which is 0.19 % of 12 V. The promise is kept with a good margin.

**What the last column teaches.** Without sense, the same supply seems to lose 323 mV, or 2.7 %. Somebody would have sent it back as faulty. The missing 300 mV are 5 A x 60 mΩ in the leads.

**What to report.** "Regulation 0 to 5 A: 23 mV ±2 mV, measured with sense at the output, after 30 s at each point, room 23 °C."

### 8.2 The answer to a sudden load

**Task.** The same supply feeds a board whose current jumps from 1 to 4 A. How deep is the dip?

1. Choose the pulse function: level A 1 A, level B 4 A, 5 ms each, 200 pulses.
2. Use the high range with 2.5 A/µs. The step of 3 A then takes 1.2 µs.
3. Connect OSC-01 to the output of the supply with a short reference lead. MAN-OSC-01, chapter 2 says when this lead may be connected. Trigger on **MON**.
4. Record, then repeat with 0.25 A/µs.

| Where measured | 2.5 A/µs | 0.25 A/µs |
|---|---|---|
| At the input of the load | About 2.5 V during the edge of 1.2 µs | About 250 mV during the edge of 12 µs |
| At the output of the supply | 85 mV, back within 40 µs | 40 mV, back within 40 µs |

**How to read it.** The loop of the leads has 1 µH. The dip of 2.5 V is made there: 1 µH x 2.5 A/µs. It exists only at the far end of the cable. The supply itself has a dip of 85 mV.

**Which number is right?** Both, for different questions. The first is what a board at the end of this cable would feel. The second is the quality of the supply. For a real board, look into its data sheet for the speed. A processor may need the fast step, a motor controller never does. If the dip at the board is the problem, a capacitor at the board helps, and a better supply does not.

### 8.3 The capacity of a lithium cell

**Task.** A round cell with a rated 2.5 Ah has been in a drawer for two years. How much is left?

**Before the test.** The data sheet gives a stop voltage of 3.0 V and allows a steady discharge of 20 A. P10, chapter 6 permits this type of cell. The case is smooth and dry. The cell was charged by its data sheet, and then rested until its case was at room temperature.

**Setting.** Battery function, CC, 5 A. With this current, the test needs about half an hour and fits into one session with setup. The power is only about 17 W.

1. Tray, sensor on the case, fuse of 8 A in the plus lead close to the cell.
2. Stop voltage 3.0 V, longest time 40 minutes, largest charge 2.8 Ah.
3. Sense leads to the poles of the cell.
4. Polarity checked: 4.17 V on DMM-01. Connect plus last, then press **Input**.
5. Stay at the bench. Note time, voltage and temperature every five minutes.

| Time | Voltage | Case |
|---|---|---|
| 0 min | 3.98 V | 24 °C |
| 5 min | 3.78 V | 27 °C |
| 10 min | 3.63 V | 30 °C |
| 15 min | 3.50 V | 32 °C |
| 20 min | 3.37 V | 34 °C |
| 25 min | 3.20 V | 36 °C |
| 28.9 min | 3.00 V | 38 °C |

**Result of the sample run.** The load stops with D-09. The display shows 2.41 Ah and 8.46 Wh. The case ends at 38 °C, below the limit of section 2.4.

**Check.** 5 A for 28.9 minutes are 5 x 28.9 / 60 = 2.41 Ah. The mean voltage is 8.46 / 2.41 = 3.51 V, which fits the table. The error of the current is 0.45 %, so the capacity is 2.41 Ah ±0.01 Ah.

**How to judge it.** The cell has 96 % of its rated value. But capacity depends on the current. Many data sheets measure at a fifth of the capacity, here 0.5 A. At such a small current, this cell would show a little more. Compare only values with the same current and the same stop voltage.

**After the test.** The voltage climbs to 3.24 V within ten minutes. This is normal and no reason to go on. Remove the fuse, let the cell cool, and handle it as P10, chapter 6 describes. An empty cell should not stay connected to the load.

### 8.4 The internal resistance of a cell

**Task.** The cell from section 8.3 is to feed a motor that takes 15 A at the start. Will the voltage stay above 3.3 V with a full cell?

1. Prepare the tray, the sensor, the fuse and the stop voltage as in section 8.3. The pulse function has no temperature stop, so watch the sensor yourself.
2. Use the pulse function with sense at the poles: level A 1 A, level B 5 A, 1 second each, three pulses.
3. Read the voltage at the end of each level.

**Result of the sample run.** 4.132 V at 1 A and 4.000 V at 5 A. The difference is 132 mV for 4 A. The internal resistance is 0.132 / 4 = 33 mΩ.

**Error.** Each voltage alone is right to ±7 mV, so the worst case for the difference would be ±14 mV, or 11 %. Both readings lie in the same range and one second apart. Section 7.2 allows ±2 mV for each, which gives 3 %.

**Answer.** At 15 A, the voltage falls by 14 A x 33 mΩ = 462 mV below the value at 1 A. The cell still has about 3.67 V. The full cell is good enough. At half charge, where the voltage at 1 A is about 3.6 V, only 3.14 V remain. The table in section 8.3 helps to find the border: 3.3 V at 15 A belong to about 3.63 V at 5 A, which this cell has after ten minutes. The motor thus needs a cell that is about two thirds full.

**A second look.** The number depends on the time of the pulse. After one millisecond you would find about 20 mΩ, since the slow processes in the cell have not begun. State the time together with the value.

### 8.5 The curve of a small solar panel

**Task.** A panel rated for 20 W stands under the lamp frame of the bench. At which voltage does it give the most power?

1. Cover the panel, connect it, and clip sense to its terminals. Uncover it. The open-circuit voltage is 19.8 V, far below the live-work limit.
2. Low current range, high voltage range. Highest current 1 A.
3. **Test**, **Sweep**, from 19.8 V down to 1 V, 95 points with 50 ms each. The sweep takes less than 5 seconds.
4. Repeat after ten minutes under the lamp.

| Voltage | Current | Power |
|---|---|---|
| 19.8 V | 0 A | 0 W |
| 18.0 V | 0.176 A | 3.17 W |
| 17.0 V | 0.253 A | 4.30 W |
| 16.2 V | 0.281 A | 4.55 W |
| 15.0 V | 0.295 A | 4.43 W |
| 10.0 V | 0.305 A | 3.05 W |
| 2.0 V | 0.310 A | 0.62 W |

**Result of the sample run.** The best point is 16.2 V with 4.55 W. The panel gives less than a quarter of its rated power, because the lamps are much weaker than the light in its data sheet. This is not a fault of the panel.

**Second run.** After ten minutes, the panel is 18 °C warmer. The open-circuit voltage is 18.6 V, and the best point has moved to 15.1 V with 4.30 W. A charging circuit that is fixed to 16.2 V would lose power on a warm day.

**Why CV and not CC?** From 0.30 to 0.31 A, the voltage falls from about 12 V to nearly zero. In CC, a set value of 0.312 A would already be impossible, and the panel would collapse. In CV, every point of the curve can be reached and held.

### 8.6 At which current does the protection act?

**Task.** The supply from section 8.1 is rated for 5 A. Its data sheet says that it switches off between 6 and 7 A.

1. Choose **Ramp** in CC: start 5 A, end 8 A, 0.1 A in each 200 ms. The ramp has 31 values and takes 6.2 seconds.
2. Limits: 8.5 A, 110 W. The highest power of the ramp would be 12 V x 8 A = 96 W.
3. The end condition is a drop of the voltage by 20 %.
4. Run it, wait two minutes, and run it again with 2 seconds for each value.

**Result of the sample run.** The fast ramp ends at 6.4 A and the slow one at 6.3 A. The protection reacts partly to heat, so the slow value is the more careful one. Both lie inside the promised range. The error of the current is 23 mA, much less than the step of 0.1 A. The step decides what you may write: "between 6.2 and 6.3 A at 2 s for each step".

**Then look at the recovery.** After the input goes off, does the supply come back by itself? This one needs its mains switch. The user of the final device should know this, so it belongs in the report.

### 8.7 A source that tips over in constant power

**Task.** A device takes 60 W at 9 to 12 V. It hangs at the end of a thin cable harness with 0.25 Ω in total. Does the source stay stable?

**Calculate first.** The voltage at the device is V = V0 - R x I, and the power is V x I. For V0 = 12 V, this gives 5.67 A and 10.58 V. The highest possible power is 12² / (4 x 0.25) = 144 W. At V0 = 9 V, it is only 81 W. At 7.7 V, it is 59 W, less than the device wants.

**Setup.** PSU-01, channel 1, limit 9.8 A, feeds the harness. ELD-01 works in CP with 60 W. Limits: 9.5 A, start voltage 9.5 V, stop voltage 7.0 V, no sense, because the loss in the harness is the subject of the test.

1. Begin at 12 V and read voltage and current.
2. Turn the supply down in steps of 0.5 V with the input on.
3. Compare each point with the calculation.

| Supply | Current, calculated | Voltage at the load, calculated | Measured |
|---|---|---|---|
| 12 V | 5.67 A | 10.58 V | 5.68 A, 10.56 V |
| 10 V | 7.35 A | 8.16 V | 7.37 A, 8.14 V |
| 9.5 V | 8.00 A | 7.50 V | 8.03 A, 7.47 V |
| 9 V | 8.83 A | 6.79 V | Stopped by D-09 |

**Result of the sample run.** The harness is good down to a supply of about 9.2 V. Below this, the device gets less than the 7 V that were chosen as the end.

**What would happen without a stop voltage?** The current climbs while the voltage falls. At 7.7 V, there is no stable point left, and the load goes to its highest current. The harness would then carry 9.5 A and turn 23 W into heat. The limits belong into every CP test for this reason.

**The way out.** A harness with half the resistance moves the edge down. So does a higher supply voltage. A capacitor at the device helps against short dips only.

### 8.8 A supply that is larger than the load

**Task.** A supply for 48 V and 8 A must be tested. That is 384 W, and ELD-01 takes 300 W.

**Bad ideas.** "Only for ten seconds" is not possible, because the load has no reserve for short times. Two loads in parallel are not available. Reducing the voltage tests another supply than the one you have.

**Good idea.** Test up to the limit and say so. At 48 V, 6.2 A are 297.6 W. This covers 78 % of the rated current.

1. Check the air: the inlet shows 26 °C, so no derating applies.
2. Range 150 V and 40 A. Limits 6.5 A, 300 W, stop voltage 44 V.
3. Read the regulation at 0, 2, 4 and 6.2 A.
4. Stay at 6.2 A for ten minutes and watch the inlet temperature.

| Current | Voltage with sense | Power |
|---|---|---|
| 0 A | 48.21 V | 0 W |
| 2 A | 48.17 V | 96.3 W |
| 4 A | 48.13 V | 192.5 W |
| 6.2 A | 48.09 V | 298.2 W |

**Result of the sample run.** The voltage falls by 20 mV for each ampere up to 4 A, and by 18 mV for each ampere after that. If the line went on, about 48.06 V would remain at 8 A.

**What you may claim.** "Regulation up to 6.2 A measured, 0.25 %. The value at 8 A is an estimate." A straight line says nothing about the protection or the heat at 8 A. If the last 22 % are important, a fixed resistor in parallel can take a part of the current. A resistor of 24 Ω takes 2 A and turns 96 W into heat, so it needs a cover, a stable place and a check by SOP-05.

## 9 Data, remote control and firmware

### 9.1 What the load stores

| Kind | Format | Content |
|---|---|---|
| Log | CSV | Time, voltage, current, power, temperature at **TEMP** |
| Battery result | CSV and TXT | Curve, charge, energy, reason for the stop |
| Sweep, ramp | CSV | One line for each point |
| Setup | ELS | Mode, ranges, limits, functions |

The internal storage of ELD-01 has 1 GB. The log takes one to ten readings in a second, which is about 24 kB for each minute at the highest rate. Space is no problem for years, so nobody cleans up, and this is the real trouble. Give each file the name of your project and move it directly after the test. P8, chapter 3 has the form of the name.

ELD-01 has 15 setup memories. A recalled setup never switches the input on. Look at the stop voltage after each recall, because a setup for one type of cell can be wrong for another that looks the same.

### 9.2 Getting files out

**Files**, **Send** writes to the project folder on the lab share. A USB socket is at the front. The conditions for a stick are in P8, chapter 4. Keep the battery result together with the type and the number of the cell. A capacity without a cell is only a number.

### 9.3 Commands

The remote control socket port of ELD-01 is 5055. The load takes text lines and answers each question with one line.

| Line | Meaning |
|---|---|
| `mode cc high` | Mode and range |
| `set 5.000` | Set value in the unit of the mode |
| `limit amp 6.0` | Highest current |
| `limit watt 80` | Highest power |
| `stop volt 3.00` | Stop voltage |
| `input on` | Input on |
| `input off` | Input off |
| `read` | Voltage, current, power, temperature |
| `reason` | Why the input went off |

The order matters: mode, limits, set value, input. A change of the mode sets the set value to zero and opens the input. A program that changes from CC to CP in the middle of a test will therefore see a gap.

### 9.4 A program that ends safely

A load that misses the right moment empties a cell too far. Do not leave the end of a test to your program alone. Set stop voltage, time and temperature in the load itself, and let the program only observe. If the network fails, the load goes on until its own condition is met.

Read the reason after each end. "Input off" can mean that the capacity is reached, but also that a sensor fell off. A list of capacities without the reasons mixes both. In addition, let the program check every ten seconds whether the temperature changes at all. A value that stays the same to the last digit usually comes from a sensor that lies on the bench.

### 9.5 Firmware

The approved firmware version of ELD-01 is 1.6.4. It appears for two seconds at the start and under **Status**. Another version can count the charge during a pause in another way. If you see one, stop and ask the duty technician. SOP-08 has the rules for changes.

## 10 Care and maintenance

### 10.1 A look before and after

| Part | Good | Not good |
|---|---|---|
| Bolts and lugs | Clean, flat, bright | Blue or brown colour, bent lug |
| Flap | Closes by itself | Cracked or missing |
| Sensor for the case | Shows room temperature | Shows dashes or jumps |
| Rear grille | Free, no fluff | Grey layer, a cable against it |
| Cables | Soft along the full length | A stiff place, a dark place, open strands |

A lug with a changed colour was hot. Do not tighten it again and go on. The metal below the surface is damaged, and the next test makes it hotter. Take another cable, and give the bad one to the duty technician; see P10, chapter 3.

### 10.2 Air

Dust is the main enemy of a load. The filter at the front can be pulled out with two fingers while the instrument is off. Tap it out over a bin, not over the bench. If it is still grey, tell the duty technician, who has spare filters. Never run the load without its filter. The dust would settle on the power stage, where nobody can reach it.

### 10.3 Cleaning the case

The case and the display follow P7, chapter 4. The terminals are the only special place. Wipe them with a dry cloth. If you see a green or white layer, a cell has probably leaked there. Do not touch it with bare fingers, and report it as damage.

### 10.4 Fuse

The mains fuse of ELD-01 is T 5 A. It protects only the electronics and the fans and has nothing to do with your source. The power input has no fuse at all, which is why section 2.4 asks for one in the lead of a cell. P10, chapter 5 names the person who replaces a mains fuse.

### 10.5 Carrying the load

The load has a mass of more than 12 kg, and most of it is in the heat sink at the rear. It tips backwards when you lift it at the front. Two people lift it by the recessed grips at the sides. After a hot test, wait until the fan has stopped. P5, chapter 6 decides whether the instrument may leave its bench at all.

### 10.6 Work for the duty technician

Members do not open the case. The duty technician checks once a year the fans, the insulation of the input and the torque of the inner connections, and compares the temperature input with a standard. Tell this person if the fans sound rough, if the voltage reading with an open input grows from week to week, or if the inlet value is above the room temperature in a cold instrument. Such notes come at the right time when nothing has failed yet.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What the load does | What you do |
|---|---|---|---|
| D-01 | Reverse polarity at the input | Tone; it cannot stop the current | Switch off the source or open the fuse at once, then exchange the leads and report it by P7, chapter 5 |
| D-02 | Input voltage above 155 V | Input off | Switch the source off; tag the load and report the overload by P7, chapter 5 |
| D-03 | Overpower: the product of voltage and current was above the limit | Input off | Compare with section 3.2 and with your own power limit |
| D-05 | Overtemperature of the power stage | Input off, fans at full speed | See section 11.2 |
| D-07 | Temperature of a cell too high, or sensor missing | Input off | Look at the cell first and at the sensor second |
| D-09 | Undervoltage: the source fell below the stop voltage | Input off | Normal end of a battery test; else see section 11.3 |
| D-11 | Sense open, crossed, or more than 0.5 V of loss in a lead | Input off | Check the sense leads, then the thickness of the cables |

Turn the knob to clear a code. The input stays off until you press **Input** again.

### 11.2 D-05 although the power is below the limit

The limit of 300 W assumes cool air at the inlet. Go through this list:

1. Leave the instrument on. The fans bring the temperature down in about ten minutes. Without mains they stand still, and the heat stays inside.
2. Look at **Inlet**. Above 35 °C, less power is permitted; section 3.3 has the numbers.
3. Compare the inlet with the room. If it is much warmer, the hot air comes back. Check the free space of section 4.1.
4. Pull out the filter and look through it at a lamp.
5. Listen: do both fans run?
6. Try again with half the power for ten minutes. If D-05 comes back, report the load as P7, chapter 5 describes.

### 11.3 The source gives up

| Situation | Likely reason | Try this |
|---|---|---|
| Supply switches off as soon as the input goes on | CC pulls at the soft start, or the supply is too small | Start voltage at 80 %; CR in place of CC |
| Supply clicks once in a second | Its protection starts again and again | Lower the current; compare with its rating |
| D-09 at once with a full cell | Loss in long leads, no sense | Sense at the poles; thicker leads |
| Voltage falls slowly over minutes | The source heats up | Note the temperature; repeat with a cooled source |
| Voltage breaks down suddenly in CP | More power than the source can give | Calculate by section 6.5 |
| Current stays below the set value | Less than 1.0 V at the input | Shorter leads; section 3.2 |

### 11.4 Unsteady readings

A reading that dances by some millivolts at a constant current is usually the ripple of the source. Set the mean to 1 second. If the current itself is unsteady, the control of the load and that of the source disturb each other. You can recognise this with OSC-01 at **MON**: a clean wave of some kilohertz is a sign of swinging.

Do the following, one at a time:

1. Change from **Fast** to **Calm**.
2. Twist the leads and shorten them.
3. Put a capacitor of 100 µF or more at the output of the source. Watch its polarity and its rated voltage.
4. Change the mode. CR is the calmest of the four.

If the source swings alone, with a simple resistor as its load, you have found its fault. Write it down, because it is a result.

### 11.5 Results that look wrong

| Result | Reason in most cases |
|---|---|
| Capacity much too high | Stop voltage too low, or cell charged above its data sheet |
| Capacity much too low | Large current, cold cell, or an earlier end by time or temperature |
| Regulation looks bad for every supply | Sense not connected |
| Efficiency above 100 % | One of two instruments in the wrong range, or voltage measured at two different points |
| Panel gives different curves each time | Lamp or panel still warming up |
| Internal resistance different from a colleague's | Another pulse length |

### 11.6 A code that is not in the table

Write down the code, the mode, the set value and the last thing that you did. Switch the source off, then the load. Start the load again without a source. If the self-test passes and the code stays away, continue with a small current. If it comes again, the instrument needs the duty technician. Codes above D-50 come from the inside of the load, and nothing that a member can do changes them.

### 11.7 When to stop at once

End the test, tag the load and report it if you notice one of these:

- An input voltage above 150 V, with or without D-02, also if the load still works.
- Smoke, a sharp smell, or a crackling sound from the terminals. SOP-10 comes first in this case.
- A current of more than 20 mA while the input is off and the polarity is right. The power stage may be damaged, and the load can no longer protect a cell.
- D-01 with leads that are not crossed.
- A fan that does not start in the self-test.
- A flap that is missing or a terminal that can be turned by hand.

Disconnect the source before anything else. Then follow P7, chapter 5.

## 12 Quick reference

### 12.1 Ten steps for every test

1. Level right for the highest current? Second person needed?
2. Voltage, current and power inside the table of section 3.2.
3. Leads chosen by SOP-05, twisted, sense clipped to the source.
4. Rear side of the load free.
5. Mode and range.
6. Limits: current, power, start, stop, time.
7. Source off or fuse out; connect.
8. Source on; read voltage and sign.
9. Input on with a small value, then the real one.
10. Input off, source off, wait, disconnect.

### 12.2 Mode in one line

| You test | Start with |
|---|---|
| A voltage supply | CC |
| A driver with constant current | CV |
| A supply that does not start | CR |
| The effect of a real device | CP with a stop voltage |
| A cell | Battery function |
| A panel | Sweep |

### 12.3 Additional rules for a cell

- Kind and size permitted by P10, chapter 6.
- Sensor on the case, tray below, fuse in the plus lead.
- Stop voltage from the data sheet.
- A member at the bench from the first to the last minute.
- Limit of the case temperature: section 2.4.

### 12.4 Sentences that should make you stop

- "The input is off, so I can change the lead."
- "It is only a small cell."
- "The load will switch off when it gets too much."
- "We do not need sense for this."
- "The cable gets warm, but it holds."

Each of them was said at this bench before a test that had to be repeated. The answers are in sections 2.2, 2.4, 2.6, 6.10 and 4.3, in this order.
