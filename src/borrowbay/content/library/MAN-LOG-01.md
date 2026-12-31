# MAN-LOG-01 Logic analyzer manual

Version 1, effective 2026-08-15. This manual applies to the logic analyzer LOG-01 at bench 2. The duty technician maintains it. The analyzer records many digital lines at the same time and shows them as high, low and decoded messages.

## 1 About this manual

### 1.1 What this manual covers

LOG-01 is a box without a screen. It works together with the lab computer at bench 2 and the capture program on it. This manual describes the box, the probe pods, the capture program and the way from a question about a digital circuit to an answer. The method for probing a live circuit is in SOP-02. The protection of sensitive parts against static discharge is in SOP-03.

### 1.2 Logic analyzer or oscilloscope?

A logic analyzer knows only two states. It compares each line with a threshold and stores a 1 or a 0. It does not know if a high level is 3.3 V or 2.1 V. Use this table before you choose:

| Question | Instrument |
|---|---|
| In which order do 12 lines change? | LOG-01 |
| Which bytes go over the bus during one second? | LOG-01 |
| Is the edge steep enough? Is there ringing? | OSC-01 |
| Is the high level right? | OSC-01 or DMM-01 |
| Why does a message fail only sometimes? | LOG-01 to find it, OSC-01 to look at the signal |

If your first capture looks impossible, change to the oscilloscope for a moment. An invalid level is the most frequent reason for a picture that makes no sense.

### 1.3 Words used in this manual

| Word | Meaning |
|---|---|
| Pod | A small box with 16 data inputs and one clock input at the end of a ribbon cable |
| Flying lead | A single wire from the pod to one test point |
| Threshold | The voltage between low and high |
| Timing mode | The analyzer samples with its own clock |
| State mode | The clock of your circuit says when to sample |
| Skew | The time difference between channels for signals that change together |
| Bus | A group of lines that the program shows as one number |

### 1.4 Related documents

SOP-01 has the steps before and after a session. P8 says where captures are stored. P5, chapter 2 describes the use of a lab computer that belongs to an instrument. MAN-OSC-01 describes the oscilloscope at the next bench.

## 2 Safety

### 2.1 Ground leads are earth connections

All ground leads of the two pods are joined to each other, to the case of LOG-01 and to protective earth. Through the USB cable they are also joined to the lab computer.

> **Warning:** Connect a ground lead only to the ground of a circuit that is isolated from the mains or earthed at this point. A ground lead on any other point makes a short circuit through the pod and the computer.

Pay attention to boards with two grounds, for example with an isolated bus interface. The two sides may be at different voltages. Connect both pods to the same side. If you need both sides, make two captures or use the isolated side of the board that brings the signal over.

### 2.2 Only low voltages

This instrument is made for logic signals. The limits in section 3.2 are far lower than those of the oscilloscope. Do not connect a pod to relay coils, motor drivers, telephone lines or the switching node of a converter, even if they switch "between two levels". Voltages above the limit of P12, chapter 3 must not be present on the part of the circuit where you attach the leads.

> **Warning:** Switch the circuit off before you attach or remove a flying lead. The clips are small and slip easily. A clip between two pins can join a supply to an output and heat a part within a second.

### 2.3 Static discharge

The inputs of the pods are protected, but the open board in front of you often is not. Follow SOP-03, chapter 4 for the wrist strap. For a circuit that is live, SOP-02, chapter 2 has the rule about the strap.

### 2.4 Who may use the instrument

The general rule for the level in P6, chapter 3 applies. This manual has no additional demand for LOG-01.

## 3 Limits and specifications

### 3.1 Main data

| Property | Value |
|---|---|
| Number of channels | 32 data channels in two pods of 16 |
| Clock inputs | 2, one in each pod; they can also be recorded as data |
| Timing mode, all 32 channels | Up to 500 MHz, one sample each 2 ns |
| Timing mode, 16 channels | Up to 1 GHz, one sample each 1 ns, pod A only |
| State mode | Clock of the circuit up to 200 MHz |
| Memory | 64 million samples for each channel |
| Skew between channels | 1 ns at most, within and between the pods |
| Maximum power consumption | 45 W |
| Mass | 2.6 kg with both pods |
| Connection | USB to the lab computer |

### 3.2 Input limits

| Property | Value |
|---|---|
| Highest voltage at an input | ±30 V peak, DC and AC together |
| Input resistance and capacitance | 100 kΩ with 8 pF, each channel |
| Threshold | -5 to +5 V in steps of 10 mV, one value for each pod |
| Error of the threshold | ±(50 mV + 1 % of the setting) |
| Smallest swing | 500 mV peak to peak, centred on the threshold |
| Shortest pulse in timing mode | 1.5 sample periods |

The ±30 V protect the input. They are not a working range. A signal of 24 V is safe for the pod, but the threshold ends at +5 V. A slow 24 V edge then crosses the threshold close to its foot, and noise on a "low" level of 4 V can count as high. Use a divider for such signals: 47 kΩ in series and 10 kΩ to ground give about 4 V from 24 V and are slow. They suit signals below 100 kHz.

### 3.3 Load on the circuit

Each channel puts 100 kΩ and 8 pF on the line. This has three effects:

- A line with a weak pull-up of 100 kΩ falls to half of its high level. Attach only lines with a driver or with a pull-up of 10 kΩ or less.
- Eight extra picofarads matter little for a chip output, but they can stop a crystal.
- An I2C bus at 400 kHz with long wires is already close to its capacitance limit. One pod lead is acceptable, and two on the same line are not.

### 3.4 Which speed is enough?

| Signal | Fastest detail | Sample rate |
|---|---|---|
| UART, 115,200 bit/s | 8.7 µs for each bit | 1 MHz |
| I2C, 400 kHz | About 0.6 µs | 10 MHz |
| SPI, 10 MHz | 50 ns for half a clock | 100 MHz |
| SPI, 50 MHz | 10 ns for half a clock | 500 MHz, or state mode |
| Memory bus, 100 MHz | 10 ns for a cycle | State mode |

As a rule, sample at least five times in the shortest pulse. A signal at one time in the period can be up to one sample away from its real place. With one sample each 2 ns, two edges that are shown together may be 2 ns apart, plus the skew.

### 3.5 Environment

Use LOG-01 at 5 to 45 °C without condensation. The two pods get warm; 40 °C at the surface is normal.

### 3.6 Which mode allows what

Some settings exclude each other. The program shows a grey button without an explanation, so look here first.

| Function | Timing, 32 channels | Timing, 16 channels | State mode |
|---|---|---|---|
| Highest rate | 500 MHz | 1 GHz | 200 MHz clock |
| Glitch capture | Yes, then 16 channels | No | No |
| Transition storage | Up to 250 MHz | No | No |
| Qualifier | No | No | Yes |
| Serial decoders | Yes | Yes | Parallel and SPI only |
| Repeat and collect | Yes | Yes | Yes |

If you need both the order of cycles and the time inside a cycle, make two captures with the same trigger. The first in state mode finds the wrong cycle. The second in timing mode shows its edges.

## 4 Setting up

### 4.1 Place and connections

1. Put the box flat on the bench. Keep 10 cm free behind LOG-01, because the fan blows to the rear.
2. Check that the two pod cables are locked in sockets A and B. The red edge of the ribbon points to the left.
3. Check the USB cable to the lab computer. Use the socket marked "LOG". A hub between the two slows the transfer and can break the connection.
4. Look at the flying leads. Take out a lead with a bent contact or a cut sleeve.

Do not connect a pod while LOG-01 is on. The pod contains its own processor and may start in a wrong state.

### 4.2 Switching on

1. Switch the box on first and wait for the self-test. The self-test of LOG-01 takes 20 seconds, and the lamp turns from orange to green.
2. Log in to the lab computer with your own account.
3. Start the capture program. The title line shows "LOG-01 connected" and the two pods.
4. Choose **File**, **New from default**. Otherwise, the setup of the last user stays.

The warm-up time of LOG-01 from cold is 5 minutes. After that, the threshold is within its limits. For a check if any activity exists on a line, you need no warm-up.

### 4.3 Attaching the leads

Plan on paper before you attach. A table with channel, colour, test point and expected level costs five minutes and saves an hour. The colours of the leads repeat after ten channels, so write the number as well.

1. Switch the circuit off.
2. Attach the ground lead of each pod that you use. Take a ground pin near the signals.
3. Attach the signals, one after the other, and tick each one in the table.
4. If edges are faster than 5 ns, use one ground lead for every four channels. Each pod has four ground leads.
5. Pull lightly at each clip.
6. Look for clips that touch each other. Turn them, or put a piece of tape between them.
7. Switch the circuit on.

Check also that a chip in a socket is fully pressed in. A clip can push a loose contact together, and the fault is then gone while you measure.

The grip hooks hold wires and pins with a distance of 1.27 mm or more. For smaller distances, solder thin wires of 30 to 50 mm to the board and hook the leads to these wires. Fix them with tape, so that a pull does not tear a pad.

### 4.4 A test connector on your own board

If you design a board, plan a row of pins for the analyzer. Put a ground pin after every second signal, and use a distance of 2.54 mm. The leads without hooks fit directly on such pins. A resistor of 22 Ω near the driver keeps the reflections of the lead away from the circuit. You will be glad of this row at the first bus fault.

### 4.5 Setting the threshold

The threshold must lie in the middle between the highest low level and the lowest high level. Each pod has one threshold. Put signals of different logic families on different pods.

| Family | Low, at most | High, at least | Threshold |
|---|---|---|---|
| 5 V CMOS | 1.5 V | 3.5 V | 2.50 V |
| 5 V TTL-compatible | 0.8 V | 2.0 V | 1.40 V |
| 3.3 V CMOS | 0.8 V | 2.0 V | 1.40 V |
| 2.5 V CMOS | 0.7 V | 1.7 V | 1.20 V |
| 1.8 V CMOS | 0.6 V | 1.2 V | 0.90 V |
| 1.2 V CMOS | 0.4 V | 0.8 V | 0.60 V |

For 1.8 V CMOS, set the threshold to 0.90 V. For 1.2 V logic, the smallest swing of 500 mV leaves little room. Check the real levels with OSC-01 first.

If you do not know the family, use **Find threshold**. The program moves the threshold through the full range for two seconds and shows at which values the line toggles. Take the middle of the band in which the line toggles steadily. The function needs a signal that is active during these two seconds.

### 4.6 Lead length and ground at higher speed

A flying lead is 25 cm long. At a slow bus, this does not matter. At edges of 1 to 2 ns, the lead and the 8 pF at its end form a resonance, and the signal at the pod can cross the threshold two times. Work through these measures in order until the double edges disappear:

1. Attach the ground lead beside the fastest signal and not at the edge of the board.
2. Give the clock its own ground lead.
3. Lead signal and ground side by side, twisted by one turn for each 2 cm.
4. Put a resistor of 100 Ω between the test point and the clip. It damps the resonance and takes load from the circuit.
5. Shorten the connection with a wire soldered to the board, as section 4.3 describes.

Compare the result with OSC-01 and its short spring contact. If the oscilloscope shows a clean edge, the double edge belongs to your leads.

### 4.7 Preparing a setup before the session

The capture program can also run without the box. On another lab computer, open **Demo mode** and prepare names, groups, thresholds, decoders and the trigger sequence. Demo mode offers a sample capture with UART, I2C and SPI traffic, so you can test a decoder and a search. Save the setup in your project folder and load it at bench 2. This moves about twenty minutes of typing out of your time at the instrument.

What demo mode cannot test is the behaviour of the inputs: threshold, skew and the live arrows. Check these three first when you are at the bench.

## 5 Controls and basic operation

### 5.1 The window of the capture program

| Area | Content |
|---|---|
| Left column | Channels, names, groups and a small arrow that moves when the line changes |
| Centre | Waveforms against time |
| Lower part | Table of samples or decoded messages |
| Top line | Mode, sample rate, memory, trigger, **Run** and **Stop** |
| Right column | Markers, measurements, search |

The small arrows show live activity also without a capture. Look at them first. A channel that should toggle and has a still arrow is not connected, or its threshold is wrong.

### 5.2 First capture

1. Give each used channel a name, and switch the others off.
2. Set timing mode at 100 MHz and a memory of 1 million samples. This covers 10 ms.
3. Set the trigger to "any edge" on a line that is certain to change.
4. Press **Run**. The box waits, records and sends the data.
5. Drag over a part of the waveform to enlarge it. The key **F** shows the full capture again.
6. Compare with your expectation. Is the clock at the right frequency? Does the chip select go low before the clock starts?
7. Now adapt rate and memory to the question.

Start small. A capture of 64 million samples on 32 channels takes about 40 seconds to reach the computer. Ten short attempts teach you more in this time.

### 5.3 Rate, memory and duration

The duration is the number of samples divided by the rate.

| Sample rate | 1 million samples | 64 million samples |
|---|---|---|
| 1 MHz | 1 s | 64 s |
| 10 MHz | 100 ms | 6.4 s |
| 100 MHz | 10 ms | 640 ms |
| 500 MHz | 2 ms | 128 ms |
| 1 GHz | 1 ms | 64 ms |

**Transition storage** saves a sample only when a line changes, together with the time. A quiet line then fits many minutes into the memory. For a line that changes at nearly every sample, it halves the capacity, because each time stamp needs a place too. Use it for buses with long pauses.

### 5.4 Names, groups and number formats

Group the lines of a bus in the right order: the most significant line first. Choose the format for the group: binary, hexadecimal, decimal, signed or text. If a counter seems to jump 0, 8, 4, 12, the order is reversed. The command **Reverse group** corrects it without moving a wire.

Write names as in the schematic. For a line that is active when low, add **_n** to the name. This prevents the usual mistake at the trigger.

### 5.5 Markers

Set marker A and marker B with a double click. The right column shows the time between them, 1 divided by the time, and the number of edges of a chosen line. **Snap** moves a marker to the nearest edge. The difference of two snapped markers has an uncertainty of one sample period plus the skew, if they are on two channels. On the same channel, the skew does not count.

### 5.6 Comparing two captures

**Compare** puts a stored capture below the new one and marks all differences. Align both at the trigger. For captures in timing mode, set a tolerance of two samples, or every edge appears as a difference. A comparison of a good and a bad board is often the fastest way to a fault. Use the same setup file, rate and trigger for both.

### 5.7 Printing a waveform for a report

A picture with 32 lines and 10 ms on one page is unreadable. Reduce it before you export:

1. Hide the lines that the text does not mention.
2. Put the lines in the order of cause and effect, from the top to the bottom.
3. Zoom until the important distance fills about one third of the width.
4. Place marker A and marker B, so that the picture contains the time.
5. Choose **Light background**, then **Export picture**.
6. Write the sample rate and the threshold into the caption.

For a long exchange, a table of ten messages tells more than a picture. Export the messages and add a column with your own comment.

## 6 Measurement functions

### 6.1 Timing mode

In timing mode, the analyzer uses its own clock. It shows when lines change in relation to each other. Use it for delays, pulse widths, glitches, order of events and all slow serial buses.

Its limit is the sample period. A pulse of 1 ns between two samples of 2 ns distance is invisible. **Glitch capture** marks a sample period in which the line changed two times. The mark shows that something happened, but not at which moment. Glitch capture needs a pulse of at least 1.5 ns and halves the number of channels.

### 6.2 State mode

In state mode, the clock of your circuit takes the samples. You see one line in the table for each clock cycle, as the circuit itself sees it. Use it for parallel buses, memories and state machines.

1. Attach the clock of the circuit to the clock input of pod A.
2. Choose the edge: rising, falling or both.
3. Set the window in which the data are stable. The start value is 1.5 ns before to 1.0 ns after the edge.
4. Add a qualifier if needed. For example, "only when chip select is low" stores only the cycles that concern your chip.
5. Run **Eye finder** for buses above 50 MHz. It moves the window for each channel until the samples are safe.

The mode needs a clock that runs. If it stops, the analyzer waits, and code LA-07 appears after two seconds. A clock that stops in pauses is normal in some systems. In this case, tick **Clock may stop**.

### 6.3 Trigger conditions

| Condition | Example | Use |
|---|---|---|
| Edge | Falling edge of CS_n | Start of a transfer |
| Pattern | Address = 0x3F and WR_n = 0 | A certain access |
| Pattern longer or shorter than | READY low for more than 5 µs | Hanging handshake |
| Pulse width | Pulse on RESET_n shorter than 1 µs | Glitch at reset |
| Bus change | The value of a group changes to one outside a list | Illegal state |
| Serial | I2C address 0x50, write | One device of many |
| No activity | No edge on TX for 100 ms | Program has stopped |

You can place the trigger point anywhere in the memory. For the cause of a fault, put it at 90 %. For its effect, put it at 10 %.

### 6.4 Trigger sequence

A trigger sequence has up to eight steps. Each one waits for a condition, counts it and then goes on, starts again or triggers. Read it as a sentence before you enter it:

"Wait for a falling edge of CS_n. Then, if the byte 0x9F follows within 2 µs, wait for the next rising edge of CS_n. If CS_n does not rise within 50 µs, trigger. Otherwise start again."

If the fault comes only in the thousandth message, let the sequence count. Build a sequence from the back. Test the last condition alone, then add the one before it. If a sequence never fires, the program shows in which step it waits. This display is often the answer: a step that is never reached names the event that never happens.

### 6.5 Serial decoders

| Decoder | Lines | Highest rate | You must know |
|---|---|---|---|
| UART | 1 for each direction | 20 Mbit/s | Rate, number of bits, parity, inverted or not |
| I2C | 2 | 5 MHz | Nothing more; addresses are shown with 7 bits |
| SPI | 3 to 4, or 6 for four data lines | 100 MHz | Clock mode, bit order, active level of the select line |
| CAN | 1, behind the transceiver | 1 Mbit/s | Bit rate and sample point |
| Single-wire bus | 1 | Standard speed | Nothing more |
| Parallel | Up to 32 | As the mode allows | Order of the lines, clock or strobe |

A decoder works on a stored capture. You can add, change and remove decoders without a new capture. Several can run side by side, for example SPI for a memory and UART for the debug output. The table shows all messages in the order of time.

For CAN, attach the lead to the logic pin of the transceiver and not to the bus wires. The bus uses a difference between two wires, and a single threshold cannot read it.

### 6.6 SPI clock modes

SPI has four modes, and a wrong one gives plausible nonsense. The clock can rest low or high, and the data can be valid at the first or at the second edge.

| Mode | Clock at rest | Data are read at |
|---|---|---|
| 0 | Low | Rising edge |
| 1 | Low | Falling edge |
| 2 | High | Falling edge |
| 3 | High | Rising edge |

Look at the waveform and find the edge in the middle of each data bit. This is the reading edge. If all bytes are shifted by one bit, for example 0x3E in place of 0x9F, the mode or the first clock edge is wrong.

### 6.7 Search and statistics

**Search** finds every place where a condition is true in the stored data. It uses the same conditions as the trigger. **Statistics** counts pulses and gives the shortest, longest and mean width. Use it to check a clock: a clock of 10 MHz that is sometimes 9 ns longer shows a second group in the histogram.

**Filter** removes messages from the table, for example all successful reads. If one line in 10,000 is a fault, filter the good ones out and read the rest.

### 6.8 Joint use with the oscilloscope

The socket **TRIG OUT** gives a pulse of 3.3 V and 100 ns at the moment of the trigger. Connect it to the external trigger of OSC-01 with a BNC cable. LOG-01 then finds the event, and the oscilloscope shows the signal at this moment. The pulse at **TRIG OUT** comes 85 ns after the event. Set the horizontal position of OSC-01 by this value.

The other direction works as well. **TRIG IN** accepts 0 to 5 V with a threshold of 1.4 V. Connect the grounds of both instruments to the same point of the board, so that no large ground loop forms.

### 6.9 Export of bus values

A group can be exported as numbers against time. A converter with a parallel output can thus be tested without its own software: record 100,000 values in state mode, export them, and calculate the noise and the missing codes on the computer. Check the first ten values by hand against the waveform before you trust the order of the bits.

### 6.10 Checking set-up and hold times

A flip-flop needs stable data for a certain time before the clock edge (set-up) and after it (hold). LOG-01 can measure these times for 15 data lines and a clock at the same time.

1. Use pod A only, timing mode at 1 GHz, with the clock on a normal channel and not on the clock input.
2. Give clock and data the same length of lead.
3. Capture 1 million samples, then open **Set-up and hold** and choose the reading edge.
4. The table shows the shortest time before and after the edge for each line.

| Result for a line | Limit in the data sheet | Decision |
|---|---|---|
| Set-up 6 ns | 2 ns | Safe: the margin is larger than the error of ±2 ns |
| Set-up 3 ns | 2 ns | Not decided: the error of ±2 ns is larger than the margin of 1 ns |
| Set-up 1 ns | 2 ns | Suspicious: measure with OSC-01 |

The error of ±2 ns is the sum of one sample period and the skew. For a bus above about 100 MHz, this is too coarse. Use the margin table only as a search tool: it points to the worst line, and the oscilloscope gives the value.

### 6.11 Looking at firmware through free pins

Free pins of a microcontroller are the cheapest window into a program. Set a pin at the start of a task and clear it at the end. With eight pins, you see eight tasks run, wait and interrupt each other.

- Write the pin directly in the register. A slow library call can add more time than the task takes.
- Use one pin as a number line: send a short burst with the count of a state. Three pulses mean state 3.
- For more information, send bytes over a free SPI port at a high rate. One byte at 10 MHz costs the program less than 1 µs, and the decoder prints it with its time.

Remove or switch off this code before the final test, because it changes the time behaviour. State in the report if the measurement was done with it.

## 7 Accuracy and calibration

### 7.1 Time

The sample clock has an error of ±20 ppm at 10 to 40 °C in the room. For an interval of 1 ms, this is 20 ns. For short intervals, the sample period and the skew are more important.

| Measurement | Error in timing mode at 500 MHz |
|---|---|
| Pulse width on one channel, 100 ns | ±2 ns |
| Delay between two channels, 100 ns | ±3 ns |
| Period of a slow signal, 10 ms | ±200 ns |
| Mean period over 1,000 cycles of 1 µs | ±0.002 ns for each cycle, plus 20 ppm |

The last row shows a useful method. A longer interval with many cycles reduces the share of the sample period.

### 7.2 Threshold

At a setting of 1.40 V, the error is ±64 mV. The analyzer thus decides somewhere between 1.336 and 1.464 V. A signal that stays in this band can appear as high, low or as a series of short pulses. Such pulses are typical for a floating input.

A slow edge changes a voltage error into a time error. An edge that rises 3.3 V in 1 µs crosses the band of 128 mV in 39 ns. Two channels with the same slow edge can therefore seem to change at different times.

### 7.3 Calibration interval

LOG-01 is calibrated every 24 months. This is longer than the general interval in P9, chapter 3, because the instrument measures states and not voltages. Between two calibrations, the check in section 7.4 is enough.

### 7.4 Check of all channels

Do this check when a channel looks suspicious, and when you begin a longer series of work.

1. Switch the box on and wait for the warm-up.
2. Hook leads 0 to 7 to the pin **TEST** at the front and one ground lead to the pin beside it. The pin gives 3.3 V at 10 MHz.
3. Set the threshold to 1.40 V and capture 1 million samples at 500 MHz.
4. Use **Statistics**. Each channel must show pulses between 48 and 52 ns.
5. Go on with the next eight leads.

All edges must lie within one sample of each other. If one channel is missing, exchange its lead with a good one. If the fault moves with the lead, replace the lead. If it stays at the channel, report the pod.

### 7.5 What to report

Write mode, sample rate, threshold and the way of the connection with each result. "CS_n goes low 18 ns ±3 ns before the first clock edge, timing mode, 500 MHz, threshold 1.40 V, flying leads" can be repeated. "Setup time OK" cannot.

### 7.6 How sure is "it never happens"?

A capture without a fault proves only that no fault occurred in the recorded time. If a fault happens about once in ten minutes, one minute without a fault means nothing. As a rule, watch for three times the mean distance between two faults. A quiet run of this length would occur by chance in about 5 % of the cases.

The recorded time is shorter than the time at the bench. Between two captures, the box sends its data, and events in this pause are lost. For a statement about rare events, use the trigger and let the box wait. It looks at each sample while it waits, so nothing escapes between the start and the trigger. Note the start and the end of the waiting time.

## 8 Worked examples

### 8.1 A memory that answers with 0xFF

**Task.** A microcontroller reads the identity of an SPI memory. It should get EF 40 18, but it gets FF FF FF.

1. Attach CS_n, CLK, MOSI and MISO and one ground lead, with the board off. The clock is 8 MHz.
2. Set timing mode, 100 MHz, 1 million samples, threshold 1.40 V for 3.3 V logic.
3. Trigger on the falling edge of CS_n, at 10 % of the memory.
4. Add the SPI decoder with mode 0.

**Result of a sample run.** MOSI shows the command 0x9F. MISO stays high for the full transfer. CS_n rises after 8 clocks and falls again before the next byte. The memory forgets a command when CS_n rises, so it never answers.

**Cause.** The software uses the automatic select line of the controller, which rises after each byte. After a change to a line set by the program, the capture shows one low phase with 32 clocks and the bytes EF 40 18.

**Lesson.** The waveform showed the fault, and the decoder alone would have shown only 0xFF. Look at the lines first.

### 8.2 One missing pulse in a million

**Task.** A stepper driver loses a step from time to time. The controller sends pulses of 5 µs at 20 kHz.

1. Attach STEP at the controller and STEP at the driver, on both sides of the connector. Attach DIR and FAULT_n too.
2. Use timing mode at 10 MHz with transition storage.
3. Set the trigger to "no edge on STEP at the driver for more than 60 µs, while MOVE is high". Attach MOVE as a fifth line.
4. Put the trigger point at 90 % and start. Stay near the bench, or follow P5, chapter 5.

**Result of a sample run.** After 14 minutes the trigger fires. The controller has sent the pulse, and it is missing at the driver. The fault is in the connector between them. A light push on the plug makes it appear every few seconds.

**Lesson.** Record a signal at both ends. One channel more separates "never sent" from "never arrived".

### 8.3 A parallel bus with the wrong data

**Task.** A display shows wrong colours. It gets 16 data lines and a write strobe WR_n from a processor. The strobe has 20 MHz.

1. Attach the 16 lines to pod A and WR_n to the clock input of pod A. Use a ground lead for every four channels.
2. Choose state mode, rising edge of WR_n, and run **Eye finder** while the display shows a moving picture.
3. Let the software send a test pattern in which one line is high at a time: 0x0001, 0x0002, 0x0004 and so on.
4. Read the table.

**Result of a sample run.** The table shows 0x0001, 0x0002, 0x0004, 0x0010, 0x0008, 0x0020. The lines D3 and D4 are exchanged. A look at the board confirms that two traces cross.

**Check.** Before you blame the board, check your own table of leads. Switch the board off and follow the leads of channels 3 and 4 to their pins, one by one. Here both sit on the right pins, so the exchange is on the board. If two leads were exchanged, the table of the analyzer would be wrong and the display would show the right colours.

### 8.4 How long does an interrupt take?

**Task.** A program must react to a button signal within 50 µs.

1. Add one line to the program that sets a free pin high at the start of the interrupt routine and low at its end.
2. Attach the button signal and the pin.
3. Trigger on the button edge, 100 MHz, 1 million samples, and repeat the capture 200 times with **Repeat and collect**.
4. Read the histogram of the time between the two edges.

**Result of a sample run.** The typical value is 4.2 µs. Three captures show 61 µs. In these cases a second line, attached to the pin of the communication routine, is high. This routine blocks the interrupts for up to 57 µs.

**Lesson.** The mean of 200 runs is 5 µs and looks perfect. The largest value answers the question.

### 8.5 A reset that comes too early

**Task.** A board with three supplies starts only at the second attempt.

A logic analyzer can also watch supplies, as long as you ask only "above or below the threshold". Attach the 3.3 V rail to pod A with a threshold of 2.90 V. Attach the 1.8 V rail to pod B with a threshold of 1.60 V. Attach RESET_n to pod B too. Trigger on the rising edge of the 3.3 V rail. Use 1 MHz and 1 million samples for one second.

**Result of a sample run.** In a failed start, RESET_n rises 3 ms before the 1.8 V rail passes 1.60 V. In a good start, it rises 5 ms after it. The data sheet of the processor asks for at least 1 ms after the last rail. The delay of the reset chip varies with the temperature of its capacitor.

**Limit of the method.** You do not see a dip that stays above the threshold. Repeat the critical moment with OSC-01, as MAN-OSC-01, chapter 8 shows for a slow start-up.

### 8.6 Two devices with the same address

**Task.** An I2C bus has a temperature sensor and a clock chip. Since a new display was added, the sensor sometimes gives impossible temperatures.

1. Attach SDA and SCL with one lead each. The bus runs at 100 kHz with pull-ups of 4.7 kΩ, so the load is no problem.
2. Use timing mode at 5 MHz with transition storage, and add the I2C decoder.
3. Record 10 seconds of normal operation, then use **Statistics by address**.

| Address | Messages | Without acknowledge |
|---|---|---|
| 0x48 | 412 | 0 |
| 0x68 | 10 | 0 |
| 0x3C | 0 | 0 |

**Reading the table.** The display should have the address 0x3C, but nobody speaks to it. The sensor at 0x48 gets 412 messages, although the program reads it ten times in a second, which would be about 100. The other 312 are for the display, because its driver in the program was also set to 0x48.

**Proof.** Filter the table for 0x48 and look at the lengths. The messages with two bytes are the sensor, the ones with 17 bytes are display data. Both devices answer to the same address, so their acknowledge bits overlap. When the sensor is read at the same time, the display pulls bits low.

**Solution.** The display has a solder bridge for its address, and it stood at 0x48 too. Change the bridge and the address in the driver to 0x3C. After this, the statistics show 100 messages at 0x48 and 312 at 0x3C. A repeated check of one minute shows no impossible temperature.

### 8.7 Checking a serial link at its limit

**Task.** A UART link between two boards runs at 921,600 bit/s. It works on the bench and fails in a warm case.

A UART tolerates a rate difference of about 3 % between both sides. The two clocks and the rounding of the dividers share this budget.

1. Attach both directions and one ground lead. Capture 1 second at 25 MHz.
2. Send the byte 0x55 from each side. It gives a regular pattern of short pulses.
3. Use **Statistics** for the pulse width. The mean over some thousand pulses is far better than one sample period.

**Result of a sample run.** The ideal bit is 1.0851 µs. Board A sends with 1.0857 µs, which is 0.06 % slow. Board B sends with 1.063 µs, which is 2.0 % fast. In the warm case, the value of board B falls to 1.050 µs, or 3.2 % fast. Board B uses an internal oscillator without a crystal. The link needs a crystal, a lower rate with a better divider, or a calibration by software.

**Lesson.** "It works" at room temperature had almost no margin. Measure the margin, and the fault explains itself.

### 8.8 A state machine that stops

**Task.** A pump controller stops about once a day in a state that the drawing does not contain. The state is coded in three lines, S0 to S2, and changes with a clock of 1 MHz.

1. Attach S0 to S2, the clock and the four inputs START, STOP, LEVEL and FAULT_n. Group the three state lines, with S2 first.
2. Give the numbers names: 0 idle, 1 fill, 2 run, 3 drain, 4 fault. The program then writes the names into the waveform.
3. Use state mode with the falling edge, half a period after the outputs change.
4. Trigger on "bus change to 5, 6 or 7", with the trigger point at 90 %. These are the illegal values.

**Result of a sample run.** The controller goes from 2 to 6 and stays there. One clock before, LEVEL changes only 3 ns before the clock edge, as a second capture in timing mode shows. LEVEL comes from a switch and has no relation to the clock. Two of the three state bits saw the old value and one saw the new value.

**Solution.** Pass each input from outside the clock system through two flip-flops in series before it reaches the state machine. Add a rule that sends each illegal state back to 4. A capture with **Repeat and collect** should then show no value above 4. Section 7.6 explains how long you have to watch before this means something.

## 9 Data, remote control and firmware

### 9.1 Where the data are

LOG-01 has no internal storage: it has none that keeps data after a switch-off. Each capture goes to the memory of the lab computer, and it is lost if you close the program without saving.

| Kind | Ending | Content |
|---|---|---|
| Capture | .cap | Samples, names, decoders and markers |
| Setup | .cfg | Everything without samples |
| Table | .csv | Samples or messages as text |
| Picture | .png | The visible waveforms |

A capture with 64 million samples on 32 channels needs up to 260 MB. Use **Crop to markers** before you save. For most reports, the 2 ms around the event are enough.

### 9.2 Setups

The program of LOG-01 keeps 50 setup memories on the lab computer. They are visible for all members. For lasting work, save the setup as a file beside your data on the lab share. The table of leads belongs in the comment field of the setup; without it, the names of the channels are a puzzle a month later. For two boards with a different order of pins, copy the setup and change the table for each board.

### 9.3 Saving to the lab share

1. Choose **File**, **Save as**, and go to your project folder.
2. Use the names from P8, chapter 3.
3. Export a CSV table too if somebody without the capture program must read the data.
4. Log out of the computer at the end of your work. The next member needs an own login.

### 9.4 Automatic captures

The capture program can run a list of steps from a file: load a setup, wait for a trigger, save, repeat. Use this for long searches. LOG-01 has no socket for remote control, because all control goes through the program on the computer.

Set a limit for the number of files. A list that saves a capture of 100 MB every ten seconds fills your space on the share in minutes. P8, chapter 2 has the size of the space.

### 9.5 Firmware and program

The approved firmware version of LOG-01 is 3.1.0, and the capture program must have the same first two numbers. At each start, the program compares them. If it offers an update, choose **Not now** and tell the duty technician. SOP-08 has the rules for changes. A new program version can store files that the old one cannot open.

## 10 Care and maintenance

### 10.1 Flying leads

The leads suffer more than everything else. Remove them by the plastic body and never by the wire. Do not roll them up tightly. After use, put the hooks into the box with the numbered places, so that a missing one is seen at once. Two missing hooks are no reason for a report as a fault, but tell the duty technician, as P10, chapter 3 describes for small parts.

### 10.2 Pods and ribbon cables

A ribbon cable breaks inside when it is bent sharply. Lead it in a curve of at least 5 cm. Do not put anything on it. If the last eight channels of a pod show the same nonsense, a broken ribbon is likely.

### 10.3 Cleaning

Use the general rule in P7, chapter 4 for the box. Do not clean the inside of the lead sockets. Oxide and dust can be removed by plugging a lead in and out three times.

### 10.4 Fuse

The mains fuse of LOG-01 is T 1.6 A, at the rear beside the switch. P10, chapter 5 says who replaces it. LOG-01 has no fuse for the inputs. An input that got more than its limit is damaged for ever, often without a visible sign. The check in section 7.4 finds it. Tag and report the box also if the check is good.

### 10.5 After each use

1. Switch the circuit off and remove the signal leads first, the ground leads last.
2. Save and check your files, then close the program.
3. Switch the box off and leave the pods connected.
4. Clear the bench by SOP-01, chapter 5.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | What to do |
|---|---|---|
| LA-03 | Pod missing: a pod does not answer | Switch the box off, seat the cable of the pod until it locks, start again |
| LA-07 | Clock lost: state mode sees no clock | Check the clock line, its threshold and the option **Clock may stop** |
| LA-12 | Overtemperature of the box; the capture has stopped | Free the rear, switch off for 10 minutes, then try again |
| LA-15 | Connection to the computer lost | Check the USB cable, start the program again; the capture in the box is lost |

If LA-12 comes a second time with a free rear side, the fan may be defective. Stop and report it by P7, chapter 5.

### 11.2 A line shows nothing

1. Look at the arrow of the channel. If it is still, measure the point with DMM-01 or OSC-01.
2. Is the channel on, and is it on the pod that you think?
3. Is the ground lead attached to this pod? Without it, all channels of the pod can be still or show the same noise.
4. Does the threshold fit? A 1.8 V signal never crosses 2.50 V.
5. Exchange the lead.

### 11.3 A line shows too much

| What you see | Likely cause | Help |
|---|---|---|
| Many short pulses at each edge | Slow edge with noise at the threshold | Move the threshold by 200 mV; use a filter of 3 samples |
| The same pulses on neighbouring lines | Too few ground leads | One for every four channels |
| 60 Hz pattern on a line | The lead hangs in the air | Attach it or switch the channel off |
| Pulses only while a motor runs | Interference in the leads | Short leads, away from the motor cable |
| Double clock edges in state mode | Reflection on the clock line | Attach the lead near the receiver; put 22 Ω at the driver |

The digital filter removes pulses shorter than 1 to 8 samples from the display. It hides the problem and does not solve it. Switch it off again before you look for glitches.

### 11.4 The decoder shows errors

First check the simple things: the right lines, the right threshold and at least five samples for each bit. Then go by the decoder:

| Decoder | Sign | Cause |
|---|---|---|
| UART | Every byte has a framing error | Wrong rate, or inverted signal |
| UART | Errors only in long messages | Rates of the two sides differ by more than 3 % |
| I2C | "No acknowledge" after each address | Wrong address or no supply at the device |
| I2C | Start without stop | Reset in the middle of a transfer |
| SPI | Shifted bytes | Wrong mode, or a capture that starts inside a transfer |
| SPI | Correct bytes in reversed bit order | Bit order set to the wrong end |
| CAN | Errors only with a second node | Sample points differ |

### 11.5 The circuit changes when you attach the analyzer

If the circuit works only with the leads attached, or only without them, think of three effects. The 100 kΩ pull a floating input to a clear level and hide a missing pull-up. The 8 pF slow down a glitch that disturbed the circuit before. The ground lead joins two parts of the circuit that had a bad ground connection. Remove the leads one after the other until the behaviour changes. The last lead points to the place of the fault.

### 11.6 The trigger does not fire

- Press **Stop**. The program then shows the last samples, also without a trigger. Often the condition simply never happened.
- Read the condition word by word. "Low" for a line with **_n** means active.
- Check a pattern for lines that change some nanoseconds apart. Add "stable for more than 20 ns".
- In state mode, a condition is tested only at clock edges. A short event between two edges does not exist for it.
- In a sequence, look at the step in which it waits.

### 11.7 The program is slow or stops

Large captures need memory. Close other programs, crop the capture, and remove decoders that you do not need. If the program does not answer for a minute, wait first: a decoder may work on 64 million samples. If you must end it, the capture in the box is still there until you press **Run** again, as long as the USB connection has not failed. Start the program and choose **Read last capture**. After LA-15, the capture is lost.

### 11.8 Problems in state mode

| What you see | Likely cause | Help |
|---|---|---|
| Every line of the table is the same | Data window in the wrong half of the clock | Change the edge or run **Eye finder** |
| Each value appears two times | Both edges chosen for a single-edge bus | Choose one edge |
| Values are right, but some are missing | Qualifier too strict, or clock pulse below 1.5 ns | Remove the qualifier, look at the clock with OSC-01 |
| One line is wrong at high speed only | This line has a longer way than the others | Move the window of this channel alone |
| LA-07 although the clock runs | Clock on a data channel, or threshold of the pod wrong for the clock | Use the clock input; clock and data of a pod share the threshold |

### 11.9 Problems with files and setups

| Problem | Cause | Help |
|---|---|---|
| A capture opens without names | Only the table was exported, not the capture | Save as .cap; load the setup file to get the names back |
| A setup gives an error at the pod | It was made for 32 channels, and one pod is missing | Seat the pod or edit the setup |
| Times in the CSV file look rounded | Spreadsheet format with too few digits | Import the time column as text or in nanoseconds |
| The file is far larger than expected | Transition storage was off during a quiet signal | Use transition storage; crop the old file |
| Two captures do not align | Different trigger positions | Align both at the trigger marker, not at zero |

### 11.10 When to stop

Stop, tag and report if a pod smells or is too hot to hold, if an input got more than ±30 V, if a socket is broken, or if the self-test ends with a red lamp. With a smell or smoke, SOP-10 comes first.

## 12 Quick reference

### 12.1 From the question to the capture

1. Write the question as a sentence with a time or a value in it.
2. Choose timing mode for "when" and state mode for "what".
3. Make the table of leads.
4. Attach with the circuit off, ground first.
5. Set the threshold for the logic family.
6. Look at the arrows.
7. Capture small, then larger.
8. Set the trigger on the fault, at 90 % of the memory.
9. Save the capture, the setup and the table of leads.

### 12.2 Values at a glance

| Item | See |
|---|---|
| Input limits and load | Sections 3.2 and 3.3 |
| Rate for a bus | Section 3.4 |
| Threshold for a family | Section 4.5 |
| Duration of a capture | Section 5.3 |
| SPI modes | Section 6.6 |
| Codes | Section 11.1 |

### 12.3 Table of leads

Copy this form for each setup. A filled example for an SPI memory:

| Channel | Name | Test point | Level | Note |
|---|---|---|---|---|
| A0 | CS_n | U4 pin 1 | 3.3 V | Active when low |
| A1 | CLK | U4 pin 6 | 3.3 V | 100 Ω in series, own ground lead |
| A2 | MOSI | U4 pin 5 | 3.3 V | From the controller |
| A3 | MISO | U4 pin 2 | 3.3 V | From the memory |
| Ground A | GND | U4 pin 4 | 0 V | First on, last off |

### 12.4 Five typical mistakes

- No ground lead on the second pod.
- A threshold for 5 V on a 1.8 V bus.
- A capture of the maximum length for an event of 20 µs.
- Trust in a decoder without a look at the waveform.
- A result without the sample rate. Nobody can then say how exact it is.
