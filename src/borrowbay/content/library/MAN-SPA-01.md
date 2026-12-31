# MAN-SPA-01 Spectrum analyzer manual

Version 1, effective 2026-08-15. This manual applies to the spectrum analyzer SPA-01 at bench 4. The duty technician maintains it. The analyzer shows how much power a signal has at each frequency, from very weak to strong.

## 1 About this manual

### 1.1 What this manual covers

This manual describes the limits of the RF input, the settings that decide what you can see, and the measurement functions. It works through eight tasks that members often have. It also explains why the same signal can show three different levels, and which one belongs in the report.

You should know what a decibel is. Section 1.4 repeats the few numbers that you need. The care of RF connectors is not described here; it is in SOP-04, and you need it before you attach the first cable.

### 1.2 Which RF instrument for which question?

| Question | Instrument |
|---|---|
| Which frequencies does my circuit produce, and how strong are they? | SPA-01 |
| How much does my filter or cable change a signal? | VNA-01 |
| How well does my antenna or amplifier input match 50 Ω? | VNA-01 |
| I need a clean test signal of a known level | SIG-01 |
| What does the signal look like against time, up to 200 MHz? | OSC-01 |

SPA-01 has no built-in source. A passive part shows nothing on its screen until you feed a signal through it.

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Span | The width of the shown frequency range |
| RBW | Resolution bandwidth: the width of the filter that moves over the span |
| VBW | Video bandwidth: a smoothing of the trace after the detector |
| Reference level | The level of the top line of the screen |
| Attenuator | A switchable divider between the input and the first mixer |
| Preamplifier | An amplifier for weak signals in front of the mixer |
| Noise floor | The trace without a signal |
| Spurious line | A line that the analyzer makes itself |

### 1.4 Decibels in one table

The unit dBm is a power compared with 1 mW. At 50 Ω, each power belongs to a voltage.

| Level | Power | Voltage at 50 Ω, RMS |
|---|---|---|
| +30 dBm | 1 W | 7.1 V |
| +20 dBm | 100 mW | 2.24 V |
| +10 dBm | 10 mW | 0.71 V |
| 0 dBm | 1 mW | 224 mV |
| -30 dBm | 1 µW | 7.1 mV |
| -100 dBm | 0.1 pW | 2.2 µV |

Three more decibels mean double the power. Six more decibels mean double the voltage. Never add two levels in dBm; convert them to mW first.

## 2 Safety

### 2.1 The input is easy to destroy

The most expensive mistake at this bench takes one second: a cable from a transmitter or an amplifier goes straight into the input. Nothing smokes, and the analyzer still starts. It only shows all levels some decibels too low from then on, and the next members trust them.

> **Warning:** Find out the highest level of your source before you connect it. If you cannot find out, put 30 dB of attenuation between source and input and measure first at the setting in section 5.2.

### 2.2 DC and charged cables

The input accepts only a limited DC voltage. A long coaxial cable that is open at both ends can hold a charge. Join its centre contact to its shell for a moment before you connect it. Use a cap with a built-in short for this, or touch both with the 50 Ω termination from the accessory drawer. If your circuit has a supply voltage on its RF output, use a DC block.

### 2.3 RF power and people

Power at radio frequency can burn the skin at a connector that is open or loose. The burn goes deeper than it looks.

> **Warning:** Switch the source off before you open an RF connection. Never touch the centre contact of a cable while a source feeds it, also if a meter shows no DC voltage.

Do not use an antenna to send. The rule for signals that leave a cable belongs to MAN-SIG-01, chapter 2. An antenna for receiving is allowed at SPA-01, as long as no transmitter near it can bring more than -20 dBm to the input.

### 2.4 Earth

The shell of the input is joined to protective earth. The circuit that you connect is then earthed too. Measurements on circuits joined to the mains are not possible with this instrument. For voltages of the circuit in general, P12, chapter 3 applies.

### 2.5 Who may use the instrument

The general rule in P6, chapter 3 applies. If you have never used an RF instrument, ask for an introduction to SOP-04 first. A cross-threaded connector is the second most frequent damage at this bench.

### 2.6 Order of connecting

Most overloads happen while people change cables. This order prevents them:

1. Source off, or its output off.
2. Settings of the analyzer: preamplifier off, attenuator at 20 dB or more.
3. Attenuator or DC block onto the analyzer, then the cable, then the circuit.
4. Source on at its lowest level, then up in steps of 10 dB while you watch the screen.
5. For the way back: source off first, and only then the cable.

An amplifier can swing at a frequency that you do not expect, above all if its output is open. It then gives its full power also without an input signal. Never connect an amplifier under development without an attenuator that can take its full supply power.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Lowest frequency | 9 kHz |
| Highest frequency | 3 GHz |
| Resolution bandwidth | 10 Hz to 3 MHz, in steps of 1, 3, 10 |
| Attenuator | 0 to 50 dB in steps of 2 dB |
| Noise floor, preamplifier off | -148 dBm in 1 Hz, attenuator at 0 dB |
| Noise floor, preamplifier on | -163 dBm in 1 Hz, attenuator at 0 dB |
| Phase noise | -95 dBc in 1 Hz at 10 kHz from a carrier of 1 GHz |
| Level accuracy | ±1.5 dB, conditions in section 7.1 |
| Front connector | N female, 50 Ω |
| Maximum power consumption | 60 W |
| Mass | 6.8 kg |

### 3.2 Input limits

Three limits apply at the same time. The first is the general limit for the RF instruments of the lab in SOP-04, chapter 3. It applies to SPA-01 with the preamplifier off. It is lower than the damage level of the instrument, and that is on purpose.

| Condition | Limit |
|---|---|
| Preamplifier off, normal work | The value in SOP-04, chapter 3 |
| RF input with the preamplifier on | 0 dBm |
| Damage level, preamplifier off, attenuator at 10 dB or more | +30 dBm |
| Damage level, preamplifier off, attenuator below 10 dB | +23 dBm |
| DC voltage at the input | 50 V at most |

> **Warning:** With the preamplifier of SPA-01 on, the RF input takes at most 0 dBm. This limit is stricter than the general RF limit in SOP-04, chapter 3 and replaces it. Switch the preamplifier off before you connect a stronger signal.

The limits count for the sum of all signals and not for the part on the screen. If you look at a weak line at 100 MHz, a signal of +25 dBm at 2 GHz still reaches the mixer.

### 3.3 The level for a correct result

The damage level says what survives. A correct result needs a much lower level at the mixer. The mixer level is the input level minus the attenuator setting.

| Mixer level, sum of all signals | Effect |
|---|---|
| Above -5 dBm | The mixer compresses: the trace is too low |
| -20 dBm | Good for general level measurements |
| -30 dBm | Own harmonics of the analyzer 70 dB below the signal |
| -40 dBm | For the measurement of very small distortion |

In automatic mode, the analyzer keeps the mixer at or below -10 dBm for a signal at the reference level. Signals outside the span are not part of this calculation.

### 3.4 Noise floor for each bandwidth

A narrow filter lets less noise through. Each step of ten in the RBW moves the noise floor by 10 dB. Each 10 dB of attenuation raises it by 10 dB.

| RBW | Preamplifier off, 0 dB | Preamplifier on, 0 dB | Preamplifier off, 10 dB |
|---|---|---|---|
| 1 MHz | -88 dBm | -103 dBm | -78 dBm |
| 100 kHz | -98 dBm | -113 dBm | -88 dBm |
| 10 kHz | -108 dBm | -123 dBm | -98 dBm |
| 1 kHz | -118 dBm | -133 dBm | -108 dBm |
| 10 Hz | -138 dBm | -153 dBm | -128 dBm |

Below 100 kHz, the noise floor is up to 15 dB higher than in the table.

### 3.5 Sweep time

The narrower the filter, the longer it needs. The analyzer calculates the shortest correct time and shows it as **SWT**.

| Span | RBW 100 kHz | RBW 1 kHz | RBW 10 Hz |
|---|---|---|---|
| 1 MHz | 5 ms | 2.5 s | Not useful |
| 10 kHz | - | 25 ms | 250 s |
| 100 MHz | 25 ms | 250 s | Not useful |

If you set a shorter time by hand, the lines get lower and move to the right. The word **UNCAL** then appears. Never report a value from a trace with the word **UNCAL**.

### 3.6 Environment

Use the analyzer at 5 to 40 °C without condensation. Section 7.1 gives the narrower range for full accuracy.

### 3.7 Working out a safe setup

Add levels and losses before you connect. The example is an amplifier with a gain of 26 dB that gets -5 dBm from a generator.

| Step | Level |
|---|---|
| Expected output: -5 dBm + 26 dB | +21 dBm |
| Highest possible output, from the data sheet at full saturation | +27 dBm |
| After an outer attenuator of 20 dB, 2 W | +7 dBm |
| Mixer level with an inner attenuator of 30 dB | -23 dBm |

Plan with the highest possible output and not with the expected one. The amplifier can reach saturation by a typing mistake at the generator. With the preamplifier off, the +7 dBm at the input are far below the limit, and the mixer works in its good range. With it on, they are above the limit of 0 dBm. The outer attenuator takes 0.5 W and gets warm; its rating of 2 W leaves a margin.

If the numbers leave less than 6 dB up to a limit, choose the next larger attenuator. A lost 10 dB of sensitivity can be recovered with a narrower filter. A burnt mixer cannot.

## 4 Setting up

### 4.1 Place and cable

1. Keep 10 cm free behind the instrument. The air leaves at the rear.
2. Check the input connector by SOP-04, chapter 4 before you attach anything.
3. Choose a cable that is rated for your frequency. The blue cables of bench 4 lose about 0.6 dB for each metre at 1 GHz and 1.1 dB at 3 GHz.
4. Hold the cable straight, turn only the nut, and use the torque from SOP-04, chapter 5.
5. If your cable has another connector, use one adapter and not a chain of three. Each adapter adds an error of up to 0.2 dB.
6. Support a heavy filter or attenuator with foam. Its weight bends the input connector.

### 4.2 Switching on

SPA-01 stays in standby when nobody uses it. The reference oscillator is then warm.

1. Press the power button. The self-test of SPA-01 takes 90 seconds.
2. If the lamp was orange before you pressed the button, the instrument came from standby. From standby, SPA-01 is ready 5 minutes after the start.
3. If the lamp was off, somebody has cut the power. The warm-up time of SPA-01 from cold is 30 minutes.
4. Remove all signals from the input.
5. Press **System**, **Align now**. The alignment takes 40 seconds and corrects the level with an internal source.
6. Press **Preset**.

Check the word **EXT** in the top line. It means that the analyzer uses the 10 MHz reference of another instrument. If the cable is missing and the setting is still there, code S118 appears.

### 4.3 The state after Preset

| Setting | Value after Preset |
|---|---|
| Span | Full: 9 kHz to 3 GHz |
| Reference level | 0 dBm |
| Attenuator | Automatic, 10 dB |
| Preamplifier | Off |
| RBW and VBW | Automatic, 3 MHz |
| Detector | Peak |
| Trace | Clear and write |

This state is a safe start for signals up to the general limit. It is not a good state for measuring: the wide filter hides everything below about -73 dBm.

### 4.4 Joining the reference of two instruments

If you measure a signal of SIG-01 to better than a few hertz, both instruments should use the same 10 MHz reference. Connect **10 MHz OUT** of SIG-01 to **10 MHz IN** of SPA-01 with a BNC cable. Set **System**, **Reference**, **External**. The top line shows **EXT**, and after some seconds the frequency difference becomes zero.

With a common reference, a wrong frequency of the shared source is invisible. Use the method for comparing levels and small shifts, and not for checking whether a frequency is right.

### 4.5 Correcting for cables and probes

Every part between your circuit and the input changes the level, and the change depends on the frequency. For a wide span, one number for the external gain is not enough. A correction table solves this.

1. Take the loss of your cable at some frequencies from its data sheet, or measure it with VNA-01 as MAN-VNA-01, chapter 8 shows.
2. Press **Ampl**, **Correction**, **New table**.
3. Enter pairs of frequency and gain. A loss is a negative gain. Five pairs are enough for a short cable.
4. Give the table the name of the cable, for example "blue-2m".
5. Switch it on. The sign **CORR** appears.

Between two points, the analyzer uses a straight line. Outside the first and the last point, it uses the value of the nearest one. The table moves the noise floor as well, so a lossy cable makes the noise look higher at the upper end. This is right: a signal at your circuit must be stronger there to be seen.

## 5 Controls and basic operation

### 5.1 Front panel

| Area | Keys | Use |
|---|---|---|
| Main | **Freq**, **Span**, **Ampl** | Which part of the spectrum, and which levels |
| Filter | **BW**, **Sweep** | RBW, VBW, time |
| Trace | **Trace**, **Detector** | Average, maximum hold, comparison |
| Marker | **Peak**, **Marker**, **Delta** | Reading numbers |
| Functions | **Measure** | Channel power, harmonics, zero span |
| Store | **File**, **Quick save** | Files and pictures |

The keys open menus at the right side. Enter numbers with the keypad and close them with the unit key. The value 100 with the key **MHz** is not the same as 100 with **kHz**; the unit is the most common typing mistake.

### 5.2 First look at an unknown signal

1. Put an attenuator of 30 dB at the input. Its own power rating must be higher than the power of the source; the rating is printed on its body.
2. Press **Preset**, then set the attenuator of the analyzer to 30 dB by hand.
3. Switch the source on.
4. Look at the full span and note the strongest line. Add the 30 dB of the outer attenuator to its level.
5. Switch the source off. If the real level is safely below the limit, remove the outer attenuator.
6. Switch the source on, and set the reference level 5 dB above the strongest line.
7. Reduce the span around the line of interest, and let the RBW follow.

Enter the outer attenuator under **Ampl**, **External gain**, as a negative number. The screen then shows the level at your circuit.

### 5.3 Reference level and attenuator

The reference level moves the scale. The attenuator protects the mixer. In automatic mode, they are coupled, and this is right most of the time. Uncouple them in two cases:

- A weak line stands beside a strong one outside the span. Raise the attenuator by hand, because the coupling does not know the strong one.
- You look for the weakest signals and you are sure that nothing strong is present. Set the attenuator to 0 dB.

### 5.4 Resolution bandwidth

The trace shows the shape of the filter and not of the signal. A pure sine wave with an RBW of 100 kHz looks like a hill 100 kHz wide. Two lines can be told apart if their distance is larger than the RBW. If one is 40 dB weaker, the distance must be about five times the RBW, because the filter has sloping sides.

| Task | RBW |
|---|---|
| Overview of a wide range | 1 to 3 MHz |
| Lines of a clock with 10 MHz distance | 300 kHz |
| Sidebands of a converter with 100 kHz switching frequency | 10 kHz |
| Hum sidebands at 60 Hz | 10 Hz |

### 5.5 Markers

**Peak** puts the marker on the highest point. **Next peak** goes to the next lower one. **Delta** fixes the first marker, and the second one shows the difference in frequency and level. A difference is more exact than two single levels, as section 7.2 explains.

The marker shows the frequency of a screen point. With 1,001 points and a span of 1 GHz, a point is 1 MHz wide. Use **Count** for a real count of the frequency. It needs a line at least 20 dB above the noise.

### 5.6 Searching a wide range for weak lines

A full span with a narrow filter would take hours. Divide the work:

1. Sweep the full range with an RBW of 1 MHz and maximum hold for ten sweeps. Note everything that stands out.
2. Divide the range into parts of 100 to 300 MHz. Use 100 kHz with the attenuator at 0 dB, if the sum of all signals allows it.
3. For places of special interest, such as the band of your receiver, use 1 to 10 kHz over a few megahertz.
4. Switch your circuit off and repeat step 2 as a reference. Radio stations reach the bench and stay in this trace.

| Part | RBW | Noise floor, 0 dB | Time for one sweep |
|---|---|---|---|
| 9 kHz to 3 GHz | 1 MHz | -88 dBm | 20 ms |
| 200 MHz | 100 kHz | -98 dBm | 50 ms |
| 5 MHz | 10 kHz | -108 dBm | 125 ms |
| 1 MHz | 1 kHz | -118 dBm | 2.5 s |

The function **Sweep list** runs up to eight such parts one after the other and stores each trace. It saves the typing and avoids a forgotten part.

### 5.7 Reading a trace step by step

A trace looks like a mountain picture, and people begin with the highest peak. A fixed order prevents wrong conclusions:

1. Read the settings at the edge of the screen: centre, span, RBW, attenuator, detector, trace mode.
2. Find the noise floor. Compare it with section 3.4. If it is much higher, something raises it.
3. Look at the shape of the main line. If it has the width of the RBW, the line itself is narrower than the filter.
4. Look for symmetry. Pairs of lines at equal distance left and right come from modulation.
5. Look for equal distances over the full span. They point to a clock or a switching frequency.
6. Only now put a marker on something.

## 6 Measurement functions

### 6.1 Detectors

Each screen point stands for many values. The detector decides which one is shown.

| Detector | Shows | Use |
|---|---|---|
| Peak | The highest value | Search for lines, short signals |
| Sample | One value at random | Noise with a uniform look |
| RMS | The real power in the point | Noise, digital signals, channel power |
| Lowest | The lowest value | Finding a steady line below pulses |

A sine wave has the same level in all four. Noise differs by about 10 dB between peak and RMS. If two people report different noise levels for the same amplifier, ask for the detector first.

### 6.2 Traces

| Trace | What it does | Good for |
|---|---|---|
| Clear and write | New trace in each sweep | Setting up |
| Maximum hold | Keeps the highest value of all sweeps | Signals that jump or come seldom |
| Minimum hold | Keeps the lowest value | Showing steady lines |
| Average | Mean of 2 to 1,000 sweeps | Steady lines close to the noise |
| Stored | Stays unchanged | Comparison before and after |

Average with the RMS detector uses the power. **Log average** uses the decibel values and shows noise 2.5 dB too low. Choose **Power average** for each noise measurement.

### 6.3 Preamplifier

The preamplifier lowers the noise floor by 15 dB. Its price is a lower limit at the input and more distortion. Use it only if the sum of all signals at the input is below -30 dBm. Set the attenuator to 0 dB first. An attenuator of 20 dB in front of the preamplifier takes away more than it gives.

### 6.4 Zero span

With a span of zero, the analyzer stays at one frequency and shows level against time. It becomes a receiver with the RBW as its filter. You can see the pulses of a remote control, the envelope of an amplitude modulation, or the time that a transmitter needs to start.

1. Put the line in the middle of the screen and set the span to zero.
2. Choose an RBW that is wider than the modulation: at least three times its highest frequency.
3. Set the sweep time to show some periods.
4. Trigger with **Video** at a level in the middle of the change.

The shortest rise time is about 0.35 divided by the RBW, or 0.12 µs at 3 MHz.

### 6.5 Channel power

A digital signal spreads its power over a band. A marker on the top shows only the part inside one RBW. The function **Channel power** adds the power over the full band. Set the centre and the width of the channel, an RBW of about 1 % of the width, and the RMS detector. The result has the unit dBm for the full channel.

For a signal with an even level, you can check it by hand: channel power is marker level plus 10 times the logarithm of channel width divided by RBW. With -52 dBm in 30 kHz and a width of 3 MHz, the sum is -52 + 20 = -32 dBm.

### 6.6 Harmonics

**Harmonics** measures the carrier and up to nine multiples in one table. It gives each one in dBc, which means decibels below the carrier. Before you believe the table, test if the harmonics come from the analyzer:

1. Note the level of the second harmonic.
2. Raise the attenuator by 10 dB.
3. If the harmonic stays at its level, it belongs to the signal.
4. If it falls by more than 2 dB, the analyzer makes a part of it. Raise the attenuator again until it stays.

### 6.7 Limit lines

A limit line is a curve on the screen that a trace must not cross. Enter it as a table of frequency and level, and save it with a name. The analyzer shows **Pass** or **Fail** and marks the highest crossing. A line that you enter is your own; the lab stores no official limit lines, and a "Pass" at this bench is not a proof of conformity.

### 6.8 Near-field probes

The accessory drawer of bench 4 has two loops and one rod with a BNC connector. They pick up the field a few millimetres above a board. A loop reacts to current and the rod to voltage. They have an insulating cover, but they are not made for touching live parts.

> **Warning:** Use the near-field probes of bench 4 only above circuits below the live-work limit in P12, chapter 3. Keep the probe cable away from fans and hot parts.

The level depends on distance and angle. Near-field values compare places and versions of the same board. They do not say how much the device sends out at a distance.

### 6.9 Demodulation by ear

**Listen** makes the AM or FM content of a line audible at the headphone socket. A radio programme, the rattle of a converter or the hum of a supply can be recognised in seconds. Set the volume low before you put the headphones on. Listen only to signals of your own setup and to broadcast stations.

### 6.10 Intermodulation of two signals

Two strong signals in one amplifier create new lines. If the signals are at 100 MHz and 101 MHz, the third-order lines are at 99 MHz and 102 MHz. These two are the most disturbing ones, because no filter can remove them so close to the signals.

1. Combine two generators with a power combiner. SIG-01 gives one signal; the second must come from your own setup.
2. Set both signals to the same level, 10 dB below the point where the amplifier compresses.
3. Set the attenuator until the third-order lines no longer change when you add 10 dB.
4. Measure the distance between one signal and its nearest third-order line.

The intercept point at the output is the level of one signal plus half of this distance. With two signals of 0 dBm and a distance of 50 dB, it is +25 dBm. Check the result: if both signals fall by 5 dB, the third-order lines must fall by 15 dB. If they do not, the generators influence each other or the analyzer takes part.

### 6.11 Noise density

The marker function **Noise** gives the noise in 1 Hz, already corrected for the filter shape and the detector. Use it for amplifiers and references. The noise of your circuit must be higher than that of the analyzer by at least 6 dB; otherwise correct it with the table in section 7.4.

Example: an amplifier with a gain of 30 dB and a noise figure of 5 dB has a noise of -174 + 30 + 5 = -139 dBm in 1 Hz at its output. The analyzer has -148 dBm at 0 dB attenuation. The distance is 9 dB, and the shown value is about 0.5 dB too high. With an attenuator of 10 dB, the noise of the analyzer would be -138 dBm, and the measurement would be useless.

### 6.12 Occupied bandwidth

**Occupied bandwidth** finds the width that contains 99 % of the power of a signal. Set the span to about two or three times the expected width and the RBW to about 1 % of it. Use the RMS detector and an average over 20 sweeps. If the span is too large, the noise beside the signal counts as power, and the width comes out too large. Check that the noise is at least 30 dB below the top of the signal.

## 7 Accuracy and calibration

### 7.1 Conditions

The level accuracy is ±1.5 dB under these conditions: warm instrument, alignment done, 20 to 30 °C in the room, a signal at least 20 dB above the noise, an attenuator setting of 10 dB or more, and automatic sweep time. With the preamplifier on, use ±2 dB. Below 100 kHz, use ±2.5 dB.

Run **Align now** again when the room temperature has changed by more than 6 °C. The alignment corrects the drift of the filters and amplifiers inside.

### 7.2 Difference measurements

Many errors are equal for two signals that you measure one after the other. For a difference, only the changes count.

| Comparison | Error |
|---|---|
| Two lines of equal frequency, same settings, 10 dB apart | ±0.2 dB |
| Same, 60 dB apart | ±0.6 dB |
| Two lines at 100 MHz and 1 GHz, same settings | ±1.0 dB |
| After a change of the attenuator | Add ±0.3 dB |
| After removal and new connection of the cable | Add ±0.1 dB |

An example is the loss of an attenuator. Measure the source with a direct cable, then with the attenuator in between. The difference has an error of about ±0.4 dB, although each single value has ±1.5 dB.

### 7.3 Mismatch

If source and input do not have exactly 50 Ω, a part of the power goes back and forth. The error depends on the length of the cable and cannot be calculated from the levels alone. An attenuator of 6 to 10 dB at the input reduces it. The standing wave ratio of the input is below 1.5 with an attenuator setting of 10 dB, and up to 2.5 at 0 dB. This is one more reason not to work at 0 dB without need.

### 7.4 Signals near the noise

A line close to the noise looks too high, because the noise adds to it.

| Shown distance to the noise | The line is too high by |
|---|---|
| 3 dB | 3.0 dB |
| 6 dB | 1.3 dB |
| 10 dB | 0.5 dB |
| 20 dB | Below 0.1 dB |

Subtract the value from the table, or reduce the RBW until the distance is large enough. The table applies to the RMS detector with power average.

### 7.5 Frequency

The internal reference has an error of ±1 ppm for each year since the calibration, plus ±0.5 ppm for the temperature. At 1 GHz, 1 ppm is 1 kHz. If you must know a frequency better, use a common reference with a better source, and say in the report which one.

### 7.6 Calibration interval

SPA-01 is calibrated every 12 months. P9, chapter 2 explains the label. After an overload of the input, the label is no longer valid, no matter which date it shows. Tag SPA-01 and report the overload as P7, chapter 5 describes.

### 7.7 Quick check of the level

1. Connect SIG-01 with a cable of 1 m, and set 100 MHz and -10 dBm.
2. Set the centre to 100 MHz, the span to 1 MHz, the RBW to 10 kHz and the attenuator to 10 dB.
3. The marker must show -10.2 dBm ±2.2 dB. The cable loses 0.2 dB, and both instruments have their own error.
4. Change the level of SIG-01 in steps of 10 dB down to -60 dBm. Each step must be 10 dB ±0.5 dB on the screen.

A failure in step 3 with good steps in step 4 points to a damaged attenuator or connector.

### 7.8 Which error is the largest?

Before a long improvement, estimate the parts of the error. The example is a single level of -30 dBm at 900 MHz, measured through 2 m of cable.

| Part | Without care | With care |
|---|---|---|
| Analyzer | 1.5 dB | 1.5 dB |
| Cable loss not entered | 1.1 dB | 0.1 dB with a measured loss |
| Mismatch at 0 dB attenuation | 0.9 dB | 0.3 dB with a 10 dB attenuator |
| Worn adapter | 0.5 dB | 0.1 dB |
| Noise, 12 dB distance | 0.3 dB | 0.0 dB with a narrower filter |

With care, the analyzer itself is the main part, and a better cable would not help any more. If you need less than 1.5 dB, compare with a known level: set SIG-01 to the same frequency and level, measure both in the same way, and use the difference. The result is then as good as SIG-01, whose accuracy is in MAN-SIG-01, chapter 7.

## 8 Worked examples

### 8.1 Harmonics of a transmitter module

**Task.** A module for 434 MHz sends with 10 dBm at its cable output. Its harmonics should be 40 dB below the carrier.

1. The level is known from the data sheet, and it is below the limit. Use an outer attenuator of 10 dB in addition, because modules can be set wrongly.
2. Set the external gain to -10 dB, the reference level to +15 dBm and the attenuator of the analyzer to 20 dB.
3. Set the module to a steady carrier. Read the carrier with a span of 10 MHz.
4. Use **Harmonics** with five multiples. The fifth is at 2.17 GHz and still inside the range.
5. Test with 10 dB more attenuation.

| Line | Frequency | Level | Distance |
|---|---|---|---|
| Carrier | 434 MHz | +9.4 dBm | - |
| Second | 868 MHz | -36.1 dBm | 45.5 dB |
| Third | 1,302 MHz | -28.7 dBm | 38.1 dB |
| Fourth | 1,736 MHz | -58 dBm | 67 dB |
| Fifth | 2,170 MHz | -49 dBm | 58 dB |

**Result of the sample run.** The third harmonic misses the aim by 1.9 dB. The levels do not change with more attenuation, so they belong to the module. The error of a difference at two frequencies is ±1 dB, so the miss is real. A low-pass filter at the output is needed.

### 8.2 A weak line beside a strong one

**Task.** A mixer gives a wanted signal of -20 dBm at 100 MHz. You suspect an unwanted line at 100.05 MHz about 70 dB lower.

1. The distance is 50 kHz. An RBW of 1 kHz separates the lines, because the distance is 50 times the filter.
2. Calculate the noise. With 10 dB of attenuation, the noise floor at 1 kHz is -108 dBm. The unwanted line at -90 dBm would be 18 dB above it.
3. Think of the phase noise. At 50 kHz from the carrier, the analyzer has about -105 dBc in 1 Hz. In 1 kHz this is 30 dB more: -75 dBc, or -95 dBm.
4. The phase noise of the analyzer is thus higher than its noise floor, and the line would stand only 5 dB above it. Use an RBW of 100 Hz, which gives 15 dB.
5. Set the span to 200 kHz, average 20 sweeps and wait about 50 seconds for each.

**Result of a sample run.** A line stands at 100.05 MHz with -91 dBm, 71 dB below the wanted signal. It disappears when the oscillator of the mixer is switched off, so it belongs to the circuit.

### 8.3 Noise from a switched converter

**Task.** A board with a converter disturbs a radio receiver at 27 MHz. You look for the source.

1. Attach the large loop to the input. Set 1 to 60 MHz, an RBW of 100 kHz, the preamplifier on and maximum hold. The loop delivers far less than -30 dBm.
2. Hold the loop 5 mm above each part of the board and move it slowly.
3. Store the trace of the strongest place. Then switch the converter off and compare.
4. Change to the small loop for the exact place.

**Result of a sample run.** The strongest place is not the coil but the diode beside it, with a broad hill at 24 to 31 MHz. The hill is the ringing of the diode at each switching edge. After a small resistor and capacitor are placed across the diode, the hill falls by 14 dB. The receiver works.

**Lesson.** The distance of the lines is the switching frequency, here 250 kHz. The hill shows which edge makes them strong. The switching frequency alone would not have led to the diode.

### 8.4 Output of an oscillator with sidebands

**Task.** An oscillator at 50 MHz drives a converter chip. The result of the converter contains lines at a distance of 60 Hz.

1. Connect the oscillator through a DC block. Its output has 1.6 V of DC.
2. Set the centre to 50 MHz, the span to 1 kHz and the RBW to 10 Hz. A sweep takes 25 seconds.
3. Look at both sides of the carrier.

**Result of a sample run.** Lines stand at ±60 Hz and ±120 Hz, 52 dB and 47 dB below the carrier. The line at ±120 Hz is the stronger one. This points to the ripple after a rectifier and not to a magnetic field of the mains. With a battery in place of the supply, both lines vanish in the noise. The regulator of the oscillator needs a better filter.

### 8.5 Channel power of a digital radio link

**Task.** A radio module fills a channel of 2 MHz. You need its total power and the power in the neighbouring channel.

1. Let the module send without pause. If it sends in short packets, use maximum hold for the shape and zero span for the duty cycle.
2. Set the channel width to 2 MHz, the RBW to 20 kHz and the RMS detector. Average the power over 50 sweeps.
3. Set the neighbour at a distance of 5 MHz with the same width.

**Result of a sample run.** The channel has +3.1 dBm, and the neighbour has -44 dBm, a distance of 47 dB. The marker on the top of the hill showed only -15 dBm, because it sees 20 kHz of 2 MHz. The check by hand fits: -15 + 20 = +5 dBm for an even level, and the real hill is lower at its sides.

### 8.6 Pulses of a remote control

**Task.** A door sensor sends short messages at 868 MHz. The receiver misses some of them. You want the length of the messages, the pause between them and the level.

1. Fix the sensor at a distance of 1 m from a short receiving antenna. The antenna is for receiving only, and the level stays below the -20 dBm of section 2.3.
2. Find the line with maximum hold: centre 868 MHz, span 2 MHz, RBW 30 kHz. Press the button of the sensor some times. The line is at 868.31 MHz.
3. Set the span to zero, the RBW to 300 kHz and the sweep time to 200 ms.
4. Set the video trigger to -50 dBm, single sweep, and press the button.

**Result of a sample run.** The sensor sends three messages of 18 ms with pauses of 25 ms. The first has -31 dBm. The second and the third have -38 and -44 dBm. The supply voltage of the sensor falls while it sends, and its power falls with it.

**Proof.** With a bench supply in place of the small cell, all three messages have -31 dBm. The cell is too weak or old, or the board needs a larger capacitor. OSC-01 can show the voltage during the message; see MAN-OSC-01, chapter 8.

### 8.7 Loss of a filter without a network analyzer

**Task.** A low-pass filter should pass 50 MHz and stop 150 MHz. VNA-01 is in use, and SIG-01 is free.

1. Connect SIG-01 directly to the analyzer with the two cables and one adapter. Set 50 MHz and 0 dBm, and note the level. Do the same at 150 MHz.
2. Switch the output off, put the filter in place of the adapter, and switch it on.
3. Measure the same two frequencies with the same settings.

| Frequency | Direct | With filter | Loss |
|---|---|---|---|
| 50 MHz | -0.6 dBm | -1.1 dBm | 0.5 dB |
| 150 MHz | -0.9 dBm | -47.3 dBm | 46.4 dB |

**Error.** At 50 MHz, the error of the difference is about ±0.4 dB, so the loss is between 0.1 and 0.9 dB. At 150 MHz, it is about ±0.8 dB. For the stop band this is good enough. For the pass band it is weak, because the value itself is so small. VNA-01 gives a far better value there and shows the full curve.

**Trap.** At 150 MHz, the third harmonic of a 50 MHz signal can also be seen. Set the generator to 150 MHz for the second value. Do not read the harmonic of the 50 MHz signal.

### 8.8 An amplifier that oscillates

**Task.** An amplifier for 100 MHz gives a distorted output, but only with a long cable at its input.

1. Assume the worst level. The amplifier can give +23 dBm at saturation. Use an outer attenuator of 20 dB, 2 W.
2. Remove the input signal and close the input of the amplifier with 50 Ω. Look at the full span with maximum hold. Nothing stands above the noise.
3. Replace the termination by the long cable, open at its far end, and look again.

**Result of a sample run.** A line appears at 1.72 GHz with +4 dBm, although no signal is applied. When you move your hand near the cable, the line shifts by some megahertz. A real signal would not react to a hand. The amplifier has gain far above its working range, and the open cable gives the feedback a path.

**Solution.** A resistor of 10 Ω in series with the input and a better ground below the amplifier stop the oscillation. Test it again with the open cable, a shorted cable and three lengths of cable. An amplifier that is quiet at one length can still swing at another.

**Lesson.** Look at the full span first, also if you are interested in 100 MHz only. With a span of 10 MHz around the wanted signal, the line at 1.72 GHz stays invisible, and the distortion remains a riddle.

## 9 Data, remote control and firmware

### 9.1 Files

| Kind | Format | Content |
|---|---|---|
| Trace | CSV | Frequency and level for 1,001 to 10,001 points, with the settings in the header |
| Picture | PNG | The screen |
| Setup | STA | Settings, limit lines and correction tables |

**Quick save** writes a picture and a trace with the same name. This is the best habit: the picture shows the idea, and the trace lets you calculate.

### 9.2 Storage

The internal storage of SPA-01 has 4 GB. It holds more than 100,000 traces, but a search in a full folder is slow. P8, chapter 5 describes when files are deleted. SPA-01 has 12 setup memories. They keep limit lines and correction tables as well, so check after a recall if an external gain from another setup is active. The sign **CORR** in the top line shows it.

### 9.3 Moving files

Save to the project folder on the lab share with **File**, **Network**, or to a USB stick at the front. P8, chapter 4 has the rule for the stick. The CSV file uses a point as the decimal sign and a comma between columns.

### 9.4 Remote control

The remote control socket port of SPA-01 is 5023. Text commands end with a line feed. A short program for one trace has these steps:

| Command | Effect |
|---|---|
| `*IDN?` | Name and firmware version |
| `FREQ:CENT 100MHZ` | Centre frequency |
| `FREQ:SPAN 1MHZ` | Span |
| `INIT:CONT OFF` | Stops the continuous sweep |
| `INIT:IMM;*WAI` | One sweep, then wait |
| `TRAC:DATA? TRACE1` | Sends the levels |

Without `*WAI`, the program reads the trace of the sweep before. The levels then belong to the old setting, and nothing warns you. Set the waiting time of your program longer than the sweep time in section 3.5.

### 9.5 Firmware

The approved firmware version of SPA-01 is 6.0.3. You find it under **System**, **Info**. A different version can treat averages in another way, so old and new results may differ. Tell the duty technician and read SOP-08 before you continue.

### 9.6 A script for a series

For a series over temperature or supply voltage, write the settings into the program and not only on the screen. A good series has these properties:

- It sends **Preset** first, and then every setting that matters. The result does not depend on the member before.
- It reads the error list after each step and stops at S101.
- It stores the trace and the marker value, not the marker value alone.
- It measures a reference at the start, in the middle and at the end, for example a line of SIG-01. If the reference changes by more than 0.3 dB, the series is not usable.
- It switches the preamplifier off at the end, also after an error.

Watch the first round yourself. For the time after it, P5, chapter 5 tells you how long a running measurement may be alone.

## 10 Care and maintenance

### 10.1 Connector

The input connector decides the quality of every result. SOP-04 says how to inspect and clean it, and with which torque you close it. Three habits are special for this bench:

- Leave the short N adapter ("connector saver") on the input. It takes the wear. The duty technician replaces it.
- Put the cap on the input when no cable is attached.
- Never use the input as a handle or as a rest for a heavy part.

### 10.2 Cleaning the case

P7, chapter 4 has the rule for the case and the screen. The connectors are the exception, and only SOP-04 applies to them.

### 10.3 Fuse

The mains fuse of SPA-01 is T 2 A, in the power socket at the rear. P10, chapter 5 says who may replace it. The RF input has no fuse. An attenuator that has burnt out cannot be repaired at the bench.

### 10.4 Before you leave the bench

1. Switch the source off, then remove the cable at the analyzer.
2. Put on the cap.
3. Press **Preset**, which also switches the preamplifier off.
4. Save and delete your files.
5. Press the power button briefly. The lamp must turn orange. Leave SPA-01 in standby, which keeps the reference warm, and do not cut the power at the rear.
6. Put the attenuators, the loops and the DC block back into the drawer.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| S101 | Input overload: the mixer or the converter gets too much | Switch the source off, raise the attenuator, find the real level |
| S118 | Reference unlocked: the external 10 MHz is missing or too weak | Connect it with at least 0 dBm, or choose **Internal** |
| S207 | Overtemperature | Free the rear, let the fan run for 10 minutes in standby |

S101 is a warning for the result and often also for the instrument. After S101 with a level above the limits in section 3.2, do the quick check in section 7.7, then tag the instrument and report the event, also if the check passes. If S207 returns with a free rear, stop and report it.

### 11.2 No signal

1. Is the source on? SIG-01 starts with its output off.
2. Is the frequency inside the span? Press **Preset** and look at the full range.
3. Is the level above the noise? Compare with section 3.4.
4. Is **External gain** set to a wrong value? The sign **CORR** shows it.
5. Does the cable work? Exchange it. Look at the centre contact of both ends.
6. Does the quick check with SIG-01 work? Then the analyzer is fine, and the fault is in your circuit.

### 11.3 Lines that should not be there

| Sign | Likely cause | Test |
|---|---|---|
| Line at 0 Hz at the left edge | Always there: leakage of the first oscillator | None needed |
| Line stays when the cable is removed | Made by the analyzer | Note it as a known line |
| Line moves by 2 kHz when the source moves by 1 kHz | Second harmonic, from source or analyzer | Attenuator test in section 6.6 |
| Lines at a radio or telephone frequency | The cable or the circuit picks up a station | Close the case, use a shorter cable |
| Many lines at an equal distance | A switched converter or a digital clock near by | Switch lamps, chargers and screens off one after the other |
| Two lines beside two strong signals, at an equal distance | Intermodulation | 10 dB more attenuation: if they fall by more than 10 dB, the analyzer makes them |

### 11.4 The level is wrong

| Difference to the expectation | Think of |
|---|---|
| 3 dB or 6 dB | Voltage read as power, open voltage or matched voltage, power divider |
| 10, 20 or 30 dB | Forgotten attenuator or external gain |
| 1 to 3 dB, larger at high frequency | Cable loss, worn adapter |
| Changes when you touch the cable | Loose nut or broken shield |
| Falls in steps of 10 dB, but too low by several dB in all | Damaged input; do the quick check |
| Level rises with the RBW | You measure noise or a wide signal, not a line |

### 11.5 The trace is unsteady

A trace that jumps has one of three reasons. The signal itself may be pulsed; use maximum hold or zero span to see it. The sweep may be faster than the pulses, so that each sweep meets another part. Or a connection is loose. Move the cable gently at each end and watch the marker. A change of more than 0.2 dB means that the connection needs cleaning and the right torque, or the cable is at its end.

### 11.6 Noise floor higher than in the table

| Cause | How to recognise it | Help |
|---|---|---|
| Attenuator not at 0 dB | The value on the left side of the screen | Lower it if the signals allow |
| Peak detector in use | Noise about 10 dB higher than with RMS | RMS and power average |
| Strong signal outside the span | The noise falls when you remove the cable | Put a filter in front of the input |
| Noise from your circuit | The noise falls when the circuit is off | This is a result and not a fault |
| Correction table active | **CORR** in the top line | Switch it off, or accept the higher floor |
| Damaged input | None of the above helps; the quick check fails | Tag and report the instrument |

### 11.7 The frequency is wrong

Without a common reference, an error of up to about 1.5 kHz at 1 GHz is normal in the first year after the calibration. A larger one has other reasons. With a wide span, the marker reads the screen point and not the line; use **Count**. If all frequencies are wrong by the same share, an external reference with a wrong value is active: look for **EXT**, and choose **Internal** to compare. If the difference changes over minutes, the source or the analyzer is still warming up. A crystal oscillator on a new board drifts by some parts in a million during its first ten minutes.

### 11.8 Problems with files and remote control

| Problem | Cause | Help |
|---|---|---|
| CSV values are all in one column | The spreadsheet expects a semicolon | Choose the comma as the separator at the import |
| Level in the file and in the picture differ | The trace was still running between the two saves | Stop with **Single** before you save |
| No connection to the instrument | Another program holds the socket | Close it, or press **Local** |
| The program stops after some traces | Waiting time shorter than the sweep | Use the sweep time that the analyzer reports, plus two seconds |

### 11.9 When to stop

Stop, tag and report the instrument if the input got more than its limit, if the connector is bent, if the quick check fails, or if **Align now** ends with an error two times. If you smell burning, SOP-10 comes first.

## 12 Quick reference

### 12.1 Before you connect

1. Highest level of the source known, also of parts outside the span.
2. DC on the line known; DC block ready.
3. Preamplifier off.
4. Connector inspected (SOP-04).
5. Outer attenuator in place, if anything is uncertain.

### 12.2 Before you write a value down

1. No **UNCAL**, no S101.
2. **CORR** and external gain as you want them.
3. RBW narrower than the distance of the lines.
4. Line at least 20 dB above the noise, or corrected with section 7.4.
5. Attenuator test done for harmonics and intermodulation.
6. Detector right: RMS for noise, any for a line.

### 12.3 Values at a glance

| Item | See |
|---|---|
| Limits at the input | Section 3.2 |
| Mixer level | Section 3.3 |
| Noise floor for an RBW | Section 3.4 |
| Warm-up and alignment | Section 4.2 |
| Accuracy of a difference | Section 7.2 |
| Codes | Section 11.1 |

### 12.4 A complete line for the report

"Third harmonic of the 434 MHz carrier: 38.1 dB ±1 dB below the carrier, measured with SPA-01, RBW 100 kHz, peak detector, attenuator 20 dB, outer attenuator 10 dB, harmonics unchanged with 10 dB more attenuation." With this line, another member can repeat the measurement without a question.
