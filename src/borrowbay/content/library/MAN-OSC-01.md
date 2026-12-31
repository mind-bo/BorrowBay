# MAN-OSC-01 Oscilloscope manual

Version 1, effective 2026-08-15. This manual applies to the oscilloscope OSC-01 at bench 1. The duty technician maintains it. The oscilloscope shows how a voltage changes with time, on up to four channels at once.

## 1 About this manual

### 1.1 What this manual covers

This manual tells you how to connect, set, read and look after OSC-01. It gives the limits of the inputs and the supplied probes, explains the measurement functions, and works through five typical tasks from the first connection to the written result. It does not teach circuit theory. It assumes that you know the difference between DC and AC, and that you can read a schematic.

Where the lab has a common rule for all instruments, this manual names the document that owns the rule. If a rule in this manual and a common rule differ, P12, chapter 1 tells you which one to follow.

### 1.2 How to find what you need

| Your question | Go to |
|---|---|
| Can I connect this signal? | Chapter 3 |
| Which probe setting do I need? | Section 4.3 |
| The picture does not stand still | Section 5.4 |
| How exact is my reading? | Chapter 7 |
| How do I get the data into a report? | Chapter 9 |
| What does the code on the screen mean? | Section 11.1 |
| I have used the instrument before and need a reminder | Chapter 12 |

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Channel | One input with its own amplifier, scale and offset |
| Division | One square of the screen grid; the screen has 10 across and 8 up |
| Record | All samples that belong to one trigger event |
| Trigger | The event that fixes time zero of the picture |
| Bandwidth | The frequency at which a sine wave is shown at about 71 % of its real height |
| Reference lead | The short lead with a clip at the side of a probe, joined to the metal shell of the input |

### 1.4 Related documents

Use this manual together with the following documents. SOP-01 gives the steps before and after each session. SOP-02 describes how to probe a circuit that is live, and P12 sets the voltage limits. P8 says where measurement files go. If you need a logic picture of more than four lines, MAN-LOG-01 describes a better instrument for the task. If you need the level of one frequency beside a much stronger one, use the spectrum analyzer in MAN-SPA-01.

## 2 Safety

### 2.1 The input shells are earthed

The metal shells of all four BNC inputs are joined to each other and to protective earth through the mains cable. The reference lead of a passive probe is joined to the shell. It follows that the reference lead is an earth connection and never a second free test point.

> **Warning:** Connect the reference lead only to a point that is at earth potential or fully isolated from earth. A reference lead on any other live point makes a short circuit through the oscilloscope and can cause burns, fire and damage.

Before you attach the first reference lead, switch the circuit off and find out how it is supplied. A battery-powered board is isolated until something else joins it to earth, such as a USB cable to a computer. An output of a bench supply is isolated only if its earth link is open. If you do not know, treat the circuit as earthed and measure the voltage between the planned point and earth with DMM-01 first, by the method of SOP-02.

> **Warning:** Never disconnect, cover or bypass the protective earth of the oscilloscope to "float" a measurement. The whole metal frame would then take the voltage of the circuit.

### 2.2 Measuring between two points that are not at earth

You often need the voltage across a part that has neither end at earth, for example a sense resistor in the positive supply line. Use two channels:

1. Switch the circuit off.
2. Fit the tip of probe 1 to one end of the part and the tip of probe 2 to the other end.
3. Join both reference leads to the earthed reference point of the circuit. If the circuit has no such point, clip the two leads to each other and to nothing else.
4. Set both channels to the same scale and the same probe factor.
5. Switch the circuit on, and select **Math**, then **CH1 - CH2**.

The method works well when the difference is not much smaller than the two voltages. With 12 V on both ends and a difference of 20 mV, the errors of the two channels hide the result. In that case use DMM-01 for a steady value.

### 2.3 Voltage limits for people

The limits in chapter 3 protect the instrument. They do not say what is safe for you. The limit for work on a live circuit is in P12, chapter 3. The stricter limit for a probe that you hold in your hand is in SOP-02, chapter 3. A probe rating above these limits is no permission to work above them.

### 2.4 Mains circuits

Do not connect OSC-01 to the mains, to a mains filter, or to the primary side of a switched power supply. The lab keeps no differential high-voltage probe for this instrument, and the supplied probes are not suitable for the short, strong surges of a mains circuit. If your project needs such a measurement, ask the safety coordinator before you plan the setup.

### 2.5 Who may use the instrument

The training level follows the general rule in P6, chapter 3. This manual asks for no higher level. Work on live circuits has further conditions about people, which SOP-02, chapter 2 lists.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Number of channels | 4 analog channels |
| Bandwidth | 200 MHz for the instrument alone, DC coupled; about 140 MHz together with a 10:1 probe |
| Rise time of the instrument | 1.75 ns |
| Vertical resolution | 8 bit, 256 steps over the full screen height |
| Highest sample rate | 2 GSa/s with one channel on |
| Longest record | 40 million points with one channel on |
| Time scale | 1 ns to 50 s for each division |
| Front connector | BNC, one for each channel and one for the external trigger |
| Maximum power consumption | 90 W |
| Mass | 4.2 kg |

### 3.2 Input limits

These are the highest values at the BNC socket. The limit of your setup is the smallest value in the chain: socket, probe, and the rule for people.

| Input setting | Highest voltage | Note |
|---|---|---|
| 1 MΩ, up to 100 kHz | 300 V RMS or 300 V DC | DC and AC parts together |
| 1 MΩ, 1 MHz | 50 V RMS | Read values between the rows from the next higher frequency |
| 1 MΩ, 10 MHz and above | 5 V RMS | The input protection absorbs energy at high frequency |
| 50 Ω | 5 V RMS | Applies at DC too; there is no margin for a short overload |
| External trigger | ±8 V | 1 MΩ, no probe factor |

> **Warning:** The 50 Ω setting opens at an overload (E11), but too slowly to protect the input. More than 5 V RMS can destroy the input resistor within a second. Set the input to 1 MΩ before you connect a source that you have not measured.

A voltage above the socket limit is allowed only in front of a suitable probe. With a 10:1 probe, the socket sees one tenth of the voltage at the tip.

### 3.3 Limits of the supplied probes

Four switchable passive probes stay with the instrument. The switch on the handle selects the factor.

| Property | Switch at 10:1 | Switch at 1:1 |
|---|---|---|
| Highest voltage at the tip | At 10:1: 300 V RMS up to 100 kHz | At 1:1: 100 V RMS up to 100 kHz |
| Bandwidth of the probe | At 10:1: 200 MHz | At 1:1: 8 MHz |
| Load on the circuit | 10 MΩ with 12 pF | 1 MΩ with 95 pF |
| Smallest useful signal | About 10 mV peak to peak | About 1 mV peak to peak |

The permitted voltage of the probe also falls with frequency. At 10 MHz, keep the signal at the tip of a 10:1 probe below 30 V RMS.

### 3.4 Sample rate, memory and channels

The channels share the converters and the memory. The more channels you switch on, the fewer samples each one gets.

| Channels on | Sample rate for each channel | Longest record for each channel |
|---|---|---|
| 1 | 2 GSa/s | 40 million points |
| 2 | 1 GSa/s | 20 million points |
| 3 or 4 channels on | 500 MSa/s | 10 million points |

Switch off channels that you do not need. With four channels on, sine waves above about 200 MHz are close to half the sample rate, and fast edges show false ripples. For edges faster than 5 ns, use one or two channels.

### 3.5 Vertical scale

At 1 MΩ, the scale goes from 1 mV to 5 V for each division. At 50 Ω, it goes from 1 mV to 1 V for each division. These values are for a probe factor of 1. With the factor set to 10, the screen shows 10 mV to 50 V for each division.

At 1 mV and 2 mV for each division, the instrument limits the bandwidth to 20 MHz to keep the noise low. The letter **B** beside the channel number shows this limit.

### 3.6 Environment

Use the oscilloscope at 5 to 40 °C and at a relative humidity below 80 %, without condensation. Full accuracy needs the narrower temperature range in section 7.1.

### 3.7 Finding the limit of your setup

Work out the limit before you connect, and write it into your plan. Four questions are enough:

1. What is the highest voltage at the point, with the peak of every AC part and with the overshoot at switch-on?
2. What does the probe allow at this frequency?
3. What does the socket allow after the probe factor?
4. What does the rule for people allow for the way in which you will connect?

| Example | Probe | Socket | People | Result |
|---|---|---|---|---|
| 24 V DC supply with 2 V of ripple at 100 kHz | 10:1 gives 300 V | 2.6 V arrive | Below the limits of P12 and SOP-02 | Connect with 10:1 |
| 24 V DC supply, probe at 1:1 | 100 V | 26 V arrive at 1 MΩ | As above | Possible; never select 50 Ω |
| Radio amplifier, 40 V peak at 10 MHz | About 28 V RMS, close to the limit of 30 V RMS | 2.8 V RMS arrive | As above, but the tip can burn the skin | Use a fixed connection and an attenuator |
| Output of a mains converter, primary side | Not suitable | Not suitable | Not allowed here | Do not connect; see section 2.4 |

The third row shows a common mistake. A person checks the voltage at DC and forgets that every limit falls with frequency. If you cannot answer one of the questions, measure with the least risky method first: DMM-01 for the steady part, then the oscilloscope at 10:1 with 1 MΩ.

## 4 Setting up

### 4.1 Before you switch on

Follow SOP-01, chapter 2 first. Then check the points that are special for this instrument:

1. Look at the four BNC sockets. A bent centre contact damages the next probe.
2. Look along each probe cable. Do not use a probe with a cut sleeve, a loose handle or a missing tip cover.
3. Keep 10 cm free behind the instrument and nothing on top of it. The fan draws air from the left side and blows it out at the rear.
4. Unfold the front feet only on a flat surface. With the feet out, a pull on four probe cables can tip the instrument forward.
5. Set the probe switches to 10:1. This is the safe start for an unknown signal.

### 4.2 Switching on

1. Press the power button at the lower left. The button turns from amber to white.
2. Wait for the self-test. The self-test of OSC-01 takes 45 seconds and ends with the last setup on the screen.
3. Read any code in the bottom line. Section 11.1 explains it.
4. Press **Default** to remove the settings of the member before you. The default is 1 V for each division, 1 µs for each division, all channels at 1 MΩ, DC coupled and probe factor 10.

The warm-up time of OSC-01 from cold is 20 minutes. You can look at signals earlier, but a voltage or a time that you want to report needs the full warm-up. Use the wait for the compensation of the probes in section 4.4 and for writing the name of the test into the session log.

### 4.3 Choosing the probe setting

Use 10:1 for almost everything. It loads the circuit less, has the larger bandwidth and gives the input more protection. Use 1:1 only for a small, slow signal, such as the ripple of a supply below about 50 mV.

| Task | Setting | Reason |
|---|---|---|
| Logic signal of a microcontroller | 10:1 | 12 pF is small enough for most outputs |
| Quartz oscillator pin | 10:1, only at the output pin | Even 12 pF can stop the oscillation at the input pin |
| Ripple of 5 mV on a supply | 1:1 | Avoids the tenfold noise of the 10:1 setting |
| Output of SIG-01 or another 50 Ω source | No probe, 50 Ω cable, input at 50 Ω | No reflections and the right level |
| High-ohm divider, 1 MΩ or more | 10:1, and correct for the load | The probe forms part of the divider |

OSC-01 does not detect the position of the probe switch. After each change, set the same factor in the channel menu under **Probe**. A forgotten factor gives a value that is wrong by ten times and looks believable.

### 4.4 Compensating a 10:1 probe

A 10:1 probe contains a small adjustable capacitor. It must match the 14 pF of the input, or the height of fast signals is wrong. Compensate each probe at the start of every session and whenever you move it to another channel.

1. Connect the probe to the channel that you will use.
2. Fit the tip to the contact marked **COMP** at the lower right, and the reference lead to the contact beside it. The **COMP** contact gives a square wave of 1 kHz and 3 V.
3. Press **Auto**. Two or three periods appear.
4. Look at the flat parts of the wave. Use the supplied plastic screwdriver to turn the screw at the plug of the probe.
5. Stop when the top is flat from the edge to the next edge.

| Picture | Meaning | Effect on a 10 MHz signal |
|---|---|---|
| Flat top | Correct | Right height |
| Overshoot that sinks slowly | Too much compensation | Shown up to 30 % too high |
| Rounded front corner | Too little compensation | Shown up to 30 % too low |

If the screw reaches its end before the top is flat, the probe does not suit the input or is damaged. Mark it, take another one and report it as P7, chapter 5 describes.

### 4.5 The reference lead matters

The supplied reference lead is 15 cm long. Together with the 12 pF of the tip, its inductance forms a resonance near 120 MHz. An edge of 2 ns then shows ringing that is not in the circuit. For edges faster than 10 ns, take off the hook and the long lead and use the short spring contact from the probe bag. It reaches a ground point about 5 mm from the tip. SOP-02, chapter 4 shows how to choose the point.

## 5 Controls and basic operation

### 5.1 Front panel

| Area | Controls | Use |
|---|---|---|
| Vertical | One scale knob and one position knob for each channel | Height and position of the trace |
| Horizontal | Scale, position, **Zoom** | Time for each division, position of the trigger |
| Trigger | Level knob, **Menu**, **Force** | When the picture starts |
| Run | **Run/Stop**, **Single**, **Auto**, **Default** | Start and stop of the capture |
| Analysis | **Measure**, **Cursors**, **Math**, **FFT** | Numbers and calculated traces |
| Store | **Save**, **Recall**, **Print** | Files, setups and screen pictures |

Press the scale knob to change between coarse and fine steps. Press the position knob to return the trace to the centre. A press on the trigger level knob sets the level to the middle of the signal.

### 5.2 First picture of an unknown signal

1. Set the probe and the channel to 10:1 and check that the expected voltage is below the limits.
2. With the circuit off, attach the reference lead first and the tip second.
3. Set 5 V and 1 ms for each division, then switch the circuit on.
4. Turn the vertical scale until the trace fills about six of the eight divisions.
5. Turn the time scale until you see two to five periods.
6. Set the trigger to the same channel and press the level knob.
7. Switch the circuit off before you remove the tip and then the reference lead.

The **Auto** button does steps 3 to 6 for a repeating signal above 50 Hz. Do not trust it for a signal with rare pulses, a slow ramp or two very different frequencies. It chooses a time scale from the strongest part and can hide the rest.

### 5.3 Coupling and offset

**DC** coupling shows the whole signal and is the right choice in most cases. **AC** coupling removes the steady part with a high-pass filter of 7 Hz. Use it for a small ripple on a large steady voltage. Two effects can mislead you:

- A slow square wave looks tilted, because the filter lets the flat parts sink.
- After you connect a steady voltage, the trace needs about 0.2 seconds to settle. During this time it may be off the screen.

Offset is often better than AC coupling. It subtracts a known voltage of up to ±20 V at the 1 MΩ input and leaves the slow parts in the picture. For a 3.3 V supply, set the offset to 3.3 V and the scale to 20 mV for each division. At a scale below 50 mV for each division, the offset range is ±2 V at the socket, so a 10:1 probe is needed for this example.

### 5.4 A picture that stands still

If the trace runs across the screen, the trigger does not find the same point in each period. Work down this list:

1. Is the trigger source the channel that you look at?
2. Does the level line lie inside the signal? The small arrow at the right edge shows it.
3. Is the mode **Auto**? Then the instrument starts a picture without an event after 25 ms. Choose **Normal** for signals below 40 Hz.
4. Does the signal cross the level more than once in each period? Raise **Holdoff** until it is a little longer than one burst.
5. Is there noise on the edge? Switch on **Noise reject**, which makes the trigger window about twice as wide.

### 5.5 Single capture

Use **Single** for an event that happens once, such as a switch-on. Set the scales from an estimate, set the level to about one third of the expected step, and press **Single**. The button stays amber until the event comes. The record then stays on the screen, and you can zoom into it.

Place the trigger point two divisions from the left if you want to see what follows. Place it near the right edge if you look for the cause of a fault. The memory keeps the time before the trigger too.

### 5.6 Zoom

**Zoom** shows the whole record in the upper part and a stretched section in the lower part. The number of samples does not change, so zoom cannot show more than was captured. If the enlarged section shows straight lines between few points, take a new record with a shorter time scale or a larger memory.

### 5.7 Setups that you use again

A saved setup saves several minutes in each session and makes results comparable. Save it after the first good picture, not after you have tried ten other things.

1. Press **Save**, then **Setup**, and choose a free memory.
2. Enter the project and the task, for example "pump-ripple".
3. Save the same setup as a file in your project folder too, because another member can replace the memory.
4. After a recall, check the probe factor and the input resistance. The setup restores the menu, but it cannot move the switch on the probe.

A setup stored with 50 Ω is a risk for the next signal. Before you save, set all channels that you do not use to 1 MΩ and switch them off.

## 6 Measurement functions

### 6.1 Automatic measurements

The **Measure** menu offers 28 values. Up to six are shown below the grid at the same time. Each one uses the part of the record that is visible on the screen.

| Value | Needs | Typical mistake |
|---|---|---|
| Peak to peak | Trace fully on the screen | Includes noise spikes, so it grows with the length of the record |
| Amplitude | Flat top and flat base | Used on a sine wave, where it has no clear meaning |
| RMS, cycle | At least one full period | RMS over the screen with 1.3 periods gives a wrong value |
| Frequency | Two edges in the same direction | A second crossing by noise doubles it |
| Rise time, 10 % to 90 % | Edge spread over two divisions or more | Edge too steep on the screen, so only a few samples count |
| Duty cycle | Stable flat levels | Ringing crosses the 50 % line |

If a trace leaves the screen at the top or the bottom, the value has a question mark behind it. The question mark means that samples were cut off. Never write such a value into a report.

**Statistics** adds the mean, the smallest and the largest value and the number of records. A mean over 100 records is a good start for a repeating signal.

### 6.2 Cursors

Cursors are lines that you move by hand. Use them when the automatic value takes the wrong part of the signal, for example the first pulse of a burst. The menu gives time, 1/time, voltage and difference. **Track** ties a cursor to the trace, so that it shows the sample at that time. The cursor position is no more exact than the screen allows; stretch the picture first.

### 6.3 Trigger kinds

| Kind | It waits for | Good for |
|---|---|---|
| Edge | A crossing of the level, up or down | Almost every first look |
| Pulse width | A pulse shorter or longer than a set time, 4 ns to 10 s | Glitches, missing clock edges |
| Runt | A pulse that crosses one level and not the second | Two outputs that work against each other |
| Slope | An edge slower or faster than a set time | Weak driver, wrong pull-up |
| Pattern | A combination of high and low on several channels | Chip select with a certain address line |
| Serial | Start, address or data on UART, I2C or SPI up to 20 Mbit/s | One message in a long exchange |
| Line | The frequency of the mains | Hum that comes from the supply |

To find a rare glitch, first look with the edge trigger and with **Persistence** on. Traces then stay on the screen for a set time, and a rare one shows as a thin line. Measure its width roughly. Then set the pulse trigger to a time a little above that width and wait.

### 6.4 Acquisition modes

**Sample** is the normal mode. **Peak detect** keeps the smallest and the largest value of each interval at slow time scales, so a pulse of 2 ns still shows at 10 ms for each division when one channel is on. **Average** takes the mean of 2 to 1,024 records and removes noise that does not repeat. Use it only with a stable trigger; a trigger that wanders makes averaged edges slower than they are. **High resolution** takes the mean of neighbouring samples in one record. It gives up to 11 bit for slow signals and works for a single event.

| You want to see | Choose | Do not choose |
|---|---|---|
| A repeating signal under noise | Average | Peak detect |
| A single slow curve with small steps | High resolution | Average |
| A narrow pulse at a slow time scale | Peak detect | High resolution |

### 6.5 Memory and time

The time that a record covers is the number of points divided by the sample rate. At 2 GSa/s, 40 million points cover 20 ms. At 500 MSa/s, 10 million points cover the same 20 ms. When you choose a slower time scale, the instrument lowers the sample rate to fit the memory.

Before a long capture, find the fastest detail that you must see. Take at least five samples across it. For a serial line with a bit time of 1 µs, 5 MSa/s is enough, and one channel can then record 8 seconds.

A sample rate that is too low can show a slow wave that does not exist. This false picture is called aliasing. If you suspect it, change the time scale by one step. A real signal keeps its frequency; a false one jumps.

### 6.6 Spectrum with FFT

The FFT function turns one record into a picture of level against frequency. It works on up to 1 million points. The width of one frequency line is 1 divided by the length of the record: a record of 10 ms gives lines of 100 Hz.

1. Show at least ten periods of the lowest frequency of interest.
2. Press **FFT** and choose the channel.
3. Choose the window. **Hann** suits most signals. **Flat top** gives the most exact height. **Rectangle** suits a single pulse that starts and ends at zero.
4. Set the centre and the span, then read the peaks with **Peak search**.

The 8 bit converter limits the picture. Lines more than about 50 dB below the strongest one are lost in the noise. When you need a weak line beside a strong one, use SPA-01, which is made for the task. Check first that the signal suits its input, because its limits are far lower than those of an oscilloscope; see MAN-SPA-01, chapter 3.

### 6.7 XY display

XY shows channel 2 against channel 1 and removes time. Two sine waves of the same frequency give an ellipse. For the phase angle, divide the height of the ellipse where it crosses the centre line by its full height. The arcsine of this quotient is the angle. The display is also useful for the curve of a part that you drive with a slow triangle wave. The usable frequency in this mode ends at 1 MHz, because the delay between the two channels then becomes visible.

### 6.8 Mathematics and reference traces

**Math** offers sum, difference, product, integral and derivative. The product of a voltage and a current trace gives power, if you set the unit and factor of both channels. The derivative makes noise stronger; use High resolution before it. **Reference** keeps up to four traces from an earlier record on the screen, so that you can compare a board before and after a repair.

### 6.9 Serial decoding

The decoder prints the bytes of UART, I2C and SPI below the trace. It uses the same threshold as the trace trigger. Set the threshold to half of the supply of the bus: 1.65 V for a 3.3 V bus. The table view lists up to 10,000 messages with their times. For CAN, for parallel buses and for more than four lines, use LOG-01.

### 6.10 Segmented memory

Short bursts with long pauses fill the memory with nothing. **Segments** divides the memory into 2 to 1,000 parts. Each trigger event fills one part, and the pause is not stored. The instrument keeps the time of each event with a step of 1 ns, so you can still calculate the distance between bursts. After an event it needs 2 µs before it can accept the next one. An event inside this gap is lost without a message.

Example: a radio module sends a burst of 200 µs once a second. A normal record of 60 seconds would have only 670 kSa/s. With 60 segments of 250 µs, each burst is stored at 2 GSa/s.

### 6.11 Limit test

**Limit test** compares each record with a band around a reference trace. You choose the width of the band in divisions and in time. The instrument counts passed and failed records, and it can stop or save a picture at the first failure. Use it to watch a board during a slow change, for example while a power supply is turned down in steps.

Set the band wider than the noise of the trace, or good records fail. A band of ±0.4 divisions and ±0.1 divisions in time is a good start. The test checks up to 50 records in a second, so a rare fault between two records can pass unseen. For rare faults, use the pulse or runt trigger instead. If you leave a running test, the rule in P5, chapter 5 applies.

## 7 Accuracy and calibration

### 7.1 Conditions

Full accuracy of OSC-01 needs three conditions: the warm-up is complete, the self-calibration is valid, and the room is at 18 to 28 °C. Outside this range of temperature, take twice the stated error up to the limits in section 3.6.

### 7.2 Vertical accuracy

The DC gain error is ±3 % of full scale, which is eight divisions. An offset adds ±1 % of the offset value and ±2 mV. The error depends on the scale and not on the reading.

| Scale | Full scale | Error of a steady voltage |
|---|---|---|
| 20 mV for each division | 160 mV | ±4.8 mV |
| 500 mV for each division | 4 V | ±120 mV |
| 2 V for each division | 16 V | ±480 mV |

A reading of 1 V at 2 V for each division can thus be wrong by almost half. Let the signal fill six divisions, and the error falls to about ±4 % of the reading. The supplied probes add ±2 % at 10:1.

An oscilloscope shows shape. For a steady voltage that must be right to better than 3 %, use the bench multimeter; its accuracy is in MAN-DMM-01, chapter 7.

### 7.3 Time accuracy

The time base has an error of ±5 ppm. For a period of 1 ms, this is 5 ns. For most measurements, the position of the cursor is the larger error. The delay between two channels at the same scale is below 0.2 ns. Two probes of different length add more, about 5 ns for each metre of cable. To remove it, connect both probes to **COMP** and set **Deskew** until the edges lie on each other.

### 7.4 Bandwidth and rise time

The rise time on the screen contains the rise time of the signal and that of the instrument. For the 10:1 probe and the instrument together, use 2.5 ns. The real value is the square root of the measured value squared minus 2.5 ns squared.

| Shown rise time | Real rise time | Remark |
|---|---|---|
| 10 ns | 9.7 ns | Correction not needed |
| 5 ns | 4.3 ns | Correct the value |
| 3 ns | 1.7 ns | Rough estimate only |
| 2.5 ns | Not known | The instrument shows itself |

With a cable at the 50 Ω setting, a sine wave of 200 MHz appears about 30 % too small. With a 10:1 probe, this happens at about 140 MHz. With a cable at the 50 Ω setting, keep the frequency below 50 MHz for a height that is right to about 3 %. With the probe, stay below 35 MHz.

### 7.5 Self-calibration

The self-calibration adjusts the zero line and the gain against an internal reference. Run the self-calibration when the room temperature has changed by more than 5 °C since the last one, or when the zero line lies more than 0.2 divisions beside the marker. The self-calibration takes 6 minutes and needs a warm instrument.

1. Remove all cables from the inputs.
2. Press **Utility**, then **Self-cal**, then **Start**.
3. Do not touch the panel until **Passed** appears.

The self-calibration does not replace the yearly calibration. It makes no comparison with a standard outside the instrument.

### 7.6 Calibration interval

OSC-01 is calibrated every 12 months. The label at the front shows the due date. P9, chapter 2 explains the labels, and P9, chapter 7 says what to do if a calibration finds a value out of tolerance.

A quick check between calibrations takes two minutes. Measure the **COMP** output with a compensated probe. The height must be 3.0 V ±0.15 V and the frequency 1.000 kHz ±1 Hz. A larger deviation is a fault, so report it. The check says nothing about the 50 Ω path or about high frequencies.

### 7.7 A small error calculation

You measure a step on the 3.3 V rail. The channel is at 500 mV for each division with an offset of 2 V and a 10:1 probe. The reading is 3.28 V.

| Part | Calculation | Size |
|---|---|---|
| Gain | 3 % of 4 V | 120 mV |
| Offset | 1 % of 2 V, plus 2 mV at the socket, which is 20 mV at the tip | 40 mV |
| Probe | 2 % of 3.28 V | 66 mV |
| Sum, worst case | | 226 mV |

The result is 3.28 V ±0.23 V. It cannot prove that the rail is inside a tolerance of ±5 %, which is ±0.165 V. The shape of the step is still useful. Measure the steady level with the multimeter and use the oscilloscope for the time and the dip. For the difference between two levels in one record, the offset part disappears, and the gain part applies to the difference only if you use the cursors on the same trace.

## 8 Worked examples

### 8.1 Ripple on a 5 V supply

**Task.** A switched converter gives 5 V. Its data sheet promises a ripple below 20 mV peak to peak. The switching frequency is 400 kHz.

1. Switch the converter off. Set the probe to 1:1, because 20 mV is small and 400 kHz is far below 8 MHz. The 5 V are below every limit in section 3.3.
2. Remove the long reference lead. Use the short spring contact across the output capacitor, so that the loop does not pick up the magnetic field of the coil.
3. Set the channel to a factor of 1, AC coupling, a bandwidth limit of 20 MHz and 5 mV for each division.
4. Switch on the converter with its normal load. Set 1 µs for each division and trigger on the rising edge.
5. Read peak to peak with statistics over 100 records.

**Result of a sample run.** The mean is 13.6 mV. At 5 mV for each division, full scale is 40 mV and the error is ±1.2 mV. Report "13.6 mV ±1.2 mV peak to peak, 20 MHz limit, 1:1 probe". The promise is kept.

**Check.** Touch the tip and the spring contact to the same ground point. The trace must shrink to below 2 mV. If 10 mV remain, the setup picks up noise, and the first result is worth nothing.

### 8.2 Rise time of a clock output

**Task.** A clock driver of 25 MHz must have edges faster than 6 ns.

1. Use one channel only for 2 GSa/s, with the probe at 10:1 and the short spring contact.
2. Connect with the circuit off, then switch it on. Set 1 V and 5 ns for each division.
3. Choose **Rise time**. The instrument finds the 10 % and 90 % levels itself.
4. Compare the levels with the flat parts of the picture. Ringing can move them.

**Result of a sample run.** The screen shows 4.8 ns. The corrected value is the square root of 4.8² - 2.5², which is 4.1 ns. The driver meets the limit. The uncorrected value would also pass, but the report should give the corrected one and say so.

**What can go wrong.** With the 15 cm reference lead, the same edge showed an overshoot of 1.1 V and a rise time of 3.9 ns. The overshoot vanished with the short contact. It belonged to the lead and not to the board.

### 8.3 One bad message on an I2C bus

**Task.** A sensor with the address 0x48 fails to answer about once in a minute.

1. Connect channel 1 to the clock and channel 2 to the data line, both 10:1, with one reference lead for each probe.
2. Set the decoder to I2C with a threshold of 1.65 V.
3. Choose the serial trigger **I2C**, condition **Missing acknowledge**, address 0x48.
4. Set the record to 2 ms with the trigger at 80 %, so that most of it lies before the fault.
5. Press **Single** and wait.

**Result of a sample run.** The record shows that the clock stays low for 0.4 ms before the failed message. The sensor holds the line because it is still busy. The software asked again too early. The fault is not on the wires.

**Alternative.** Without the serial trigger you would record many good messages. If the bus has more than two devices that you want to compare, move to LOG-01 and its deeper decoder.

### 8.4 Slow start-up of a board

**Task.** A board starts in about two seconds, but sometimes it hangs. You want the 12 V input, the 3.3 V rail and the reset line in one picture.

1. Use channels 1, 2 and 3. Each then has 10 million points.
2. Set 500 ms for each division. The picture covers 5 seconds, and the sample rate is 2 MSa/s.
3. Switch on **Peak detect**, because a short drop of the reset line would fall between two samples.
4. Trigger on channel 1, rising, at 4 V, and place the trigger one division from the left.
5. Press **Single**, then switch the supply on.

**Result of a sample run.** In a failed start, the reset line rises 40 ms before the 3.3 V rail reaches 3.0 V. In a good start the order is reversed. Save both records as reference traces and lay them over each other for the report.

**Next step.** The delay of the reset chip depends on a capacitor. MAN-LCR-01 describes how to measure it after you have removed it from the board.

### 8.5 Switch-on current of a small motor

**Task.** A 12 V motor takes 0.4 A when it runs. The driver switches off at each start. You want to see the current of the first 100 ms.

1. Switch the supply off and put a resistor of 0.05 Ω, 2 W, into the return line of the motor. One end of the resistor is then the reference point.
2. Check that the supply output is isolated from earth, as section 2.1 describes.
3. Fit the reference lead to the end of the resistor on the supply side and the tip of a 1:1 probe to the motor side.
4. Set 50 mV and 10 ms for each division, a bandwidth limit of 20 MHz and High resolution. Move the zero line two divisions down, so that the peak stays on the screen.
5. Set the trigger to 20 mV, rising, at two divisions from the left. Press **Single** and switch the motor on.

**Result of a sample run.** The peak is 210 mV, which means 4.2 A. After 60 ms, the voltage has fallen to 20 mV, or 0.4 A. The driver switches off at 4 A, so the start current is very probably the cause.

**Check of the resistor.** At 4.2 A, the resistor takes 0.88 W for a short time. The voltage lost in it is 0.21 V, which is small beside 12 V. A resistor of 1 Ω would have changed the start itself. The error of the reading is ±12 mV or ±0.24 A, so the peak lies between 3.96 A and 4.44 A. Add the tolerance of the resistor before you report it. A measurement of the resistor with four wires is described in MAN-DMM-01, chapter 6.

## 9 Data, remote control and firmware

### 9.1 What you can save

| Kind | Format | Content |
|---|---|---|
| Table of samples | CSV | Time and voltage for each channel, with a header of settings |
| Screen picture | PNG | The screen as shown, 1280 x 800 points |
| Full record | WFM | All points with 8 bit; the instrument can load it again |
| Setup | SET | All settings, no samples |

CSV files are large. One channel with 40 million points gives about 900 MB and takes several minutes to write. Save the visible section only, or save WFM and export a part later.

### 9.2 Storage in the instrument

The internal storage of OSC-01 has 8 GB and is shared by all members. It is a place for the way to the lab share, not an archive. P8, chapter 5 says when stored files are deleted. OSC-01 has 20 setup memories. Give your setup a name with the short name of your project; a setup called "test" is soon replaced by the next "test".

### 9.3 Moving files

1. Press **Save**, and choose format, channel and section.
2. Choose **Network** to write into the project folder on the lab share, or **USB** for the front socket.
3. Wait for the green tick before you remove a stick.
4. Open the file on a lab computer and check the first lines.

The rules for USB sticks are in P8, chapter 4. The front socket reads sticks with FAT32 or exFAT and up to 64 GB.

### 9.4 Remote control

The instrument accepts text commands over the lab network. The remote control socket port of OSC-01 is 5025. Commands end with a line feed. The first command of a program should ask for the identity, so that the program stops if it is connected to another instrument.

| Command | Effect |
|---|---|
| `*IDN?` | Returns name and firmware version |
| `CH1:SCALE 0.5` | Sets 500 mV for each division |
| `ACQ:STATE SINGLE` | Starts one capture |
| `ACQ:DONE?` | Returns 1 when the record is complete |
| `MEAS:VPP? CH1` | Returns the peak to peak value in volts |

Ask `ACQ:DONE?` in a loop with a pause of 100 ms, and stop after a set time. A program without such a limit waits for ever if the trigger never comes. When a program controls the instrument, the word **REMOTE** is in the top line. Press **Local** to take the panel back.

### 9.5 Firmware

The approved firmware version of OSC-01 is 4.2.1. You see it under **Utility**, then **About**. If another version is shown, tell the duty technician before you measure. SOP-08 describes who may change the firmware and what follows.

## 10 Care and maintenance

### 10.1 After each use

1. Switch the circuit off, then remove the tips and the reference leads.
2. Put the tip covers on, and roll each probe cable into a loop of about 15 cm. Do not wind it around the instrument.
3. Copy your files, then delete them from the instrument.
4. Press **Default**, so that nobody starts with your 50 Ω setting.
5. Finish with SOP-01, chapter 5.

### 10.2 Cleaning

The cloth and the liquid for the case are in P7, chapter 4. For this instrument, two points come on top. Do not press on the screen; it reacts to touch and marks easily. Never let liquid run into the BNC sockets.

### 10.3 Checking a probe

A probe is the part that fails first. Do this check once in a while and after each fall:

| Check | Good | Bad |
|---|---|---|
| Move the cable near both ends during a display of **COMP** | The trace stays | The trace jumps: broken wire |
| Compensation | Flat top is possible | The screw has no effect |
| Hook | Springs back | Stays open |
| Reference lead, measured with DMM-01, probe not connected to anything | Below 1 Ω from the clip to the shell | Above 1 Ω |

Do not repair a probe. P10, chapter 3 describes how to get a new one.

### 10.4 Mains fuse

The mains fuse of OSC-01 is T 2.5 A, in the drawer below the power socket. P10, chapter 5 says who may replace it. A fuse that fails again shows a fault inside the instrument. Never use a higher value.

### 10.5 Moving the instrument in the lab

OSC-01 weighs little, but its screen and knobs are exposed. Before you move it to another bench, read P5, chapter 6. Remove all probes, hold it by the handle and keep the screen towards your body.

### 10.6 Function check after a fall or a repair

Use this list when the instrument was moved, when another member reported a doubt, or after a visit to the repair bench. It needs one good probe, a 50 Ω cable and about ten minutes after the warm-up.

1. Compare the **COMP** signal on all four channels with the same probe. Compensate it again on each channel. The heights must agree within 0.1 V.
2. Move each position knob from end to end. The trace must follow without jumps.
3. Set the trigger source to each channel in turn. The picture must stand still each time.
4. Connect SIG-01 with 1 MHz and 0 dBm to a 50 Ω input. The height must be about 0.63 V peak to peak.
5. Save one PNG and read it back on a lab computer.

A failed step is a reason for a report. A passed list shows that the instrument works; it does not replace a calibration.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| E11 | Channel overload: the input voltage is above the limit of the 50 Ω setting, and the input has opened | Remove the signal, set 1 MΩ, find the real voltage, then confirm the message |
| E22 | Self-calibration failed | Remove all cables, wait for the end of the warm-up and start it again; report a second failure |
| E31 | Overtemperature: the instrument has switched off the inputs | Free the air path, let the fan run for 10 minutes, then restart |
| E44 | Storage full | Copy and delete your own files; do not delete the files of others |

E11 does not mean that the input survived. After each E11, connect a compensated probe to **COMP** and set the input to 1 MΩ; the square wave must look normal. Remove the probe and set the input back to 50 Ω. Then measure the 50 Ω input with the ohm function of DMM-01, with OSC-01 on and nothing else connected. A value between 49 and 51 Ω is good. Tag the instrument and report the overload by P7, chapter 5, also if the check is good.

If E31 comes back with a free air path, stop, switch off and report it. Do not point a fan at the instrument to continue.

### 11.2 No trace or a flat line

| What you see | Likely cause | Test |
|---|---|---|
| No line at all | Channel off, or trace moved off the screen | Press the channel button, then the position knob |
| Flat line at zero | Coupling set to ground, broken probe, circuit off | Hold the tip to **COMP** |
| Flat line at a voltage | Time scale far too short, or a stuck signal | Set 10 ms for each division |
| Line only after **Force** | Trigger level outside the signal | Press the level knob |

### 11.3 Wrong height

A value that is ten times too large or too small comes from the probe factor. A value that is half of the expected one comes from a 50 Ω source on a 50 Ω input: the generator shows the level for a matched load, or it shows the open voltage. MAN-SIG-01, chapter 5 explains the setting. A value that falls with rising frequency comes from the bandwidth, from the 1:1 setting or from poor compensation.

If the height changes when you touch the probe handle, the reference lead is open. The signal then returns through your hand or through the mains earth.

### 11.4 Noise and hum

1. Hold tip and reference lead together at the measuring point. What remains is picked up by the loop.
2. If it has 60 Hz, look for a second earth path, often the USB cable of a computer. Disconnect the computer with the circuit off and compare.
3. If it has a frequency between 20 kHz and 500 kHz, switch off lamps and chargers at the bench one after the other.
4. If it is wide-band, limit the bandwidth to 20 MHz or use Average.

Never remove hum by opening the protective earth of an instrument or of the circuit.

### 11.5 Measurements that change the circuit

Some circuits work only while the probe is connected, or stop when it touches. The 12 pF of the tip delays an edge or adds the capacitor that was forgotten. Test it with a second probe at the same point. If the behaviour changes again, the circuit is too sensitive for a passive probe at this place. Choose a point behind a driver or add a series resistor of 1 kΩ at the tip for slow signals. The resistor and the tip then form a low-pass filter of about 13 MHz.

### 11.6 Trouble with triggers and decoders

| What you see | Likely cause | What to do |
|---|---|---|
| **Single** fires at once | Level inside the noise, or edge direction wrong | Set the level to one third of the step; use Noise reject |
| Pulse trigger never fires | Pulse narrower than the bandwidth can show, or wrong polarity | Look with persistence first and measure the width |
| Decoder shows only errors | Threshold wrong, clock and data exchanged, or fewer than five samples for each bit | Set half of the bus supply, exchange the sources, shorten the time scale |
| UART text has wrong letters | Bit rate more than 3 % away, or inverted signal | Measure the shortest bit with cursors and enter 1 divided by this time |
| I2C decoder misses the last byte | Record ends inside the message | Move the trigger point to the left |
| Trigger works on channel 1 only | Trigger source did not follow the change of the channel | Open the trigger menu and choose the source |
| Time of the event wanders by a few ns | Slow edge with noise on it | Trigger on the faster signal and measure the slow one |

### 11.7 When to stop

Stop, tag and report the instrument as P7, chapter 5 describes in each of these cases: an input above its limit, with or without E11, a smell of burning, liquid inside, a cracked socket, a second E22 or E31, a failed check from section 7.6, or an electric tingle on the metal parts. With a smell or a tingle, follow SOP-10 first.

## 12 Quick reference

### 12.1 Start in ten lines

1. Check bench, cables and label (SOP-01).
2. Switch on and wait for the end of the self-test.
3. Press **Default**.
4. Set the probe switch and the channel to 10:1.
5. Compensate each probe at **COMP**.
6. Check the voltage against chapter 3 and P12, chapter 3.
7. Circuit off: reference lead first, then tip.
8. Circuit on: fill six divisions, show two to five periods.
9. Set the trigger, then measure.
10. Circuit off: tip first, then reference lead.

### 12.2 Settings for common tasks

| Task | Probe | Coupling | Mode | Trigger |
|---|---|---|---|---|
| Logic signal, 3.3 V | 10:1 | DC, 1 V for each division | Sample | Edge at 1.65 V |
| Ripple of a supply | 1:1, short contact | AC, 20 MHz limit | Sample, statistics | Edge, same channel |
| Switch-on | 10:1 | DC | Peak detect, Single | Edge at one third of the step |
| Small slow sensor signal | 1:1 | DC with offset | High resolution | Line or edge |
| Rare glitch | 10:1 | DC | Persistence, then Single | Pulse width |

### 12.3 What to write down

A picture without its conditions cannot be repeated. Write these points into the session log or the header of the file: the probe and its factor, input resistance, bandwidth limit, scale, mode, number of averages, and the point where the reference lead was attached. For a rise time, say if the value is corrected. For a voltage, give the error from section 7.2. P9, chapter 6 describes the form of a reported result.
