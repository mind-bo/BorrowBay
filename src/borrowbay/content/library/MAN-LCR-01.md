# MAN-LCR-01 LCR meter manual

Version 1, effective 2026-08-15. This manual applies to the LCR meter LCR-01 at bench 3. The duty technician maintains it. The meter measures the capacitance, inductance and loss of single parts that are free of any voltage.

## 1 About this manual

### 1.1 One measurement, many names

LCR-01 does only one thing. It drives a small sine current through a part, measures voltage and current, and compares their size and their phase. The result is an impedance: two numbers at one frequency. Capacitance, inductance, series resistance, loss factor and quality factor are different ways to write these two numbers.

This is the key to the whole manual. The meter does not know what you have clamped into it. If you ask for a capacitance, it will show the capacitance of a coil, usually with a minus sign. You have to choose the frequency, the level and the model that fit the part, and chapter 6 explains how.

### 1.2 What it is not for

| Task | Better choice |
|---|---|
| Resistance at DC, a fuse, a contact | DMM-01, see MAN-DMM-01, chapter 6 |
| Leakage current of a capacitor | DMM-01, see MAN-DMM-01, chapter 8 |
| Behaviour of a small coil in a radio circuit | VNA-01, see MAN-VNA-01, chapter 6 |
| Saturation of a coil at a large current | A pulse test with OSC-01, see MAN-OSC-01, chapter 6 |
| Capacity of a cell in ampere-hours | ELD-01, see MAN-ELD-01, chapter 6 |

LCR-01 measures parts and not circuits. On a populated board, it sees everything that is connected between the two points.

### 1.3 Symbols

| Symbol | Meaning |
|---|---|
| Z | Impedance, the ratio of voltage to current, in ohms |
| X | The part of Z that stores energy; negative for a capacitor, positive for a coil |
| Cs, Ls, Rs | Values of the series model: an ideal part in line with a resistor |
| Cp, Lp, Rp | Values of the parallel model: an ideal part beside a resistor |
| ESR | Equivalent series resistance, another name for Rs of a capacitor |
| D | Loss factor, Rs divided by the size of X; small is good |
| Q | Quality factor, 1 divided by D; large is good |
| DUT | The part that you measure |

### 1.4 Companion documents

P12, chapter 7 deals with stored energy in general, and SOP-03 with parts that a static discharge can destroy. P9 explains labels, check measurements and the statement of a result. SOP-01 frames each session.

## 2 Safety

### 2.1 A charged capacitor is the main danger

The meter itself is harmless: its test signal has at most 2 V RMS. The capacitors that you bring to it are not. A capacitor from a power supply can hold its charge for days, and it can recover a part of its voltage after a short discharge.

> **Warning:** Discharge a capacitor to below 1 V before you connect it to LCR-01. This limit is for this meter and is stricter than the general rule in P12, chapter 7. Measure the voltage with DMM-01 immediately before you connect the part.

Two reasons stand behind the strict limit. The general rule protects people, but the input of this meter resolves microvolts and needs more care. In addition, a remaining charge falsifies the result long before it damages anything.

### 2.2 How to discharge

Make the circuit free of voltage and discharge the capacitor in it, by the method and with the conditions of P12, chapter 7. Above the lab limit for live work, this is not a task for an untrained person. After that, treat the removed part as follows:

1. Hold the part by its body. Clip a resistor of 1 kΩ, 5 W across its two ends and wait. Do not use a screwdriver or a bare wire: the current is enormous, it damages the foil inside and throws sparks.
2. For this discharge, wait for at least five time constants. One time constant in seconds is the capacitance in microfarads divided by 1,000 for this resistor. For 1,000 µF, wait 5 seconds or more.
3. Measure the voltage with DMM-01.
4. Leave the resistor connected for another minute if the part is an electrolytic above 100 µF. Then measure again. The voltage must stay below 1 V.
5. Take the resistor off and connect the part to the meter without delay.

The recovery in step 4 is called dielectric absorption. An electrolytic that was at 50 V for a long time can climb back to 2 or 3 V within some minutes, although it showed 0 V before.

### 2.3 What the protection of the meter covers

A protection circuit absorbs a mistake with a charged part up to an energy of 0.5 J and a voltage of 200 V. The energy is half of the capacitance times the square of the voltage.

| Capacitance | Voltage at which the energy is 0.5 J |
|---|---|
| 10,000 µF | 10 V |
| 1,000 µF | 32 V |
| 100 µF | 100 V |
| 10 µF | 316 V, so the limit of 200 V comes first |

These numbers are the edge of damage and not permitted values. After such a mistake, follow section 11.1. The rule of 1 V applies to every capacitor, also to a small one.

### 2.4 Bias voltage

The meter can add a DC voltage of up to 40 V to the test signal. During this time, the part is charged, and the clips carry the voltage.

> **Warning:** Do not touch the clips or remove the part while the display shows L-17. Switch the bias off and wait until the code disappears. Connect a polarised capacitor with its plus end at the terminals marked H, or it can heat up and burst.

L-17 stays on the display after you press **Bias off** until the voltage at the part is below 1 V. The meter discharges the part through 1 kΩ inside. For 1,000 µF at 40 V, this takes about 4 seconds.

Wear safety glasses when you bias an electrolytic above 100 µF. A part with reversed polarity or too much voltage can open at its vent within seconds.

### 2.5 Transformers

A transformer multiplies the test voltage. If you connect the winding with few turns, a winding with 50 times as many turns gives up to 100 V at its open ends, from a test signal of only 2 V. For a transformer, always connect the winding with the larger number of turns to the meter. The only exception is the second direction in section 6.9. If you do not know which winding of a transformer is the larger one, set a level of 50 mV and keep your hands off the free ends. Section 8.5 shows a full example.

### 2.6 Who may use the meter

This manual names no higher level, so the general rule in P6, chapter 3 applies.

## 3 Limits and specifications

### 3.1 General data

| Property | Value |
|---|---|
| Highest frequency | 300 kHz |
| Lowest frequency | 20 Hz |
| Test level | 10 mV to 2 V RMS, open circuit |
| Source resistance | 100 Ω |
| Highest test current | 20 mA RMS |
| Highest DC voltage at the terminals | 40 V, only from the built-in bias |
| Energy that the input survives | 0.5 J, at 200 V or less |
| Best accuracy | ±0.05 %, under the conditions of section 3.3 |
| Front connector | A set of four BNC: H current, H potential, L potential, L current |
| Maximum power consumption | 40 W |
| Mass | 3.1 kg |
| Ambient conditions | 5 to 40 °C, below 75 % relative humidity |

Never connect a voltage from another source to the terminals, not even one below 40 V. The value describes the bias of the meter itself.

The range of frequencies ends far below the radio range. A coil with its own resonance at 100 MHz, or a chip capacitor in an antenna circuit, cannot be judged here in its working state. At 300 kHz you still get the right low-frequency value of the part. For its behaviour above, use VNA-01.

### 3.2 Range of values

| Quantity | Useful range | Remark |
|---|---|---|
| Impedance | 10 mΩ to 10 MΩ | At one frequency, never all of it with the best accuracy |
| Capacitance | 0.5 pF to 100 mF | Small values at high frequency, large values at low frequency |
| Inductance | 0.1 µH to 1,000 H | As above, the other way round |
| Loss factor D | 0.0005 to 10 | Smaller values are lost in the error |

### 3.3 Accuracy by impedance and frequency

The accuracy depends on two things: how large the impedance of your part is, and at which frequency you ask. The table gives the error of Z in percent, for 1 V, speed **Medium** or **Slow**, no cable, a warm meter and a fresh correction.

| Frequency | 1 to 10 Ω | 10 to 100 Ω | 100 Ω to 100 kΩ | 100 kΩ to 1 MΩ | 1 to 10 MΩ |
|---|---|---|---|---|---|
| 20 to 100 Hz | 0.60 | 0.20 | 0.10 | 0.25 | 1.0 |
| Above 100 Hz to 10 kHz | 0.40 | 0.10 | 0.05 | 0.12 | 0.60 |
| Above 10 kHz to 100 kHz | 0.60 | 0.15 | 0.10 | 0.40 | 3.0 |
| Above 100 kHz to 300 kHz | 1.5 | 0.40 | 0.30 | 1.5 | Not specified |

From 0.1 to 1 Ω, the error is ±3 %, and below 0.1 Ω it is ±2 mΩ. The middle column is the comfortable one. Section 6.3 shows how to move your part into it by a better choice of the frequency.

### 3.4 Factors that make the error larger

| Condition | Effect on the value of section 3.3 |
|---|---|
| Level 100 mV to below 1 V | Multiply by 1.5 |
| Level 50 mV to below 100 mV | Multiply by 2 |
| Level 10 mV to below 50 mV | Multiply by 4 |
| Level above 1 V | Multiply by 1.2 |
| Speed **Fast** | Multiply by 2 |
| Cable of 1 m | Add 0.02 % up to 100 kHz, 0.10 % above |
| Cable of 2 m | Add 0.05 % up to 100 kHz, 0.30 % above |
| Room at 5 to 18 °C or 25 to 40 °C | Multiply the error by 2 |

The level in this table is the level that you set. The voltage that arrives at the part is smaller, and section 6.4 explains why.

### 3.5 Bias

The bias goes from 0 to 40 V in steps of 10 mV, with an error of ±(0.5 % + 20 mV). The current is limited to 50 mA. A capacitor of 1,000 µF therefore needs 0.8 seconds to reach 40 V. The meter waits for this before it shows a value.

### 3.6 Fixtures of bench 3

| Fixture | Cable setting | Suitable for | Weak point |
|---|---|---|---|
| Box with two spring contacts | 0 m | Parts with wire legs | Contact pressure falls with thick legs |
| Chip holder with a slide | 0 m | Chip parts from 1 to 6 mm | The slide must be at the same place in open correction |
| Tweezers | 1 m | Fast sorting of chip parts | Your hand changes the stray capacitance |
| Four-wire clips, red and black | 1 m | Large coils, electrolytics with screws | Magnetic coupling between the cables |
| Extension with four plugs | 2 m | Sensors and parts at a distance | Larger error above 100 kHz |

Cables are possible only with a length of 0, 1 or 2 m. The meter corrects the phase of these three lengths. Another length gives errors that grow with the frequency, and no correction removes them completely.

## 4 Setting up

### 4.1 At the bench

Keep 10 cm free behind the instrument. Put it at least 30 cm away from mains transformers, soldering stations and large supplies, because their magnetic fields induce hum in coils that you measure. The table under the fixture should not be made of metal. A steel plate below an open coil changes its inductance by several percent.

### 4.2 Switching on

LCR-01 has no standby. It starts cold in each session, so begin with it and prepare the rest while it warms up.

1. Remove all parts from the fixture.
2. Press the switch at the lower right. The self-test of LCR-01 takes 18 seconds and compares the four measuring paths with internal resistors.
3. Look at the lower line. A code from section 11.1 may appear. L-23 is normal at this point, because no correction exists yet.
4. Press **Default**: 1 kHz, 1 V, speed **Medium**, automatic model, bias off, cable 0 m.

The warm-up time of LCR-01 from cold is 30 minutes. This time applies to LCR-01 in place of the general one in P9, chapter 4. Before it ends, the phase drifts, and small loss factors are wrong first.

What you can do meanwhile: discharge and sort the parts, look up the test conditions in their data sheets, connect the fixture and prepare the table for the results. A rough measurement is possible after 5 minutes with twice the error of chapter 3. A correction made during the warm-up is worthless afterwards.

### 4.3 Connecting a fixture

The four BNC sockets belong together. The two outer ones carry the current, the two inner ones measure the voltage. The shells are the guard of the meter and are joined to earth.

1. Push the fixture onto all four sockets at once and close the two levers. For cables, connect the plugs by their labels: Hc, Hp, Lp, Lc.
2. Set **Setup**, **Cable** to 0, 1 or 2 m.
3. Move the cables to the position that they will keep during the measurement.
4. Fix them with tape or a weight. A cable that moves changes the correction.

The part must not be connected to earth at any point. If you measure a sensor inside a metal housing, disconnect the housing or join it to the guard and to neither of the two ends.

### 4.4 Open and short correction

A fixture has a stray capacitance of 0.5 to 5 pF between its contacts and a resistance of 5 to 20 mΩ in them. Its leads also have 10 to 50 nH. The correction measures these values and removes them from each result.

1. Wait until the warm-up is complete.
2. **Open:** Leave the contacts empty, at the distance that the part will have. Press **Correct**, **Open**, and take your hands away.
3. **Short:** Close the contacts with the supplied shorting bar. Do not use a piece of wire, which has an inductance of its own. Press **Correct**, **Short**.
4. Choose **All** for the full range of frequencies, which takes 90 seconds for each step, or **Spot** for the current frequency only, which takes 5 seconds.
5. Read the check line. The rest must be below 0.02 pF after the open step for a fixture without cable and below 0.05 pF with a cable. After the short step, it must be below 2 mΩ.

When you need a new correction:

| Event | New correction? |
|---|---|
| Another fixture or cable length | Yes, both steps |
| The room temperature changed by more than 4 °C since the last one | Yes, both steps |
| Slide or clips moved to another distance | Open step |
| Another frequency after **Spot** | Yes, both steps |
| Another level or speed | No |
| Meter switched off and on | Yes, both steps of the correction |

L-23 appears when a correction is missing or does not belong to the current setup. A value under L-23 is only a first look.

### 4.5 Contact quality

The potential lines remove the resistance of the contacts from the result. They cannot help if a contact is open or changes. Scrape oxide from old wire legs with a plastic eraser, and wipe off flux. Press **Contact** once: the meter shows the resistance of the four contacts. Values below 1 Ω are good. At 10 Ω and more, the result of a low impedance becomes wrong, although nothing looks strange.

### 4.6 Parts that react to static electricity

Most capacitors and coils do not mind a static discharge. Sensors with a built-in transistor, thin-film parts and microphones do. Handle them by SOP-03, chapter 5, and set the level to 50 mV or less for the first measurement.

## 5 Controls and basic operation

### 5.1 Panel and display

| Element | Function |
|---|---|
| Two large lines | Main value and second value, for example Cs and D |
| Lower line | Frequency, level, bias, speed, model, codes |
| **Freq**, **Level**, **Speed** | Direct keys with preset steps; hold a key to enter a number |
| **Model** | Series, parallel or automatic, and the pair of values |
| **Correct** | Open, short, contact check |
| **Bias on**, **Bias off** | Separate keys; **Bias on** needs a press of one second |
| **Sweep**, **Bins**, **Monitor** | Functions of chapter 6 |
| **Store**, **System** | Files, network, firmware |

**Monitor** replaces the lower line with the voltage and the current that really exist at the part. It is the most useful key that nobody uses.

### 5.2 The first measurement of a known part

1. Read the value on the part and find its test conditions. Without a data sheet, use the table in section 6.3.
2. Discharge it if it can store a charge (section 2.2).
3. Set frequency, level and model.
4. Do the open and short correction if one is missing.
5. Insert the part up to its body. Legs of 10 mm on both sides add about 15 nH and some milliohms.
6. Take your hand away and wait until the third digit is steady.
7. Write down both values, the frequency, the level and the model.

### 5.3 The first measurement of an unknown part

Begin at 1 kHz and 100 mV with the display set to **Z** and **phase**. The phase tells you what the part is.

| Phase at 1 kHz | Probably | Next step |
|---|---|---|
| -90 to -80° | Capacitor | Cs or Cp, and D |
| -80 to -20° | Capacitor with large loss, or with a resistor | Compare 100 Hz and 10 kHz |
| -20 to +20° | Resistor, fuse, a coil at too low a frequency | Raise the frequency to 100 kHz |
| +20 to +80° | Coil with a large wire resistance | Raise the frequency |
| +80 to +90° | Good coil | Ls and Q |

Then measure at a second frequency ten times higher. For an ideal capacitor, Z falls to one tenth. For an ideal coil, it becomes ten times larger. Any other behaviour shows a loss, a core or a resonance.

### 5.4 Speed

| Speed | Time at 1 kHz and above | Time at 20 Hz | Use |
|---|---|---|---|
| **Fast** | 25 ms | 0.1 s | Sorting |
| **Medium** | 120 ms | 0.4 s | Normal work |
| **Slow** | 0.6 s | 2 s | Small D, high impedance |

**Average** takes the mean of 2 to 64 results. Averaging removes noise and leaves all errors of the setup as they are.

### 5.5 Range hold

The meter chooses its internal range by itself. For a series of equal parts, press **Range hold** after the first one. The next parts are measured faster and with the same range, so small differences between them are real. If a part of another size follows, L-30 appears. Release the hold.

### 5.6 Relative values

**Delta** shows the difference from a stored value in units or in percent. Store a good part as the reference, then compare the others with it. The differences are more exact than the absolute values, since the error of the meter is nearly the same for all of them. For two capacitors of 10 nF, a difference of 0.01 % is still visible, although the absolute error is 0.05 %.

## 6 Measurement functions

### 6.1 Choosing the pair of values

| Pair | Use it for |
|---|---|
| Cs and D | Capacitors in general |
| Cs and ESR | Electrolytics, filter capacitors |
| Cp and D | Small ceramics, cables |
| Ls and Q | Coils and chokes |
| Ls and Rs | Coils when the loss in ohms is needed |
| Z and phase | Unknown parts, loudspeakers, piezo parts |
| R and X | Input for a simulation |

All pairs come from the same measurement. You can change the pair after the measurement, and the meter calculates it again without touching the part.

### 6.2 Series or parallel model

A real capacitor has a resistance in line with it, and also a leakage beside it. The meter has only two numbers and can describe only one of them. The two models give different capacitances: Cp is Cs divided by (1 + D²).

| D | Difference between Cs and Cp |
|---|---|
| 0.01 | 0.01 % |
| 0.1 | 1 % |
| 0.3 | 8 % |
| 1 | 50 % |

With a small D, the choice does not matter. With a large D, follow the size of the impedance. In a low impedance, the resistance in line dominates, so take the series model. In a high impedance, the leakage beside the part dominates, so take the parallel model. The automatic setting changes at 1 kΩ: series below, parallel above. Write the model into the result, because a data sheet for electrolytics nearly always means Cs.

### 6.3 Choosing the frequency

The first rule is the data sheet. A manufacturer promises a value at one frequency, and only this frequency can show if the promise is kept. Without a data sheet, start here:

| Part | Frequency | Reason |
|---|---|---|
| Capacitor below 100 pF | 100 or 300 kHz | Otherwise the impedance is in the megohms |
| 100 pF to 10 nF | 10 kHz | Middle column of the table in section 3.3 |
| 10 nF to 10 µF | 1 kHz | As above |
| Above 10 µF | 120 Hz | The value of most data sheets |
| Coil below 10 µH | 100 or 300 kHz | Otherwise the wire resistance hides the coil |
| 10 µH to 1 mH | 10 or 100 kHz | Close to the use in a converter |
| 1 to 100 mH | 1 kHz | Below the resonance of the winding |
| Above 100 mH | 120 Hz | As above |

The second rule is the impedance. This table shows the size of the impedance of ideal parts. Find your part and look for a value between 100 Ω and 100 kΩ.

| Part | 100 Hz | 1 kHz | 10 kHz | 100 kHz |
|---|---|---|---|---|
| 100 pF | 15.9 MΩ | 1.59 MΩ | 159 kΩ | 15.9 kΩ |
| 10 nF | 159 kΩ | 15.9 kΩ | 1.59 kΩ | 159 Ω |
| 1 µF | 1.59 kΩ | 159 Ω | 15.9 Ω | 1.59 Ω |
| 100 µF | 15.9 Ω | 1.59 Ω | 0.16 Ω | ESR dominates |
| 10 µH | 6.3 mΩ | 63 mΩ | 0.63 Ω | 6.3 Ω |
| 1 mH | 0.63 Ω | 6.3 Ω | 63 Ω | 628 Ω |
| 100 mH | 63 Ω | 628 Ω | 6.28 kΩ | 62.8 kΩ |

A coil of 10 µH at 100 Hz has only 6 mΩ of reactance, but its wire may have 50 mΩ. The meter then measures the wire, and the inductance on the display is a guess.

### 6.4 Level, and what reaches the part

The source has 100 Ω. Together with the part it forms a divider, so the part gets the set level only if its impedance is far above 100 Ω.

**Example.** A ceramic capacitor of 10 µF has 15.9 Ω at 1 kHz. With a level of 1 V, only 0.16 V reach it. Ceramics of the common high-value kinds change their capacitance with the AC voltage. At 0.16 V the part reads perhaps 15 % less than at its specified voltage, and a good part looks bad.

There are two remedies:

- **Lower frequency.** At 120 Hz, the same capacitor has 133 Ω and gets 0.8 V of the 1 V. Most data sheets for more than 10 µF ask for 120 Hz and 0.5 V, exactly for this reason.
- **Level hold.** Press **Level**, **Hold**. The meter then raises its source until the part really has the set voltage. It can do this up to the 20 mA of section 3.1. With 15.9 Ω, the limit is 0.32 V. If the target is not possible, the level blinks.

For coils with a core, the current matters and not the voltage. Use **Monitor** to see it, and compare coils at the same current.

| Kind of part | Level to start with |
|---|---|
| Film, mica and stable ceramic | 1 V |
| High-value ceramic | Value of the data sheet, often 0.5 or 1 V, with **Hold** |
| Electrolytic | 0.5 to 1 V |
| Air coil | 1 V |
| Coil with a core | Level that gives the current of the data sheet, often 1 to 10 mA |
| Sensor, semiconductor junction | 10 to 50 mV |

### 6.5 Bias

A bias shows how a capacitor behaves in its circuit. High-value ceramics lose a large part of their capacitance under a DC voltage. Junctions become smaller with a reverse voltage. Electrolytics should not see a reversed voltage from the test signal, and a bias of 2 V prevents this.

1. Check the rated voltage of the part and stay at or below it.
2. Connect the plus end to the side marked H.
3. Set the voltage under **Bias**, **Value** while the bias is off.
4. Hold **Bias on** for one second. L-17 appears and stays.
5. Wait until the value is steady. Some ceramics need a minute, because their material settles slowly.
6. Press **Bias off**, wait until L-17 disappears, and only then remove the part.

> **Warning:** Do not use the bias with a coil or a transformer. The winding is a short circuit for DC, and its stored energy makes a voltage spike when you open the contact. The bias is for capacitors and reverse-biased junctions only.

### 6.6 Sweep

**Sweep** repeats the measurement at up to 201 points of frequency, level or bias and draws a curve. A sweep of frequency with logarithmic steps is the fastest way to understand a part. A straight line that falls by a factor of ten for each decade is a capacitor. A minimum is the point where its inductance takes over. A maximum in a coil is its own resonance.

The duration is the number of points times the time of section 5.4. At 101 points and **Medium**, plan about 15 seconds above 1 kHz and up to 40 seconds if the sweep begins at 20 Hz. For a sweep, the correction must be of the kind **All**.

Look at each curve near 120 Hz and 60 Hz. A small spike there is hum that the part picked up. Leave these two frequencies out, or use a shielded place.

### 6.7 Sorting with bins

**Bins** puts each part into one of up to nine classes. You give the limits as a tolerance around a nominal value, and a separate limit for D. The display shows the number of the bin in large figures, and a short beep reports a good part.

1. Measure one part by hand with **Slow**. This is the reference for the setup.
2. Set the nominal value and the classes, for example ±1 %, ±2 % and ±5 %.
3. Set **Fast**, **Range hold** and the trigger to **Contact**. The meter then starts by itself when it feels a part.
4. Sort the parts. After every 50 parts, measure the reference again.
5. If the reference moved by more than 0.1 %, make a new correction and repeat the last 50 parts.

**Fast** has twice the error. For the class of ±1 %, an error of 0.1 % is still fine. For classes of ±0.1 %, sort with **Slow** and accept the time.

### 6.8 Resistance at low frequency

At 20 or 100 Hz, Rs of a resistor is close to the DC value. The meter is not a replacement for DMM-01, whose error is smaller. It is useful to find out if a wire-wound resistor has too much inductance for a current sensor. For a part of 0.1 Ω with 20 nH, the reactance at 100 kHz is 13 mΩ, and the impedance is only 1 % higher. At 1 MHz it would be 0.13 Ω, more than the resistance itself.

### 6.9 Mutual values of two coils

Two windings on one core can be described with four measurements: the first winding with the second one open and shorted, and the same in the other direction. A second way uses the windings in line. Connect them once so that their fields add, and once so that they oppose. The mutual inductance is one quarter of the difference between the two results.

Example: the sum gives 412 µH, the opposed connection 88 µH. The mutual inductance is 324 µH divided by 4, which is 81 µH. Section 2.5 applies here too, because a winding with open ends can carry more voltage than the source. For the direction with the smaller winding at the meter, set 50 mV, insulate the ends of the open winding and keep your hands off them.

### 6.10 What the second value tells you

The main value gets all the attention, but the second one finds more faults. A capacitor whose capacitance is still right can have ten times its normal loss.

| Kind of part, healthy | Typical D or Q | Suspicious |
|---|---|---|
| Film capacitor, 1 kHz | D below 0.001 to 0.01 | D above 0.02 |
| Stable small ceramic, 1 kHz | D below 0.001 | D above 0.005 |
| High-value ceramic, 1 kHz | D 0.01 to 0.025 | D above 0.05 |
| Aluminium electrolytic, 120 Hz | D 0.05 to 0.2 | D above 0.35 |
| Power choke with ferrite, 100 kHz | Q 20 to 80 | Q below 10 |
| Any coil with a shorted turn | - | Ls and Q both far too small |

A coil with one shorted turn has almost the same DC resistance as a good one. An ohmmeter misses the fault, and LCR-01 finds it in seconds, provided that you have a good part to compare.

## 7 Accuracy and calibration

### 7.1 Conditions

The values of section 3.3 apply with a complete warm-up, a fresh correction and a room at 18 to 25 °C. For the wider range from 5 to 40 °C, use the factor in section 3.4. The part has a temperature too. High-value ceramics change by several percent between 20 and 30 °C, and a part that you held in your fingers for a minute is close to 30 °C. Use plastic tweezers and give it two minutes to cool.

### 7.2 From the table to the error of your result

1. Read Z from the display, or calculate it from the value and the frequency.
2. Take the percentage from section 3.3.
3. Multiply by all factors of section 3.4 that apply, then add the part for the cable.
4. For a capacitor or a coil with D below 0.1, this percentage is also the error of C or L.
5. The error of D is the percentage divided by 100. It is an absolute number, not a fraction of D.
6. The error of the series resistance is the percentage of the reactance X, not of the resistance.

Points 5 and 6 surprise many members. They mean that a very good part cannot be measured well.

### 7.3 Example: a film capacitor of 10 nF

At 1 kHz and 1 V, the reading is Cp = 9.962 nF and D = 0.0008. The impedance is 16.0 kΩ, so the middle column applies with 0.05 %.

| Quantity | Error | Result |
|---|---|---|
| Capacitance | 0.05 % of 9.962 nF is 0.005 nF | 9.962 nF ±0.005 nF |
| Loss factor | 0.05 divided by 100 is 0.0005 | 0.0008 ±0.0005 |

The capacitance is excellent. The loss factor says only "smaller than 0.0013". Do not write that this part is better than another one with 0.0010; the meter cannot see the difference in absolute terms. With **Delta** and the same setup, a comparison of the two parts is possible.

### 7.4 Example: the same capacitor under worse conditions

You use the tweezers with 1 m of cable, a level of 100 mV and **Fast**, and the room has 27 °C. The factors are 1.5 for the level, 2 for the speed and 2 for the temperature. The error becomes 0.05 % x 6 = 0.30 %, plus 0.02 % for the cable, 0.32 % in total. It is now ±0.032 nF. For sorting to ±5 %, this is still enough. For a precise filter, it is not.

### 7.5 Limits of the correction

The correction removes what is constant. It cannot remove what changes between the correction and the measurement: the position of the slide, the pressure of a clip, your hand near the tweezers. Repeat a critical measurement three times and remove the part each time. The spread of the three values is the honest error of your handling. It is often larger than the error of the meter, above all below 10 pF and below 0.1 Ω.

### 7.6 Calibration

LCR-01 is calibrated every 12 months. The due date is on the label beside the fixture levers. For the meaning of the label, see P9, chapter 2. If the date has passed, relative measurements do not become allowed by themselves; the same chapter tells you what is possible.

### 7.7 Check with a known part

The case with the check standards at bench 3 holds a capacitor of 100 nF, CS-4, and an inductor of 1 mH, CS-5. Their present values are in the lid of the case.

1. Finish the warm-up and make the correction.
2. Discharge the capacitor and measure it at 1 kHz and 1 V. The meter's share of the error is ±0.05 %.
3. Measure the coil at 10 kHz and 1 V. Its impedance is 63 Ω, and the meter's share of the error is ±0.10 %.
4. Combine this share with that of the standard, judge the difference and fill in the record, all as P9, chapter 5 describes.

If a check fails, first repeat the correction and clean the contacts. A second failure is a fault; report it by P7, chapter 5.

## 8 Worked examples

### 8.1 Is this electrolytic still good?

**Task.** A power supply has more ripple than before. You removed its output capacitor: 470 µF, 25 V, tolerance ±20 %.

1. Make the correction **All** with empty and then with shorted contacts, as section 4.4 describes.
2. Discharge the part as in section 2.2. The voltage after a minute is 0.3 V.
3. Insert it at once with plus at H. Set 120 Hz, 1 V, model Cs and ESR, bias 2 V.
4. Read, then change only the frequency to 100 kHz and read again.
5. Switch the bias off and wait for the end of L-17.

| Frequency | Cs | D | ESR |
|---|---|---|---|
| 120 Hz | 438 µF | 0.082 | 0.25 Ω |
| 100 kHz | Negative value | - | 0.061 Ω |

**Reading the result.** The limits for the capacitance are 376 and 564 µF, so 438 µF pass. The reactance at 120 Hz is 3.03 Ω. D times this value is 0.25 Ω, which confirms the ESR.

The negative value at 100 kHz is no fault. The legs and the foil have about 15 nH. Above roughly 60 kHz, this inductance is stronger than the capacitance, and the part acts as a coil. Only the ESR is useful there.

**Error.** At 3 Ω, the table gives 0.40 %, so the capacitance is right to ±1.8 µF. The ESR at 120 Hz is uncertain by 0.4 % of 3.03 Ω, which is ±0.012 Ω. At 100 kHz, the impedance is below 0.1 Ω, and the error is ±2 mΩ.

**Decision.** A new part of the same type shows 0.058 Ω at 100 kHz. The capacitor is healthy, and the ripple has another cause. Without the comparison with a new part, 0.061 Ω would have said nothing.

### 8.2 A power choke of 100 µH

**Task.** A choke for a converter should have 100 µH ±20 % at 100 kHz. You also want to know its losses.

1. Use the box fixture and make the correction **All**.
2. Set 100 kHz, 1 V, model Ls and Q. Lay the choke 5 cm away from metal.
3. Read 97.4 µH and Q = 48.
4. Press **Monitor**: the current is 8.5 mA and the voltage at the part 0.52 V.
5. Repeat at 100 mV to see the effect of the core.

**Reading the result.** The reactance is 61.2 Ω. Divided by Q, this gives Rs = 1.28 Ω. The DC resistance, measured with DMM-01, is only 0.11 Ω. The difference of 1.17 Ω comes from the core and from the skin of the wire. A calculation of the converter with the DC resistance alone would forget most of the losses at this frequency.

**Error.** The column for 10 to 100 Ω gives 0.15 %. The inductance is 97.4 µH ±0.15 µH. The error of D is 0.0015 with D = 0.0208, so Q lies between 45 and 52. Do not write "Q = 48.3".

**Effect of the level.** At 100 mV, the meter shows 95.1 µH. The core has a lower permeability at a small field. The difference of 2.4 % is real and no fault of the meter. State the current with the result.

**What the measurement does not show.** In the converter, the choke carries 2 A of direct current. Its inductance then can be much smaller. LCR-01 cannot supply this current.

### 8.3 The timing capacitor of a reset circuit

**Task.** A board releases its reset line about 40 ms too early. A capacitor of 1 µF charges from 3.3 V through 100 kΩ, and the reset ends when it reaches half of the supply. You suspect the capacitor, a high-value ceramic in a chip case.

**Expectation.** The delay is 0.693 x 100 kΩ x 1 µF, which is 69 ms.

1. Switch the board off, let it discharge, and check with DMM-01. Remove the capacitor with two soldering irons and without force. Let it cool for some minutes.
2. Use the chip holder. Set 1 kHz, 1 V with **Hold**, model Cs and D. At 1 µF, the impedance is 159 Ω and the level can be held.
3. Measure without bias, then with 1.65 V and with 3.3 V.
4. Do the same with a new part from the stock.

| Bias | Removed part | New part |
|---|---|---|
| 0 V | 0.431 µF, D = 0.031 | 0.982 µF, D = 0.019 |
| 1.65 V | 0.428 µF | 0.971 µF |
| 3.3 V | 0.419 µF | 0.948 µF |

**Result.** With 0.43 µF, the delay is 0.693 x 100 kΩ x 0.43 µF, about 30 ms. This is 39 ms shorter than planned and explains the fault. The bias is not the reason, since it takes only 3 % of the new part. The removed part has lost more than half of its layers, probably through a crack after the board was bent.

**Check.** The error of the meter is 0.05 % and plays no role here. The heat of the soldering iron does. High-value ceramics gain some percent when they are heated and lose them again over days. Compare both parts after the same treatment: heat the new part once with the iron too.

### 8.4 A ceramic capacitor of 15 pF

**Task.** An oscillator runs 200 parts in a million too fast. The two load capacitors should have 15 pF ±5 %.

**Problem.** The stray capacitance of the fixture is a few picofarads, a large fraction of the part.

1. Choose the frequency. At 10 kHz, 15 pF have about 1 MΩ and an error of 0.60 %. At 300 kHz, they have 35 kΩ and an error of 0.30 %. Take 300 kHz.
2. Use the chip holder, not the tweezers. Set the slide with the part in place, take the part out, and do not move the slide.
3. Make the open correction in this position with **Spot**, then the short correction with the bar.
4. Set **Slow**, **Average** 16, model Cp and D. Insert the part with plastic tweezers.
5. Remove and insert it three times.

| Attempt | Cp |
|---|---|
| Without correction | 17.93 pF |
| 1 | 15.21 pF |
| 2 | 15.23 pF |
| 3 | 15.20 pF |

**Result.** The mean is 15.21 pF. The error is 0.30 % or 0.046 pF from the table, 0.02 pF from the rest of the open correction, and about 0.02 pF from handling. Together this is ±0.09 pF. The part is inside 14.25 to 15.75 pF.

**Lesson.** Without the open correction, the part would have failed the test by a wide margin. The capacitor is good, and the search moves on to the traces of the board, which are part of the load as well.

### 8.5 Leakage inductance of a small transformer

**Task.** A signal transformer has 200 turns and 20 turns. You need its main inductance and how tightly the two windings are coupled.

1. Follow section 2.5: connect the winding with 200 turns to the meter. The open winding with 20 turns then has only one tenth of the test voltage.
2. Set 10 kHz, 1 V, model Ls and Rs. With the other winding open, read 4.82 mH.
3. Short the 20 turns with a thick wire, as short as possible. Set 100 kHz and read 38.6 µH.
4. Remove the wire and repeat step 2. The value must be the same as before.

**Reading the result.** The first value is the main inductance. The second one is what remains when the other winding cancels the field: the leakage inductance. The coupling factor is the square root of 1 - 0.0386 divided by 4.82, which is 0.996.

**Why two frequencies?** At 10 kHz, 4.82 mH have 303 Ω and lie in the best column. The leakage inductance has only 2.4 Ω there, with an error of 0.40 %, and the resistance of the windings disturbs it. At 100 kHz it has 24 Ω and an error of 0.15 %.

**Trap.** A long wire in step 3 adds its own inductance. Its effect on the side with 200 turns is multiplied by the square of the ratio, here by 100. A wire with 30 nH adds 3 µH, or 8 % of the result.

### 8.6 Where is the cable broken?

**Task.** One wire of a two-wire cable of 20 m has no connection from end to end. It lies in a duct, and both ends come out near the bench. You want to know on which side you should open the duct.

**Idea.** The two wires form a capacitor. Up to the break, the capacitance grows evenly with the length.

1. Disconnect both ends of the cable from all devices. Check with DMM-01 that no voltage is on it.
2. Set 10 kHz, 1 V, model Cp and D. Use the four-wire clips with an open correction. The capacitance of the clips is then removed.
3. Measure between the two wires at end A: 583 pF, D = 0.012.
4. Move the clips to end B, leave the meter and its setting as they are, and read 1,420 pF, D = 0.012.
5. Divide: 583 / (583 + 1,420) is 0.291. The break is at 29.1 % of the length, 5.8 m from end A.

**Check.** The sum of 2,003 pF over 20 m is 100 pF for each metre, which is a normal value for such a cable. If the sum were far from it, a second break or a wet place would be likely.

**Limits.** The method works while the cable is short compared with the wavelength; at 10 kHz this is no concern. A large D, for example 0.2, points to water in the cable. The capacitance is then too high on this side, and the calculated place is too far away.

### 8.7 Three bags of parts without a label

**Task.** Three bags with chip capacitors of the same size have lost their labels. All parts are near 10 nF or 100 nF. Which bag may be used in a precise filter?

A precise filter needs a stable ceramic. High-value ceramics of the same capacitance look the same but change with voltage. The bias makes the difference visible.

1. Take three parts from each bag. Set 1 kHz, 1 V, model Cs and D.
2. Measure at 0 V and at 20 V bias. First make sure that no part is rated below this voltage. Here, the purchase list shows that all three types are rated for 50 V.

| Bag | 0 V | 20 V | Change | D at 0 V |
|---|---|---|---|---|
| A | 10.02 nF | 10.02 nF | 0 % | Below 0.0005 |
| B | 9.71 nF | 8.43 nF | -13 % | 0.018 |
| C | 98.9 nF | 71.2 nF | -28 % | 0.021 |

**Result.** Bag A is a stable ceramic and suits the filter. Bags B and C are high-value ceramics for supply lines. Write new labels with the measured value, the conditions and the word "measured", so that nobody takes them for the original data.

## 9 Data, remote control and firmware

### 9.1 Results and files

| Kind | Format | Content |
|---|---|---|
| Result list | CSV | Main and second value, frequency, level, bias, model, code, bin |
| Sweep | CSV and PNG | Table of points and the curve |
| Setup | LCS | All settings with the limits of the bins |
| Correction | COR | Open and short data with fixture, cable length, temperature and time |

The internal storage of LCR-01 has 128 MB. The result list holds 5,000 results; the oldest one is overwritten when it is full. For a sorting job with more parts, export the list in between. LCR-01 has 30 setup memories, and beside them 10 places for corrections.

A recalled correction is valid only for the same fixture, cable, slide position and temperature. The meter compares the temperature and shows L-23 if it does not fit. It cannot notice that you use another fixture. If in doubt, make a new one; it takes three minutes.

### 9.2 Export

Press **Store**, **Export** and choose the list, the sweep or the screen. The target is either your project folder on the lab share or a stick in the front socket. P8, chapter 3 says how to name the file, and P8, chapter 4 which sticks are permitted. The time after which files inside an instrument are deleted is in P8, chapter 5.

Look into the CSV file before you clear the list. Each line must have its conditions. A list of 200 capacitances without the frequency is worth nothing a month later, and nobody remembers it.

### 9.3 Remote control

LCR-01 understands text commands over the lab network. The remote control socket port of LCR-01 is 5027, and a line feed ends each command.

| Command | Effect |
|---|---|
| `*IDN?` | Name and firmware version |
| `FREQ 1000` | Frequency in hertz |
| `VOLT 0.5` | Level in volts RMS |
| `FUNC CSD` | Model and pair: Cs and D |
| `APER SLOW` | Speed |
| `CORR:STAT?` | 1 if the correction fits the setup, otherwise 0 |
| `BIAS:VOLT 5` | Sets the bias, does not switch it on |
| `BIAS:STAT ON` | Switches the bias on; works only after **Remote bias** was allowed at the panel |
| `TRIG` | One measurement |
| `FETC?` | Sends main value, second value and code |

Read the third number of `FETC?` each time. It is 0 for a valid result. A program that ignores it treats an empty fixture as a very small capacitor.

A useful order for a program is: identity, `CORR:STAT?`, settings, one reading of a known part, then the series. If the known part is wrong, the program should stop and tell you, and not work through the whole list.

> **Warning:** A program can switch the bias on while your fingers are at the clips. Allow **Remote bias** only for a setup that you watch, and take it away at the end. Never change a part before L-17 has disappeared.

### 9.4 Foot switch and contact

A foot switch in the drawer fits the rear socket **TRIG**. It starts one measurement and leaves both hands free for the tweezers. The electronic contact **BIN 1** beside it closes for a good part. It switches up to 24 V DC and 20 mA, enough for a lamp or a counter.

### 9.5 Firmware

The approved firmware version of LCR-01 is 3.3.1, shown for two seconds after the self-test and under **System**, **Info**. A deviation is a matter for the duty technician; do not continue with measurements that will be reported. The procedure for a change is SOP-08.

## 10 Care and maintenance

### 10.1 Contacts and fixtures

The contacts decide the quality of the results more than the electronics does. Look at them before each correction.

| Part | Care | Replace or report when |
|---|---|---|
| Spring contacts of the box | Pull a strip of clean paper through | The strip shows black lines after three passes |
| Chip holder | Blow dust away, wipe the two faces with a dry swab | A part no longer lies flat |
| Tweezers | Wipe the tips; keep them in the sleeve | The tips do not meet |
| Four-wire clips | Check that both halves of each jaw have their own wire | The contact check shows more than 10 Ω after cleaning |
| BNC plugs | Turn them gently, never pull at the cable | The ring turns without locking |

Do not sharpen contacts with a file or sandpaper. The gold layer would be gone, and the next open correction would drift. Small parts such as shorting bars and springs are stock items; P10, chapter 3 tells you how to get one.

### 10.2 Case

Clean the case by the general rule in P7, chapter 4. Switch the meter off first. No liquid may come near the four sockets, since a film of moisture between them acts like a part of some megohms.

### 10.3 Mains fuse

The mains fuse of LCR-01 is T 1 A. It sits in the holder above the mains socket. P10, chapter 5 says who may replace it; this manual makes no exception. There is no fuse in the measuring input. A charged part that exceeds the energy of section 2.3 damages the input itself.

### 10.4 End of the work

1. Switch the bias off and wait for the end of L-17.
2. Remove the part and leave the fixture open.
3. Export your results.
4. Press **Default**. This deletes the limits of the bins and sets the cable to 0 m.
5. Take the fixture off, put it into its box and close it.
6. Switch the meter off. It has no standby, so the lamp must be dark.
7. Discharge your capacitors once more before you put them into a bag. A bias leaves some charge in a part, and the next person touches the bag without a warning.

### 10.5 Transport

The meter is light, but the levers of the fixture and the four sockets break easily. Remove every fixture before you lift it. After a move or a fall, do the check of section 7.7. P5, chapter 6 applies to a move to another bench.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| L-08 | Fixture open: no part, or a contact without connection | Insert the part, check the contacts with **Contact** |
| L-17 | Bias on, or the part still has more than 1 V from it | Hands off; press **Bias off** and wait |
| L-23 | Correction missing, or it does not fit the setup | Make open and short correction |
| L-30 | Value beyond the held range, or an impedance too small for the level | Release **Range hold**, reduce the level |
| L-33 | A voltage from outside at the terminals | Keep off the metal ends; switch off any source, take the part by its body, discharge it, then do the check of section 7.7 |
| L-41 | Overtemperature | Free the rear, switch off for 15 minutes, then restart |

L-08 and a very small capacitor look alike to the meter. Below 1 pF at a low frequency, the code can appear although a part is inserted. Raise the frequency.

After L-33, do not go on as if nothing had happened. The protection may have done its work, or it may be damaged. Only the two check standards can tell you. Tag the meter and report the event by P7, chapter 5, also if the check is good. A second L-41 with free space at the rear is also a reason for a report.

### 11.2 The value looks impossible

| What you see | Explanation | What to do |
|---|---|---|
| Negative capacitance | The part is a coil at this frequency, or above its resonance | Lower the frequency, or read Ls |
| Negative inductance | The part is a capacitor, or a coil above its resonance | Lower the frequency |
| Negative D or negative Rs | The loss is smaller than the error, or the correction is wrong | Accept "below the error", or correct again |
| Capacitance changes with every insertion | Stray capacitance or bad contact | Fixed position, clean contacts |
| Capacitance much too high at 100 Hz, right at 10 kHz | Leakage or moisture beside the part | Dry the part, use Cp and D |
| Inductance falls when you move the coil | Metal below or beside it | Move it to a free place |
| Value of an electrolytic falls slowly | It is still taking up charge from the bias | Wait one minute |

### 11.3 The value differs from the data sheet

Go through the conditions before you doubt the part. Six questions find nearly every case:

1. Is the frequency the one in the data sheet?
2. Does the full level arrive at the part? Look at **Monitor**.
3. Is the model the same, Cs or Cp, Ls or Lp?
4. Is there a bias in the data sheet, or in your setup?
5. Which temperature does the part have?
6. When was a high-value ceramic heated for the last time? It loses 1 to 5 % in the first weeks after soldering.

Only when all six answers fit does the part have a different value. For a report, write the answers beside the result. They show the reader that the difference is real.

### 11.4 Unsteady readings

| Pattern | Cause | Remedy |
|---|---|---|
| Noise near 60 or 120 Hz only | Hum from the mains | 100 or 130 Hz, or turn the coil by 90° |
| Noise with high impedance | Open, unshielded part | Metal plate under the part joined to the shell of a plug, **Slow** |
| Drift in one direction, fast at first | Part cools after handling | Wait |
| Jumps when the cable moves | Broken shield or loose plug | Another cable, new correction |
| Jumps with a period of some seconds | Automatic range between two ranges | **Range hold** |

### 11.5 Measuring on a board

Sometimes a part cannot be removed. A measurement in place is possible with limits. The board must be without supply and without charge, and the result contains everything that is in parallel. Use a level of 50 mV, so that no semiconductor junction conducts. A capacitance can then only read too large, and an inductance only too small.

The result is a hint and no proof. If a decoupling capacitor of 100 nF reads 4.8 µF, you see the sum of all capacitors on the rail. If it reads 0 Ω, the rail has a short circuit, and you know more than before. To measure one part exactly, lift one of its ends.

### 11.6 When to stop

Stop the work if a capacitor swells, becomes warm or smells, or if a clip gets hot. Press **Bias off**, keep your face away and leave the part where it is until it has cooled. If there is smoke, a smell of burning or liquid, follow SOP-10. After L-33, a cracked socket or a second failed check, stop, tag the meter and report it by P7, chapter 5.

## 12 Quick reference

### 12.1 The order of a good measurement

1. Meter on, warm-up, fixture on.
2. Parts discharged, voltage checked with DMM-01.
3. Cable length set.
4. Frequency, level and model from the data sheet.
5. Open and short correction.
6. Part in, hand away, **Monitor** looked at.
7. Both values and all conditions written down.
8. Bias off, L-17 gone, part out.

### 12.2 Start values

| Part | Frequency | Level | Pair | Bias |
|---|---|---|---|---|
| Ceramic, 15 pF | 300 kHz | 1 V | Cp and D | Off |
| Film, 10 nF | 1 or 10 kHz | 1 V | Cs and D | Off |
| High-value ceramic, 1 µF | 1 kHz | 1 V with **Hold** | Cs and D | Voltage of the circuit |
| Electrolytic, 470 µF | 120 Hz, then 100 kHz | 1 V | Cs and ESR | 2 V |
| Choke, 100 µH | 100 kHz | 1 V | Ls and Q | Never |
| Transformer | 10 kHz | 1 V at the larger winding | Ls and Rs | Never |
| Unknown | 1 kHz | 100 mV | Z and phase | Off |

### 12.3 A result that others can use

A complete line looks like this: "C7, 1 µF, removed part: Cs = 0.431 µF, D = 0.031, 1 kHz, 1 V held, no bias, 23 °C, chip holder, corrected". P9, chapter 6 has the general form of a reported result. If you leave the conditions out, the next person has to measure again.
