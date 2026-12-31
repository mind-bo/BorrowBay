# MAN-VNA-01 Network analyzer manual

Version 1, effective 2026-08-15. This manual applies to the network analyzer VNA-01 at bench 5. The duty technician maintains it. The analyzer sends a known signal into a part and measures how much is reflected and how much passes through.

## 1 About this manual

### 1.1 What this manual covers

VNA-01 measures parts: filters, cables, attenuators, antennas, amplifier inputs. It does not measure signals that other devices make. This manual describes the limits of the ports, the correction with a calibration kit, the measurement of one-port and two-port parts, and the reading of the diagrams. Nine worked examples show the full way.

The analyzer is the most exact RF instrument of the lab, and the result depends more on your hands than on the electronics. Most of the errors come from connectors and cables that were cleaned, tightened or moved in the wrong way. SOP-04 is therefore as important as this manual.

### 1.2 Which question fits?

| Question | Right instrument |
|---|---|
| Loss and pass band of a filter | VNA-01 |
| Match of an antenna or an input | VNA-01 |
| Length of a cable, place of a break | VNA-01 with the time domain |
| Harmonics or noise of an amplifier | SPA-01 |
| Inductance of a coil at 10 kHz | LCR-01 |
| Inductance of a coil at 100 MHz | VNA-01 |

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Port | One of the two test connectors; each can send and receive |
| S11 | Reflection at port 1 |
| S21 | Transmission from port 1 to port 2 |
| S12, S22 | The same in the other direction |
| Return loss | The reflection in decibels, as a positive number |
| Correction | The calculation that removes the errors of cables and connectors; many people call it user calibration |
| Kit | A box with standards of known behaviour: open, short, load, through |
| Reference plane | The place where the correction makes the errors zero |
| DUT | Device under test, the part that you measure |

This manual uses "correction" for the work that you do yourself, and "calibration" only for the regular calibration of the instrument by the calibration coordinator.

### 1.4 Reflection in numbers

| Return loss | Standing wave ratio | Reflected power |
|---|---|---|
| 6 dB | 3.0 | 25 % |
| 10 dB | 1.92 | 10 % |
| 14 dB | 1.50 | 4 % |
| 20 dB | 1.22 | 1 % |
| 30 dB | 1.07 | 0.1 % |

The screen shows S11 as a negative number. A return loss of 20 dB is an S11 of -20 dB.

## 2 Safety

### 2.1 Who may use the instrument

> **Warning:** Work alone with VNA-01 needs Level 2. The general rule in P6, chapter 3, by which Level 1 is enough, does not apply to this instrument.

The higher level protects the ports and the kits. A worn standard gives wrong corrections to every member after you, and nobody sees it on the screen. P6, chapter 4 describes the way to Level 2.

### 2.2 RF power

The output of the analyzer itself is a few milliwatts and harmless. An amplifier that you measure can give much more. Before you open a connection behind an amplifier, switch the amplifier off.

> **Warning:** Do not connect an amplifier output, a transmitter or an antenna near a transmitter directly to a port. Use an attenuator that keeps the port below the limit in section 3.2.

### 2.3 DC voltage

A port accepts only a small DC voltage. Many amplifiers and active antennas have their supply on the RF line. Measure the line with DMM-01 before you connect it, and use a DC block if there is a voltage. The voltage limits for people are in P12, chapter 3; circuits above them are not measured with VNA-01.

### 2.4 Antennas

A measurement of an antenna sends a weak signal into the room. For the source levels of this instrument and an antenna inside the lab, no permission is needed if you use -20 dBm or less and a sweep. For anything stronger, the rule in MAN-SIG-01, chapter 2 applies. Section 8.3 shows how to test the match with the antenna in a closed box, so that almost nothing leaves it.

### 2.5 Weight and handling

The analyzer weighs 11.5 kg and has its connectors at the front. Do not lift or turn VNA-01. If it must move, tell the duty technician. Do not lean on the test cables.

### 2.6 Parts that can surprise you

Some parts are not as passive as they look. Check these cases before you connect them:

| Part | Surprise | Measure |
|---|---|---|
| Long cable | Charge between centre contact and shell | Short both ends for a moment before you connect |
| Active antenna | Supply voltage on the RF line | DC block, or its own supply unit |
| Filter with a large capacitor | Charge from an earlier test | Discharge it, then check with DMM-01 |
| Amplifier without a load | Oscillates at full power | Attenuator first, supply last |
| Switch or limiter | Changes its behaviour with the level | Measure at two source levels and compare |

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Number of channels | 2 test ports |
| Lowest frequency | 100 kHz |
| Highest frequency | 6 GHz |
| Source level | -45 to +5 dBm; +5 dBm is the maximum output level |
| IF bandwidth | 10 Hz to 500 kHz |
| Dynamic range | 110 dB at an IF bandwidth of 10 Hz and +5 dBm, 10 MHz to 4 GHz; less outside this range, see section 3.3 |
| Points in one sweep | 2 to 10,001 |
| Front connector | 3.5 mm male, 50 Ω, on both ports |
| Maximum power consumption | 110 W |
| Mass | 11.5 kg |

A 3.5 mm connector fits an SMA connector. The two are not equal in precision. A poor SMA connector can damage a 3.5 mm one, so section 4.2 puts a test cable in between.

### 3.2 Input limits

| Property | Limit |
|---|---|
| RF power into a port of VNA-01 | +10 dBm at most, all signals together |
| DC voltage at a port | 10 V at most |
| DC current through a port | 100 mA, only with the bias input |

> **Warning:** The RF power into a port of VNA-01 must not exceed +10 dBm. This limit is stricter than the general one for RF inputs in SOP-04, chapter 3, and it applies to both ports, also while the analyzer itself sends.

For a correct value the level must be lower. Above 0 dBm at the receiver, the receiver compresses, and an amplifier appears to have less gain than it has. Keep the level at port 2 below -5 dBm.

### 3.3 Noise and IF bandwidth

The IF bandwidth decides between speed and noise. Ten times narrower gives 10 dB more dynamic range and takes ten times as long.

| IF bandwidth | Dynamic range | Time for 401 points |
|---|---|---|
| 100 kHz | 70 dB | 10 ms |
| 10 kHz | 80 dB | 60 ms |
| 1 kHz | 90 dB | 0.6 s |
| 100 Hz | 100 dB | 6 s |
| 10 Hz | 110 dB | 60 s |

The values are for a source level of +5 dBm. At -20 dBm, subtract 25 dB. Below 10 MHz, subtract another 15 dB. Above 4 GHz, the dynamic range is another 10 dB lower.

### 3.4 Accuracy after a correction

These values apply with a full two-port correction, a good kit, a warm instrument and connections made by SOP-04.

| Measurement | Error |
|---|---|
| Transmission, 0 to -40 dB | ±0.1 dB, ±1° |
| Transmission, -40 to -70 dB | ±0.4 dB, ±3° |
| Transmission, below -70 dB | ±2 dB and more, close to the noise |
| Return loss 10 dB | ±0.4 dB |
| Return loss 20 dB | ±1 dB |
| Return loss 30 dB | +4 dB, -2.5 dB |

A very good match is hard to measure. The error of the load standard in the kit is about 42 dB, and a part with 35 dB of return loss is close to it.

### 3.5 Test cables

Two test cables with an armoured sleeve belong to the instrument. They are 0.6 m long and have a female 3.5 mm connector at the instrument and a male one at the free end.

| Property | Value |
|---|---|
| Smallest bend radius | 6 cm |
| Phase change when bent once around 10 cm | Up to 2° at 6 GHz |
| Loss | 0.5 dB at 1 GHz, 1.3 dB at 6 GHz |

Do not use an ordinary cable in their place. Its phase moves by 10° or more when you move it, and the correction is lost.

### 3.6 Environment

The analyzer works at 5 to 40 °C without condensation. For the accuracy of section 3.4, the room must be at 22 to 26 °C and steady. Section 7.2 says when a change makes the correction invalid.

### 3.7 Planning the levels

For a passive part, the level at port 2 is always lower than the source level, and no plan is needed. For everything with a supply, fill in this small table before the session:

| Line | Example |
|---|---|
| Source level at the end of cable 1 | -25 dBm |
| Highest gain of the part | 22 dB |
| Expected level at the output | -3 dBm |
| Highest output from the data sheet | +20 dBm |
| Attenuator at the end of cable 2 | 20 dB, 1 W |
| Highest level at port 2 | 0 dBm |
| Expected level at port 2 | -23 dBm |

The line "highest level at port 2" must stay below the limit in section 3.2 with at least 6 dB in reserve. The line "expected level" decides the noise: here, the receiver is 28 dB below the +5 dBm of table 3.3, so an IF bandwidth of 1 kHz leaves about 62 dB. This is plenty for a gain and too little for a deep stop band.

## 4 Setting up

### 4.1 Place and power

1. Keep 10 cm free behind the instrument.
2. Clear the bench in front of the ports, so that both cables lie flat and nobody has to move them later.
3. Take the kit out of the drawer now. The standards need the same temperature as the room; 20 minutes on the bench are enough.
4. Prepare the cleaning material and the torque wrench as SOP-04, chapter 4 and chapter 5 describe.

### 4.2 Test cables stay on

The test cables remain on the ports. They protect the port connectors from wear. Members do not remove the test cables from the ports. If a port has no cable, or a cable is loose, tell the duty technician. If you are asked to help with a change, section 10.2 has the torque for the ports.

At the free end of each cable, use an adapter as a connector saver when your part has SMA connectors of unknown quality. Do the correction with the adapter in place, and it disappears from the result.

### 4.3 Switching on

VNA-01 stays in standby when nobody uses it. The lamp beside the power button is then orange.

1. Press the power button. The self-test of VNA-01 takes 120 seconds and moves a switch inside with an audible click.
2. From standby, the instrument is ready 10 minutes after the start.
3. If the lamp was off, the instrument is cold. The warm-up time of VNA-01 from cold is 45 minutes.
4. Press **Preset**. All correction data of the member before you are switched off, but not deleted.

A cold instrument takes a long time for its warm-up. Ask the duty technician why it was cut off, and look at simple questions first, such as "does the filter pass anything at all?". Do the correction only after the warm-up.

### 4.4 Settings before the correction

The correction is valid only for the settings with which it was made. Decide first:

| Setting | How to choose |
|---|---|
| Start and stop frequency | The range of interest plus 20 % on both sides |
| Number of points | At least 10 points inside the narrowest feature |
| Source level | -10 dBm for passive parts; section 6.7 for amplifiers |
| IF bandwidth | 1 kHz for most work; 100 Hz for a deep stop band |
| Sweep | Linear; logarithmic for more than two decades |

If you later narrow the frequency range, the analyzer calculates between the old points and shows **C?**. If you widen it, the correction is off, and code V221 appears.

### 4.5 One-port correction

Use it when you want only a reflection: antenna, input, termination.

1. Choose **Correction**, **New**, **1-port**, then port 1.
2. Choose the kit by the label on the box: "3.5 mm" or "N". A wrong kit in the menu gives an error of many degrees that looks like a real result.
3. Connect the open standard and press **Open**. Wait for the tick.
4. Do the same with **Short** and **Load**.
5. Press **Done** and give the correction a name with your project and the range.
6. The sign **C1** appears in the lower line.

Tighten each standard with the same torque, as SOP-04, chapter 5 describes for SMA and 3.5 mm. Hold the body of the standard and turn only its nut.

### 4.6 Two-port correction

This is the normal case for filters, cables and amplifiers. It has seven steps: open, short and load at each port, and a through connection between them.

1. Choose **Correction**, **New**, **2-port, full**.
2. Do open, short and load at port 1, then at port 2.
3. Both free ends are male, so join them with the through adapter from the kit, and choose this adapter in the menu.
4. For a stop band deeper than 80 dB, connect a load to each port and press **Isolation**. Otherwise skip this step, because it can add noise.
5. Press **Done** and save. The sign **C2** appears.

### 4.7 Is the correction good?

Never measure your part before this check. It takes two minutes.

| Connect | Look at | Good |
|---|---|---|
| Load standard at port 1 | S11 | Below -40 dB |
| Short standard at port 1 | S11 | 0 dB ±0.1 dB, one point at the left of the Smith chart |
| Through | S21 | 0 dB ±0.05 dB, phase 0° ±0.5° |
| Through, then move a cable by 5 cm | S21 | Change below 0.05 dB |

The first three standards were used for the correction. They test your work and not the kit. A better test is a part that was not used, such as the 20 dB attenuator with the blue ring in the drawer. Its measured values are in the lid of the box.

### 4.8 Choosing the number of points

Too few points hide narrow features, and too many cost time. Take the narrowest feature that you expect and give it ten points.

| Part | Range | Narrowest feature | Points |
|---|---|---|---|
| Short cable, attenuator | 6 GHz | Smooth | 201 |
| Filter with a loaded quality factor of 50 at 900 MHz | 200 MHz | 18 MHz | 201 |
| Quartz filter at 10.7 MHz | 100 kHz | 2 kHz | 801 |
| Cable of 20 m, reflections | 1 GHz | Waves with 5 MHz distance | 2,001 |

The time for one sweep grows with the points and with the filter. A quartz needs extra care: it takes time to swing up. If the curve changes when you double the sweep time, the sweep was too fast. Set **Dwell** to three times the ringing time of the part.

### 4.9 Making a correction faster

A two-port correction by an experienced hand takes about six minutes. Preparation saves more time than hurrying:

1. Lay the standards out in the order open, short, load, with their caps off, just before you begin.
2. Clean all cable ends before the first standard and not between them.
3. Set the IF bandwidth for the correction to the value of the later measurement. A narrower one lowers the noise of the correction, but it must not become so slow that the cables drift meanwhile.
4. Let one person turn the nuts and another press the keys, if two are present.
5. Save the state at once, before you connect your part.

If you need a one-port result only, do not do the two-port work. A good one-port correction gives the same reflection for a part with one connector.

## 5 Controls and basic operation

### 5.1 The screen

A trace shows one S-parameter in one format. Up to eight traces and four diagrams can be shown. The lower line shows range, points, level, IF bandwidth and the state of the correction. Look at this line before each save.

| Sign | Meaning |
|---|---|
| C1, C2 | Correction for one or two ports is active and valid |
| C? | Correction active, but interpolated or older than two hours |
| Off | No correction |
| ExtR | External 10 MHz reference in use |

### 5.2 Formats

| Format | Shows | Use |
|---|---|---|
| Log magnitude | Decibels | Loss, stop band, return loss |
| Standing wave ratio | A number from 1 | Antennas, data sheets |
| Phase | Degrees | Length, filters |
| Group delay | Nanoseconds | Filters for digital signals |
| Smith chart | Impedance | Matching |
| Linear magnitude | 0 to 1 | Calculations |

### 5.3 First measurement of a two-port part

1. Make the settings and the correction as in sections 4.4 to 4.7.
2. Connect the part between the cable ends. Turn only the nuts, and support the part, so that its weight does not pull at the cables.
3. Show S21 and S11 in log magnitude.
4. Use **Autoscale**, then set round numbers by hand, for example 10 dB for each division.
5. Put markers at the frequencies of interest.
6. Turn the part around and compare. A passive part must have the same S21 in both directions. If not, a connection is bad.
7. Save the data as a file with all four parameters.

### 5.4 Markers

Each trace has up to ten markers. **Search** finds the highest and lowest value and a chosen level. **Bandwidth** finds the points 3 dB below the maximum and shows centre, width and quality factor. **Delta** gives values against a reference marker.

A marker jumps from point to point if **Discrete** is on. Otherwise, it shows a calculated value between two points. For a steep filter edge with few points, the calculated value can be wrong by several decibels. Use more points.

### 5.5 Averages and smoothing

**Average** takes the mean of several sweeps and lowers the noise. The same effect comes from a narrower IF bandwidth, usually in less time. **Smoothing** mixes neighbouring points. It makes narrow features flatter and hides them. Use smoothing only for the group delay, with 1 to 2 % of the span, and write it in the report.

### 5.6 Stored traces

**Data to memory** keeps the present trace. **Data / memory** shows the change against it. With a stored trace of the through connection, you see small changes of a cable or the drift of the analyzer. This is no replacement for the correction, because the errors of the reflection stay.

### 5.7 Judging a curve before you save it

Compare each curve with simple physics. This finds most mistakes at the bench, while the part is still connected:

- A passive part never has gain, and it never reflects more than it gets.
- The loss of a cable rises with frequency and has no steps.
- The phase of a line falls with frequency. A rising phase over a wide range means that the reference plane lies behind the part.
- A low-pass filter has little reflection where it passes and full reflection where it stops. If both S11 and S21 are low at one frequency, power is lost as heat or by radiation.
- The curve of a mirror-symmetrical part looks the same from both sides, for S11 and for S22.

For the fourth point, calculate the sum: S11 and S21 as power shares. With S11 = -10 dB (10 %) and S21 = -3 dB (50 %), 40 % of the power has gone somewhere else.

## 6 Measurement functions

### 6.1 Reflection and the Smith chart

The Smith chart shows the impedance that belongs to a reflection. The centre is 50 Ω. The left end is a short circuit and the right end an open circuit. The upper half is inductive and the lower half capacitive.

| Place in the chart | Meaning at the frequency | Simple remedy |
|---|---|---|
| Right of the centre, on the line | Too high, for example 100 Ω | Transformer or matching network |
| Upper half on the circle of 50 Ω | 50 Ω with an inductance in series | Capacitor in series |
| Lower half on the circle of 50 Ω | 50 Ω with a capacitance in series | Inductor in series |
| Large circle around the centre | A mismatch behind a length of cable | Move the reference plane first |

A piece of line between the reference plane and the part turns the curve clockwise. Before you design a matching network, move the plane to the part.

### 6.2 Moving the reference plane

**Port extension** adds an electrical length to a port. Use it if a short line or an adapter lies between the end of the cable and your part.

1. Leave the end of the line open, or short it.
2. Choose **Port extension**, **Automatic**, and tick open or short.
3. The analyzer finds the delay and, if you want, the loss.
4. Check: the open end must now be a point at the right side of the Smith chart.

The method takes only delay and loss away. The reflection of a bad adapter stays. For such a case, do the correction at the board itself, with standards that you build on the board.

### 6.3 Electrical length and delay

The phase of a through line falls evenly with frequency. The delay is the change of the phase divided by 360° and by the change of the frequency. For a cable with a solid plastic insulator, 1 ns belongs to about 20 cm.

If the phase jumps from -180° to +180° many times, use **Unwrap** or the group delay. The distance between two points must be small enough: between neighbouring points, the phase must change by less than 180°. For a cable of 10 m, this needs a step of less than 10 MHz.

### 6.4 Group delay

A filter for digital signals must delay all frequencies by the same time. The group delay is calculated from the change of the phase between neighbouring points, the aperture. A small aperture gives noise, and a large one hides peaks. Start with 1 % of the span. Give the aperture in the report, because the number means little without it.

### 6.5 Time domain

The analyzer can calculate from the frequency sweep how a short pulse would travel through the part. The screen then shows the reflection against time or distance.

| Quantity | Rule | Example |
|---|---|---|
| Resolution | About 1.2 divided by the span | 6 GHz: 0.2 ns, or 2 cm for a reflection in a cable |
| Longest time | (Points - 1) divided by the span | 601 points over 6 GHz: 100 ns |

A reflection travels the way two times. For a distance, halve the time. The function **Gate** keeps only a chosen part of the time and removes the rest. With it, you can look at a connector alone, without the reflection of the part behind it. A gate must be at least three times as wide as the resolution.

### 6.6 Time domain of a step

The mode **Low-pass step** shows the impedance along a line, like a journey from the connector to the end. It needs a start frequency that is equal to the step between the points. Press **Set harmonic sweep** before the correction, and the analyzer chooses the right points. A trace at 45 Ω instead of 50 Ω shows a line that is too wide. A short peak upwards is inductive, for example a wire that is too long. A dip is capacitive, for example a large pad.

### 6.7 Amplifiers

An amplifier needs three decisions before you connect it:

1. **Drive level.** The input of the amplifier must be small enough. Take the level at which it compresses, and stay 20 dB below for the gain.
2. **Level at port 2.** Add drive and highest gain. Keep the sum below the value of section 3.2 with a reserve, by an attenuator behind the amplifier. Use the highest possible output of the amplifier in this calculation, because it can oscillate.
3. **Order of switching.** Connect, switch the supply of the amplifier on, then the source. Switch off in the reverse order.

Do the two-port correction with the attenuator in place at the end of cable 2. Its loss then disappears from the result. The price is a poorer value of S22, because the attenuator hides the output of the amplifier. Write each attenuator into the log, so that nobody forgets it when the setup is built a second time.

### 6.8 Compression with a level sweep

**Power sweep** keeps the frequency and changes the source level. The gain is constant at first and then falls. The point where it is 1 dB lower is the compression point. Do a power correction at the end of cable 1 first, because the source level at the port is only right to ±1 dB. Remember the limits of port 2 at the upper end of the sweep.

### 6.9 Parts on a board or in a fixture

A resistor, capacitor or coil has no connector. Solder it on a small board with two short lines and connectors. Build the same board with an open end, with a short circuit, with a 50 Ω resistor as the load, and with a through line. Use these four as your own kit under **Correction**, **User kit**. The result is good up to about 1 GHz with ordinary board material and careful work. Above that, the differences between your boards decide.

| Impedance of the part | Best connection |
|---|---|
| Below 5 Ω | Part from line to ground, S21 |
| 5 to 500 Ω | Reflection, S11 |
| Above 500 Ω | Part in series between both ports, S21 |

### 6.10 Limit lines

A limit line marks where a trace may lie. Enter pairs of frequency and value, choose upper or lower, and switch the test on. The screen shows **Pass** or **Fail** for each trace. Use it for a series of equal parts. Leave a margin for the error in section 3.4: for a limit of 20 dB return loss, set the line to 21 dB.

### 6.11 Balanced lines

A pair of lines for fast digital signals is driven with two opposite signals. VNA-01 has two ports and cannot measure a balanced pair directly. There are two ways around this. For a rough result, connect one line of the pair and close the other one with 50 Ω at both ends. You then see the single line and not the pair. For a better result, put a transformer for 100 Ω balanced to 50 Ω at each end, and make the correction with the transformers in place and with standards on the balanced side. State in the report which way you used. The result of the first way must not be compared with a limit for the pair.

### 6.12 Impedance from a reflection

For a part below 5 Ω or above 500 Ω, a reflection measurement is poor, because the value lies at the edge of the Smith chart. An example shows it. A part of 1,000 Ω has a reflection of 0.905. With an error of 0.01, the reflection lies between 0.895 and 0.915, and the calculated value between 900 and 1,130 Ω. The same error for a part of 60 Ω gives 58.8 to 61.2 Ω. This is why section 6.9 names a different connection for extreme values.

## 7 Accuracy and calibration

### 7.1 What the correction removes and what stays

| Error | Removed by the correction? |
|---|---|
| Loss and length of the test cables | Yes |
| Mismatch of the ports | Yes |
| Unequal response over the frequency | Yes |
| Noise | No; use a narrower IF bandwidth |
| Drift with temperature and time | No; make a new correction |
| Bad repetition of a connection | No; clean and tighten |
| Movement of the cables | No; fix them |
| Error of the kit | No; it limits the best result |

### 7.2 When to make a new correction

Make a new correction at the start of each session. These events end a correction earlier:

- Make a new correction when the room temperature has changed by more than 2 °C since the last one.
- Make a new correction after two hours, also if nothing has changed. The sign **C?** reminds you.
- A cable was moved strongly, removed or exchanged.
- The source level, the range or the number of points has changed.
- A later check with the load standard shows more than -35 dB. Directly after the correction, the stricter -40 dB of section 4.7 counts.

Do not use a stored correction of another session for a result that you report. It is good enough for a first look.

### 7.3 Repeatability

Your result cannot be better than the repeatability of your connections. Measure it: connect the part, save, remove it, turn it by 90°, connect it again and save. Do this four times. The spread of the values is the part of the error that you make yourself. With clean connectors and the right torque, it is below 0.05 dB at 3 GHz. If it is 0.3 dB, clean and inspect everything before you continue.

### 7.4 Calibration interval

VNA-01 is calibrated every 12 months, together with both kits. The kits have their own labels. If the label of a kit is out of date, the correction cannot be better than "for information", even if the label of the instrument is valid. P9, chapter 2 explains the labels.

### 7.5 Check with the known attenuator

Do this check when you doubt a result:

1. Make a two-port correction from 10 MHz to 3 GHz with 201 points.
2. Connect the 20 dB attenuator with the blue ring.
3. Compare S21 at 100 MHz, 1 GHz and 3 GHz with the table in the lid.
4. A difference of up to 0.15 dB is good. S11 must be below -26 dB.

If it fails, make the correction again with cleaned connectors. If it fails a second time, report the instrument and the kit as P7, chapter 5 describes.

### 7.6 Reporting

Give the S-parameter, the value, the frequency, the source level, the IF bandwidth, the kind of correction and the reference plane. "S21 = -1.32 dB ±0.1 dB at 900 MHz, -10 dBm, 1 kHz, full two-port correction at the ends of the cables, part with SMA connectors" is complete.

### 7.7 A small error budget

The loss of an adapter is 0.12 dB at 3 GHz on the screen. Can you say that it is below 0.2 dB?

| Part | Size | Source |
|---|---|---|
| Correction and kit | 0.10 dB | Section 3.4 |
| Repeatability of two connections | 0.04 dB | Own test by section 7.3 |
| Movement of the cable | 0.02 dB | Own test with the through |
| Drift in 15 minutes | 0.01 dB | Own test |

The worst sum is 0.17 dB, so the loss could be anywhere up to 0.29 dB. The answer is no. Combined as independent parts, the error is 0.11 dB, and the upper end is 0.23 dB, which is still not enough.

A trick helps with small losses: connect several equal adapters in a chain. Five of them show 0.61 dB ±0.12 dB, which means 0.122 dB ±0.024 dB for each, if all are equal. The statement "below 0.2 dB on average" is then safe.

## 8 Worked examples

### 8.1 A band-pass filter

**Task.** A filter for 868 MHz should have a loss below 2 dB from 863 to 870 MHz and more than 40 dB at 800 MHz.

1. Choose 700 to 1,040 MHz. The narrowest feature is the edge, about 5 MHz wide. With 1,601 points the step is about 0.2 MHz, which is enough.
2. Set -10 dBm and 1 kHz. The dynamic range is 90 dB minus 15 dB for the lower level, thus 75 dB. This is far enough for 40 dB.
3. Make a two-port correction and the check in section 4.7.
4. Connect the filter. Show S21 with 10 dB for each division and S11 in a second diagram.
5. Set markers at 800, 863 and 870 MHz.

| Marker | S21 | S11 |
|---|---|---|
| 800 MHz | -46.2 dB | -0.4 dB |
| 863 MHz | -1.71 dB | -14.8 dB |
| 870 MHz | -1.94 dB | -11.9 dB |

**Result of the sample run.** The filter meets both demands. At 870 MHz the margin is 0.06 dB, and the error is ±0.1 dB. The report must say "at the limit" and not "passed".

**Check.** Turned around, S21 stays the same within 0.03 dB. The connections are good.

### 8.2 The place of a break in a cable

**Task.** A coaxial cable of 12 m has a fault. You want to know where to cut.

1. Do a one-port correction from 10 MHz to 1 GHz with 1,001 points. The longest time is about 1,010 ns, far more than needed.
2. Connect one end of the cable and leave the far end open.
3. Choose **Time domain**, **Band-pass**, and set the speed of the cable to 66 % of the speed of light.
4. Read the peaks.

**Result of a sample run.** A peak of 0.31 stands at 7.40 m and a second, smaller one at 12.05 m. The second is the open end, so the cable is not fully broken. The resolution is 1.2 ns, or about 12 cm in the cable. The fault is between 7.3 and 7.5 m.

**Look from the other side.** From the far end, the fault appears at 4.65 m. The sum is 12.05 m, so the speed is set correctly. At this place, the cable had been crushed by a chair.

### 8.3 Match of an antenna

**Task.** A small antenna for 2.44 GHz sits on a board with a short line. It should have a return loss of more than 10 dB from 2.40 to 2.48 GHz.

1. Set 2.2 to 2.7 GHz, 401 points, -20 dBm. The low level keeps the radiation small.
2. Do a one-port correction at the end of cable 1.
3. Remove the matching parts and measure the line with an open end. Use **Port extension** to move the plane to the pads.
4. Put the parts back, and lay the board on foam, at least 30 cm away from metal and from your hands.
5. Read S11.

**Result of a sample run.** The minimum is at 2.31 GHz with -19 dB, and at 2.44 GHz the value is only -7 dB. The antenna is too long. After 1.6 mm have been cut, the minimum is at 2.45 GHz, and the return loss is above 11 dB in the full band.

**With little radiation.** If the antenna goes into a metal box with absorbing foam, the curve moves only by some megahertz. Use the box for a series, and check one sample in the open.

**Trap.** Your hand near the antenna moves the minimum by 50 MHz. The same will happen in the closed device. Measure again with the case.

### 8.4 Loss of a cable for a correction table

**Task.** You need the loss of a 2 m cable for the table in MAN-SPA-01, chapter 4.

1. Set 100 kHz to 3 GHz, logarithmic, 201 points, -10 dBm, 1 kHz.
2. Make a two-port correction with the adapters that fit the N connectors of the cable. Use the N kit, so that the plane lies at the N connectors.
3. Connect the cable and lay it in a loose loop.
4. Save S21, and export the five frequencies that you need.

| Frequency | Loss |
|---|---|
| 10 MHz | 0.11 dB |
| 100 MHz | 0.37 dB |
| 500 MHz | 0.85 dB |
| 1 GHz | 1.23 dB |
| 3 GHz | 2.24 dB |

**Reading.** The loss grows with the square root of the frequency at first, because the current flows only in the skin of the copper. From 100 MHz to 1 GHz, the factor is 3.3 and not exactly 3.16. The insulator adds the rest.

### 8.5 Gain of a small amplifier

**Task.** An amplifier for 50 MHz to 2 GHz has a nominal gain of 18 dB and an output of at most +17 dBm. Measure gain and input match.

1. Plan the levels. The drive is -30 dBm, and the expected output is -12 dBm. The highest possible output is +17 dBm, and it would exceed the limit of the port. An attenuator of 20 dB brings it to -3 dBm.
2. Put the attenuator at the end of cable 2 and make the two-port correction there.
3. Connect the amplifier with its supply off. Check its supply line with DMM-01 for DC at the output. Use a DC block if there is any.
4. Switch the supply on, wait two minutes, and then switch the source on.
5. Set the IF bandwidth to 100 Hz, because drive and attenuator cost a lot of dynamic range.

**Result of a sample run.** The gain is 18.4 dB at 100 MHz and 16.9 dB at 2 GHz. S11 is below -12 dB. At a drive of -25 dBm the gain is the same, so the amplifier is not compressed.

**Check for oscillation.** A gain curve with a sharp peak, or a curve that changes when you touch the supply wire, points to an oscillation. Switch the source off and look at the output with SPA-01 through the same attenuator, as MAN-SPA-01, chapter 8 shows.

### 8.6 Impedance of a line on a board

**Task.** A line on a prototype should have 50 Ω. The digital signal on it shows reflections.

1. Solder an SMA connector at one end of the line. Leave the other end open. The board has no supply.
2. Choose **Low-pass step** and **Set harmonic sweep** up to 6 GHz with 601 points.
3. Make a one-port correction at the end of the cable, and connect the board.
4. Show the impedance against time.

| Section | Impedance | Meaning |
|---|---|---|
| 0 to 0.1 ns | 44 Ω | Pad of the connector, too large |
| 0.1 to 0.6 ns | 57 Ω | Line |
| Dip at 0.35 ns | 49 Ω | Test point |
| After 0.6 ns | Rises without limit | Open end |

**Result of the sample run.** The line has 57 Ω, 14 % above the plan. The times are for the way there and back, so the line has an electrical length of 0.25 ns, or about 38 mm on this material. The board maker had used a thicker insulator than ordered. A line that is 0.1 mm wider would have about 50 Ω.

**Limit.** After the first large step, the later values are less exact, because part of the pulse no longer reaches them.

### 8.7 A coil at high frequency

**Task.** A coil has a nominal value of 100 nH. It must work as a coil up to 400 MHz.

1. Build a small board with the coil from line to ground, and the open and short boards for a user kit, as section 6.9 describes.
2. Do a one-port correction with the user kit from 1 MHz to 1.5 GHz.
3. Show the impedance on the Smith chart and as a series inductance.

| Frequency | Reactance | Calculated inductance |
|---|---|---|
| 10 MHz | 6.3 Ω | 100 nH |
| 100 MHz | 64 Ω | 102 nH |
| 400 MHz | 300 Ω | 119 nH |
| 950 MHz | Changes its sign | Own resonance |

**Result of the sample run.** The own resonance is at 950 MHz. At 400 MHz, the coil appears 19 % larger, because its winding capacitance acts in parallel. It still works as a coil, but a filter must be designed with 119 nH at this frequency. LCR-01 cannot show this, since its range ends far below; see MAN-LCR-01, chapter 3.

### 8.8 Ten equal parts

**Task.** Ten low-pass filters come from a small production. Each must have less than 0.8 dB of loss at 100 MHz and more than 45 dB at 300 MHz.

1. Make one state with a two-port correction, two traces and two limit lines. Set the pass band limit to 0.7 dB and the stop band limit to 45.4 dB. The margins are the errors from section 3.4.
2. Measure filter 1 four times with a new connection each time. The spread is 0.03 dB at 100 MHz, so the connection is under control.
3. Measure the filters 1 to 10, then filter 1 again. Save one file for each measurement.
4. Look at the through after the last filter. It shows 0.02 dB, so the correction is still good.

**Result of the sample run.** Eight filters pass. Filter 4 has 0.74 dB, which lies between the two limits. It is neither proved good nor proved bad; decide with the customer of the parts, or measure it with more care. Filter 9 has 31 dB at 300 MHz. Under the microscope, one capacitor is missing its solder.

**Lesson.** The repeated measurement of filter 1 at the end protects the series against a drift that nobody noticed.

### 8.9 The very small resistance of a capacitor

**Task.** A ceramic capacitor of 10 nF filters a supply line. You want to know its impedance from 10 to 200 MHz, down to some milliohms.

1. Choose the connection. The part is far below 5 Ω, so section 6.9 asks for S21 with the part from line to ground. With S11, an error of 0.01 in the reflection would already be 0.25 Ω.
2. Set 10 to 200 MHz, logarithmic, 201 points, -10 dBm and 100 Hz. The dynamic range is 100 dB minus 15 dB for the lower level, thus 85 dB. One sweep takes about 3 seconds.
3. Make the two-port correction with the user kit, on boards of the same shape without the part.
4. Connect the board with the capacitor and read S21. The board has no supply.
5. Calculate the impedance. For a part from line to ground that is far below 25 Ω, the impedance is about 25 Ω times S21, with S21 as a plain factor.

| Frequency | S21 | Factor | Impedance |
|---|---|---|---|
| 10 MHz | -24.2 dB | 0.062 | 1.54 Ω |
| 56 MHz | -55.9 dB | 0.0016 | 0.040 Ω |
| 200 MHz | -28.6 dB | 0.037 | 0.93 Ω |

**Result of the sample run.** The lowest value is 40 mΩ at 56 MHz, the own resonance of the capacitor. Below it, the part works as a capacitor. Above it, its own inductance of 0.8 nH decides, and a larger capacitor of the same shape would not help at 200 MHz.

**Error.** At -56 dB, section 3.4 gives ±0.4 dB, or about ±5 %. The result is thus 40 mΩ ±2 mΩ. The noise lies at -85 dB, thus 29 dB below the measured value, and moves it by 3.5 % at most. This is less than the error above. With an IF bandwidth of 10 Hz the noise is another 10 dB lower and moves the value by about 1 %, but one sweep then takes ten times as long.

**Trap.** A long path from the line to the part adds its own inductance. Measure a board with a short wire in place of the capacitor: what it shows belongs to the board and not to the part.

## 9 Data, remote control and firmware

### 9.1 Files

| Kind | Format | Content |
|---|---|---|
| S-parameters | S-parameter file, `.s1p` or `.s2p` | Frequency and complex values, with the reference impedance |
| Trace | CSV | One trace in the shown format |
| Picture | PNG | The screen |
| State | STX | Settings, correction, limit lines |

Save the S-parameter file in every case. It contains magnitude and phase of all four parameters, and you can calculate every format from it later. A CSV file with decibels has lost the phase.

### 9.2 Storage and setups

The internal storage of VNA-01 has 32 GB. VNA-01 has 16 setup memories, and each one can include a correction. A state with a correction belongs to one day and one pair of cables. Give it a date in its name. P8, chapter 5 says when files in the instrument are deleted.

### 9.3 Moving files

The network is the normal way: **File**, **Save**, **Lab share**, then your project folder.

If you need a stick, use only the USB stick from the accessory drawer of VNA-01 for this instrument. The general permission for private sticks after a scan, in P8, chapter 4, does not apply to VNA-01. The reason is the operating system of the analyzer, which cannot get a protection program. Copy the files from the lab stick to a lab computer, delete them from the stick, and put the stick back in the drawer.

### 9.4 Remote control

The remote control socket port of VNA-01 is 5030. A program should follow the same order as your hands:

| Step | Command | Remark |
|---|---|---|
| Identity | `*IDN?` | Stop if the name is not VNA-01 |
| Load the state | `MMEM:LOAD "proj-868.stx"` | With today's correction |
| Check the correction | `CORR:STAT?` | Must return 1 |
| One sweep | `INIT:IMM;*OPC?` | Returns 1 at the end |
| Save | `MMEM:STOR:SNP "part-07.s2p"` | All four parameters |

A program cannot see a loose nut. For each new part, let it stop and ask for a look at S21 in both directions.

### 9.5 Firmware

The approved firmware version of VNA-01 is 5.4.2. See **System**, **About**. The definitions of the kits belong to the firmware. After a change, somebody must check them. For this reason, never accept an update that the analyzer offers. SOP-08 describes the right way.

### 9.6 Handing results to other programs

Most circuit simulators read S-parameter files. Three details cause most of the trouble:

- **Order of the ports.** Write down which connector of the part was at port 1. For a filter it does not matter, for an amplifier it decides between gain and isolation.
- **Reference plane.** The file contains everything between the planes of your correction, also an adapter that you forgot. Say in the header what is included.
- **Range.** A simulator that needs values at 0 Hz or above 6 GHz guesses them. Add a DC value from a measurement with DMM-01, and do not trust a simulation above the last measured point.

The header of the file accepts lines that start with an exclamation mark. Use them for the part number, the date, the state of the correction and your project. A file without a header is a mystery after a month.

## 10 Care and maintenance

### 10.1 Connectors and kits

SOP-04, chapter 4 describes inspection and cleaning. For the kits, two rules are added:

- Put each standard into its own hole of the box directly after use. A standard that falls on the floor is no standard any more. Tell the calibration coordinator, even if it looks perfect.
- Do not use a standard as a termination or an adapter in a setup. Common terminations are in the drawer below.

### 10.2 Torque at the test ports

> **Warning:** Tighten a connection at the test ports of VNA-01 with 0.9 N·m. Use the wrench with the red handle. The general value for SMA connectors in SOP-04, chapter 5 does not apply to the 3.5 mm connectors of these ports.

The ports are steel and need the higher torque for a repeatable contact. An ordinary SMA connector of brass would suffer from it. At the free ends of the test cables, where you connect your parts, use the value for the connector of your part.

Hold the cable with one hand, so that it does not turn. Set the wrench at a right angle, and stop when it gives way. Do not pull through a second time.

### 10.3 Cleaning the case

P7, chapter 4 applies to the case and the screen. Do not blow air into the ports. Close unused cable ends with the plastic caps.

### 10.4 Fuse

The mains fuse of VNA-01 is T 3.15 A, in the socket at the rear. See P10, chapter 5 for its replacement. The ports have no fuse.

### 10.5 Before you leave the bench

1. Switch the source off, and then the supply of your part.
2. Remove the part. Leave the test cables on the ports and put caps on their ends.
3. Count the standards in the kits and close the boxes.
4. Save your files, and delete them and your state from the analyzer.
5. Press **Preset** and then the power button briefly. The orange lamp shows standby. Do not switch off at the rear.
6. Write the connections of the session into the log, so that SOP-04, chapter 6 can work.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| V204 | Port overload: the receiver of a port gets too much power, and the source has been switched off | Switch the DUT off, add attenuation, then confirm |
| V221 | Correction off: the settings no longer fit | Go back to the old settings or make a new correction |
| V310 | Overtemperature | Free the rear, wait 15 minutes in standby, make a new correction |
| V350 | External reference unlocked | Check the 10 MHz cable or choose **Internal** |

After V204, check the port with the load and short standards. If the check in section 4.7 fails, the receiver may be damaged. Tag the instrument and report the overload by P7, chapter 5, also if the check is good.

### 11.2 The result makes no sense

| What you see | Likely cause | Help |
|---|---|---|
| S21 of a passive part above 0 dB | Correction with the wrong through, or a cable moved | New correction |
| S11 above 0 dB for a passive part | Wrong kit in the menu, or a dirty standard | Check the name of the kit, clean, repeat |
| Even waves over the full range, 0.5 dB high | Loose connection or reflection at both ends of a cable | Clean, tighten; time domain shows the place |
| Noise at -60 dB | IF bandwidth too wide or level too low | 100 Hz, more level |
| S21 and S12 of a passive part differ | One connection is poor | Turn the part around; see which end keeps the fault |
| A step in the curve at one frequency | The internal range switch and an old correction | New correction |
| Everything at 0 dB, flat | Nothing connected, or an open end | Connect the part; check the cable |

### 11.3 The correction fails

1. Is the kit the one that you chose in the menu?
2. Did you press **Open** while the short was connected? This happens often. Repeat the steps in order.
3. Is the source level the same for all standards?
4. Look at the centre contacts of the cable ends and of the standards. A pin that is too long pushes into the partner.
5. Is the instrument warm?

If the load standard shows -25 dB directly after a correction, one of the standards moved during the measurement. Fix the cable with a small weight of foam and try again.

### 11.4 The curve drifts

A slow change of the phase, with a steady magnitude, comes from the temperature of the cables. Keep your hands off them, and keep the warm air of other instruments away. A change of the magnitude in steps comes from a connection. Measure the through every 20 minutes and save it. You can then see in the report how much the setup moved during the series.

### 11.5 Problems with the time domain

| What you see | Cause | Help |
|---|---|---|
| Peaks appear at wrong, short times | The part is longer than the longest time, so echoes fold back | More points or a smaller span |
| Peak too wide to separate two places | Span too small | Wider span |
| Small peaks around each large one | Sharp ends of the frequency range | Choose the window **Normal** or **High** |
| Distance wrong by a constant share | Speed of the cable not set | Measure a cable of known length |
| Distance wrong by a constant length | Reference plane not at the connector | New correction or port extension |

### 11.6 Problems with files and remote control

| Problem | Cause | Help |
|---|---|---|
| A simulator shows a mirrored part | Ports exchanged in the file | Exchange S11 with S22 and S21 with S12, and note it |
| Values in the file differ from the screen | Smoothing, port extension or gate acts on the screen only | Choose **Save processed data**, or switch the functions off |
| A loaded state shows V221 | Correction not included when it was saved | Make a new correction |
| The program waits without end | Trigger on **Hold** | Send one sweep and ask for its end |

### 11.7 When to stop

Stop, tag and report if a port connector turns with the nut, if a centre contact is bent or missing, if V204 appeared, if a port got more than the limit in section 3.2, or if the check with the known attenuator fails two times. Smoke and smell belong to SOP-10.

## 12 Quick reference

### 12.1 The way to a good result

1. Warm instrument, kit at room temperature.
2. Connectors inspected and cleaned (SOP-04).
3. Range, points, level and IF bandwidth decided.
4. Correction made with the right kit.
5. Load, short and through checked.
6. Part connected with the right torque, cables fixed.
7. S21 compared in both directions.
8. S-parameter file saved, conditions written down.

### 12.2 Values at a glance

| Item | See |
|---|---|
| Limits of the ports | Section 3.2 |
| Dynamic range for an IF bandwidth | Section 3.3 |
| Errors after a correction | Section 3.4 |
| Reasons for a new correction | Section 7.2 |
| Torque at the ports | Section 10.2 |
| USB stick | Section 9.3 |

### 12.3 Five typical mistakes

- Making the correction first and choosing the frequency range afterwards.
- Turning the part instead of the nut.
- Using the load of the kit as a termination for an hour of work.
- Showing S11 of an antenna measured beside a metal lamp.
- Writing "loss 0.03 dB" with an error of 0.1 dB.
