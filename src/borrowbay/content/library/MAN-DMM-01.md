# MAN-DMM-01 Bench multimeter manual

Version 1, effective 2026-08-15. This manual applies to the bench multimeter DMM-01 at bench 3. The duty technician maintains it. The multimeter gives one number for a steady quantity: voltage, current, resistance, frequency or temperature.

## 1 About this manual

### 1.1 What the instrument is good at

DMM-01 is the most exact voltmeter in the lab and the slowest way to look at a signal. It takes the mean over a fixed time and shows up to 6½ digits. Such a number invites trust, and most mistakes at this bench come from trust in digits that mean nothing. This manual therefore spends more space on "what does the number include?" than on the buttons.

Choose another instrument in these cases:

| You want to know | Use |
|---|---|
| The shape of a signal, or a dip shorter than 20 ms | OSC-01, see MAN-OSC-01, chapter 6 |
| The value of a capacitor or a coil | LCR-01, see MAN-LCR-01, chapter 6 |
| A current while you change the voltage in small steps | SMU-01, see MAN-SMU-01, chapter 6 |
| The temperature of a surface that you cannot touch | CAM-01, see MAN-CAM-01, chapter 6 |

### 1.2 Terms

| Term | Meaning here |
|---|---|
| Count | The smallest step of the display in the selected range |
| Range | The span of values that one setting can show; its name is the nominal end |
| PLC | One period of the mains, which is 16.7 ms at 60 Hz; the unit of the integration time |
| Null | A stored value that the meter subtracts from every reading |
| Burden voltage | The voltage that is lost in the meter when it measures a current |
| HI and LO | The upper (red) and lower (black) terminal of the voltage and resistance input |
| Sense | The second pair of terminals, used for the measurement with four wires |

### 1.3 Other documents that you need

P12 has the voltage limits for people, and SOP-02 has the method for a circuit that is live. Both apply every time you measure on a circuit with its supply on. P9 explains the calibration label and the way to state a result. SOP-01 describes the start and the end of a session. If a rule there differs from one here, P12, chapter 1 says which one you follow.

## 2 Safety

### 2.1 The rating of the meter is not your limit

The voltage input accepts far more than a person may work with. The number printed beside the terminals says what the meter survives. It gives no permission to connect it.

> **Warning:** Before you connect to a live circuit, compare its voltage with the lab limit in P12, chapter 3. Above that limit, further measures and a second person are needed, although DMM-01 itself could measure the voltage.

For probes that you hold in your hand, SOP-02, chapter 3 has a stricter limit. Above it, you fit clips while the circuit is off, take your hands away, and only then switch on. The reason is simple: a slip of the hand is the most common accident with a multimeter.

### 2.2 Leads in the current terminals

A current terminal is almost a short circuit. Its resistance is so small that any source sees a piece of wire. A lead that was left in the 3 A or 10 A terminal after a current measurement turns the next voltage measurement into a short circuit.

> **Warning:** Never connect the current terminals across a voltage source, a battery or a supply rail. The meter must be in series with a load. A short circuit can burn your hand and throw out hot metal before the fuse opens.

Make it a habit in two moves. When a current measurement ends, switch the circuit off and move the red lead back to **HI** at once. When you sit down at the meter, look at the terminals before you look at the display.

DMM-01 helps you. It beeps and shows **LEAD?** if a plug is in a current terminal while a voltage or resistance function is selected. Do not rely on the beep alone; a worn plug does not always close the contact.

### 2.3 Mains circuits

Do not measure at a mains socket, in a distribution board, or on the primary side of a mains supply with DMM-01. The fuses and the input are not a replacement for the protective equipment and the training that this work needs. If your project needs a mains quantity, speak with the safety coordinator before you plan the setup.

### 2.4 Voltage between LO and earth

The LO terminal is isolated from protective earth. You can therefore measure across a part in the middle of a circuit without making a short circuit, which an oscilloscope with its earthed shells cannot do. The isolation has a limit: LO may be at most 200 V away from earth. The metal of an unused lead on HI then has a high voltage too.

> **Warning:** All terminals are joined inside the meter. If one lead touches a live point, the free end of every other lead can be live. Connect the LO lead first and remove it last, and never leave a free lead on the bench.

### 2.5 Resistance and diode functions

These functions send their own current through the part. They need a circuit without any voltage. Switch the supply off, let the capacitors discharge, and check with the DC voltage function that nothing remains. P12, chapter 7 describes the discharge of a capacitor. A charge that stays in a large capacitor gives a wrong value at best, and a damaged input at worst.

### 2.6 Coils in a current path

A coil keeps its current going. If you open the current path at a plug while current flows through a motor, a relay or a large choke, a spark with a high voltage appears at the gap. Bring the supply down and wait until the reading is zero. Then open the path.

### 2.7 Training level

This manual asks for no special level for ordinary measurements, so the general rule in P6, chapter 3 applies. One task needs more: the change of a fuse of the current terminals, described in section 10.3.

## 3 Limits and specifications

### 3.1 General data

| Property | Value |
|---|---|
| Display | 6½ digits, 1,200,000 counts |
| Functions | DC and AC voltage, DC and AC current, resistance with 2 or 4 wires, diode, continuity, frequency, period, temperature |
| Highest DC voltage at the input | 1000 V between HI and LO; no permission for people, see section 2.1 |
| Highest AC voltage at the input | 750 V RMS, and 1,100 V peak with any DC part |
| Highest current | 10 A at the 10 A terminal, for the time in section 6.6 |
| Highest voltage between LO and earth | 200 V |
| Maximum power consumption | 30 W |
| Mass | 3.7 kg |
| Permitted ambient conditions | 5 to 40 °C, below 70 % relative humidity, no condensation |

Most ranges show 20 % more than their name. The 10 V range reads up to 12 V, and the 1 kΩ range up to 1.2 kΩ. The ranges at the top of each function have no such reserve: 1000 V DC, 750 V AC, 3 A and 10 A end at their name.

### 3.2 DC voltage

The accuracy is the sum of two parts: a percentage of the reading and a percentage of the range. It applies under the conditions of section 7.1 with an integration time of 10 PLC or more.

| Range | Smallest step | Input resistance | Accuracy, % of reading + % of range |
|---|---|---|---|
| 100 mV | 0.1 µV | More than 10 GΩ, or 10 MΩ | 0.0050 + 0.0035 %, after Null |
| 1 V | 1 µV | More than 10 GΩ, or 10 MΩ | 0.0040 + 0.0007 % |
| 10 V | 10 µV | More than 10 GΩ, or 10 MΩ | 0.0035 + 0.0005 % |
| 100 V | 100 µV | 10 MΩ | 0.0045 + 0.0006 % |
| 1000 V | 1 mV | 10 MΩ | 0.0045 + 0.0010 % |

The input resistance is more than 10 GΩ in the ranges up to 10 V, and 10 MΩ above. In the three lower ranges, **Config**, **Input R** lets you choose 10 MΩ as well. The real value of the 10 MΩ lies within ±1 %. The current that the input itself sends into your circuit is below 50 pA.

An open input in a range above 10 GΩ drifts to any value, often several volts. This is not a fault. Nothing defines the voltage of a wire that is connected to nothing. Join HI and LO, and the reading falls to a few microvolts.

### 3.3 AC voltage

The AC function shows the true RMS value of the AC part. The DC part is blocked by a capacitor and does not count. The accuracy below is for a sine wave above 10 % of the range.

| Frequency | Accuracy, % of reading + % of range |
|---|---|
| 10 to 20 Hz | 0.35 + 0.04, filter **Slow** |
| 20 Hz to 20 kHz | 0.06 + 0.03 |
| 20 to 50 kHz | 0.12 + 0.05 |
| 50 to 100 kHz | 0.60 + 0.08 |

The ranges are 100 mV, 1 V, 10 V, 100 V and 750 V RMS. In addition, the product of voltage and frequency must stay below 20 million volt-hertz. At 100 kHz, this allows 200 V. Up to 26 kHz, the full 750 V are possible for the meter. The input has 1 MΩ with 100 pF, much less than for DC. At 100 kHz, the 100 pF alone act like 16 kΩ.

### 3.4 Current

| Range | Terminal | Resistance of the path, with fuse | Burden voltage at the end of the range | Accuracy DC, % of reading + % of range |
|---|---|---|---|---|
| 100 µA | 3 A | 100 Ω | 10 mV | 0.050 + 0.025 |
| 1 mA | 3 A | 100 Ω | 100 mV | 0.050 + 0.006 |
| 10 mA | 3 A | 5.2 Ω | 52 mV | 0.050 + 0.020 |
| 100 mA | 3 A | 5.2 Ω | 520 mV | 0.050 + 0.005 |
| 1 A | 3 A | 0.25 Ω | 250 mV | 0.10 + 0.010 |
| 3 A | 3 A | 0.25 Ω | 750 mV | 0.15 + 0.020 |
| 10 A | 10 A | 0.03 Ω | 300 mV | 0.20 + 0.020 |

The 3 A terminal is protected by a fuse of F 3.15 A, the 10 A terminal by a fuse of F 11 A. Both are rated for 1000 V. The fuse protects the meter and not your circuit; a transistor dies much sooner than a fuse opens.

AC current is measured in the ranges from 10 mA to 10 A, at 20 Hz to 5 kHz. The accuracy is 0.10 % of the reading plus 0.04 % of the range up to 3 A, and 0.25 % plus 0.06 % in the 10 A range.

The column with the burden voltage explains many "faults" of healthy boards. A radio module that draws pulses of 90 mA loses almost half a volt in the 100 mA range. It resets, although its supply shows the right value at the terminals of the source.

### 3.5 Resistance

| Range | Test current | Accuracy, % of reading + % of range |
|---|---|---|
| 100 Ω | 1 mA | 0.010 + 0.004 |
| 1 kΩ | 1 mA | 0.010 + 0.001 |
| 10 kΩ | 100 µA | 0.010 + 0.001 |
| 100 kΩ | 10 µA | 0.010 + 0.001 |
| 1 MΩ | 5 µA | 0.012 + 0.001 |
| 10 MΩ | 500 nA | 0.040 + 0.001 |
| 100 MΩ | 500 nA, shared with an internal 10 MΩ | 0.80 + 0.010 |

These values are for four wires, or for two wires after Null. Without Null, two wires add the resistance of the leads and contacts, 0.1 to 0.3 Ω for the supplied leads. The voltage at an open input in this function is at most 10 V. In the 1 kΩ range, a part never sees more than 1.2 V.

### 3.6 Diode, continuity, frequency

- **Diode:** 1 mA of test current and a display up to 5 V. White and blue light diodes therefore glow and show their voltage.
- **Continuity:** 1 mA in the 1 kΩ range. The continuity beep comes below 10 Ω. You can set the threshold between 1 and 1,000 Ω.
- **Frequency and period:** 10 Hz to 300 kHz, accuracy 0.01 % of the reading, from 100 mV RMS upwards.

### 3.7 Leads and clips in the drawer of bench 3

| Item | Highest voltage | Highest current | Remark |
|---|---|---|---|
| Test lead pair with tips, red and black | 1000 V | 10 A | Protective caps on the tips |
| Grabber clips, two pairs | 300 V | 3 A | For thin legs and wire ends |
| Four-wire clip pair, blue | 60 V | 5 A | Each jaw has its own wire |
| Tweezers for small parts | 30 V | 0.1 A | Only for parts without a supply |
| Temperature sensor Pt100, steel tip | Not for live parts | - | Four wires, -50 to 200 °C |

The weakest item sets the limit of the full path. A 1000 V input with a 60 V clip is a 60 V instrument.

## 4 Setting up

### 4.1 Place and air

Keep 10 cm free behind the instrument. It has no fan. The warm air rises through the slots at the rear, and the voltage reference sits near them. A meter that stands in the exhaust air of another instrument drifts all the time. Do not put DMM-01 on top of a warm power supply, and do not cover the top with paper.

### 4.2 Switching on

DMM-01 stays in standby when nobody uses it. In standby, the power button glows amber, the display is dark, and the reference stays at its working temperature.

1. Look at the terminals and remove every plug that is still there.
2. Press the power button. The button turns white.
3. Wait for the self-test. The self-test of DMM-01 takes 25 seconds and checks the converter, the memory and both current paths.
4. Read any code in the lower line and look it up in section 11.1.
5. Press **Reset**. The meter goes to DC voltage, automatic range, 10 PLC, Null off.

From standby, the meter is ready 5 minutes after you switch it on. If the button was dark before you pressed it, the meter was without power, and the warm-up time from cold is 60 minutes. This is longer than the general rule in P9, chapter 4, because the reference and the resistors for the ranges need the time to settle. For DMM-01, the time in this section applies.

You may use the meter during the warm-up for simple questions, for example "is the rail on?" or "is this wire broken?". Do not write such a value into a report. After 15 minutes, the extra error at 10 V is still about 0.006 %, which is more than the full error of a warm meter.

### 4.3 The five places for a lead

| Terminal | Use | Never |
|---|---|---|
| **HI** (red) | Voltage, resistance, diode, frequency, temperature | Current |
| **LO** (black) | Common point for everything | A point far from earth, see section 2.4 |
| **Sense HI, Sense LO** (blue ring) | Resistance and temperature with four wires | More than 200 V |
| **3 A** (white ring) | Currents up to 3 A | A voltage source without a load |
| **10 A** (yellow ring) | Currents up to 10 A | A voltage source without a load |

Push each plug in to the stop. A plug that is half in the terminal adds a contact resistance that changes when the cable moves.

### 4.4 Choosing the range

Automatic range works well for a single reading. It has three weak points, and in these cases you should set the range by hand:

1. **Input resistance.** When the meter goes from the 10 V to the 100 V range, its input changes from more than 10 GΩ to 10 MΩ. A source with a high resistance changes its voltage at this moment.
2. **Current.** When the meter changes from 100 mA to 1 mA, the resistance of the path rises twenty times. A circuit can switch off.
3. **Speed.** Each change takes up to 0.3 seconds. In a log, this makes gaps.

Take the lowest range that holds the largest expected value. For a rail of 5 V, use the 10 V range.

### 4.5 Integration time

The converter takes the mean of the input over the integration time. A time of one or more full mains periods removes hum, because the positive and negative halves cancel out.

| Setting | Integration time | Useful digits | Readings in a second, Auto zero on | Extra error, % of range |
|---|---|---|---|---|
| 100 PLC | 1.67 s | 6½ | 0.3 | 0 |
| 10 PLC | 167 ms | 6½ | 3 | 0 |
| 1 PLC | 16.7 ms | 5½ | 30 | 0.0002 |
| 0.2 PLC | 3.3 ms | 5½ | 130 | 0.0010 |
| 0.02 PLC | 0.33 ms | 4½ | 600 | 0.0100 |

**Auto zero** measures the internal zero after each reading and subtracts it. It halves the speed. Keep it on for everything except fast series. If you switch it off, take a new zero with **Zero once** when the room changes by 1 °C or more.

### 4.6 Null

Null removes a value that is always there: the resistance of the leads, the small voltage of the contacts, or the current that flows without your part.

1. Prepare the setup exactly as for the measurement, with the leads joined at the place where the part will be.
2. Select the function and the range by hand. A Null belongs to one range.
3. Wait until the last digit is quiet, then press **Null**. The sign **Δ** appears.
4. Connect the part and read.

Press **Null** again to remove it. The most frequent wrong result with this function is a Null from the member before you. Check for the sign **Δ** before you believe a voltage.

## 5 Controls and basic operation

### 5.1 The front panel

| Group | Keys | Remark |
|---|---|---|
| Functions | **DCV**, **ACV**, **DCI**, **ACI**, **Ω2**, **Ω4**, **Freq**, **Diode**, **Temp** | The lamp in the key shows the active function |
| Range | **+**, **-**, **Auto** | The display shows the range at the right |
| Reading | **Run**, **Single**, **Hold**, **Null** | **Hold** freezes a stable value |
| Evaluation | **Stats**, **Limits**, **Trend**, **Scale** | See chapter 6 |
| System | **Config**, **Store**, **Utility**, **Local** | Settings, files, firmware |

The large line shows the reading. The small line below it has a second value, for example the frequency of an AC voltage, or the DC part. Press **2nd** to choose it.

### 5.2 A steady voltage, step by step

1. Estimate the voltage and check it against section 2.1. If you do not know it, assume the highest voltage that the source can give.
2. Plug black into **LO** and red into **HI**. Select **DCV** and a range above the estimate.
3. Connect black to the reference point of the circuit, then red to the point to be measured.
4. Read three values in a row. If they differ by more than a few counts, see section 11.2.
5. Lower the range if the value allows it. Read again.
6. Remove red first, then black.

Write the range beside the value. "5.0132 V" says little; "5.0132 V, 10 V range, 10 PLC" lets another person work out the error.

### 5.3 A current, step by step

1. Switch the circuit off. Open the path at a place where the meter does no harm, normally in the positive line near the supply.
2. Estimate the largest current, including the moment of switch-on. If it can be above 3 A, use the 10 A terminal.
3. Plug red into the current terminal and black into **LO**. Select **DCI** and the range by hand.
4. Connect the source to the red lead and the load to the black lead. Check once more that the load is really in the path.
5. Switch on and read. Compare the voltage at the load with the voltage at the source; the difference is the burden voltage.
6. Switch off, wait for zero, close the path again, and move the red lead back to **HI**.

If the sign is negative, the current flows from black to red. Nothing is damaged.

### 5.4 A resistance, step by step

1. Free the part from every voltage, and lift one end if it sits on a board. Other parts in parallel can only make the reading smaller.
2. For values above 1 kΩ, use **Ω2**. For smaller values, use Null or **Ω4**.
3. Do not touch both ends with your fingers. The skin has between 100 kΩ and some megohms and appears in parallel.
4. For values above 1 MΩ, wait until the reading stops moving. Each 100 pF of cable needs about 1 ms at 10 MΩ, but the insulation of a cable needs seconds.

A reading that depends on the direction of the leads shows that a diode is in the path, or that a voltage remains.

### 5.5 Hold and trend

**Hold** waits until three readings agree within 0.01 % and then freezes the value with a beep. It is useful when you must look at the tips and not at the display. For a noisy source, set the window wider, up to 1 %.

**Trend** draws the last 2 to 60 minutes as a line. Look at it before you accept a value that should be steady. A slope that you did not notice in the numbers is obvious in the picture.

### 5.6 Before you store a setup

**Store**, **Setup** keeps function, range, integration time, Null, limits and scale. It also keeps the value of the Null. A setup with a Null that belongs to other leads is wrong. Set Null to off before you store, and take a new one after each recall.

## 6 Measurement functions

### 6.1 DC voltage in detail

The function takes the mean. A voltage that is 4.9 V half of the time and 5.1 V the other half reads exactly 5.0 V. If the supply has a dip, the meter hides it. For any circuit that behaves strangely, look at the rail with OSC-01 as well, even if DMM-01 shows a perfect value.

**A second DC value in the small line.** Press **2nd**, **AC part** while the meter is in **DCV**. A rail with 5.0003 V DC and 0.180 V AC is not healthy. This check takes three seconds and finds oscillating regulators.

**Small voltages.** Below about 1 mV, two different metals at two different temperatures make a voltage of their own. Copper and tin give a few microvolts for each degree of difference, and copper and steel give more. Use copper leads without a steel clip, let the joints cool after soldering, and keep your fingers away from them. To find the size of the effect, exchange the direction of the current in your circuit. The part of the reading that does not change its sign comes from the contacts.

### 6.2 AC voltage in detail

The value is the true RMS of the AC part. It is right for any shape as long as the frequencies stay inside the band and the peaks are not too high. The ratio of peak to RMS is the crest factor.

| Signal | Crest factor | Extra error, % of reading |
|---|---|---|
| Sine wave | 1.41 | 0 |
| Square wave, equal halves | 1 | 0.05 |
| Triangle | 1.73 | 0.05 |
| Pulses, 10 % of the time | About 3 | 0.2 |
| Pulses, 4 % of the time | About 5 | 0.5 |
| Pulses, 1 % of the time | About 10 | Not suitable; use OSC-01 |

For the total RMS of a voltage with both parts, measure DC and AC and add the squares: the total is the square root of DC² + AC². Section 8.4 has an example. A meter that shows "0.000" in AC on a battery is therefore correct.

Three filters are available. **Slow** goes down to 10 Hz and needs 2.5 seconds for each reading. **Medium** starts at 20 Hz with 0.6 seconds, and **Fast** at 200 Hz with 0.1 seconds. Hum of 60 Hz read with **Fast** is too small and unsteady.

### 6.3 Resistance with two wires

In **Ω2**, the current and the voltmeter use the same two leads. The reading contains the leads and all contacts. For 10 kΩ, 0.2 Ω are 0.002 % and nobody cares. For 10 Ω, they are 2 % and the result is useless without Null. After Null with the leads joined, a rest of about 10 to 30 mΩ stays, because no contact is the same twice.

### 6.4 Resistance with four wires

With four wires, one pair carries the test current and the other pair measures the voltage directly at the part. Almost no current flows in the second pair, so its resistance has no effect. Use this method below about 100 Ω, with long cables, and for every value that must be better than 0.1 Ω.

1. Connect **HI** and **LO** to the outer ends of the part. These two carry the current.
2. Connect **Sense HI** and **Sense LO** to the inner points, between which you want to know the resistance. Sense HI is on the same side as HI.
3. Select **Ω4** and the range.
4. Check the arrangement: move one current clip by a millimetre. The reading must stay. If it moves, a sense lead sits on the clip and not on the part.
5. Take 10 readings with **Stats**, and write down mean and range.

The blue clip pair does steps 1 and 2 with one grip on each side. Each lead may have up to 100 Ω, so thin wires into a chamber or a machine are no problem.

If a sense lead is open, the display shows **M-40**. Without the check behind this code, the voltmeter pair would float and could show a believable number.

What four wires cannot do is create a larger signal. At 1 mA, a resistor of 50 mΩ gives 50 µV. The range part of the error is 4 mΩ, which is 8 % of such a resistor. The arithmetic for such parts and the better way with a larger current are in section 8.1.

| Resistance | Error with **Ω4**, 100 Ω range | Advice |
|---|---|---|
| 100 Ω | ±14 mΩ, 0.014 % | Four wires are ideal |
| 10 Ω | ±5 mΩ, 0.05 % | Good |
| 1 Ω | ±4.1 mΩ, 0.41 % | Enough for most checks |
| 0.1 Ω | ±4 mΩ, 4 % | Use an external current |
| 0.01 Ω | ±4 mΩ, 40 % | Use an external current |

### 6.5 High resistance

Above 10 MΩ, everything around the part is part of the measurement: the insulation of the leads, a fingerprint, damp air. The 100 MΩ range has the additional error of its method and shows at most 120 MΩ. For larger values, measure the current that a known voltage drives, as in section 8.3, or use the guard of SMU-01, described in MAN-SMU-01, chapter 6.

### 6.6 Current

The current functions differ from all others because the meter becomes a part of the circuit. Ask three questions before you choose the range:

1. How much voltage may I take away from the load? Multiply the current by the resistance of the path in section 3.4.
2. What is the largest pulse? The mean can be 5 mA with pulses of 200 mA. The range must hold the pulse, or the reading is too small without any message.
3. Will the current change by more than a factor of ten during the reading? Then one range does not fit both, and you need two measurements.

For more than 3 A, let the leads be short and use the lead pair with the thick cable. At 10 A, the path in the meter alone turns 3 W into heat. Keep such a measurement below 10 minutes at a time, or the shunt warms up and the reading climbs by up to 0.05 %.

A setup that counts as a high-current setup has its own procedure; SOP-05, chapter 1 tells you when this is the case.

For currents above 10 A, use an external shunt and the 100 mV range. The meter then sees only a small voltage, and its fuses play no part.

### 6.7 Diodes and continuity

The diode test shows the forward voltage at 1 mA. Typical values are 0.55 to 0.7 V for silicon, 0.2 to 0.35 V for Schottky parts, and 1.7 to 3 V for light diodes. In the other direction, the display shows **OPEN**. A value of 0.000 V in both directions is a short circuit.

The continuity beep reacts within 10 ms. It is good for finding a wire in a bundle. It is bad for judging a contact, because a joint of 5 Ω also beeps although it would burn at 2 A. For a judgement, read the number.

### 6.8 Frequency and period

The frequency function counts the crossings of zero of the AC part during 0.1, 1 or 10 seconds. It is exact for clean signals. Noise near zero makes additional crossings and a value that is too high.

### 6.9 Temperature with a contact sensor

**Temp** reads the supplied Pt100 with four wires and converts the resistance with a stored curve. At 25 °C, the sensor has 109.73 Ω. One degree changes it by about 0.39 Ω.

| Error source | Size | What helps |
|---|---|---|
| Sensor itself | ±0.3 °C near room temperature | Calibrate at one point, then use **Scale** |
| Meter, 1 kΩ range | ±0.05 °C | Nothing needed |
| Contact to the surface | 1 to 10 °C too low on a warm part | Thermal paste, tape over the tip, cable along the surface |
| Heat from the test current | About 0.02 °C in still air | Nothing needed |

The contact is almost always the largest error. A steel tip that is only pressed against a warm housing shows a value between the housing and the room. SOP-07 describes the way with the thermal camera, which has other errors; two methods that agree are worth more than one with many digits.

Other sensors can be read as a resistance, and **Scale** or your own table converts the value. The meter has no input for thermocouples.

### 6.10 Statistics

**Stats** collects readings and shows the mean, the smallest and largest value, the standard deviation and the number. Three rules make the numbers useful:

- Wait until the value is steady before you start. A drift enters the standard deviation and looks like noise.
- The uncertainty of the mean falls with the square root of the number. From 1 to 100 readings, it becomes ten times smaller. From 100 to 200, hardly anything changes.
- No number of readings removes an error of the range or the reading. A mean of 10,000 readings with a wrong Null is precisely wrong.

### 6.11 Limits and sorting

**Limits** compares each reading with a lower and an upper value. The display turns green or red, and the counter shows passed and failed parts. The LIMIT contact at the rear switches at the same time; section 9.5 has its data.

To sort 40 resistors of 4.7 kΩ ±1 %, set 4.653 and 4.747 kΩ, use the four-wire clip or the tweezers after Null, and choose 1 PLC. The error of the meter is ±0.6 Ω, which is small beside the 47 Ω of the tolerance. Parts that fall within 1 Ω of a limit are undecided. Put them into a third box.

### 6.12 Scale

**Scale** calculates m times the reading plus b and shows a unit of up to four letters. Use it for an external shunt, a divider or a sensor with a voltage output. For a shunt of 10 mΩ, m is 100 and the unit is A. The word **SCALE** stays on the display as long as the function is on. Read it. A forgotten scale from another project has the same effect as a forgotten Null.

## 7 Accuracy and calibration

### 7.1 Conditions for the values in chapter 3

- The warm-up of section 4.2 is complete.
- For full accuracy of DMM-01, the room at the bench has 21 to 25 °C.
- The integration time is 10 PLC or more, with Auto zero on.
- A Null was taken where the table asks for it.
- The last calibration is valid.

Between 5 and 21 °C and between 25 and 40 °C, add one tenth of the stated error for each degree beyond the range. At 30 °C, you are 5 degrees beyond it, so the error becomes 1.5 times as large.

### 7.2 How to calculate the error of a reading

Take the row of the range, multiply the first number by the reading and the second by the range, then add.

| Reading | Range | Part of the reading | Part of the range | Error |
|---|---|---|---|---|
| 5 V | 10 V | 175 µV | 50 µV | ±0.23 mV |
| 5 V | 100 V | 225 µV | 600 µV | ±0.83 mV |
| 1 V | 1 V | 40 µV | 7 µV | ±47 µV |
| 1 V | 10 V | 35 µV | 50 µV | ±85 µV |
| 50 mV | 100 mV | 2.5 µV | 3.5 µV | ±6 µV |
| 50 mV | 10 V | 1.8 µV | 50 µV | ±52 µV |

The last two rows show the price of a wrong range. The reading looks almost the same, and the error is nine times as large.

### 7.3 How many digits to write down

Write the digits that the error allows and no more. For 5 V in the 10 V range, the error of 0.23 mV reaches the fourth digit behind the point. "5.0132 V ±0.0002 V" is honest. The display may show 5.013 247 V, and the last two digits are useful only for differences.

### 7.4 A complete example: is the rail inside its tolerance?

A rail of 3.3 V may deviate by ±1 %, that is, from 3.267 to 3.333 V. The room has 27 °C. The reading in the 10 V range is 3.3298 V.

| Part | Calculation | Size |
|---|---|---|
| Reading | 0.0035 % of 3.3298 V | 0.117 mV |
| Range | 0.0005 % of 10 V | 0.050 mV |
| Temperature | 2 degrees beyond 25 °C, two tenths of 0.167 mV | 0.033 mV |
| Sum | | 0.20 mV |

The rail is at 3.3298 V ±0.0002 V and inside the tolerance with a distance of 3.2 mV. The oscilloscope could not answer this question, because its error is larger than the full tolerance.

### 7.5 Errors that no table contains

| Effect | Size, typical | Seen when |
|---|---|---|
| Load of 10 MΩ on a divider with 500 kΩ of source resistance | -4.8 % | 100 V range or 10 MΩ selected |
| Contact voltage of mixed metals | 1 to 20 µV | Readings below 10 mV |
| Voltage loss in the earth line of the circuit | 1 to 100 mV | LO at the supply and not at the part |
| Hum with less than 1 PLC | Up to the size of the hum | Long open leads |
| Rectified radio signal | Some mV, changes when you move | Transmitter near the bench |

The third row deserves attention. If you connect LO at the terminal of the supply and HI at the chip, your reading contains the voltage lost in the return wire. Put LO at the earth pin of the chip.

### 7.6 Calibration

DMM-01 is calibrated every 12 months. The label at the left side shows the due date. P9, chapter 2 explains the label, and P9, chapter 7 describes what happens when a calibration finds a value out of tolerance. Members do not adjust the meter. The calibration menu is locked.

### 7.7 A check in three minutes

The short start check of SOP-01, chapter 3 belongs to every session. Do this longer one with a warm meter before an important series, or when a result surprises you:

1. Join HI and LO with a short copper wire, select the 100 mV range and wait for 30 seconds. Take a Null and wait again. The reading must stay between -3.5 and +3.5 µV.
2. Measure the check resistor of 100 Ω, CS-2, with four wires in the 100 Ω range. The case with the check standards is at this bench. The meter's share of the error is ±14 mΩ; P9, chapter 5 shows how to add the share of the standard and how to judge the difference.
3. Connect the HI lead to the 3 A terminal in **Ω2**. The value must be below 0.6 Ω. Do the same with the 10 A terminal; it must be below 0.4 Ω. The beep and the sign **LEAD?** are normal during this step. The two values prove that both fuses are intact.

Write the result on the record that P9 names. A failed check is a fault. Report it as P7, chapter 5 describes, and do not correct the result with a factor.

## 8 Worked examples

### 8.1 A resistor of about 50 milliohms

**Task.** A current-sense resistor has the print R050. You want its value to 0.5 % or better.

**Why not Ω4?** Section 6.4 shows an error of 4 mΩ, which is 8 % here. A larger current is needed. Instead of measuring this current separately, you compare two voltages: one at the unknown resistor, one at a known resistor in the same path. The same current flows through both, so it cancels out.

1. With the supply off, connect PSU-01, a reference resistor of 1 Ω (±0.1 %, 5 W) and the unknown resistor in series. Set 0.5 A as the current limit and 2 V as the voltage.
2. Attach the sense points directly at the body of each resistor, not at the clips that carry the current.
3. Switch on and wait 30 seconds. The reference takes 0.25 W and the unknown part 13 mW, so both stay cool.
4. Measure the reference with DCV in the 1 V range.
5. Measure the unknown resistor in the 100 mV range.
6. Switch off, exchange the two supply leads, switch on and repeat both readings. The sign changes.

| Reading | Forward | Reversed | Half of the difference |
|---|---|---|---|
| Reference | 500.12 mV | -500.12 mV | 500.12 mV |
| Unknown | 25.239 mV | -25.233 mV | 25.236 mV |

**Result.** The resistance is 25.236 divided by 500.12, times 1 Ω: 50.46 mΩ. The contacts made 3 µV, which the reversal has removed.

**Error.** The meter adds 0.005 % for the reference and 0.02 % for the small voltage. The tolerance of the reference with 0.1 % is much larger. The sum is about 0.12 %, or ±0.06 mΩ. The tolerance of ±1 % ends at 50.50 mΩ. The reading lies inside, but with its error it reaches beyond this end, so the report says "at the limit", as P9, chapter 6 asks.

### 8.2 The current of a sensor board in work and in sleep

**Task.** A board at 3.3 V sends data for 2 seconds every 10 minutes and sleeps in between. Two cells with 2,400 mAh supply it. How long do they last?

1. Work out the ranges. In work, about 85 mA are expected. The 100 mA range would take 85 mA times 5.2 Ω, which is 0.44 V, and the board would see only 2.86 V. The 1 A range takes 21 mV. Choose it.
2. With the supply off, put the meter into the positive line and switch on. Read during the transmission with 1 PLC.
3. For sleep, use the 100 µA range. It must not carry the 85 mA. Put a short wire with a small switch in parallel with the meter and close the switch.
4. Let the board start, send and fall asleep. Then change the range and open the switch.
5. Read the sleep current with 10 PLC. Close the switch before the next transmission.

| State | Range | Reading | Error | Voltage lost |
|---|---|---|---|---|
| Sending | 1 A | 84.62 mA | ±0.19 mA | 21 mV |
| Sleep | 100 µA | 12.41 µA | ±0.03 µA | 1.2 mV |

**Result.** The mean current is (84.62 mA x 2 s + 0.01241 mA x 598 s) divided by 600 s, which is 0.294 mA. The cells last about 8,150 hours or 340 days on paper.

**What the result teaches.** Sleep takes only 4 % of the charge. It would be a waste of time to improve it. A transmission of 1 second in place of 2 nearly doubles the life of the cells. Their self-discharge and the cold season shorten the calculated time, so promise less.

**Trap.** Without the switch, the board starts through 100 Ω, never reaches its voltage and resets for ever. The meter then shows an overload again and again, and the board looks defective.

### 8.3 A small leakage current

**Task.** A connector must have less than 10 nA of leakage between two contacts at 24 V. You suspect flux from the last repair.

**Method.** The 100 µA range has an error of 25 nA, which is too much. Use the voltmeter as the measuring resistor. With **Input R** at 10 MΩ, each nanoampere makes 10 mV.

1. With PSU-01 off, connect its positive output to the first contact. Connect the second contact to **HI** and the negative output to **LO**. The meter is then on the low side, which keeps hum small.
2. Set **DCV**, 1 V range and **Input R** 10 MΩ. The range can show up to 120 nA.
3. Lay the connector on a clean plastic foil. Do not touch it after cleaning. Do not let the leads lie on each other.
4. Switch 24 V on and measure first without the connector, with the same leads in the same place.
5. Switch off, insert the connector, switch on, wait until the reading is steady, about one minute, and read.

| Object | Reading | Current | Minus the empty setup |
|---|---|---|---|
| Leads only | 3.1 mV | 0.31 nA | - |
| New connector | 8.4 mV | 0.84 nA | 0.53 nA |
| Repaired connector | 912 mV | 91.2 nA | 90.9 nA |
| The same after cleaning with the approved cleaner | 11.6 mV | 1.16 nA | 0.85 nA |

**Result.** The repaired connector fails, and after cleaning it passes. The error of the method is 1 % from the 10 MΩ, plus the input current of up to 0.05 nA.

**Correction for a large leakage.** With 912 mV at the meter, the connector sees only 23.1 V. Its resistance is 23.1 V divided by 91.2 nA, which is 253 MΩ. At the full 24 V, it would leak 95 nA.

**When to change the method.** The highest current is 1.2 µA in the 10 V range with 10 MΩ. If you expect more, take the 100 µA range of the current function. Its error of 25 nA no longer matters at 2 µA or above.

### 8.4 The real power in a heater with a switched supply

**Task.** A driver feeds a heating foil of 10 Ω with 12 V pulses at 100 Hz, on for 30 % of the time. How much power does the foil take?

1. With the driver off, clip HI and LO to the foil. Switch on.
2. Read DCV with 10 PLC: 3.600 V. This is the mean.
3. Read ACV in the 10 V range with the filter **Medium**: 5.499 V.
4. Calculate the total RMS: the square root of 3.600² + 5.499² is 6.573 V.
5. Calculate the power: 6.573² divided by 10 Ω is 4.32 W.

**Check by thinking.** During the pulse, the foil takes 12² divided by 10, which is 14.4 W. For 30 % of the time, the mean is 4.32 W. Both ways agree.

**The usual mistake.** With the mean voltage alone, 3.6² divided by 10 gives 1.30 W. This is less than one third of the truth. A foil that was chosen for 2 W would overheat.

**Limits of the method.** The peak of the AC part is 8.4 V, so its crest factor is 1.5, which section 6.2 allows. At 20 kHz and more, the steep edges contain frequencies above 100 kHz, and the AC value becomes too small.

### 8.5 The temperature of a closed box for 30 minutes

**Task.** A controller sits in a closed box. You want the temperature near its processor during the first 30 minutes and a warning at 60 °C.

1. Before you close the box, tape the tip of the Pt100 to the lid of the processor. The circuit inside must be off and below the limit of section 2.1, because the steel tip is a conductor. Put a thin insulating film between tip and lid, since the lid can be joined to a supply rail.
2. Lead the cable through a gap and connect the four plugs.
3. Select **Temp** and set the range to 1 kΩ. In the 100 Ω range, the value would leave the range at about 51 °C and the log would have a gap at the change.
4. Set 10 PLC, one reading every 10 seconds, and 180 readings.
5. Set **Limits** to an upper value of 60 °C.
6. Start the log, wait for three readings, then switch the controller on.

**Result of a sample run.**

| Time after switch-on | Temperature |
|---|---|
| 0 min | 23.4 °C |
| 5 min | 38.9 °C |
| 10 min | 46.7 °C |
| 20 min | 52.5 °C |
| 30 min | 54.0 °C |

The curve becomes flat, but it is not steady at the end. The distance to the final value was about halved in each 5 minutes. The last step from 20 to 30 minutes was 1.5 °C, and a further rise of about 0.5 °C is likely. The final value is therefore near 54.5 °C at a room temperature of 23.4 °C.

### 8.6 A divider that lies

**Task.** A battery monitor divides 24 V by three with 2 MΩ and 1 MΩ. The software reports 24 V, but the meter shows 7.5 V at the middle and not 8 V. Who is right?

1. Look at the range. The member before you had set 100 V by hand, and the input has 10 MΩ.
2. Calculate the source resistance of the divider: 2 MΩ in parallel with 1 MΩ is 667 kΩ.
3. The meter with 10 MΩ and the 667 kΩ form a second divider: 8 V times 10 divided by 10.667 is 7.50 V. This explains the reading.
4. Set the 10 V range with **Input R** above 10 GΩ. The reading is now 7.999 V.

**Result.** The board is right, and the first reading was right too: the voltage really was 7.5 V as long as the meter was connected. The measurement had changed the circuit.

**Rule of thumb.** With 10 MΩ, the error in percent is about ten times the source resistance in megohms. For 1 kΩ, it is 0.01 %. For 100 kΩ, it is already 1 %.

### 8.7 Where does the voltage go?

**Task.** A supply is set to 5 V. A board with a load of 1.5 A gets only 4.71 V and works badly.

**Idea.** You do not measure resistances with the supply off. You measure, under full load, the voltage along each piece of the path. A good piece has almost none.

1. With the supply off, clip LO and HI to the two ends of the first piece. Switch on, read in the 100 mV or 1 V range, and switch off.
2. Repeat for each piece, in the order of the current.
3. Add all values and compare with the missing voltage.

| Piece of the path | Voltage at 1.5 A | Resistance |
|---|---|---|
| Positive cable | 64 mV | 43 mΩ |
| Plug, positive contact | 139 mV | 93 mΩ |
| Fuse holder on the board | 31 mV | 21 mΩ |
| Return cable and contact | 56 mV | 37 mΩ |
| Sum | 290 mV | 194 mΩ |

The supply gives 5.002 V and the board gets 4.712 V. The difference is 290 mV, so no piece is missing in the list.

**Result.** The plug takes almost half of the loss and turns 0.2 W into heat at one contact. Replace it first. An ohmmeter would have shown "0.1 Ω" for everything and helped nobody.

## 9 Data, remote control and firmware

### 9.1 What the meter can store

| Kind | Format | Content |
|---|---|---|
| Series of readings | CSV | Number, time since the start, value, unit, sign for an overload |
| Screen | PNG | Display with range and all signs such as Δ and SCALE |
| Setup | DMS | All settings; the meter can load it again |
| Statistics | TXT | The numbers of **Stats** with range and integration time |

The internal storage of DMM-01 has 512 MB. The memory for one series holds 1,000,000 readings, and such a series makes a CSV file of about 40 MB. DMM-01 has 8 setup memories. They are few, and everybody uses them, so keep your setups as files with your project.

P8, chapter 5 says when files in an instrument are deleted. Do not use the meter as an archive.

### 9.2 Moving the files

Open **Store**, **Files**, mark what you need, and send it by **Network** into your project folder or by **USB** onto a stick in the front socket. The word **DONE** ends the copy. Then compare the number of lines in the file with the number of readings that you expected, and delete the original in the meter.

P8, chapter 4 has the rule for USB sticks, and P8, chapter 3 the rule for file names.

### 9.3 A log without a computer

1. Select the function and set the range by hand.
2. Press **Trend**, **Log**, and set the interval and the number of readings. The shortest interval is twice the integration time plus 1 ms.
3. Set **Overload** to "mark and continue". With "stop", one spike ends the series.
4. Press **Run**. The display shows the number of the reading and the time that remains.
5. After the end, store the series before you change the function. A change of the function deletes the memory.

| Task | Integration time | Interval | Readings | Duration |
|---|---|---|---|---|
| Warm-up of a reference | 10 PLC | 5 s | 360 | 30 min |
| Voltage of a cell under load | 1 PLC | 1 s | 1,800 | 30 min |
| Contact that opens during bending | 1 PLC | 0.1 s | 600 | 60 s |
| Discharge of a capacitor | 0.2 PLC | 10 ms | 500 | 5 s |

Before you leave a running log, read P5, chapter 5.

### 9.4 Remote control

The meter takes text commands over the lab network. The remote control socket port of DMM-01 is 5026. Each command ends with a line feed.

| Command | Effect |
|---|---|
| `*IDN?` | Gives name and firmware version |
| `CONF:VOLT:DC 10` | DC voltage, 10 V range |
| `VOLT:DC:NPLC 10` | Integration time of 10 PLC |
| `INP:HIZ ON` | Input above 10 GΩ in the ranges up to 10 V |
| `READ?` | Takes one reading and sends it |
| `SAMP:COUN 100` | The next `READ?` sends 100 values |
| `SYST:ERR?` | Sends the last code from section 11.1 |

An overload arrives as the number 9.9E37. A program that calculates a mean without looking for this number produces nonsense. Give each `READ?` a time limit of at least three times the integration time; at 100 PLC with Auto zero, one reading takes more than three seconds.

Write each value to a file at once, so that a crash loses only the last line, and end every program with `SYST:LOC`, which gives the panel back.

### 9.5 Starting from another device, and starting one

Two sockets at the rear connect the meter with other equipment.

- **TRIG IN** starts one reading, or one series, when its two contacts are joined or when a logic signal falls from 5 V to 0 V. A relay contact without voltage is the best source. The chamber ENV-01 has such contacts; see MAN-ENV-01, chapter 6.
- **LIMIT** is an electronic contact that closes when the reading leaves the limits. The LIMIT contact carries up to 30 V DC and 50 mA. This is enough for a signal lamp or a logic input, and too little for a motor or a heater.

With the Pt100, **Limits** and this contact, the meter becomes a simple guard: when the temperature rises above the limit, a second device gets a signal. A program can do the same with `READ?` and its own comparison, and it can also write the time of the event.

> **Warning:** Do not use the LIMIT contact or a program as the only protection against overheating, fire or injury. A sensor that falls off reads a harmless temperature. A dangerous setup needs an independent cut-off and a person who watches it.

### 9.6 Firmware

The approved firmware version of DMM-01 is 5.0.2. Press **Utility**, **About** to see it. If you find another number, tell the duty technician before you measure. SOP-08, chapter 2 says who may change the firmware.

## 10 Care and maintenance

### 10.1 At the end of your work

1. Switch the circuit off, then remove the leads from it: red first, black last.
2. Pull all plugs out of the meter. Look at the two current terminals a second time.
3. Copy and delete your files.
4. Press **Reset**, so that no Null, scale or limit waits for the next member.
5. Press the power button briefly. It must glow amber. Do not cut the power at the rear, because the reference would become cold.
6. Put the leads into the drawer, with the caps on the tips.

### 10.2 Leads

The leads wear out long before the meter does. Pull each one gently near the plug and near the tip while the continuity beep is on. A beep that stops shows a broken wire. A cut, a melted place, or a sleeve that shows a second colour below the first means that the lead is no longer safe. Put it aside, mark it, and ask for a new one; P10, chapter 3 describes this. Do not repair a lead with tape.

Clean the case by the general rule in P7, chapter 4. Do not spray anything into the terminals. A dirty terminal causes microvolts of error and leakage; tell the duty technician.

### 10.3 The fuses of the current terminals

An open fuse is the normal end of a wrong connection. P10, chapter 5 has the general rule about who replaces fuses. For the current terminals of DMM-01, there is an exception:

A Level 2 member may replace the fuse of the current terminals of DMM-01, with the mains cable and all leads removed. Everybody else asks the duty technician. The exception is for these two fuses only. It does not include the mains fuse, and it does not apply to another instrument.

| Terminal | Fuse | Cap at the rear |
|---|---|---|
| 3 A | F 3.15 A, 1000 V | White |
| 10 A | F 11 A, 1000 V | Yellow |

1. Switch the circuit off. Remove all leads from the meter, not only the red one.
2. Press the power button, then remove the mains cable from the meter.
3. Push the cap with the right colour, turn it a quarter to the left and pull it out with the fuse.
4. Compare the new fuse with the table: letter F, current, voltage and length must be the same. Take it from the stock as P10, chapter 2 describes.
5. Insert it, push the cap and turn it to the right until it stops.
6. Connect the mains cable, let the meter start, and do step 3 of the check in section 7.7.
7. Write the change and its reason into the session log, and report the blown fuse as P7, chapter 5 asks.

> **Warning:** Never insert a fuse with a higher current, a lower voltage or another letter, and never a piece of wire or foil. A wrong fuse can burst at a short circuit and injure the person at the meter.

If the new fuse opens at once with a correct connection, stop. The meter has a fault inside. Do not try a third fuse.

### 10.4 The mains fuse

The mains fuse of DMM-01 is T 0.5 A, in the drawer beside the mains socket. Only the general rule in P10, chapter 5 applies to it. A meter that stays completely dark, although the bench has power, probably has an open mains fuse. Report it.

### 10.5 Carrying the meter

Only the persons named in P5, chapter 6 move DMM-01 to another bench. Bring your circuit to bench 3 instead. If you turn the meter or push it aside at its place, use two hands and remove the leads first. A knock can shift the reference by some parts in a million without any visible damage. After a fall, stop using it and report it, even if it still works. After a move with the power removed, the warm-up from cold starts again.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| M-12 | Overload: the value is larger than the range | Use a higher range; at the highest range, disconnect with the circuit off, then section 11.6 |
| M-20 | Storage or reading memory full | Store the series, delete your own old files |
| M-31 | A fuse of a current terminal is open | Switch the circuit off, find the reason, then section 10.3 |
| M-40 | A sense lead is open in **Ω4** or **Temp** | Check both blue plugs and the clips |
| M-88 | Overtemperature inside | Free the slots at the rear, remove the heat source, wait 15 minutes in standby |
| LEAD? | A plug is in a current terminal while another function is active | Stop, switch the circuit off, move the plug |

M-12 in a voltage function with the circuit at a normal level means that the range is too low. M-12 in **Ω2** means an open path or a value above 120 MΩ. It is not an error if you test an insulation.

M-31 comes when you select a current function. It does not come while you measure voltage, so an open fuse can stay unnoticed for weeks. If M-88 returns with free slots, switch off and report the meter as P7, chapter 5 describes.

### 11.2 The reading is not steady

| Behaviour | Likely cause | Test or remedy |
|---|---|---|
| Wanders slowly in one direction | Warm-up, or a part that heats itself | Wait 5 minutes and look at **Trend** |
| Jumps by the same amount in both directions | Hum with a short integration time | Set 10 PLC |
| Drifts between any values | Open lead or open input | Join the tips; the reading must go to zero |
| Changes when somebody walks past | High resistance and static charge | Shorter leads, metal plate under the part joined to LO |
| Changes when you move a plug | Bad contact | Another lead |
| Is steady for minutes, then takes a step | Automatic range | Set the range by hand |

### 11.3 The current function shows zero

1. Is the red plug in the current terminal and not in **HI**?
2. Does the function key **DCI** or **ACI** show its lamp?
3. Is the circuit closed? With the meter in the path and an open fuse, the circuit has no supply.
4. Do step 3 of section 7.7 with the circuit disconnected. An overload there means an open fuse.
5. Is the range far too high? In the 3 A range, a current of 5 µA is lost in the error of 600 µA.

### 11.4 The value is steady and wrong

This is the dangerous case, since nothing warns you. Go through the list in this order; the causes that occur most are at the top.

| Factor or sign | Likely cause |
|---|---|
| Wrong by a fixed amount | A Null of another setup, sign **Δ** |
| Wrong by a fixed factor, or a strange unit | **Scale** is on |
| Resistance too small | Another part in parallel, or your fingers |
| Resistance too large by 0.1 to 0.3 Ω | Leads without Null |
| Voltage too small, only at a high-resistance point | Input at 10 MΩ, see section 8.6 |
| Voltage right at the meter and wrong at the load | Loss in the path, see section 8.7 |
| AC value zero although there is a voltage | It is a DC voltage, or the filter **Fast** at a low frequency |
| AC value too small | Frequency above the band, or very narrow pulses |
| Current too small, load works badly | Burden voltage |

### 11.5 Two instruments disagree

First compare the errors and not the numbers. OSC-01 with 3.41 V and DMM-01 with 3.330 V do not contradict each other. Next compare the place: both must measure between the same two points. Then compare the quantity. The oscilloscope may show the top of a ripple, while the meter shows the mean. If a contradiction remains, connect both at the same time. When one reading changes as the other instrument is connected, you have found a load effect and not a fault.

### 11.6 When to stop

Stop, tag and report DMM-01 as P7, chapter 5 describes if one of these things happens: a cracked terminal, a smell, liquid inside, a failed check from section 7.7, a fuse that opens again without a reason, or a voltage above the limits of chapter 3 at the input. After a voltage that was too high, the meter can still show plausible values. For a smell of burning, smoke, a shock or a burn, SOP-10 comes before everything else.

## 12 Quick reference

### 12.1 Before you touch the circuit

1. Current terminals empty?
2. Signs **Δ** and **SCALE** off?
3. Button white for long enough (section 4.2)?
4. Voltage below the limits of P12 and SOP-02?
5. Range above the largest value?
6. Black first, red second. Afterwards, red first and black last.

### 12.2 Settings for common tasks

| Task | Function | Range | Time | Special point |
|---|---|---|---|---|
| Supply rail | **DCV** | 10 V | 10 PLC | Look at the AC part too |
| High-resistance divider | **DCV** | Up to 10 V | 10 PLC | Input above 10 GΩ |
| Board in sleep | **DCI** | 100 µA | 10 PLC | Bridge the meter for the start |
| Resistor of 4.7 kΩ | **Ω2** | 10 kΩ | 1 PLC | One end free |
| Resistor below 100 Ω | **Ω4** | 100 Ω | 10 PLC | Sense clips inside |
| Resistor below 1 Ω | **DCV** twice | 100 mV and 1 V | 10 PLC | Known resistor in series |
| Leakage below 100 nA | **DCV** | 1 V | 10 PLC | Input at 10 MΩ |
| Transformer output, low voltage | **ACV** | By hand | **Medium** | Clips, circuit off |

### 12.3 Lines for the session log

Write the function, range, integration time and input resistance. Add the Null value if you used one, the room temperature if it is outside 21 to 25 °C, and the load of the circuit during the reading. Give the error from section 7.2 behind the value. The form of a reported result is in P9, chapter 6.
