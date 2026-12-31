# SOP-02 Probing live circuits

Version 1, effective 2026-09-15. This procedure applies to every member who connects OSC-01, LOG-01 or DMM-01 to a circuit that is live or will be live during the measurement. The safety coordinator is responsible for it, and the duty technician looks after the probes.

## 1 Purpose and scope

### 1.1 When to use this procedure

Use it whenever a probe, a clip or a flying lead touches a circuit that has a supply connected, a charged capacitor or a battery. A circuit is live from the moment when the first source is joined to it. It stops being live when all sources are off or removed and the stored energy is gone.

The procedure covers three instruments: the oscilloscope OSC-01, the logic analyzer LOG-01 and the bench multimeter DMM-01. Other instruments also touch live circuits; their manuals and SOP-05 have the steps for them.

### 1.2 The best live measurement is none

Ask first if the circuit must be live at all. Many questions have an answer without power:

| Question | Way without power |
|---|---|
| Is this track broken? | Resistance with DMM-01, circuit off and discharged |
| Is this the right resistor? | Resistance with one end lifted, or LCR-01 |
| Are these two pins joined? | Continuity check, circuit off |
| Is there a short circuit on the supply? | Resistance of the rail, circuit off |
| Which way does the diode point? | Diode test, circuit off |

If only a live measurement helps, plan it so that no hand is near the circuit while it has power. Fitting a clip with the circuit off takes one minute.

### 1.3 Order of rules

Several limits meet at one test point: the limit for people, the limit of the probe and the limit of the input. The smallest one counts. P12 is the general document for electrical safety. Where this procedure is stricter than P12, it applies to work with the three instruments named above. P12, chapter 1 describes the order.

### 1.4 What you need

- The schematic, with the test points marked and the highest voltage at each point.
- The instrument, its probes and its manual.
- Insulated clips, tip covers and the short spring contacts for the oscilloscope probes.
- Safety glasses.
- A source with a current limit and an output key that you can reach without crossing the circuit.

## 2 People and preparation

### 2.1 Who may probe

A member may probe a live circuit with OSC-01, LOG-01 or DMM-01 after the training for the instrument. P6, chapter 3 says which level a member needs for which work.

Above the live-work limit in P12, chapter 3, further conditions apply. P12, chapter 5 describes the second person and the plan F-12. Without them, the circuit stays off. A colleague who works on something else at the next bench is not a second person.

### 2.2 Visitors

The general number of visitors for each supervisor is in P11, chapter 4. For live probing with OSC-01, LOG-01 or DMM-01, a stricter rule applies: one supervisor looks after only 1 visitor. The supervisor does nothing else during this time and stands within reach of the output key. If a second visitor joins, switch the circuit off, or ask another supervisor to look after this person.

What a visitor may do with an instrument is described in P11, chapter 5. The supervisor says "power on" and "power off", and nobody else does.

### 2.3 Wrist strap and live circuits

A wrist strap protects parts. It also joins your body to earth, and with that it makes a shock more likely if you touch a live part. SOP-03, chapter 4 asks for the strap when you handle an open assembly without power. Live probing is another case, and the following rule applies to it.

> **Warning:** Do not wear a wrist strap while you work with OSC-01, LOG-01 or DMM-01 on a live circuit above 30 V, DC or peak. Take the strap off before you switch the circuit on.

The change of the strap has a fixed place in the sequence:

1. Fit the clips and leads with the circuit off, with the strap on if the assembly is sensitive.
2. Move your hands away from the assembly.
3. Take off the strap, and hang it at the side of the bench, away from the circuit.
4. Switch on and measure.
5. Switch off, wait until the circuit is discharged and check it.
6. Put on the strap again before you touch the assembly.

At 30 V or below, you may keep the strap on if it has its built-in resistor and passed its test. Never replace the strap by a bare wire.

### 2.4 Prepare yourself

1. Take off rings, watches, bracelets and necklaces. A ring across a battery terminal becomes red hot, even at 12 V.
2. Dry your hands. Do not probe with a cut or a wet bandage on your fingers.
3. Put on safety glasses. Safety glasses are required for every live probing under this procedure, because capacitors and semiconductors can burst at any voltage.
4. Close long sleeves, and tie back long hair.
5. Clear the bench of loose metal, spare leads and drinks.

### 2.5 Prepare the circuit

1. Switch all sources off, and find every source. A board can get power from a USB cable, from a programming tool or from a battery on its rear side.
2. Discharge the capacitors as P12, chapter 7 describes.
3. Mark the test points with a small flag or a coloured dot, so that you do not search for them under power.
4. Fix the board. A board that slides when you press on it is the usual reason for a slipped tip.
5. Cover neighbouring parts at a different voltage with insulating film if the distance to the test point is below 5 mm.
6. Set the current limit of the source to the smallest value that the circuit needs.
7. Decide where your second hand stays. The best place is on your lap.

### 2.6 The words before power

Say what you expect before each switch-on: "Test point 4, 24 volts, clip is on, current limit one ampere." If you cannot say the expected voltage, you are not ready. Go back to the schematic.

## 3 Voltage and method

### 3.1 Find the highest voltage

The voltage that matters is the highest one that can appear at the test point, in normal operation and at the moment of a fault. Add the following to the nominal value:

- The tolerance of the supply, and the charging voltage of a battery instead of its nominal voltage.
- The peak of an AC part. A sine wave reaches 1.41 times its RMS value.
- The voltage without a load. A small transformer can give 20 % more when nothing is connected.
- The pulse of a coil or a motor at switch-off. Without a diode, it can be many times the supply.
- The voltage on the other side of a switch, a fuse or a regulator that fails.

### 3.2 Which method is allowed

| Highest voltage at the test point | Method for OSC-01 and DMM-01 | Hands during power |
|---|---|---|
| Up to 42 V DC or peak | Hand-held probe or fixed clip | Behind the finger guard, one hand only |
| Above 42 V, up to the limit in P12, chapter 3 | Insulated clips, fitted with the circuit off | Away from the circuit |
| Above the limit in P12, chapter 3 | Insulated clips, fitted with the circuit off, and all conditions of P12 | Away, at the distance in P12, chapter 4 |
| Mains, or any part joined to the mains | No probing under this procedure | Ask the safety coordinator |

The first row is the rule that members forget most often. For OSC-01 and DMM-01, probing by hand is allowed only up to 42 V DC, and above that you use clips that you fit with the circuit off. This rule is stricter than the general lab limit in P12, chapter 3. The reason is the distance: with a hand-held probe your fingers are a few centimetres from the metal, and a slip is always possible.

For a voltage with an AC part, use the peak value for the table, with the DC part added. The limit for AC in P12, chapter 3 must be kept as well.

For LOG-01, the method is always the same. The leads of LOG-01 are fitted and removed with the circuit off at any voltage, and its inputs accept only the low voltages in MAN-LOG-01, chapter 3.

> **Warning:** A probe with a high voltage rating is no permission to hold it at this voltage. The rating protects the probe. The limits in this section protect you.

### 3.3 Worked examples

| Circuit | Highest voltage | Decision |
|---|---|---|
| Logic board, 5 V from USB | 5.25 V | Hand-held is allowed; clips are still better |
| 24 V supply, tolerance 10 % | 26.4 V | Hand-held is allowed |
| Battery of ten lithium cells in series, "36 V" | 42.0 V when full | At the limit without a margin; use clips, fitted with the battery disconnected |
| Telecom supply, "48 V", adjustable up to 57 V | 57 V | Clips only; still below the limit of P12 |
| Transformer 15 V RMS with a voltage doubler, no load | 15 V x 1.2 x 1.41 x 2 = 50.8 V | Clips only |
| Relay coil at 24 V without a diode, measured at the switch | Far above 60 V for some microseconds | Clips only and the conditions of P12 |

The fifth row shows how a harmless "15 V" becomes a voltage for which a hand-held probe is not allowed. Write the calculation into the session log.

### 3.4 Sources that you cannot switch off

A battery, a solar panel and a charged capacitor have no output key. Treat them as live at all times.

1. Open the circuit at a connector or a fuse before you fit a clip.
2. If no such point exists, cover the solar panel with an opaque sheet, or add a switch to the plan and build it in before you connect the battery.
3. Never fit a clip to a bare battery terminal with the other terminal uncovered. Put an insulating cap on the terminal that you do not need.
4. Keep the leads as short as possible, and put a fuse close to the battery.

P10, chapter 6 describes the handling of cells. A lithium cell that gets hot, hisses or swells is an emergency; follow SOP-10, chapter 5.

### 3.5 If the voltage is not known

An unknown voltage is a voltage above the limit. Fit clips with the circuit off, and use DMM-01 first in the DC range and then in the AC range. Start with the highest range. After you have both values, go back to the table in section 3.2 and choose the method. Never "touch it quickly" to find out.

## 4 Choice of probe

### 4.1 Which instrument for which question

| You want to know | Instrument | Connection |
|---|---|---|
| Is the supply there, and is its value right? | DMM-01 | Voltage leads with tips or clips |
| Does the voltage dip when the motor starts? | OSC-01 | 10:1 probe with hook |
| Is there ripple of a few millivolts? | OSC-01 | 1:1 probe with spring contact |
| In which order do the lines change? | LOG-01 | Flying leads and ground leads |
| What is the current of the circuit? | DMM-01, current terminals | Wired in series, with the circuit off |

Start with DMM-01 if you are not sure. It shows the steady voltage without any connection to earth, and it tells you if the next instrument is safe to connect.

### 4.2 The probe changes the circuit

Every instrument takes a small current from the test point. In a circuit with high resistance, this current changes the voltage. Take a divider of two resistors of 1 MΩ, whose source resistance is 500 kΩ, at 10 V. The true value in the middle is 5.00 V.

| Connection | Load | Voltage that remains | Error |
|---|---|---|---|
| DMM-01 with an input of 10 MΩ | 10 MΩ | 4.76 V | -4.8 % |
| OSC-01 with a 10:1 probe | 10 MΩ | 4.76 V | -4.8 % |
| OSC-01 with a 1:1 probe | 1 MΩ | 3.33 V | -33 % |
| LOG-01 | 100 kΩ | 0.83 V | -83 % |

The capacitance matters too. The tip of a 10:1 probe adds 12 pF, and a 1:1 probe adds far more. A crystal can stop, and a fast edge can become slow. If the circuit behaves differently with the probe, the probe is a part of the circuit. Choose a point behind a driver.

### 4.3 Tips, hooks and clips

| Tool | Good for | Not for |
|---|---|---|
| Bare tip with finger guard | A short look at one point, up to the hand-held limit | Long measurements, fine pitch |
| Tip with cover | Points close to other metal | Thick terminals |
| Hook of the oscilloscope probe | Component legs and wire loops | Flat pads |
| Insulated crocodile clip | Terminals, bolts, thick wires | Chip pins |
| Grip hook of LOG-01 | Pins with a distance as in MAN-LOG-01, chapter 4 | Supply rails with high current |
| Soldered wire | Fine pitch and long tests | Circuits that you must not modify |

For a hand-held tip, use the cover so that at most 4 mm of metal is free. A long bare tip easily joins two pins of a chip.

If a hand-held reading needs more than 10 seconds, stop and use a clip.

### 4.4 The reference lead of OSC-01

The reference lead of a passive probe is joined to protective earth inside the oscilloscope. MAN-OSC-01, chapter 2 explains why. The choice of its point is therefore a question of safety first and of signal quality second.

> **Warning:** Attach the reference lead of an OSC-01 probe only to a point that you have checked with the test in section 6.2. On any other point, the lead can short the circuit to earth and burn.

Choose the point in this order:

1. It belongs to the reference net of the circuit, often called 0 V or GND. Follow it in the schematic, and do not trust the colour of a wire.
2. It has passed the earth test.
3. It is close to the signal. For edges faster than 10 ns, use the spring contact and a ground pad a few millimetres away.
4. It is not behind a sense resistor, a filter coil or a fuse, seen from the supply.
5. All probes use the same net. Two reference leads on two different nets join these nets through the oscilloscope.

Never clip to a heat sink. In many power supplies it carries the voltage of the switch.

### 4.5 The ground leads of LOG-01

With LOG-01, every ground lead leads to earth and to the computer of bench 2 at the same time; see MAN-LOG-01, chapter 2. Use the same order as in section 4.4. One circuit with two isolated sides needs two captures. If a USB cable already joins your board to the lab computer, the board is earthed, and every further ground must be the same net.

### 4.6 Check the probe before you use it

1. Bend the lead gently near both ends and look for a crack.
2. Check that the finger guard is whole and the cover sits firmly.
3. Compare the reading at a known voltage: the **COMP** contact of OSC-01, or a battery of about 9 V for DMM-01.
4. If one of the checks fails, put the lead aside and mark it. P10, chapter 3 describes how to get another one.

## 5 Steps with OSC-01

### 5.1 Fixed connection, for every permitted voltage

This is the normal way. Use it also when a hand-held probe is allowed.

1. Check the highest voltage against section 3.2 and against the limits of the input and the probe in MAN-OSC-01, chapter 3.
2. Switch the circuit off, discharge it, and check with DMM-01 that it is off.
3. Do the earth test in section 6.2 for the planned reference point. After it, switch the circuit off and discharge it again.
4. Set the probe switch and the channel to 10:1 and the input to 1 MΩ.
5. Attach the reference lead to the reference point.
6. Attach the tip with its hook or clip to the test point.
7. Pull lightly at both, and lay the cable so that nobody can catch it.
8. Take your hands away. Check the strap by section 2.3.
9. Say the expected value, and switch the circuit on.
10. Look at the current of the source first and at the trace second. If the source is in its current limit, switch off.
11. Measure. Change scales at the instrument only, not at the circuit.
12. Switch off, discharge and check, then remove the tip first and the reference lead last.

### 5.2 Moving the tip by hand, up to the hand-held limit

This method is for OSC-01 at points up to the hand-held limit of section 3.2. It is useful if you compare the same signal at many points.

1. Do steps 1 to 5 of section 5.1. The reference lead stays fixed for the full time; it is never moved with the circuit on.
2. Replace the hook by the tip with its cover.
3. Switch the circuit on, with the tip in its holder and not on the bench.
4. Hold the probe behind the finger guard, like a pen. Rest the side of your hand on the bench or on an insulating block.
5. Keep the other hand away from the circuit, from the metal frame and from the instrument.
6. Look at the test point, touch it at a right angle, and hold still.
7. Look at the screen only when the tip is stable. If your eyes must move far, press **Single** before you start, and read the result later.
8. Lift the tip straight up, and move on to the next point.
9. Put the probe back into the holder before you do anything else.

If the tip slips even once, switch off and use a clip.

### 5.3 A signal between two points

If neither of the two points is at earth, do not connect the reference lead to one of them. Use two channels and the difference, as MAN-OSC-01, chapter 2 describes. Both tips are fitted with the circuit off. The table in section 3.2 applies to each point against earth, and also to the difference between the points.

A battery-powered circuit is a special trap. It is isolated only while nothing else is connected. As soon as you attach a charger, a USB cable or LOG-01, it can be earthed at another point. Repeat the earth test after each new connection.

### 5.4 Example: supply dip on a 24 V drive

**Task.** A controller restarts when its motor starts. You want to see the 24 V rail at this moment.

- **Highest voltage.** The supply gives 24 V with a tolerance of 10 %. The motor feeds energy back when it stops, and the maker of the drive promises less than 36 V. This is below the hand-held limit, but the event needs a waiting time, so the fixed connection is right.
- **Reference point.** The negative terminal of the controller. The earth test shows 0.02 V DC and 0.01 V AC, and the terminal is joined to earth in the supply.
- **Connection.** 10:1 probe with a hook at the positive terminal. The input sees at most 3.6 V.
- **Setting.** 5 V and 20 ms for each division, trigger at 20 V on the falling edge, **Single**.
- **Result of a sample run.** The rail falls from 24.1 V to 15.8 V for 30 ms. The controller needs 18 V.
- **After the run.** Motor off, supply off, voltage below the value in P12, chapter 7, then tip off and reference lead off.

## 6 Steps with LOG-01 and DMM-01

### 6.1 Measuring a voltage with DMM-01

1. Check the leads. The black lead goes into **LO** and the red one into **HI**, never into a current terminal.
2. Set DC or AC, and choose the highest range or the automatic range.
3. Test the meter on a known voltage. This is the first proof that it works.
4. For a point up to the hand-held limit, clip the black lead to the reference net with the circuit off, and hold only the red one. For a higher voltage, clip both with the circuit off.
5. Switch on, and read the value.
6. Switch off, or lift the red tip first.
7. Test the meter on the known voltage again, so that it is tested before and after the measurement. If it now shows nothing, your measurement proves nothing.

Steps 3 and 7 matter most when you want to know that a circuit is dead. A broken lead shows 0 V on every circuit, also on one that can kill.

> **Warning:** Never measure a voltage with a lead in a current terminal of DMM-01. The meter is then a short circuit across the source.

### 6.2 The earth test before a reference lead

Do this test for each point that will get a reference lead of OSC-01 or a ground lead of LOG-01. Use clips, because you do not know the voltage yet.

1. Circuit off and discharged. Clip the black lead of DMM-01 to the metal shell of a free BNC input of OSC-01, which is at protective earth. OSC-01 must be plugged in, and no probe is on the circuit.
2. Clip the red lead to the planned reference point.
3. Hands away. Switch the circuit on, and read the voltage in the DC range and in the AC range.
4. Switch the circuit off, discharge it, and read the resistance between the same two points.
5. Decide with the table.

| Voltage, DC and AC | Resistance, circuit off | Decision |
|---|---|---|
| Both below 1 V | Below 1 Ω | The point is earthed; use it if the schematic shows no resistor or coil between it and earth |
| Both below 1 V | Above 1 MΩ | The circuit is isolated; you may join it to earth at this one point |
| Both below 1 V | Between 1 Ω and 1 MΩ | Something is between the point and earth; do not connect, and ask the duty technician |
| One of them 1 V or more | Any value | Do not connect a reference lead; use two channels or DMM-01 |

An isolated circuit can show several volts of AC, because small capacitors in its supply couple it to the mains. The table still says "do not connect". Ask the duty technician, who can find out if a real current is behind this voltage.

### 6.3 Measuring a current with DMM-01

A current is measured in series. You must open the circuit, and that is never done live.

1. Estimate the current, including the current at switch-on. Compare it with the terminals of DMM-01 in MAN-DMM-01, chapter 3.
2. Switch the circuit off, discharge it, and open it at the planned place.
3. Move the red lead to the right current terminal, and connect the meter with clips on both sides.
4. Switch on. Read the value, and watch the voltage of the circuit too, because the meter takes a small part of it.
5. Switch off and discharge. Remove the clips, close the circuit, and put the red lead back into **HI** at once.

The last step protects the next member. If the display stays at zero in step 4, the fuse of the terminal may be open. The meter then interrupts the circuit, and the full voltage is between the two clips. Switch off before you look for the reason.

### 6.4 Connecting LOG-01

1. Measure the high level of the lines with DMM-01 or OSC-01, and check that no line can go above the input limit in MAN-LOG-01, chapter 3.
2. Do the earth test for the ground point.
3. Switch the circuit off. Attach the ground leads first and the signal leads second, by the table of leads in MAN-LOG-01, chapter 12.
4. Check that no clip touches its neighbour; MAN-LOG-01, chapter 4 shows how to separate them.
5. Switch the circuit on, and compare its current with the value before the leads were attached. A difference of more than 10 % is a sign of a short circuit or of a wrong pin.
6. Look at the arrows of the channels, and start the capture.
7. To move a lead, switch the circuit off again. There is no exception for "only one lead".

On a mixed board, for example a motor driver with a 48 V side and a 3.3 V side, mark the border between the two sides on the board with tape. The leads of LOG-01 stay on the low side.

### 6.5 Example: is the circuit dead?

**Task.** You want to solder on a board that was supplied with 48 V. The supply is off.

1. DMM-01 shows 9.1 V on the test battery. The meter works.
2. Its clips go onto two insulated terminals that were fitted to the rail before power. The display shows 31 V, although the supply is off. The large capacitors hold the voltage.
3. Discharge the rail with the resistor that P12, chapter 7 describes, and watch the display until the value is below the limit given there.
4. Wait one minute, and read again. The voltage has not come back.
5. The test battery shows 9.1 V again. The result counts.
6. Unplug the supply, so that nobody can switch it on while you solder.

Step 4 finds a capacitor that recovers part of its voltage after a short discharge.

## 7 Mistakes and troubleshooting

### 7.1 Mistakes that hurt people

| Mistake | Why it is dangerous | Better |
|---|---|---|
| Holding a probe in each hand | A current can flow from hand to hand through the chest | One lead fixed, one hand only |
| Lifting the earth of the oscilloscope to "float" it | The frame takes the voltage of the circuit | Two channels and the difference |
| Reaching across the circuit to the output key | The sleeve or arm touches the live part | Put the source on your free side |
| Working on after a tingle | The next touch may be worse | Hands off, red stop button, then SOP-10, chapter 4 |
| Trusting a dark lamp | Capacitors give no light | Measure, with proof before and after |

### 7.2 Mistakes that give wrong values

| What you see | Likely cause | Check |
|---|---|---|
| Value ten times too small or too large | Probe switch and channel factor differ | **COMP** contact |
| Value too low at a point with high resistance | Load of the probe | Calculate as in section 4.2 |
| DMM-01 shows 0 V, OSC-01 shows a signal | AC signal measured in the DC range | Change the range |
| Value jumps between two readings | Bad contact of the tip | Clip instead of a hand-held tip |

### 7.3 A tip has slipped

1. Take the probe away, and switch the output off.
2. Do not switch on again "to see if it still works".
3. Look at the place for a burn or a solder bridge.
4. Measure the resistance of the supply rail against ground with the circuit off, and compare it with the value of a good board, if you have one.
5. Switch on with a low current limit. Compare the current with the value before the slip.
6. Look at the probe tip. A melted tip has sharp edges and is replaced.
7. Write the event into the session log. If an input got more than its limit, follow SOP-09, chapter 2.

### 7.4 A lead gets warm or smokes

> **Warning:** Do not pull a hot lead off with your fingers. Switch the output off first, or press the emergency stop if you cannot reach the key.

A warm reference lead means that a current flows through it to earth. The point was not at earth, or it was no longer at earth. After the switch-off, let the lead cool, mark it and take it out of use, also if it looks good. Then repeat the earth test from the start. With smoke or a flame, SOP-10, chapter 4 comes first.

### 7.5 When to stop

Stop the measurement and ask for help in each of these cases:

- The voltage is higher than the highest value in your plan.
- The source goes into its current limit, and you do not know why.
- You need a third hand, or you must lean over the circuit.
- The method in section 3.2 does not fit the test point.
- The second person must go away, and P12 requires one.
- You feel a tingle, or somebody else does. Even a small shock is reported with F-10, as SOP-10, chapter 7 describes.

For a question about the method, ask the safety coordinator. For a question about probes and clips, ask the duty technician.

### 7.6 Records

Write into field 7 of the session log F-11: the highest voltage, the method (hand-held or clips), the reference point and the result of the earth test. Above the live-work limit, add the number of the plan F-12. A line such as "57 V, clips, reference at J2 pin 1, 0.02 V, below 1 Ω" is enough. The next member with the same board repeats the earth test.
