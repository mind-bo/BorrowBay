# MAN-SMU-01 Source measure unit manual

Version 1, effective 2026-08-15. This manual applies to the source measure unit SMU-01 at bench 7. The duty technician maintains it. The unit applies a voltage or a current to a part and measures the other quantity at the same time, from a fraction of a picoampere to 10 A in short pulses.

## 1 About this manual

### 1.1 One instrument in place of three

To record the curve of a diode, you could use a supply, a voltmeter and an ammeter. You would read two numbers for each point, move a knob and begin again. SMU-01 has all three in one box and does the same in a few seconds. It also does something that the three cannot do: it takes current back from the part, and it holds a limit that protects the part while you measure.

This freedom has a price. The unit can deliver a voltage that is dangerous for you, and it can destroy a small part in a millisecond if the limit is wrong. Chapter 2 deals with the first problem, and section 5.4 with the second.

### 1.2 Which instrument for the task?

| Task | Instrument | Reason |
|---|---|---|
| Curve of a diode, transistor, LED or solar cell | SMU-01 | Source, meter and limit in one |
| Leakage below 1 µA | SMU-01 | Guarded cables and low current ranges |
| Supply for a board with 2 A at 12 V | PSU-01 | The power of SMU-01 is too small |
| A single voltage or resistance in a circuit | DMM-01 | Faster, no source needed |
| Capacitance or inductance | LCR-01 | Needs a measuring signal with a frequency |
| Discharge of a battery | ELD-01 | Made for it; see MAN-ELD-01, chapter 8 |

### 1.3 Words used here

| Word | Meaning |
|---|---|
| Source | The quantity that you set, voltage or current |
| Limit | The highest value that the unit allows for the other quantity; also called compliance |
| Force | The two lines that carry the current |
| Sense | The two lines that only measure the voltage at the part |
| HI and LO | The two sides of the output; LO is the reference side |
| Guard | A screen around HI that has the same voltage as HI |
| Fixture | The metal box with a lid and an interlock switch |
| Sink | The unit takes power from the part |
| NPLC | Measuring time in periods of the mains; 1 NPLC is 16.7 ms |

### 1.4 How to read this manual

If you use the unit for the first time, read chapter 2 completely, then sections 4.2 to 5.5. Work through example 8.1 with a cheap diode. If you have a special task, look at the table of functions in section 6.1 and at the example that comes closest. If a result looks strange, section 11.4 lists the usual reasons.

## 2 Safety

### 2.1 The interlock

The fixture is a metal box with a lid. A switch in the lid tells the unit whether it is closed. The unit gives a high voltage only with a closed lid.

> **Warning:** For any output of SMU-01 above 42 V, positive or negative, the interlock must be closed and the part must be inside the fixture. This rule for SMU-01 is stricter than the general rule for lab sources in P12, chapter 6.

The unit helps you to keep this rule. If the lid is open, it refuses a higher setting and shows Q-14. If you open the lid during a measurement at high voltage, the output switches off at once. Do not use this as your normal way to end a measurement. Switch the output off first, and then open the lid. Below the interlock voltage the unit also works with an open lid, but keep your hands out of the fixture as long as the output is on.

> **Warning:** Never bridge the interlock, never hold the switch down with a tool, and never use a plug that pretends a closed lid. If the part does not fit into the fixture, it is not measured above the interlock voltage.

### 2.2 Training level

For work at low voltage, the general rule in P6, chapter 3 applies to SMU-01 as to other instruments. For high voltage it does not: Level 3 is needed for SMU-01 above 42 V output, also when the lid is closed. A member with a lower level may use the unit below this value, and must set the voltage limit of the session as section 5.6 describes. Leading a high-current setup, for example with pulses of 10 A, needs the higher level that SOP-05, chapter 2 names, also at low voltage. P6, chapter 4 tells you how to reach the level, and P12, chapter 5 says for which work a second person must be present.

### 2.3 What is dangerous, and where

| Place | Danger | What protects you |
|---|---|---|
| Force HI, Sense HI | Full output voltage | Fixture, output off before you open |
| Guard, the inner screen of the HI cables | The same voltage as HI | Never open a triaxial plug or cut a cable |
| A capacitor in the fixture | Charge after the output is off | Section 2.5 |
| A part after a high-power test | Burns | Wait, touch with a tool first |
| Cable at 3 A or in pulses of 10 A | Heat in thin wires | Cables by SOP-05, chapter 4 |

The guard deserves a second sentence, because its name sounds like protection. It protects the measurement and not the person. A guard at 150 V is as dangerous as the HI line itself.

### 2.4 Earth

The LO side is joined to protective earth by a link at the rear. The earth link of SMU-01 stays closed in this lab. It follows that your part must not have a second connection to earth, for example through the shell of an oscilloscope probe at another point. If you want to look at the signal with OSC-01 as well, join its reference lead to LO and to nothing else.

> **Warning:** Do not remove the earth link of SMU-01 to "lift" the output. Without it, the LO line and the case of your part can take a dangerous voltage.

### 2.5 Before you open the lid

1. Set the source to zero. If the part contains a capacitor, leave the output on until it is discharged, as section 8.8 shows. P12, chapter 7 has the general limit for touching.
2. Press **Output** and wait until its lamp is dark.
3. Look at the lamp on the fixture. Red means that the voltage inside is still high. Wait until it is off.
4. Read the voltage on the screen. It must be close to zero.
5. Open the lid.

If the red lamp stays on although the output is off, keep the lid closed and call the duty technician. The lamp may be wrong, but you cannot find that out with your hand.

### 2.6 Parts that do not belong in the fixture

Do not measure lithium cells, damaged cells or cells of unknown kind with SMU-01. The unit can charge a cell by mistake if the voltage is set above the voltage of the cell. P10, chapter 6 deals with cells. Also keep liquids, wet samples and parts with an open mains connection out of the fixture. Large capacitors above 1,000 µF do not suit the unit either: charging them takes long, and the charge at the end is hard to control.

### 2.7 Static discharge

The parts that are measured here are often sensitive. Prepare them by SOP-03, and use the wrist strap as SOP-03, chapter 4 describes while you put a part into the fixture with the output off. Remove the hand and close the lid before you switch the output on. A transistor with an open gate can be destroyed even inside the fixture, so connect the gate first.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Maximum output voltage | ±200 V |
| Maximum continuous current | ±3 A, up to ±6 V |
| Maximum continuous power | 20 W, as source or as sink |
| Pulse current | Up to 10 A for 1 ms, duty cycle 2 % at most |
| Best current resolution | 100 fA, in the 10 nA range |
| Basic accuracy, DC voltage | ±0.015 % of the reading, plus the offset in section 7.2 |
| Front connector | Four triaxial sockets |
| Shortest pulse | 100 µs |
| Points in a sweep | 2 to 5,000 |
| Maximum power consumption | 180 W |
| Mass | 8.6 kg |

### 3.2 The working area

The unit cannot give its highest voltage and its highest current together. Three areas fit into each other:

| Voltage, positive or negative | Highest steady current | Highest power |
|---|---|---|
| Up to 6 V | 3 A | 18 W |
| Above 6 V, up to 20 V | 1 A | 20 W |
| Above 20 V, up to 200 V | 100 mA | 20 W |

A setting of 30 V and 0.5 A is therefore not possible, although 15 W are below the power limit. The unit refuses it with a short text. When a sweep crosses 6 V or 20 V, the current limit must fit to the highest voltage of the sweep. Divide the sweep into two parts if you need more current in the lower part.

### 3.3 Pulses

Above 3 A, only pulses are allowed. Four limits apply at the same time: 10 A, 6 V, 1 ms and a duty cycle of 2 %. The duty cycle is the length of the pulse divided by the distance from one pulse to the next.

| Pulse | Shortest distance to the next pulse |
|---|---|
| 1 ms | 50 ms |
| 500 µs | 25 ms |
| 200 µs | 10 ms |
| 100 µs | 5 ms |

The unit checks the duty cycle itself and makes the pause longer if your setting is too short. Look at the real time in the result file, and not only at your setting.

Pulses near the upper end also fall under SOP-05. SOP-05, chapter 1 says from which current a setup belongs to it, and the pulse counts and not the average.

### 3.4 Measuring ranges

| Voltage range | Resolution |
|---|---|
| 200 mV | 1 µV |
| 2 V | 10 µV |
| 6 V | 50 µV |
| 20 V | 100 µV |
| 200 V | 1 mV |

| Current range | Resolution |
|---|---|
| 10 nA | 100 fA |
| 100 nA | 1 pA |
| 1 µA | 10 pA |
| 10 µA | 100 pA |
| 100 µA | 1 nA |
| 1 mA | 10 nA |
| 10 mA | 100 nA |
| 100 mA | 1 µA |
| 1 A | 10 µA |
| 3 A | 100 µA |
| 10 A, pulse only | 1 mA |

A resolution of 100 fA does not mean an error of 100 fA. It is the smallest step of the display. The error is in section 7.2, and in the lowest range it is about 30 times larger.

### 3.5 Lead resistance and load

| Property | Limit |
|---|---|
| Voltage lost on each force line, four wires | 1 V |
| Resistance of each sense line | 1 kΩ, for the stated accuracy |
| Capacitance between HI and LO, normal control | 10 nF in the ranges below 1 mA, 50 µF above |
| Capacitance between HI and LO, with **Slow control** | 1,000 µF in all ranges |
| Capacitance between HI and guard | 3 nF |
| Current from the guard | 2 mA |

With a larger capacitance the output can swing. The sign is a reading that jumps between two values, or a current that does not settle. Section 11.5 shows what helps.

### 3.6 Environment

Use the unit at 5 to 35 °C and below 70 % relative humidity. Damp air makes a thin film on insulators, and the film conducts. For currents below 100 pA, the air should be below 50 %. Section 7.1 gives the temperatures for full accuracy.

### 3.7 Check a plan against the limits

Five questions decide if a plan is possible. The example is a power LED with 3.2 V at 1.5 A.

| Question | Answer for the LED |
|---|---|
| Highest voltage at the part | 3.6 V, so the 6 V area |
| Highest current | 1.5 A, allowed up to 6 V |
| Voltage lost on the cables | 0.1 Ω for both ways, 0.15 V |
| Heat in the part | 4.8 W, the LED needs a heat sink or pulses |
| Interlock and level | Not needed below the limit in section 2.1 |

With a string of ten such LEDs, the voltage would be 32 V, and only 100 mA would be possible. PSU-01 is then the better source.

## 4 Setting up

### 4.1 Place

1. Keep 10 cm free behind the unit. A large fan blows the heat to the rear.
2. Put the fixture to the right of the unit, so that the short triaxial cables reach without tension.
3. Keep phones, chargers and lamps with a dimmer away from the fixture. They disturb currents below 1 nA.
4. Do not let the triaxial cables hang free. A cable that moves makes a current of some picoamperes by itself.
5. Check the plug of the interlock cable. It must click.

### 4.2 Switching on

SMU-01 stays in standby when nobody uses it, because its reference needs a long time to become stable.

1. Press the power button. The self-test of SMU-01 takes 70 seconds.
2. Read the bottom line. "Ready" must appear and no code.
3. Find out how the unit started. If the lamp was yellow, it came from standby. From standby, SMU-01 is ready 10 minutes after the start.
4. If the lamp was dark, the unit was cut off from the mains. The warm-up time of SMU-01 from cold is 40 minutes.
5. Press **Reset setup**.

During the warm-up, you can fit the part, enter the sweep and test the interlock. Currents above 1 µA can be measured roughly after some minutes. For leakage, wait for the full time.

### 4.3 The state after Reset setup

| Setting | Value |
|---|---|
| Output | Off |
| Source | Voltage, 0 V |
| Current limit | 100 µA |
| Session voltage limit | 20 V |
| Connection | Two wires |
| Range | Automatic |
| Measuring time | 1 NPLC |
| Off state | Normal |

After **Reset setup**, the current limit is 100 µA and the session voltage limit is 20 V. The values are chosen so that almost no part can be damaged. The current limit of 100 µA is the reason why many first measurements show Q-22. Raise it with thought and not by a factor of 1,000.

### 4.4 The four sockets and the triaxial cable

A triaxial cable has three conductors, one inside the other.

| Conductor | At the HI cables | At the LO cables |
|---|---|---|
| Centre | HI | LO |
| Inner screen | Guard, same voltage as HI | LO |
| Outer screen | Earth | Earth |

The sockets are **Force HI**, **Sense HI**, **Force LO** and **Sense LO**. For two wires, use the two force sockets only. A triaxial plug looks like a BNC plug but has three lugs. Do not press a BNC plug onto it. There are adapters from triaxial to BNC in many labs; this unit has none, because such an adapter can put the guard voltage on an open shell.

### 4.5 Fitting a part in the fixture

The fixture has a plate with spring sockets, two clamps for high current and a ring terminal for the guard.

1. Output off, lid open, red lamp off.
2. Put the part into the sockets. Clean its leads if they are dull.
3. Join force and sense at the part for four wires, or use the short links for two wires.
4. Check that no lead touches the metal wall.
5. Close the lid. The sign in the top line of the unit changes from **LID** to **LID OK**.

### 4.6 Testing the interlock before high voltage

Test the interlock each time before you plan an output above the interlock voltage. It needs no voltage at all.

1. Leave the output off. Close the lid and read **LID OK**.
2. Open the lid. The sign must change to **LID** within a second.
3. Leave the lid open. Set the session limit to 55 V, and enter a source voltage of 50 V. The unit must refuse it and show Q-14.
4. Set the source voltage back to zero, clear the message, and close the lid.

If one step fails, do not use the unit for high voltage. Report it by P7, chapter 5, and write the failed step into the report. Do not try to adjust the switch.

### 4.7 Two wires or four?

| Situation | Choose | Reason |
|---|---|---|
| Resistance of the part above 1 kΩ | Two wires | The cables add about 0.1 Ω, less than 0.01 % |
| Current below 1 µA | Two wires with guard | No voltage is lost on the cable |
| Part below 100 Ω | Four wires | The cable is a visible part of the result |
| Current above 100 mA | Four wires | 0.1 Ω loses 10 mV at 100 mA |
| Pulses | Four wires | The lead loses a lot of voltage for a short time |

## 5 Controls and basic operation

### 5.1 Front panel

| Area | Keys | Use |
|---|---|---|
| Source | **V**, **I**, wheel | What the unit gives |
| Limit | **Limit** | What it does not exceed |
| Measure | **Range**, **Speed**, **Wires** | How it measures |
| Functions | **Sweep**, **Pulse**, **Time** | Curves and series |
| Output | **Output** with lamp | On and off |
| Files | **Save**, **Setups** | Results and memories |

The upper number on the screen is the measured value and the lower one is the setting. They have different colours. When you copy a number, take the upper one.

### 5.2 Voltage source or current source?

Set the quantity that the part does not mind, and measure the one that changes strongly.

| Part | Source | Reason |
|---|---|---|
| Diode, forward | Current | A small step in voltage changes the current by a factor of ten |
| Diode, reverse | Voltage | The current is tiny and unknown |
| Resistor above 10 kΩ | Voltage | Good resolution of the current |
| Resistor below 10 Ω | Current | Good control of the heat |
| LED | Current | It is driven by a current in real use |
| Zener diode | Current | The voltage hardly changes |
| Capacitor leakage | Voltage | The current falls slowly to its end value |

### 5.3 First measurement of a part

1. Fit the part with the output off.
2. Choose the source, and set it to zero.
3. Set the limit from the data sheet of the part, as section 5.4 describes.
4. Press **Output**. The lamp turns blue.
5. Raise the source slowly with the wheel. Watch the upper number.
6. If Q-22 appears, stop. The limit is reached. Decide if this is expected before you go on.
7. Set the source to zero and press **Output** again.

### 5.4 The limit protects the part

The unit always controls one of two things. While the part takes less than the limit, the source value is true. When the part wants more, the limit is held, and the source value is no longer reached. The unit then shows Q-22. This is a state and not a fault.

An example: you set 5 V with a limit of 10 mA and connect 100 Ω. The part would take 50 mA. The unit holds 10 mA, and the voltage is only 1 V. A reading of 10 mA in this state says nothing about the part; it repeats your own limit.

Choose the limit with these rules:

- **Unknown part.** Take the smallest value that shows something, for example 100 µA, and raise it by steps of three.
- **Known part.** Take one half of the highest value in the data sheet for steady operation.
- **Current source.** The limit is a voltage. Take a little more than you expect. A limit of 20 V for a diode with 0.7 V is careless: if a contact opens, the full 20 V appear at the wires and strike the diode when the contact closes again.
- **Small parts.** The limit needs about 50 µs to work. A charged cable can deliver a stronger current before. Start each measurement at zero.

### 5.5 Ranges and speed

**Automatic range** is comfortable. The unit tries a range, changes it and measures again, which costs time and gives small jumps in the output of the measuring circuit. For a sweep over many decades, use automatic range with a lowest range that you allow. For a part with fast changes, choose a fixed range.

**Speed** sets the measuring time. A full period of the mains removes hum.

| Setting | Time for one value | Use |
|---|---|---|
| 0.001 NPLC | 0.017 ms | Pulses below 300 µs, very noisy |
| 0.01 NPLC | 0.17 ms | Longer pulses, fast events, noisy |
| 0.1 NPLC | 1.7 ms | Quick sweep above 1 mA |
| 1 NPLC | 16.7 ms | Normal work |
| 10 NPLC | 167 ms | Below 1 µA, best resolution |

### 5.6 Session limit for the voltage

**Limit**, **Session** sets a voltage that no function can exceed until you change it, in addition to the normal limit. It counts for source and limit. After **Reset setup** it is low. Set it a little above the highest voltage that your plan needs. If you do not have the training for high voltage, leave the session limit at 40 V or less.

### 5.7 What "off" means

| Off state | What the unit does | Use it for |
|---|---|---|
| **Normal** | Holds 0 V with a limit of 1 mA | Resistors, diodes, small capacitors |
| **Open** | Opens a relay in both force lines | Solar cells and other parts that deliver power |

With **Open**, a capacitor in the fixture keeps its charge. With **Normal**, the unit discharges it slowly. Choose **Normal** if you are not sure and the part has no source of its own.

### 5.8 After high power

The unit has a heat sink inside. After more than 10 W for more than a minute, let the fan work: the rear fan needs 2 minutes with the output off to cool the unit down. Then go to standby. If you press the power button earlier, the fan keeps running, but the heat moves into the reference, and the next member starts with a drifting instrument.

## 6 Measurement functions

### 6.1 Overview

| Function | What it does | Example |
|---|---|---|
| Point | One value, steady | 8.3 |
| Sweep, linear or logarithmic | A curve | 8.1, 8.7 |
| Pulse and pulse sweep | Short high current without heating | 8.4 |
| Time | One setting, many values | 8.6, 8.9 |
| List | Your own series of up to 5,000 settings | 8.3 |
| Reversal | Pairs with plus and minus | 8.3 |

### 6.2 Four quadrants

Draw voltage to the right and current upwards. The picture has four fields. In the first and the third, voltage and current have the same sign: the unit delivers power. In the second and the fourth, they have opposite signs: the part delivers power and the unit takes it. SMU-01 works in all four fields with the same limits.

| Field | Voltage | Current | Typical part |
|---|---|---|---|
| 1 | Plus | Plus | Diode in forward direction, resistor |
| 2 | Minus | Plus | Source with exchanged poles |
| 3 | Minus | Minus | Diode in reverse direction |
| 4 | Plus | Minus | Solar cell with light, output of a regulator |

A minus sign of the current at a positive voltage is therefore no error message. It tells you that the part is a source. If you did not expect it, a wire is exchanged or a second supply is connected.

### 6.3 Sweep

1. Choose **Sweep**, then the source, start, stop and number of points.
2. Choose linear for a resistor and logarithmic for a diode. A logarithmic sweep cannot pass through zero.
3. Set the limit for the whole sweep.
4. Set the delay. The unit waits for this time after each step before it measures.
5. Choose **Stop at limit**. The sweep then ends when Q-22 appears and does not hold the part there.
6. Close the lid and press **Run**.

The time for a sweep is the number of points multiplied by the sum of delay, measuring time and 2 ms. With 101 points, a delay of 10 ms and 1 NPLC, it is 2.9 seconds.

**Up and down** runs the sweep to the end and back. If the two curves differ, the part got warm, or the delay is too short for a capacitance. This simple test finds more mistakes than any other. Use it for the first curve of each new part.

### 6.4 Four wires

With two wires, the unit measures the voltage at its own sockets. The voltage lost in the cables is part of the result. With four wires, separate sense lines measure at the part. No current flows in them, so nothing is lost.

1. Set **Wires** to 4.
2. Lead force and sense to the part and join them there, not in the middle of the cable.
3. Put the sense contacts inside and the force contacts outside, if the part has long leads.

If a sense line is open, the unit measures through a resistor of 10 kΩ inside and still controls its output, but the voltage at the part is wrong by the drop in the force lines. No code appears. Compare the result once with two wires: the two-wire value must be a little larger.

### 6.5 Guard

An insulator is a very large resistor. The plastic in a cable has some 100 GΩ. With 20 V between centre and screen, 200 pA flow through it, and the unit adds them to the current of your part. The guard ends this. The inner screen gets the same voltage as the centre. Without a voltage between them, no current flows through the plastic.

The guard also removes the capacitance of the cable from the measurement, so small currents settle much faster. To use it inside the fixture:

- Join the guard terminal to a metal plate or ring around the HI contact.
- Never join guard to LO, to earth or to the wall. The unit then shows a wrong current, and the guard output works against a short circuit.
- Lead the guard as close to the part as possible. What is not guarded still leaks.

For currents above 1 µA the guard changes nothing. Leave it open at its terminal.

### 6.6 Time to settle

A small current needs time to charge the capacitance at the part. The time constant is resistance multiplied by capacitance. After five time constants, the rest is below 1 %.

| Resistance | Capacitance | Time constant | Wait |
|---|---|---|---|
| 1 MΩ | 100 pF | 0.1 ms | Below 1 ms |
| 1 GΩ | 100 pF | 0.1 s | 0.5 s |
| 10 GΩ | 100 pF | 1 s | 5 s |
| 100 GΩ | 20 pF, guarded | 2 s | 10 s |

Insulators have a second, slower effect. Their molecules turn in the field, and a small current flows for minutes. For this reason, a leakage value always needs a time, for example "after 60 s".

### 6.7 Pulses

A pulse shows the part before it gets warm. Set base, top, width and distance. The base is normally zero. The unit measures at the end of the top, for a time that you choose. Leave at least 50 µs before the measurement starts, because the current needs this time to become stable.

Use short, thick leads, and twist force HI and force LO. A loop of wire acts like a coil. With 1 µH and a rise to 10 A in 50 µs, it needs 0.2 V. This voltage is taken from the 6 V that the unit can give.

### 6.8 Time series

**Time** holds one setting and stores up to 100,000 values with their times. Use it for the leakage of a capacitor, for the drift of a reference or for the current of a sensor. Choose the distance between two values, not only the number. Before a long series, look at the first minute yourself. P5, chapter 5 has the rule for a running measurement that nobody watches.

### 6.9 Reversal against small voltages

Two different metals and a warm finger make a voltage of some microvolts. For a small resistor this is a large error. **Reversal** measures once with plus and once with minus current and takes half of the difference. The unwanted voltage has the same sign in both and falls out. The function repeats this up to 100 times and shows the mean and the spread.

### 6.10 Calculated values

The unit can show resistance, power, the logarithm of the current and a formula with up to three constants. The calculation uses the measured values and not the settings. For the slope of a curve, use the file and a spreadsheet, because the slope of two neighbouring points is noisy.

### 6.11 A second source for a transistor

SMU-01 has one channel. A field-effect transistor needs a second voltage at its gate, a bipolar transistor a current at its base. An alkaline 9 V block with a divider is a quiet source for a gate, and it fits into the fixture. It must not lift the LO side: join the minus pole of the battery to LO. For a family of curves with several gate voltages, change the divider by hand between the sweeps, with the output off.

## 7 Accuracy and calibration

### 7.1 Conditions

The errors in this chapter are valid after the full warm-up, at a room temperature of 20 to 26 °C, with a valid zero correction and at 1 NPLC or more. At 0.1 NPLC, take twice the offset part. At 0.01 NPLC and below, take ten times the offset part. The pulse range of 10 A is the exception, because its row in the table already includes the short times.

### 7.2 Error by range

| Range | Part of the reading | Offset |
|---|---|---|
| 200 mV | 0.015 % | 200 µV |
| 2 V | 0.015 % | 300 µV |
| 6 V | 0.015 % | 600 µV |
| 20 V | 0.015 % | 2 mV |
| 200 V | 0.015 % | 20 mV |
| 10 nA | 0.10 % | 3 pA |
| 100 nA | 0.06 % | 10 pA |
| 1 µA | 0.03 % | 100 pA |
| 10 µA | 0.025 % | 1 nA |
| 100 µA | 0.02 % | 10 nA |
| 1 mA | 0.02 % | 100 nA |
| 10 mA | 0.02 % | 1 µA |
| 100 mA | 0.025 % | 10 µA |
| 1 A | 0.05 % | 200 µA |
| 3 A | 0.08 % | 1 mA |
| 10 A, pulse | 0.3 % | 5 mA |

In the 10 nA range, the error is 0.10 % of the reading plus 3 pA. Read the table from the offset. A current of 5 nA in the 1 µA range has an error of 100 pA, or 2 %. In the 10 nA range it has 5 pA + 3 pA = 8 pA, or 0.16 %. The choice of the range matters more than the quality of the instrument.

### 7.3 Zero correction

The offset part is only valid if the unit knows its own zero. The zero correction measures it in all ranges.

1. The unit is warm, the output is off.
2. For the zero correction, take the cables off the four sockets and put the metal caps on.
3. Press **System**, **Zero correction**, **Start**. The zero correction takes 4 minutes.
4. Wait for "Passed", then connect the cables.

SMU-01 needs a new zero correction when the room temperature has changed by more than 3 °C since the last one. The screen shows date and temperature of the last one under **System**. A correction with a part or a cable at the sockets stores the error of the cable for all following members, so take step 2 seriously.

### 7.4 Calibration interval

SMU-01 is calibrated every 6 months. This is shorter than the general interval in P9, chapter 3, because the lowest current ranges drift fastest and many members rely on them. P9, chapter 2 explains the label, and P9, chapter 7 describes what happens to earlier results if a value is found out of tolerance.

### 7.5 Quick check

The drawer of bench 7 has a small box with two resistors, 1 kΩ and 1 GΩ. The true values are on its label. Use the box in the fixture:

| Resistor | Setting | Good |
|---|---|---|
| 1 kΩ | Four wires, 1 V, limit 5 mA, 1 NPLC | Within 0.15 % of the label |
| 1 GΩ | Two wires with guard, 10 V, 10 NPLC, after 10 s | Within 0.5 % of the label |
| Nothing, guard at its ring | 10 V, 10 NPLC, after 30 s | Below 5 pA |

The third line tests the fixture and not the unit. If only this line fails, the insulators are dirty; section 10.2 helps.

### 7.6 An error calculation for a resistor

You measure a resistor of 100 kΩ with 10 V. The current is 100 µA, in the 100 µA range.

| Part | Calculation | Size |
|---|---|---|
| Voltage | 0.015 % of 10 V + 2 mV = 3.5 mV | 0.035 % |
| Current | 0.02 % of 100 µA + 10 nA = 30 nA | 0.030 % |
| Leakage of the fixture | 1 TΩ parallel to 100 kΩ | Below 0.001 % |
| Sum, worst case | | 0.065 % |

The result has an error of ±65 Ω. With 1 V in place of 10 V, the current would be 10 µA with an error of 3.5 nA, or 0.035 %. The voltage would have 0.45 mV or 0.045 %. The sum is then 0.08 %, not much worse, and the resistor gets only a hundredth of the heat. For precision parts, the lower voltage is often the better choice.

### 7.7 Heat, light and movement

Three effects are not in the table, because they belong to your setup.

- **Heat.** The leakage of a silicon part doubles with about each 10 °C. A hand on the fixture for a minute can change a result by 20 %.
- **Light.** A diode in a glass case is a small solar cell. Close the lid also at low voltage.
- **Movement.** A bent or shaken cable makes up to 10 pA. Wait 30 seconds after you touched it.

## 8 Worked examples

### 8.1 Forward curve of a diode

**Task.** You want the curve of a rectifier diode for 1 A, from 1 µA to 1 A, and its ideality factor.

1. Fit the diode with four wires, anode to HI. Close the lid.
2. Choose the current as the source. Set the voltage limit to 2 V.
3. Choose a logarithmic sweep from 1 µA to 100 mA with 26 points, five for each decade. Set a delay of 10 ms and 1 NPLC.
4. Do the last decade with pulses: 500 µs wide, one in each 50 ms. Set 0.01 NPLC, so that the measuring time fits into the pulse, and take the mean of 20 pulses.

| Current | Voltage |
|---|---|
| 1 µA | 0.259 V |
| 10 µA | 0.366 V |
| 100 µA | 0.473 V |
| 1 mA | 0.580 V |
| 10 mA | 0.687 V |
| 100 mA | 0.798 V |
| 1 A, pulse | 0.941 V |

**Evaluation.** From 1 µA to 10 mA, each decade adds 107 mV. An ideal diode adds 59 mV at 25 °C. The quotient is the ideality factor, 1.8, a usual value for such a rectifier. Above 10 mA the steps get larger: 111 mV and 143 mV. The extra voltage at 1 A is about 40 mV and comes from the resistance of the crystal, about 40 mΩ.

**Why pulses?** With a steady 1 A, the diode takes almost 1 W. After one minute the reading had fallen to 0.86 V, because silicon loses about 2 mV for each degree. The fall of 81 mV means that the crystal was about 40 °C warmer. Both values are true, but they describe two different temperatures.

### 8.2 Leakage of a diode in reverse direction

**Task.** The same diode should leak less than 5 nA at 20 V.

1. Exchange the direction: cathode to HI. Use two wires. Join the guard to the ring around the HI contact.
2. Choose the voltage as the source: 20 V, limit 1 µA. This is below the interlock voltage, but the lid stays closed because of the light.
3. Set 10 NPLC, the lowest range 10 nA and a time series of one value in each second.
4. Switch on and wait until the value is steady. In the sample run this took 15 seconds.
5. Do the same without the diode, to see what the fixture adds.

| Setup | Current at 20 V |
|---|---|
| With guard, lid closed | 2.10 nA |
| Without guard, lid closed | 2.31 nA |
| With guard, lid open, lamp above | 37 nA |
| Empty fixture with guard | Below 1 pA |

**Result of the sample run.** The leakage is 2.10 nA with an error of 0.10 % and 3 pA, together 5 pA. The diode passes. Without the guard, about 200 pA through the cable were added. The third row would have led to a false alarm.

**For the report.** Write the temperature. At 35 °C instead of 25 °C, about 4 nA would be normal, and the margin to the limit would be small.

### 8.3 A shunt of 5 mΩ

**Task.** A shunt resistor has a nominal value of 5 mΩ with a tolerance of 1 %. You check if it is inside.

1. Use the two clamps for the current and four wires. Put the sense contacts on the small pads of the shunt, between the clamps.
2. Choose the current as the source, 3 A, voltage limit 1 V.
3. Choose **Reversal** with ten pairs, 1 NPLC, voltage range 200 mV.

| Current | Voltage |
|---|---|
| +3.000 A | +15.093 mV |
| -3.000 A | -15.067 mV |

**Evaluation.** Half of the difference is 15.080 mV. Divided by 3 A, this gives 5.027 mΩ. The two values differ by 26 µV in size, so a steady voltage of 13 µV was present, made by the contacts of different metal.

**Error.** The reversal removes the offset of the voltage up to a rest of about 5 µV. With 0.015 % of the reading, the voltage has an error of 7 µV or 0.05 %. The current has 0.08 % of 3 A and 1 mA, together 3.4 mA or 0.11 %. The sum is 0.16 %, or 0.008 mΩ. The shunt is inside its tolerance of 4.95 to 5.05 mΩ, also with the error.

**What goes wrong with two wires?** Cables and clamps have about 30 mΩ. The unit would show 35 mΩ, seven times too much. The value looks clean and stable, and nothing warns you.

**Heat.** The shunt takes 45 mW. The clamps get warmer than the shunt itself, so keep the current on for a short time only.

### 8.4 On-resistance of a power transistor with pulses

**Task.** A field-effect transistor promises less than 15 mΩ at a current of 10 A and a gate voltage of 9 V.

1. Fit the transistor with the output off. Drain to HI, source to LO, four wires with the sense contacts directly at the case.
2. Put a fresh alkaline 9 V block into the fixture and join plus to the gate and minus to LO. Put a resistor of 100 kΩ from gate to source, so that the gate is never open.
3. Choose **Pulse**, current, base 0 A, top 10 A, width 500 µs, distance 50 ms. The duty cycle is 1 %, inside the limit.
4. Set the voltage limit to 2 V, the voltage range to 200 mV, and the start of the measurement to 300 µs after the edge. Average 50 pulses.
5. Close the lid and run it. The series takes 2.5 seconds.

**Result of the sample run.** The voltage is 120.0 mV at 10.00 A, so the resistance is 12.0 mΩ.

**Error.** The current has 0.3 % and 5 mA, together 35 mA or 0.35 %. The offset of the voltage range is 200 µV, and at 0.01 NPLC it counts ten times. This gives 2 mV or 1.7 %. The mean over 50 pulses lowers the noise but not a fixed offset. The sum is about 2 %, so report 12.0 mΩ ±0.25 mΩ. The promise is kept.

**Check for heat.** Repeat it with a width of 1 ms. In the sample run the value rose to 12.1 mΩ. A small rise shows that the crystal hardly gets warm. A strong rise would mean that the pulse is too long for this part.

**Rules for people.** With this pulse the setup is a high-current setup. Before you start, read SOP-05, chapters 2 to 4 for people, planning and leads, and end the work by SOP-05, chapter 6.

**Safety of the part.** Without the resistor at the gate, the transistor can stay half open when the battery is removed. With 10 A it would then take the full 2 V, which is 20 W in the pulse.

### 8.5 Breakdown voltage of a protection diode

**Task.** A protection diode for a 24 V line should not conduct at 33 V and should limit above 36 V. Measure both points without going above the interlock voltage.

1. Fit the diode with the cathode to HI, two wires. Set the session limit to 40 V.
2. First point: voltage source, 33 V, limit 10 µA. Read the leakage after 5 seconds.
3. Second point: current source, 1 mA, voltage limit 40 V. Read the voltage.
4. Set the source to zero and switch the output off.

**Result of the sample run.** At 33 V, 0.4 µA flow. At 1 mA, the voltage is 36.7 V. The diode does what it should.

**Why does the source change?** Near the breakdown, the current rises steeply. A voltage source with 37 V could drive any current up to the limit. A current source gives one clear point. The heat is only 37 mW.

**Limit of this example.** The real protection happens at several amperes in microseconds. SMU-01 cannot show this, because its pulse range ends at 6 V. A diode for higher voltages needs the closed interlock and the training of section 2.2.

### 8.6 Insulation between two tracks

**Task.** On a bare board without parts, two tracks with 100 V between them lie 0.5 mm apart. The design asks for more than 10 GΩ. This example is for members with the level named in section 2.2. At 100 V, P12, chapter 5 also asks for the plan F-12 and a second person.

1. Check the interlock as section 4.6 describes.
2. Fix the board on insulating posts in the fixture. One track goes to HI, the other to LO. If a third track runs around the HI track, join it to the guard.
3. Close the lid. Set the session limit to 105 V, the source to 100 V and the current limit to 1 µA.
4. Choose a time series over 60 seconds with 10 NPLC. Switch the output on.
5. Read the value at 60 seconds. Set the source to zero, switch off and follow section 2.5.

| Board | Current after 60 s | Resistance |
|---|---|---|
| As delivered from the soldering bench | 2.50 nA | 40 GΩ |
| After cleaning and drying | 50 pA | 2 TΩ |

**Result of the sample run.** Both boards pass. The remains of flux lower the resistance by a factor of 50. In damp air the difference would be larger.

**Error.** For the first board, the current has an error of 5.5 pA or 0.2 %. For the second, 3 pA of 50 pA are 6 %, so the value is 2 TΩ ±0.12 TΩ. More digits would have no meaning.

**What the limit does.** If a flashover or a solder bridge joins the tracks, the unit holds 1 µA. The board is not burnt, and Q-22 tells you what happened.

### 8.7 A small solar cell

**Task.** A cell of 2 cm² powers a sensor. You want its curve under the lamp of the project, and its best working point.

1. Set the off state to **Open**, since the cell delivers power.
2. Fit the cell with four wires, plus to HI. The lid stays open for the light, and the session limit stays at 2 V.
3. Choose the voltage as the source, from -0.1 to 0.65 V with 76 points, limit 100 mA.
4. Switch the lamp on and wait two minutes, because lamp and cell change with their temperature.
5. Run the sweep up and down.

| Point | Voltage | Current |
|---|---|---|
| Short circuit | 0 V | -62 mA |
| Best power | 0.47 V | -56 mA |
| Open circuit | 0.58 V | 0 mA |

**Evaluation.** The minus sign shows that the cell delivers. The best power is 0.47 V multiplied by 56 mA, or 26.3 mW. The product of open voltage and short-circuit current is 36.0 mW. The quotient of both, called fill factor, is 0.73, a good value for a small silicon cell.

**Trap.** With two wires, a cable of 0.1 Ω would lose 6 mV at 56 mA, and the best power would look about 1 % smaller. With a cell of 3 A the same cable would lose 0.3 V, and the curve would be useless.

### 8.8 Leakage of an electrolytic capacitor, and a safe end

**Task.** An electrolytic capacitor of 100 µF, 25 V, should leak less than 16 µA at 16 V after two minutes.

1. Check the poles twice. Plus goes to HI. A capacitor with exchanged poles can burst, so close the lid also at this low voltage. Switch **System**, **Slow control** on, because the capacitance is above the normal limit in section 3.5.
2. Set the voltage source to 16 V with a limit of 10 mA. Charging takes 100 µF multiplied by 16 V and divided by 10 mA: 0.16 seconds. Q-22 appears for this short time, and this is right.
3. Choose a time series over 120 seconds with automatic range.

| Time | Current |
|---|---|
| 1 s | 210 µA |
| 10 s | 34 µA |
| 60 s | 5.2 µA |
| 120 s | 3.1 µA |

**Result of the sample run.** 3.1 µA are far below the limit. A capacitor that has been stored for years begins with a higher value and gets better during the test.

**The end of the test.** Do not simply switch off. To discharge a capacitor, set the source to 0 V and leave the output on. The unit discharges the capacitor with its limit of 10 mA in 0.16 seconds. Wait until the current has fallen below 10 µA and the voltage reads below 10 mV. Then press **Output**, and open the lid. A capacitor can build up a small voltage again after some minutes, so put a resistor of 1 kΩ across it before you store it.

### 8.9 Current of a sensor that sleeps

**Task.** A radio sensor runs from 3.3 V. It sleeps for ten seconds, then sends for 8 ms. You need the mean current for the choice of its cell.

1. Use SMU-01 as the supply: voltage source 3.3 V, limit 50 mA.
2. First measurement: fixed range 100 mA, 0.01 NPLC, one value in each 0.5 ms. Trigger on the rise of the current and record one burst.
3. Second measurement: fixed range 10 µA, 1 NPLC, only during the sleep. Start it after a burst and end it before the next one.

| Phase | Current | Time | Charge |
|---|---|---|---|
| Sleep | 1.80 µA | 10 s | 18 µC |
| Burst | 12.0 mA | 8 ms | 96 µC |
| Sum | | 10.008 s | 114 µC |

**Result of the sample run.** The mean is 114 µC divided by 10.008 s, or 11.4 µA. The burst takes 84 % of the charge. Shorter messages help more than a deeper sleep.

**Trap one.** In the 100 mA range, the offset is 10 µA at 1 NPLC and more with short times. The sleep current of 1.8 µA is invisible there. One single measurement cannot show both phases.

**Trap two.** In the 10 µA range, a burst drives the unit into the limit of the range. The voltage of the sensor breaks down, and it starts again. With automatic range the change can come too slowly as well. A capacitor of 100 µF at the sensor would hide the burst from the measurement, because it would deliver the current. Its own leakage would then be part of the sleep current.

## 9 Data, remote control and firmware

### 9.1 Files

| Kind | Format | Content |
|---|---|---|
| Result | CSV | Setting, measured voltage and current, time, state of the limit |
| Picture | PNG | The curve on the screen |
| Setup | SMS | All settings without results |

The column **STATE** in the result file is the most useful one. It has a 0 for a normal value and a 1 for a value at the limit. Remove all rows with a 1 before you calculate anything. A mean over a curve that stands half at the limit describes your setting and not the part.

### 9.2 Storage

The internal storage of SMU-01 has 2 GB. SMU-01 has 25 setup memories. A setup contains the session limit and the off state as well. After a recall the output is always off. Read the limit before you switch on, because the setup of another member may allow 1 A for a part that takes 10 mA. P8, chapter 5 says when files in the instrument are deleted, and P8, chapter 3 how to name them on the lab share.

### 9.3 Moving files

Use **Save**, **Network** to write into the folder of your project. The USB socket at the front is for a stick by P8, chapter 4. Take the picture and the result file together: the picture shows at once if a curve is strange, and the file lets you find out why.

### 9.4 Remote control

The remote control socket port of SMU-01 is 5060. The commands are text and end with a line feed.

| Command | Effect |
|---|---|
| `*IDN?` | Name and firmware version |
| `SYST:RSET` | Same as Reset setup |
| `SOUR:FUNC VOLT` | Voltage source |
| `SOUR:VOLT 3.3` | Sets 3.3 V |
| `SENS:CURR:LIM 0.01` | Limit of 10 mA |
| `OUTP ON` | Output on |
| `READ?` | Measures and gives voltage, current, time and state |
| `SYST:LID?` | Gives 1 for a closed lid |

Send the limit before the source, and the source before `OUTP ON`. A program that does it the other way round gives the part the old limit for a moment. The interlock does not depend on the program. No command can replace the closed lid.

### 9.5 Rules for a program

- Begin with `SYST:RSET`, so that no old setting remains.
- Ask `SYST:LID?` before a high voltage, and stop with a clear message if the lid is open.
- Read the state with each value, and end the loop when the limit is reached.
- Set the source to zero before `OUTP OFF` if the part has a capacitance.
- Put the switch-off into the part of the program that runs after an error too.
- Do not control SMU-01 from a computer at another bench. You must see the fixture while the output is on.

### 9.6 Firmware

The approved firmware version of SMU-01 is 7.1.0. You find it under **System**, **About**. The firmware contains the tables for the correction of the ranges, so a change can shift results. For SMU-01, a firmware change is therefore followed by a verification by the calibration coordinator before anybody uses the unit; the general check after a change in SOP-08, chapter 5 is not enough for this instrument.

If the screen shows another version, or if a note about a change is at the unit without the mark of the calibration coordinator, do not measure. Tell the duty technician.

## 10 Care and maintenance

### 10.1 Cables and sockets

Triaxial cables are more delicate than they look. Do not bend them tighter than the size of a hand, and do not step on them. Put the caps on the sockets when no cable is connected. Dust in a socket conducts in damp air.

| Check | Good | Bad |
|---|---|---|
| Cable alone at the socket, 20 V, guard active, after 30 s | Below 5 pA | More: moisture or a damaged cable |
| Move the cable during this test | Jumps below 10 pA, then quiet | Jumps that do not end |
| Lugs of the plug | Straight, turn without force | Bent, need pressure |

Do not repair a triaxial cable. P10, chapter 3 describes how to ask for a new one.

### 10.2 Fixture and insulators

The white insulators of the fixture decide the quality of each leakage measurement. A fingerprint on them can conduct 100 pA at 100 V. Touch them only with gloves. If the quick check in section 7.5 shows a leak in the empty fixture, ask the duty technician for a cleaning. Members do not clean the insulators themselves, because the wrong liquid leaves a film.

For the case and the screen of the unit, P7, chapter 4 applies. Loose solder and cut leads in the fixture can make a short circuit. Remove them with a brush, with the output off.

### 10.3 Mains fuse

The mains fuse of SMU-01 is T 4 A. It is in the holder beside the mains switch at the rear. P10, chapter 5 says who may replace it. The output has no fuse; it protects itself by its limits.

### 10.4 Before you leave the bench

1. Source to zero, output off, red lamp off.
2. Take your part out of the fixture, and look for loose pieces.
3. After high power, let the fan work as section 5.8 asks.
4. Copy and delete your files.
5. Press **Reset setup**, so that the low limits are active again.
6. Put caps on open sockets, and close the lid.
7. Press the power button briefly. SMU-01 goes to standby, and the lamp turns yellow. Leave the mains switch at the rear on.

### 10.5 Moving

SMU-01 belongs to bench 7 together with its fixture. Its lowest ranges change after a transport, even inside the lab. P5, chapter 6 says who may move an instrument. After a move, the unit needs the warm-up from cold and a new zero correction at its place.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| Q-14 | Interlock open: the setting needs a closed lid | Set the source to zero, close the lid, clear the message |
| Q-22 | Limit reached: the unit holds the limit and not the source value | Decide if this is expected; see section 11.2 |
| Q-60 | Overtemperature: the output is switched off | Free the rear, wait 10 minutes with the power on, then use less power |

If Q-14 stays with a closed lid, check the plug of the interlock cable one time. If it is firm and the code remains, report the fixture. If Q-60 comes back at low power, the fan or a sensor is faulty; stop and report it.

### 11.2 Q-22 appears

| Situation | Meaning | Action |
|---|---|---|
| For a moment at the start | A capacitance is charged | None |
| At the end of a sweep | The part reaches the highest value that you allowed | Remove these rows from the file |
| From the start, voltage near zero | Short circuit or a part with exchanged poles | Output off, look at the wiring |
| Current source, voltage at its limit | Open contact | Output off, check the contacts |
| Always at 100 µA | The value after **Reset setup** is still active | Set the right limit |

### 11.3 No current or no voltage

1. Is the lamp of **Output** on?
2. Is the lid closed, and does the screen show **LID OK**?
3. Does the part touch the spring contacts? Press **Output** off, then move it.
4. Is the setup made for two wires, and the part is connected with the sense sockets only?
5. Is the session limit lower than the source?
6. Put the 1 kΩ resistor of the check box in place of the part. With 1 V and a limit of 5 mA, about 1 mA must flow. If it does, the unit is fine.

### 11.4 The value is not plausible

| What you see | Likely reason | Test |
|---|---|---|
| Small resistance too large by 0.03 to 0.1 Ω | Two wires in use | Change to four |
| Leakage too high and steady | Guard missing, or dirty insulator | Empty fixture with the same settings |
| Leakage falls for minutes | Slow effect in the insulator, section 6.6 | Record a time series |
| Current with a wrong sign | Part delivers power, or HI and LO are exchanged | Turn the part round |
| Leakage changes when somebody walks by | Moving cable or electric field | Fix the cable, close the lid |
| Forward voltage falls while you watch | The part gets warm | Pulses, or less current |
| Same current for all voltages | You read the limit | Look for Q-22 |
| Value jumps at certain points of a sweep | Automatic range changes | Fixed range for this part of the curve |

### 11.5 The output swings

A swing shows as a noisy value, as a value that depends on the speed setting, or as a warm part without a reason. Transistors with high gain and large capacitors are typical causes.

1. Shorten the wires inside the fixture.
2. Put a ferrite bead or a resistor of 100 Ω directly at the gate or base of a transistor.
3. For a capacitor, put 100 Ω in series with HI. At small leakage currents the resistor loses no visible voltage.
4. Choose **System**, **Slow control**. The output then follows more slowly and accepts more capacitance.
5. Look at HI with OSC-01, reference lead at LO, but only below the interlock voltage. Above it, the lid is closed and a probe cannot be used.

### 11.6 Zero correction fails

The message "Failed at range" with a number appears if a cable is still connected, if the unit is cold, or if a cap is missing. Correct this and try one more time. If a range fails twice with caps on and a warm unit, its measuring circuit is damaged. Do not use only the other ranges; report the unit, because the ranges share many parts.

### 11.7 Sweeps with a gap or a step

A gap often sits at 6 V or 20 V, where the working area changes. Set the limit so that it fits to both sides. A step at 1 µA, 10 µA or another full decade is a change of the range. A step of less than the sum of both errors in section 7.2 is normal. If the way up and the way down differ, make the delay five times longer. If the difference stays, it is heat; if it shrinks, it was a capacitance.

### 11.8 Problems with programs

| Problem | Reason | Help |
|---|---|---|
| No connection | Another program uses the socket | Close it, press **Local** |
| `READ?` times out | A long measuring time or a slow automatic range | Longer waiting time in the program |
| All values have the state 1 | The limit was not sent, so 100 µA are active | Send `SENS:CURR:LIM` |
| The output is off after a command | A change of the source kind switches it off | Send `OUTP ON` after it |
| Q-14 in the middle of a series | The lid was touched, or the cable is loose | Do not continue by program; look at the fixture |

### 11.9 When to stop

Stop and report the unit by P7, chapter 5 if the interlock test fails, if the red lamp of the fixture stays on, if a socket or cable is damaged, if a code returns without a reason, or if the quick check fails. If you feel a tingle at the case or smell burning, take your hands away, follow SOP-10 and do not switch the unit on again.

## 12 Quick reference

### 12.1 Before the output goes on

1. Part fitted with the output off, poles checked.
2. Limit chosen from the data sheet of the part.
3. Session limit just above the highest planned voltage.
4. Two or four wires, guard for small currents.
5. Lid closed. Above the voltage in section 2.1: interlock tested, right training level.
6. Source at zero.

### 12.2 After the measurement

1. Source to zero, and a capacitor discharged with the output still on.
2. **Output** off, red lamp off, voltage near zero.
3. Then lid open.

### 12.3 Settings for common tasks

| Task | Source | Wires | Speed | Special |
|---|---|---|---|---|
| Diode forward | Current, logarithmic | 4 | 1 NPLC | Pulses above 100 mA |
| Leakage | Voltage | 2 with guard | 10 NPLC | Time in the report, lid closed |
| Shunt | Current | 4 | 1 NPLC | Reversal |
| Power transistor | Current, pulse | 4 | 0.01 NPLC | Duty cycle, short leads |
| Solar cell | Voltage | 4 | 1 NPLC | Off state **Open** |
| Capacitor leakage | Voltage | 2 | 1 NPLC | Discharge with 0 V |

### 12.4 Where to find it

| Item | Section |
|---|---|
| Interlock and training | 2.1 and 2.2 |
| Working area | 3.2 |
| Warm-up | 4.2 |
| Errors | 7.2 |
| Zero correction | 7.3 |
| Codes | 11.1 |

### 12.5 A line for the report

"Reverse leakage of the diode: 2.10 nA ±0.01 nA at 20 V and 25 °C, value after 15 s, SMU-01, two wires with guard, 10 nA range, 10 NPLC, lid closed." A leakage value without voltage, time and temperature cannot be compared with any other.
