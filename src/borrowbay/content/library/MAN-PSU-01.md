# MAN-PSU-01 Programmable power supply manual

Version 1, effective 2026-08-15. This manual applies to the programmable power supply PSU-01 at the power bench, bench 6. The duty technician maintains it. The supply feeds a circuit with a voltage, a current and a time order that you choose, and it protects the circuit if you use its limits.

## 1 About this manual

### 1.1 Purpose

A power supply looks like the simplest instrument in the lab: two numbers and one key. Most boards that die on a bench die at a power supply, though, and nearly always within the first second. The reason is mostly a current limit left over from the test before, two crossed leads, or a voltage that was changed while the board was connected.

This manual therefore puts the order of the steps before the functions. Read chapter 2 and section 5.3 before your first use, and the rest when a task needs it.

### 1.2 Who needs which part

| You want to | Read |
|---|---|
| Switch on a new board without damage | Sections 5.3 and 8.1 |
| Feed two or three rails in a fixed order | Sections 6.7 and 8.2 |
| Correct the voltage loss in long leads | Sections 6.6 and 8.3 |
| Get more voltage than one channel gives | Sections 2.4 and 6.10 |
| Know how far to trust the display | Chapter 7 |
| Understand why the output went off | Section 11.1 |

### 1.3 Terms

- **CV, constant voltage.** The supply holds the voltage. The circuit decides the current.
- **CC, constant current.** The circuit wants more than the limit. The supply holds the current and lets the voltage fall.
- **Limit.** The highest current that a channel gives. Reaching it is a normal state and not a fault.
- **OVP, overvoltage protection.** A second, independent threshold that switches the output off.
- **OCP, overcurrent protection.** An option that switches the output off when the channel stays in CC.
- **Sense.** Two thin leads that measure the voltage at the circuit and not at the terminals.
- **Floating.** Not joined to earth. All three channels of PSU-01 are floating.
- **Bleed resistor.** A fixed resistor inside the supply that empties the output capacitor.

### 1.4 Documents that belong to this one

SOP-05 covers high-current setups: cables, bolts, the check form F-08 and the order of starting. P12 sets the voltage limits for people and the conditions for covers. P10, chapter 6 has the rules for cells. The usual steps before and after your work are in SOP-01. For the opposite task, taking power from a source, use the electronic load on the same bench and MAN-ELD-01.

## 2 Safety

### 2.1 Training level

The general rule in P6, chapter 3 applies to PSU-01, because this manual names no higher level for the instrument itself. Some tasks at this bench ask for more. Leading a high-current setup needs the higher level that SOP-05, chapter 2 names, also with PSU-01 alone. A setup that falls under SOP-05, a circuit above the live-work limit, and a test of cells each have their own conditions in SOP-05, P12 and P10. A setup that grows step by step passes these borders without a signal, so check again after each change.

### 2.2 Energy at low voltage

> **Warning:** Remove rings, watches and metal bracelets before you connect anything to channel 1. At 20 A, a metal ring between two leads becomes hot enough to burn within a second, even at a voltage that you would not feel.

Low voltage protects against shock and not against heat. A tool that falls across the terminals gets the full current of the limit. Keep the bench clear of loose wire, and never lay a screwdriver on the instrument.

### 2.3 Off does not mean empty

After **Output off**, the output capacitor and the capacitors in your circuit still hold a charge. A bleed resistor of about 1 kΩ in each channel empties them.

> **Warning:** Wait 10 seconds after **Output off** of PSU-01, read the display, and touch the terminals only when it shows less than 1 V. In a high-current setup, the longer wait and the measurement in SOP-05, chapter 6 apply. They replace this rule there.

The 10 seconds are enough for the supply and for a circuit with up to about 1,900 µF. A larger capacitor needs longer. Section 3.7 shows how to calculate it. For the capacitors inside your circuit, P12, chapter 7 has the rule for discharging, and a zero on this display does not prove that a capacitor behind a diode is empty.

### 2.4 Voltages above one channel

Each channel alone stays within the live-work limit of P12, chapter 3. The series connection of channels 1 and 2 can go beyond it, and so can a channel whose negative side is raised by another source.

> **Warning:** Use the series connection of PSU-01 only with the circuit under an interlocked cover, as P12, chapter 6 requires. Connect the contact of the cover to the socket **COVER** at the rear. Never bridge the socket **COVER**.

Voltages add up through your wiring, not only through the menu. If you join two channels so that their voltages add, the largest possible settings count, as P12, chapter 3 says, and not the present ones. For channels 1 and 2 joined in this way, 80 V count, whatever you set. The cover and its contact are then needed as in the mode **Series**.

### 2.5 Voltage to earth

The outputs are floating. The insulation of the outputs of PSU-01 is made for ±120 V DC between any output terminal and earth. That is a limit of the insulation and gives no permission to work at such a voltage. A floating output becomes an earthed one as soon as an earthed instrument touches it. The BNC shell of OSC-01 is such a point; MAN-OSC-01, chapter 2 explains the consequences. A metal link between a minus terminal and the green socket does the same; look for it before you call an output isolated. Decide before you start which point of your circuit is joined to earth, and join only this one.

### 2.6 Cells and other sources

PSU-01 gives current and takes back almost none. A battery, a motor that is still turning or a second supply can push current into the output.

- Never connect a source with a higher voltage than the set value.
- Charge a cell only under the conditions of P10, chapter 6. The lower value counts if the data sheet of the cell and P10 differ. Never exceed it "to save time".
- Do not charge a pack of several cells in series unless it has its own protection and balancing circuit.
- At the end, press **Output off**, disconnect the cell, and only then use the mains switch. The bleed resistor would go on emptying it slowly.

If a cell swells, hisses or gets hot, do not go to the keys. Leave the room at once, close the door and follow SOP-10, chapter 5.

### 2.7 Emergency

The large key **All off** switches the three outputs off. It is the right key for a wrong value. For a smell of burning, smoke, fire or a shock, use the red stop button of the bench, and then follow SOP-10. The stop button removes the mains from the bench. It does not remove a charge or a battery from your circuit.

### 2.8 Questions to ask before each connection

1. What is the highest voltage between two points of the setup, and does P12 add conditions?
2. What current can flow if something shorts, and can the thinnest lead carry it?
3. Which point is joined to earth?
4. Can anything in the circuit push current back?
5. What happens if a sense lead or the negative lead falls off?

If you have no answer to one of them, find it with the output off. This takes less time than a new board.

## 3 Limits and specifications

### 3.1 Outputs

| Property | Channel 1 | Channel 2 | Channel 3 |
|---|---|---|---|
| Voltage | 0 to 60 V | 0 to 20 V | 5 V, fixed |
| Current | 0 to 20 A | 0 to 5 A | 3 A at most |
| Power | 400 W | 100 W | 15 W |
| Smallest step of the setting | 1 mV, 1 mA | 1 mV, 1 mA | No setting |
| Sense terminals, for up to 1 V of loss in each lead | Yes | Yes | No |
| Output capacitor | 470 µF | 220 µF | 100 µF |

Channel 2 gives 0 to 20 V and 0 to 5 A, at most 100 W; channel 3 gives a fixed 5 V and at most 3 A. PSU-01 has 3 channels, and they can work at the same time with their full power. The maximum output voltage of a single channel is 60 V, at channel 1. The maximum continuous current is 20 A, also at channel 1.

### 3.2 Voltage and current together

Channel 1 can give 60 V, and it can give 20 A, but not both. The maximum continuous power of channel 1 is 400 W. The product of voltage and current decides:

| Set voltage, channel 1 | Highest current | Power |
|---|---|---|
| 5 V | 20 A | 100 W |
| 12 V | 20 A | 240 W |
| 20 V | 20 A | 400 W |
| 24 V | 16.6 A | 400 W |
| 36 V | 11.1 A | 400 W |
| 48 V | 8.3 A | 400 W |
| 60 V | 6.6 A | 400 W |

At 48 V, for example, channel 1 gives at most 8.3 A. If you ask for more, the setting is accepted, but the channel reduces the voltage when the power limit is reached. The display then shows **LIM** in place of **CV** or **CC**. Channel 2 has no such corner, because 20 V and 5 A together are exactly its 100 W.

### 3.3 Quality of the output

| Property | Value | Condition |
|---|---|---|
| Ripple and noise | 3 mV RMS | Bandwidth 20 MHz, channel 1 or 2, resistive load |
| Change of voltage, no load to full load | 5 mV at most | Measured at the sense point |
| Dip after a load step from 50 to 100 % | 150 mV, back within 50 mV after 200 µs | Short leads, channel 1 at 20 V |
| Drift in 8 hours | ±(0.01 % + 2 mV) | After warm-up, constant load and room |

A supply of this kind contains a switching stage. If your circuit measures microvolts, the ripple may be too large. Add a filter or a linear regulator between supply and circuit, and place it at the circuit.

### 3.4 Terminals

| Terminal | Use | Limit |
|---|---|---|
| Front sockets, 4 mm, channel 1 | Tests with moderate current | 10 A |
| Rear clamps, channel 1 | Full range | 20 A |
| Front sockets, channels 2 and 3 | Full range | 5 A and 3 A |
| Green socket | Protective earth of the case | Reference only, no load current |

Front and rear terminals of channel 1 are joined inside. Never load front and rear at the same time, because the supply controls only the sum. A lead for 4 mm sockets can be thinner than its plug suggests. The current that a cable may carry is in SOP-05, chapter 4.

### 3.5 General data

| Property | Value |
|---|---|
| Supply | 120 V AC, 60 Hz, from the bench sockets |
| Maximum power consumption | 680 W, all channels at full power |
| Consumption with all outputs off | 45 W |
| Mass | 9.3 kg |
| Size | 43 cm wide, 9 cm high, 42 cm deep |
| Noise of the fan | Quiet up to 200 W of output, clearly audible above |

### 3.6 Protection data

| Protection | Range | Tolerance of the threshold | Reaction |
|---|---|---|---|
| OVP channel 1 | 1 to 66 V | ±0.1 V | Off within 50 µs |
| OVP channel 2 | 1 to 22 V | ±0.05 V | Off within 50 µs |
| OVP channel 3 | 6 V, fixed | ±0.2 V | Off within 50 µs |
| OCP, channels 1 and 2 | Equal to the current limit | As the current setting | Off after a delay of 0 to 1000 ms |
| Overtemperature | Fixed | - | All outputs off |

"Off" means that the power stage stops. The voltage then falls at the speed that the load and the bleed resistor allow. The fast reaction prevents a further rise. It cannot remove energy that has already arrived.

### 3.7 How fast an output falls

With no load, only the bleed resistor of 1 kΩ empties the output. The voltage falls to 37 % after a time of 1 kΩ multiplied by the total capacitance. After three such times 5 % are left, and after five less than 1 %.

| Capacitance in total | Time constant | Voltage after 10 s, start at 60 V |
|---|---|---|
| 470 µF, the supply alone | 0.47 s | 0 V |
| 2,400 µF | 2.4 s | 0.9 V |
| 5,000 µF | 5 s | 8.1 V |
| 10,500 µF | 10.5 s | 23 V |

The last row is the reason for the display check in section 2.3. Waiting alone would not be enough there. The same effect explains why the display follows slowly when you turn the voltage down without a load: from 12 V to 5 V, channel 1 needs about 0.4 seconds.

## 4 Setting up

### 4.1 Place and air

PSU-01 stands on the lower shelf of the power bench. Keep 20 cm free behind the rear panel of PSU-01; this is more than the general rule for bench instruments in P7, chapter 3. At full power the supply gives about 165 W of heat to the air behind it. The free space also keeps the rear clamps visible, and you should see a connection that carries 20 A.

The air enters at the front, at the left and right of the display. Do not lean a clipboard or a data sheet against it. If the electronic load works beside the supply, its hot air must not reach the front of the supply.

### 4.2 Before switching on

1. Read the calibration label and look at the display and the terminals. Brown marks or a melted edge at a socket mean that a contact was hot. Do not use this terminal, and report it.
2. Check that nothing is connected to the outputs. A circuit left from the person before you is not yours to power.
3. Look at the socket **COVER**. If a plug without a cover sits in it, remove the plug and tell the duty technician.
4. Choose leads that suit the highest current. For a setup under SOP-05, fill in F-08 now and not after the test.
5. Put the red lead to plus and the black lead to minus for each channel. With several channels, mark the leads with the channel number.

### 4.3 Switching on and self-test

1. Press the mains switch at the lower left.
2. Wait for the end of the self-test. The self-test of PSU-01 takes 12 seconds. The fan runs one time at full speed, and the relays click.
3. The display then shows all outputs off, 0 V and a limit of 0.100 A. PSU-01 always starts like this. It does not remember the values from the last use, and that is on purpose.
4. Open **System** and check the date, so that your records carry the right time.

If the self-test stops with a code, go to section 11.1. Do not connect a circuit to see if it "works anyway".

### 4.4 Warm-up

PSU-01 needs 15 minutes of warm-up from cold before its accuracy applies. The outputs may stay off during this time. You can use the supply immediately if a few millivolts do not matter, for example for a fan, a lamp or a first power-up. A warm-up with the outputs off is complete for small loads. If you will measure at 10 A or more, load the channel with this current for the last five minutes, because the current sensor warms itself.

### 4.5 Leads and their loss

Each lead has a resistance, and the current makes a voltage in it. Two examples show the size:

| Leads | Resistance of both leads | Loss at 1 A | Loss at 10 A |
|---|---|---|---|
| Two bench leads with 4 mm plugs, 1 m | 40 mΩ | 40 mV | 400 mV |
| Two thick leads with clamps, 1 m | 8 mΩ | 8 mV | 80 mV |

At 5 V and 10 A, the first pair takes 8 % of the voltage before the circuit gets anything, and it turns 4 W into heat. Use thicker leads first and the sense function second. Section 6.6 shows how sense works. Twist the plus and the minus lead of one channel together. It halves the disturbance that the leads send out and makes load steps cleaner.

### 4.6 Two instruments at one bench

The power bench has one supply circuit; P12, chapter 8 describes it. PSU-01 and ELD-01 may run together at full power. A soldering station, a heat gun or a second large supply on the same circuit can be too much. Add up the consumption on the rating plates before you plug in a third large device.

### 4.7 A setup that you can check at a glance

A clear layout is a protection by itself. Put the supply at the left, the circuit in the middle and the measuring instruments at the right. Lead the power wires along the back of the bench and the measuring wires along the front. Write set voltage, limit and OVP on a card in front of the circuit. When another member looks at your bench, the card and the display must agree.

## 5 Controls and basic operation

### 5.1 Front panel

| Element | Function |
|---|---|
| Three number fields | Measured voltage, current and power of each channel |
| Small line below | Set voltage, limit, OVP |
| State field | **OFF**, **CV**, **CC**, **LIM**, or a code |
| **V-set**, **I-limit** | Open the entry for the chosen channel |
| Large knob | Changes the digit at the cursor; press it to confirm |
| **Output** 1, 2, 3 | Switches one channel; green light when on |
| **Group** | Switches all channels with their planned delays |
| **All off** | Switches all channels off at once, without delays |
| **Lock** | Blocks knob and numbers; **All off** still works |

The colour of the state field deserves your attention. **CV** is green and **CC** is amber. If you expected green and see amber, the circuit takes the full limit. Switch off first and think after that.

### 5.2 Basic order

Use this order each time.

1. Output off, circuit not connected.
2. Set the voltage, then the current limit, then OVP by section 6.4.
3. Test the limit, as section 5.3 describes.
4. Output off again. Connect minus first, then plus, then sense if you use it.
5. Compare the set values with your card one more time.
6. Switch the output on and look at the state field and the current for the first five seconds.
7. At the end: output off, wait as section 2.3 describes, disconnect plus first.

Never plug a circuit in while the output is on. The output capacitor of channel 1 is charged to the full voltage at that moment. It gives its energy without any respect for the current limit, since the limit works behind the capacitor and not in front of it.

### 5.3 Setting the current limit before you connect

The limit is the best protection that this instrument offers, and it only works if it is set before the circuit is connected.

1. Estimate the normal current. The data sheet, the power of the parts or a similar board gives a first number.
2. Set the voltage that you need.
3. Press **I-limit** and enter 1.2 to 1.5 times the expected current. For a first power-up, use much less; see section 8.1.
4. To prove the setting, keep the circuit away and join plus and minus of the channel with a short thick lead while the output is off.
5. Switch the output on. The state must be **CC**, the voltage nearly zero, and the current equal to your limit.
6. Switch off and remove the short lead.

Steps 4 to 6 take twenty seconds. Test the limit with a short lead only below 10 A, at the front sockets. From this value on, trust the entry and read the small line on the display twice.

A limit that is too tight has its own danger. A processor board that needs 2 A for a few milliseconds starts, runs into the limit, loses its voltage and starts again. This looks like a fault of the board. If the state field flickers between green and amber, raise the limit in small steps, up to the value that the thinnest part can carry.

### 5.4 Changing a value during a test

You may turn the voltage while the output is on. Set the cursor to a small digit first. With the cursor at the tens, one click changes 12 V to 22 V. The option **Confirm** in the menu makes each change wait for a press on the knob. It is a good habit for every board that cannot be replaced.

Use **Lock** when the values are right.

### 5.5 Switching several channels

**Output 1**, **2** and **3** switch single channels. **Group** follows the delays of section 6.7. A channel that you do not need should be left out of the group and set to 0 V, so that a wrong plug does no harm. Channel 3 cannot be set to 0 V. Keep its sockets empty or covered if you do not use it.

### 5.6 Switching the instrument off

1. Press **All off**, wait, and read the display.
2. Disconnect the circuit.
3. After an output of more than 200 W, let the rear fan run for 3 minutes before you use the mains switch. The heat sink would otherwise pass its heat to the parts around it.
4. Press the mains switch and hang the leads on the rack.

SOP-01, chapter 5 has the general steps for the bench. If somebody else continues directly, show the person the card and the state of the outputs, and still switch the outputs off for the change.

## 6 Operating functions

### 6.1 Constant voltage

In CV, the supply compares the output with the set value many thousand times in a second and corrects it. The current follows from the circuit. This is the usual state for a board, a relay or a motor.

The border between CV and CC is a resistance: set voltage divided by limit. With 12 V and 2 A it is 6 Ω. A circuit above 6 Ω gets 12 V. A circuit below 6 Ω gets 2 A and a lower voltage. With this small calculation you can say in advance which state you will see.

### 6.2 Constant current

Use CC on purpose for light-emitting diodes, coils, heaters, electroplating and the search for a short circuit. The set voltage is then the upper limit. Choose it a little above the voltage that the load needs, so that an open contact cannot raise the output to 60 V.

Two properties surprise new users. First, the capacitor at the output is charged to the full set voltage while nothing is connected. A diode that you plug in then gets a pulse. Connect with the output off. Second, CC is slower than CV. If a short circuit appears suddenly, the first current pulse comes from the output capacitor, and only the wires limit it.

### 6.3 Power limit

Channel 1 reduces its voltage if the product goes above the limit in section 3.2. The state **LIM** is no fault. It tells you that your plan does not fit into the corner. The usual case is a converter that needs more current when its voltage falls: the supply reduces the voltage, the converter asks for more current, and both slide down. Reduce the load, or raise the voltage if the converter permits it.

### 6.4 Overvoltage protection

OVP watches the terminals and works independently of the set voltage. It protects against the wrong turn of the knob, a wrong command of a program, a lost sense lead and a source that pushes back.

Set it like this:

1. Find the highest voltage that the circuit survives, not the one that it needs.
2. Set OVP below the highest voltage that the circuit survives and at least 10 % above the set voltage. Below 5 V, use at least 0.5 V above it.
3. If the two demands do not fit together, use channel 2. Its threshold is more exact, and 0.2 V of distance is enough there.
4. With sense, add the loss in both leads, because OVP sees the terminals and not the circuit.
5. For the charge of a cell, these distances are too large. Use channel 2 and the threshold that P10, chapter 6 asks for.

After OVP has acted, the channel shows P-05 and stays off until you confirm. OVP is not a voltage setting. If you use it as one, it will switch off at every load step.

### 6.5 Overcurrent protection

The current limit keeps a fault going at a limited current. That is useful for a search and bad for a board with a short, because it goes on heating. OCP ends it: if the channel stays in CC for longer than the delay, the output goes off with P-06.

| Situation | OCP | Delay |
|---|---|---|
| Board with known, steady current | On | 20 ms, the value at the start |
| Device with a large input capacitor | On | Longer than the charging time; see section 8.4 |
| Light-emitting diodes, coils, heaters in CC | Off | CC is the wanted state here |
| Search for a short with a small current | Off | The current must flow |
| Motor | On | 500 to 1000 ms, for the start |

A setup with several rails should use **OCP group**. Then one tripped channel takes the others with it. A processor that loses its core voltage but keeps its input voltage may suffer more from this than from the short.

### 6.6 Remote sense

With sense, the supply measures at the circuit and raises the voltage at the terminals by the loss in the leads. The sense function corrects up to 1 V in each load lead. The voltage at the terminals counts for the limits: 58 V at the circuit with 1 V in each lead uses the full 60 V.

1. Output off. Connect the two load leads as usual.
2. Connect **S+** to the plus point and **S-** to the minus point of the circuit. Use a thin twisted pair. It carries almost no current.
3. Press **Sense** for this channel. The letter **S** appears beside the voltage.
4. Add the expected loss to OVP.
5. Switch on, and measure at the circuit one time with an independent instrument.

> **Warning:** Fasten the sense leads mechanically before you switch the output of PSU-01 on, and never change them while it is on. A sense lead that falls off makes the supply raise its voltage. P-11 switches the output off, but only after the voltage has gone up by about 1 V.

Do not close the loop through a switch, a fuse or a connector that can open. The sense point must be behind a part only if you want its loss to be corrected and the part cannot open. With leads of more than 3 m, a capacitor of 100 µF at the circuit keeps the control steady. If the state field flickers, the control is swinging; shorten or twist the leads.

### 6.7 Order of the channels

Many boards need their voltages in a fixed order. **Group** starts a clock, and each channel has an on delay and an off delay from 0 to 10,000 ms in steps of 1 ms.

| Setting | Meaning |
|---|---|
| On delay | Time from **Group** to the start of this channel |
| Off delay | Time from **Group** off to the stop of this channel |
| Ramp | Speed of the rise, 1 to 1000 V for each second |
| Condition | Optional: the channel starts only if another one is in CV |

The condition is safer than the time alone. If the core voltage fails to come up, the second rail then stays off. The accuracy of the delays is ±0.5 ms. For faster orders, use a sequencer chip on the board.

The off order has a weakness. The supply only stops the channel. The voltage falls with the load, so a rail with a light load can stay up longer than one that was stopped after it. Look at the real curves with OSC-01 before you trust an off order. **All off** ignores the delays.

### 6.8 Ramps

A slow rise reduces the charging current of capacitors. This current is capacitance multiplied by speed. For 4,700 µF and 100 V for each second it is 0.47 A, and for 1000 V for each second 4.7 A. A slow ramp is not always kinder. Some converters start badly if the input stays long in the middle between off and on. If a board starts well with a switch and badly with the ramp, choose a faster one.

Ramps apply to a rise only. On the way down, section 3.7 applies.

### 6.9 Lists

A list runs up to 100 steps in one channel, each with a voltage, a limit and a time from 10 ms to 1000 s. Use lists for a supply that dips, for a slow search of the lowest working voltage, and for a repeated start.

1. Write the steps on paper with the total time.
2. Choose **List**, then the channel, and enter the steps.
3. Set OVP and the limit for the highest step before you run it.
4. Run the list one time with an ordinary resistor and watch the output with OSC-01.
5. Connect the circuit and run it again.

At its end, a list holds the last step or switches the output off. Choose **Off** unless you have a reason. Short dips under 5 ms cannot be made with a list.

### 6.10 Series connection of channels 1 and 2

The mode **Series** joins minus of channel 1 with plus of channel 2 inside the instrument. The output lies between plus of channel 1 and minus of channel 2. The series output reaches up to 80 V, with 5 A at most, because the same current flows through channel 2.

1. Read section 2.4 and P12, chapter 6.
2. With the circuit disconnected, plug the contact of the cover into **COVER** and choose **Series**.
3. Test the interlock at 10 V or less, as P12, chapter 6 describes.
4. Output off. Connect the circuit under the cover, and close the cover.
5. Enter the total voltage, then the limit and OVP for the sum. The supply uses channel 1 up to 60 V first and adds channel 2 above this.
6. Switch on. If the cover opens, both channels go off within 100 ms and the display shows P-08.

The mode accepts no output without a closed contact, even at a low voltage. The interlock switches the source off, but capacitors under the cover need their time. Wait and measure as section 2.3 and P12, chapter 7 describe before you put a hand inside.

### 6.11 Positive and negative voltage at the same time

An amplifier often needs, for example, +15 V and -15 V. Join minus of channel 1 with plus of channel 2 by an external lead, and use this point as 0 V. The output at plus of channel 1 is then +15 V, and minus of channel 2 is -15 V.

The voltage between the outer terminals is 30 V here. By section 2.4, the possible 80 V count and not these 30 V. Such a circuit therefore runs only under the interlocked cover, with its contact in **COVER**, and P12, chapters 5 and 6 apply in full. Test the interlock before, as in section 6.10. A plugged contact acts on all channels in every mode. Switch both channels with **Group** and no delay, because many amplifiers dislike a single rail.

### 6.12 What the instrument cannot do

- PSU-01 cannot join channels in parallel for more current. Two regulated outputs would fight, and one would push into the other. For more than 20 A there is no supply at this bench.
- It cannot take power. A motor that brakes raises the output until OVP acts. Add a diode and a resistor, or ask for advice.
- It is not a precise source for microamperes. SMU-01 is made for them.

## 7 Accuracy and calibration

### 7.1 Error of the voltage

The error of the set and of the shown voltage is ±(0.05 % + 10 mV) for channels 1 and 2. The first part depends on the value and the second does not. The voltage error of channel 3 is ±2 %.

| Set voltage | Error | In percent |
|---|---|---|
| 1 V | ±10.5 mV | 1.05 % |
| 3.3 V | ±11.7 mV | 0.35 % |
| 5 V | ±12.5 mV | 0.25 % |
| 12 V | ±16 mV | 0.13 % |
| 48 V | ±34 mV | 0.07 % |

At low voltages the fixed part rules. For a test at 1 V with a tolerance of 1 %, PSU-01 is a source and not a proof. Measure at the circuit with DMM-01.

### 7.2 Error of the current

| Channel | Error | At 100 mA | At 2 A | At the highest current |
|---|---|---|---|---|
| Current of channel 1 | ±(0.1 % + 10 mA) | ±10.1 mA | ±12 mA | ±30 mA at 20 A |
| Current of channel 2 | ±(0.1 % + 3 mA) | ±3.1 mA | ±5 mA | ±8 mA at 5 A |

These values hold for the limit and for the shown current. For small currents, use channel 2. Below about 20 mA, the display is only a hint. A device in sleep mode that takes 40 µA cannot be told from an open lead. MAN-DMM-01, chapter 8 shows how to measure such a supply current.

### 7.3 Conditions

PSU-01 reaches its full accuracy at an ambient temperature of 5 to 40 °C, after the warm-up, with the sense function on or at the terminals without load leads. The wide range means that no correction for the room is needed. It does not mean that the air behind the instrument may be hot; the sensor for the current sits near the heat sink.

### 7.4 Calibration interval

PSU-01 is calibrated every 24 months. This interval is longer than the general one in P9, chapter 3, since the drift of the supply is small compared with its stated error. The label sits beside the mains switch. P9, chapter 2 explains what its colours mean for your work, and P9, chapter 7 what happens if a calibration finds a deviation.

### 7.5 A check in three minutes

1. After the warm-up, set channel 1 to 10 V with a limit of 0.5 A, no load.
2. Measure at the terminals with DMM-01. The reading must lie between 9.985 and 10.015 V.
3. Set 50 V. The reading must lie between 49.965 and 50.035 V.
4. Repeat with channel 2 at 10 V.
5. Write the values and the date into F-09 if you want them to count as a check in the sense of P9, chapter 5.

A deviation in only one channel points to the supply. The same deviation in both channels points to the measurement. Report a value that misses these borders after a second try.

### 7.6 Two powers and one efficiency

The display multiplies voltage and current for you. The error of the power is about the sum of both errors in percent. Example: channel 1 at 12 V and 2 A shows 24.0 W. The voltage has 0.13 % and the current 0.6 %, so the power is right to about 0.73 %, or 0.18 W.

If you calculate an efficiency from two such powers, the errors add again. An efficiency of 90 % is then known to about ±1.3 points, if both powers have this quality.

## 8 Worked examples

### 8.1 First power-up of a new board

**Task.** A control board for 12 V comes back from assembly. The designer expects 280 mA. The board exists only one time.

**Before the supply is connected.** Look at the board with a lens: turned diodes, bridges of solder, missing parts. Measure the resistance between the input and ground with DMM-01. Here, it rises slowly to 3.8 kΩ, which fits an input with a capacitor. A steady value of a few ohms would have ended the test here.

**Setting.** Channel 2, 12 V, OVP 13.2 V, OCP on. The first limit is 50 mA.

1. Set the voltage to 1 V and connect the board with the output off.
2. Switch on. The current must stay near zero, since no chip works at 1 V. It shows 0.002 A.
3. Raise the voltage in steps: 2, 3, 5 V. At 5 V, the current is 0.021 A.
4. Switch off. Set the limit to 400 mA and the voltage to 12 V. The large step is safe now, because the short at the input is excluded.
5. Switch on and read the current after 1, 10 and 60 seconds.

**Result of a sample run.** 0.31 A after one second, 0.284 A after ten and 0.284 A after sixty. The state field stays green.

**How to read it.** The first value contains the start of the processor. The steady value lies 1.4 % above the estimate, which is a good sign. A current that creeps up from second to second would show a part that gets hot. In that case, switch off and look with the thermal camera at a low current.

**Keep.** Note the three currents on the test sheet of the board. The next board of the same series then has a reference, and a difference of more than 10 % is worth a look.

### 8.2 Two rails in the right order

**Task.** A logic chip needs 1.2 V for its core and 3.3 V for its pins. The core must be there first, and the pins may follow after at least 2 ms.

**Plan.** Channel 2 gives the core voltage, because its OVP is more exact. Channel 1 gives 3.3 V.

| Setting | Channel 2, core | Channel 1, pins |
|---|---|---|
| Voltage | 1.2 V | 3.3 V |
| Limit | 1.5 A | 0.8 A |
| OVP | 1.4 V | 3.8 V |
| On delay | 0 ms | 5 ms |
| Ramp | 1000 V/s | 1000 V/s |
| Condition | None | Channel 2 in CV |
| OCP group | On | On |

The ramps need 1.2 ms and 3.3 ms. The core is thus complete at 1.2 ms, the pins start at 5 ms and are complete at 8.3 ms.

1. Run the group without the board and look at both outputs with OSC-01.
2. Connect the board with all outputs off, and repeat the record.
3. Record the way down as well.

**Result of a sample run.** On the way up, the record shows 1.3 ms and 8.4 ms, as planned. On the way down with equal off delays, the core falls within 2 ms, but the pins need 38 ms, because the pin supply has large capacitors and little load. For 36 ms, the chip has pins without a core.

**Correction.** Channel 1 stops first, and channel 2 follows with an off delay of 60 ms. The record then shows that the pins are at zero before the core falls. Save the setup under a name with the word "rails", since a wrong recall would be expensive here.

### 8.3 A device at the end of a long cable

**Task.** A drive at 12 V takes up to 6 A. The cable between supply and drive is 4 m long. The drive reports low voltage.

**Measure the cable first.** Join the two leads at the far end. Set channel 1 to a limit of 5 A and a voltage of 2 V. The supply goes to CC and shows 0.35 V at the terminals. The resistance of both leads is 0.35 / 5 = 70 mΩ, or 35 mΩ for each lead.

**Calculate.** At 6 A, each lead takes 0.21 V. The drive gets 12 - 0.42 = 11.58 V. The cable turns 6 x 0.42 = 2.5 W into heat along its length, which is harmless here.

**Decide.** Sense can correct up to 1 V for each lead, and 0.21 V is far below this. OVP was at 13.2 V. The terminals will be at 12.42 V, so section 6.4 asks for 0.42 V more. Set OVP to 13.7 V, which the drive also tolerates.

1. Output off. Lay a twisted pair for sense along the cable, and fasten it at the clamps of the drive.
2. Switch sense on and add a capacitor of 100 µF at the drive, with the right polarity.
3. Switch on and load the drive in steps of 2 A.

| Current | At the terminals | At the drive, with sense | At the drive, without sense |
|---|---|---|---|
| 0 A | 12.00 V | 12.00 V | 12.00 V |
| 2 A | 12.14 V | 12.00 V | 11.86 V |
| 4 A | 12.28 V | 12.00 V | 11.72 V |
| 6 A | 12.42 V | 12.00 V | 11.58 V |

**What it does not solve.** The sense function corrects the steady value. When the drive starts, the current jumps within microseconds, and the 4 m of cable hold it back. The dip at the drive becomes smaller with a capacitor there and not with sense.

**Limit of the method.** At 20 A the same cable would take 0.7 V in each lead. The correction would still work, but the cable would turn 28 W into heat. At such a current, SOP-05, chapter 4 also limits the length and asks for a thicker cable.

### 8.4 The device that trips OCP at each start

**Task.** An industrial module for 24 V takes 15 W. Channel 1 is set to 24 V, 1 A, OCP with 20 ms. The output goes off with P-06 each time, although 15 W are only 0.63 A.

**Calculate.** The module has 2,200 µF at its input and starts to work at 18 V.

1. Up to 18 V, the full 1 A charges the capacitor. The time is 2,200 µF x 18 V / 1 A = 40 ms.
2. Above 18 V, the module takes its 15 W, which is 0.83 A at 18 V. Only 0.17 A are left for the capacitor. This part takes about 50 ms.
3. The sum is about 90 ms in CC. The delay of 20 ms is much too short.

**Solution.** Set the delay to 200 ms. The limit stays at 1 A. A real short would then get 1 A for 200 ms, which the module and the leads can bear.

**Result of a sample run.** The voltage reaches 24 V after 91 ms and the state changes to CV. The module runs with 0.63 A.

**The trap.** With a limit of 0.8 A, the module would never start. At 18 V it wants 0.83 A, which is more than the supply gives, so the voltage falls, the module stops, and the game begins again. You would hear a soft clicking. More delay does not help in this case. Only a higher limit does.

### 8.5 Eight light-emitting diodes in series

**Task.** A string of eight white diodes should run at 350 mA. The data sheet gives 2.9 to 3.3 V for each diode.

**Setting.** The voltage of the string lies between 23.2 and 26.4 V, too much for channel 2. Use channel 1 with a limit of 0.350 A, a voltage of 28 V and OVP at 31 V. Switch OCP off, because CC is the wanted state.

1. Connect the string with the output off. Check the direction of the diodes.
2. Switch on. The state must be **CC**. Do not look straight into the diodes.
3. Read the voltage after one minute and after ten.

**Result of a sample run.** The voltage is 24.3 V at the start and 23.6 V after ten minutes. The power falls from 8.5 to 8.3 W, and the light stays nearly equal.

**What the fall tells you.** Each diode lost 0.7 V / 8 = 88 mV. White diodes lose about 2 mV for each degree, so the inside has become about 44 °C warmer. With a room at 23 °C, that is a crystal at about 67 °C. A board without a heat sink would show more.

**Why the string must not be plugged in under voltage.** With an open output, the capacitor is at 28 V. The string needs only 24.3 V. The capacitor of 470 µF would push the surplus of 3.7 V through the diodes at once, with a current that only the wires limit.

### 8.6 A converter at 72 V

**Task.** A converter for 36 to 75 V must be tested at 72 V with an output of 12 V and 4.5 A.

**Conditions.** 72 V need the mode **Series**, and P12, chapter 6 requires the interlocked cover. P12, chapter 5 also asks for the plan F-12 with the signature of the safety coordinator and for a second person, and P6, chapter 3 names the level. The test needs no hand inside while it runs. All values are read without opening the cover: the input from the display of PSU-01, the output with ELD-01 and leads that go through its cable port.

1. Place the converter under the cover, and connect input, output and two sensors for its temperature with everything off.
2. Close the cover and plug its contact in.
3. Set **Series**, 10 V, limit 1.2 A, OVP 74 V. This OVP is nearer than section 6.4 advises, because the converter must never see more than 75 V.
4. Switch on at 10 V and test the interlock, with the converter still without load: open the cover slowly. The output must go off, and the display must show P-08. Close it, confirm, and go on only if this worked.
5. Set 40 V, switch on, then go to 72 V. Load the output in steps.

**Result of a sample run.** Input 72.0 V and 0.83 A, which is 59.8 W. Output 11.98 V and 4.50 A, which is 53.9 W. The efficiency is 53.9 / 59.8 = 90 %.

**Error.** In this mode channel 1 gives 60 V and channel 2 the other 12 V, and their errors add: 40 mV + 16 mV = 56 mV, or 0.08 %. The current of 0.83 A is known to ±10.8 mA, or 1.3 %.

**End.** Load off, output off, wait, and read the display. Then follow P12, chapter 7 before you open the cover, because the converter has its own capacitors at 72 V.

### 8.7 The lowest input voltage of a regulator

**Task.** A regulator gives 5 V at 0.5 A. At which input voltage does the output fail?

**List.** Channel 2 goes from 9.0 V down to 5.0 V in steps of 0.1 V, 500 ms each. These are 41 steps and 20.5 seconds.

1. Set the limit to 0.8 A and OVP to 10 V.
2. Load the regulator with 10 Ω. The resistor turns 2.5 W into heat, so use one for 5 W or more.
3. Record the output with DMM-01, ten readings for each second.
4. Run the list, and put both curves over each other.

| Input | Output |
|---|---|
| 9.0 V | 5.012 V |
| 7.0 V | 5.011 V |
| 6.4 V | 5.009 V |
| 6.2 V | 4.986 V |
| 6.1 V | 4.897 V |
| 6.0 V | 4.799 V |

**How to read it.** Below 6.2 V, the output follows the input with a distance of 1.2 V. The regulator is fully open there. If 4.9 V is the lowest permitted output, the input must stay at 6.2 V or more. The step of the list and the error of 13 mV from the supply make the result good to about 0.1 V.

**Improve.** A second run with a warm regulator gave 6.3 V. Report the higher one, and say at which temperature you measured. For a battery device, repeat it with the largest current and not only with the usual one.

### 8.8 Finding out why a fuse on a board opens

**Task.** A small board has a fuse of 500 mA that opens now and then. The current on the display is 0.18 A, and only sometimes does the number flicker.

**Idea.** The display shows the mean over 100 ms. A short pulse cannot be read there, but the current limit can catch it.

1. Set the normal voltage of 5 V at channel 2, OVP 5.5 V, OCP on with a delay of 0 ms.
2. Start with a limit of 4.0 A. The leads and the board can carry this for a moment.
3. Lower the limit in steps of 0.5 A, each time with a new start and two minutes of normal work.

**Result of a sample run.** With 3.0 A, the board runs. With 2.5 A, OCP acts within a minute. At least one pulse therefore lies above 2.5 A. The output capacitor of the supply hides very short pulses, so a higher and shorter peak is still possible.

**Next step.** The size and the length of the pulse need another tool: a small resistor in the lead and OSC-01. The record shows 2.6 A for 40 ms when a small motor on the board starts. The fuse sees five times its rated current at each start and gets older with each one. PSU-01 found the direction, and the oscilloscope found the reason.

## 9 Data, remote control and firmware

### 9.1 Recording

PSU-01 can write voltage, current and state of each channel into a record. Choose the interval under **Record**: 0.1 s to 60 s. A record is a CSV file with one line for each reading. At the shortest interval it grows by about 60 kB for each minute. The value in each line is the mean over the interval, and the record also marks the moments when a channel changed between CV and CC.

### 9.2 Storage and setups

| Item | Value |
|---|---|
| Internal storage | 64 MB, for records and lists |
| Setup memories | 10, each with all three channels |
| File kinds | CSV for records, SET for setups, LST for lists |

The storage is small, and a full storage stops a running record without stopping the output. Look at the free space before a long run. A setup holds voltage, limit, OVP, OCP, delays and sense. After a recall, all outputs are off. Read the values before you switch on, because a setup with the right name can have been overwritten by somebody else. Keep your own copy in your project folder.

### 9.3 Moving files

Use **Send** to write into the project folder on the lab share, or the USB socket at the front. P8, chapter 4 has the rules for the stick, P8, chapter 3 those for file names. P8, chapter 5 says when files on the instrument are deleted.

### 9.4 Remote control

A program reaches the supply over the network. The remote control socket port of PSU-01 is 5050. Commands are lines of text, and each ends with a line feed.

| Command | Effect |
|---|---|
| `ID?` | Name and firmware version |
| `CH1:VOLT 12.000` | Sets the voltage of channel 1 |
| `CH1:LIMIT 0.500` | Sets the current limit |
| `CH1:OVP 13.200` | Sets the overvoltage threshold |
| `CH1:OUT ON` | Switches the output on |
| `CH1:MEAS?` | Gives voltage, current and state |
| `ALL:OFF` | Switches all outputs off |
| `ERR?` | Reads the oldest code from the list |
| `GUARD 10` | Outputs go off if no command arrives for 10 s |

Four habits make a program safe:

1. Send limit and OVP first, then the voltage, then the output.
2. Read each setting back before you switch on.
3. Use `GUARD`. If the computer stops, the outputs go off and not on.
4. Send `ALL:OFF` in the part of the program that runs after an error.

The keys at the front stay active during remote control, and **All off** always wins. Series mode can be set from a program, but it needs the closed cover just the same. A program does not replace a person at the bench; P5, chapter 5 says how long a running measurement may be alone, and SOP-05, chapter 5 has the stricter rule for a high-current setup.

### 9.5 Firmware

The approved firmware version of PSU-01 is 2.2.0, shown under **System**. If the display shows another number, tell the duty technician before you use lists or delays, because their timing can differ. SOP-08, chapter 2 says who may change the firmware. Members do not install files that they find elsewhere, not even if a message on the display offers it.

## 10 Care and maintenance

### 10.1 After use

Put the instrument back into a harmless state: outputs off, no lead in the sockets, cover plug removed, own setups copied. Look at the plugs of your leads. A brown or loose plug gets hot at the next member's bench. Put it into the box for defective leads, and see P10, chapter 3 for a replacement.

### 10.2 Cleaning

P7, chapter 4 applies to the case and the display. Pull the mains plug before you clean. Dust in the front grille is a frequent reason for code P-02. Members may remove it from the front side with a dry brush. Do not blow into the grille; the dust would go to the power stage.

### 10.3 Sockets and clamps

The 4 mm sockets wear out. A good plug sits firmly and does not turn by itself. If a plug can be pulled out with two fingers and no effort, report the socket.

The rear clamps need a look before each use above 10 A:

1. Outputs off, waited, display below 1 V.
2. The wire ends in a lug or a ferrule, as SOP-05, chapter 4 asks, and no strand stands out beside it.
3. The insulation reaches to the lug or the ferrule.
4. The wire does not move when you pull it by hand.
5. The plastic cover is in place again.

Bolts and cable lugs of a high-current setup are checked by SOP-05, chapter 4.

### 10.4 Mains fuse

The mains fuse of PSU-01 is T 8 A, in the holder beside the mains inlet. P10, chapter 5 says who replaces it. A fuse that has opened is a message: in a supply of this size, it nearly always means a fault inside. A second fuse would only repeat the fault. A member therefore reports it and does not look for a spare.

The board of the supply has further fuses that are not for members. The case stays closed.

### 10.5 Moving the supply

With 9.3 kg, the supply is too heavy for one person under P5, chapter 6. It normally stays at its bench. The same chapter says who may move it.

### 10.6 What members notice first

Report these signs in time, even if your test was good:

- The fan runs at full speed although the output is small.
- The display shows more than 20 mV with the output off and nothing connected, one minute after switching off.
- A relay clicks without a command.
- The state changes to **CC** far below the limit.

Write the setting, the load and the time into the note. "Supply is strange" helps nobody. "Channel 1, 12 V, limit 5 A, goes to CC at 3.1 A" leads the duty technician to the current sensor at once.

## 11 Messages and troubleshooting

### 11.1 Codes

| Code | Meaning | First action |
|---|---|---|
| P-02 | Overtemperature: all outputs are off | Leave the instrument on so that the fan can cool it; free the grille and the space behind; try again after 10 minutes with less power |
| P-05 | Overvoltage protection has acted | See section 11.2 |
| P-06 | Overcurrent protection has acted: the channel was in CC for longer than the delay | Disconnect the circuit, then look for the short or for the charging current of section 8.4 |
| P-08 | The contact of the cover is open, in the mode Series or with a contact plugged into **COVER** | Close the cover; do not bridge the contact |
| P-11 | Sense lead open or crossed | Output off; check both sense leads and their polarity |

A code stays on the display until you press **Confirm**. The output does not come back by itself. Write the code down first, since **Confirm** also removes it from the display.

### 11.2 After P-05

Three different stories end in the same code. Find yours:

1. **Threshold too near.** The set voltage plus the loss with sense, or a load step, reached OVP. Compare the numbers. Correct them by section 6.4.
2. **Something pushes back.** A motor, a coil or a battery raised the output. The code appears at the moment when the load is switched off or slows down.
3. **The supply itself gave too much.** The code appears without a load, at a voltage far below OVP. This is a fault. Do not connect any circuit, and report it by P7, chapter 5.

To separate them, disconnect the circuit and switch on with the same setting. If the code comes again, it is case 1 or 3. Raise OVP by 1 V with nothing connected and measure the real voltage with DMM-01.

### 11.3 The output does not do what you expect

| What you see | Likely reason | Help |
|---|---|---|
| Voltage below the set value, state **CC** | The circuit takes the full limit | Short circuit, or limit too low |
| Voltage below the set value, state **LIM** | Power limit of channel 1 | Compare with section 3.2 |
| Right voltage on the display, too low at the board | Loss in the leads | Thicker leads or sense |
| Voltage stays up after **Output off** | Large capacitor, or another source in the circuit | Wait; look for the second source |
| Output cannot be switched on | A code is open, or **Lock** is active | Confirm the code; hold **Lock** for two seconds |
| Current shown with nothing connected, up to 10 mA | Within the stated error | None |
| State flickers between **CV** and **CC** | Pulses of current near the limit | Raise the limit a little, or add a capacitor at the circuit |
| State flickers with long sense leads | Control is swinging | Twist and shorten the leads; 100 µF at the circuit |

### 11.4 Noise and disturbance

If a sensitive circuit shows a disturbance that disappears with a battery, the supply or the wiring is involved. Try these steps one by one and note the effect of each:

1. Twist the leads and move them away from the leads of other channels.
2. Join the 0 V point of the circuit with the green earth socket, if no other point is earthed.
3. Change to the other channel. If the frequency of the disturbance changes, the switching stage of the supply is the source.
4. Add a filter near the circuit: a coil of 10 µH in the plus lead and 100 µF behind it. The coil must carry the full current.
5. Look at the circuit with a short reference lead at the oscilloscope. A long one picks up the disturbance itself.

If all channels show a slow wave of 60 Hz, two points of the setup are earthed. Find the second one. Do not remove a protective earth to break the loop.

### 11.5 Problems with groups, lists and records

| What you see | Likely reason | Help |
|---|---|---|
| One channel stays off after **Group** | Its condition is not met: the other channel is in CC | Look at the state of the other channel |
| Delays look right, the order at the board is wrong | Different capacitors and loads | Record the real curves; add delay |
| A list ends too early | OCP or OVP has acted within a step | Read the code; set the limit for the highest step |
| Voltage falls more slowly than the list asks | Only the bleed resistor discharges the output | Add a load resistor |
| A record has gaps | Storage full, or the interval was changed | Free the storage; start a new record |
| The program gets no answer | Wrong port, or a missing line feed | Section 9.4 |

### 11.6 When the bench loses its supply

If the bench goes dark, first bring your circuit into a safe state: all switches of your setup off, nobody touches the wires. The supply starts again with its outputs off when the mains comes back, so your board does not start by surprise. A reset of the bench breaker follows P12, chapter 8, and for a high-current setup the stricter rule in SOP-05, chapter 7.

### 11.7 When to stop and report

Stop your work and report the instrument as P7, chapter 5 describes in these cases:

- The self-test fails two times.
- P-02 comes back after the cooling time although the air can flow.
- The check in section 7.5 fails.
- An output gives a voltage while its state is **OFF** and nothing is connected.
- A socket is loose, burnt or cracked.
- An output stays on although the contact in **COVER** is open. This is a serious fault. Pull the mains plug and tell the duty technician at once.

## 12 Quick reference

### 12.1 On one card

1. Nothing connected, outputs off.
2. Voltage, limit, OVP. Test the limit with a short lead.
3. Output off, connect minus, plus, sense.
4. Compare display and card.
5. On. Watch the state and the current for five seconds.
6. Off. Wait as section 2.3 describes. Read the display. Disconnect.

### 12.2 Where to find a number

| Question | Section |
|---|---|
| How much current at my voltage? | 3.2 |
| Which terminal for my current? | 3.4 |
| Which OVP? | 6.4 |
| How large is the error? | 7.1 and 7.2 |
| Which lead for how many amperes? | SOP-05, chapter 4 |
| Which conditions above the live-work limit? | P12, chapters 5 and 6 |

### 12.3 Mistakes that members report most often

- The limit of the last test was still in the head, but not in the instrument.
- The board was plugged in with the output on.
- OVP was left at 66 V, so it protected nothing.
- Sense was switched on and the leads were forgotten in the drawer.
- Plus and minus were right at the supply and crossed at the adapter.
- The voltage was judged at the display and not at the board.
