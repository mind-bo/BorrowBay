# SOP-04 Care of RF connectors

Version 2, effective 2026-11-16. This procedure applies to the RF connectors, adapters and cables used with SPA-01, VNA-01 and SIG-01. The duty technician owns it. It replaces version 1; the values for inspection, drying, torque and adapter life have changed.

## 1 Purpose and scope

### 1.1 What this procedure protects

An RF connector is a precision part that looks like a screw. The gap between two centre contacts is a few hundredths of a millimetre wide. A grain of metal dust, a pin that is slightly too long or a nut that is a little too loose changes the result, and none of this shows as an error code.

The damage also travels. A bad connector hurts each connector that it meets, and each of those hurts the next one. The steps below take about three minutes for each session and stop this chain.

### 1.2 When to use it

Use this procedure in these cases:

- before you make the first connection of a session at bench 4 or bench 5;
- each time you connect a part, cable or adapter that comes from another bench or from your own project;
- when a trace jumps, drifts or shows waves that you cannot explain;
- after a connector has fallen, or after a connection was forced.

BNC connectors at OSC-01 are not in the scope. They work at lower frequencies and have no nut.

### 1.3 Who may do what

| Task | Who |
|---|---|
| Inspect, clean, connect and tighten | Each member who may use the instrument |
| Decide that an adapter or a cable goes out of use | Duty technician |
| Measure the length of a centre pin with the gauge | Calibration coordinator |
| Any repair of a connector fixed to an instrument | Nobody in the lab; the duty technician arranges it |

If you use an RF instrument for the first time, ask the duty technician for the introduction to this procedure. It takes about 20 minutes with practice parts that are already worn. You clean, inspect and tighten one connection of each type. The levels in P6, chapter 3 and in the manual of the instrument apply in addition.

### 1.4 What you need

The connector box stands between benches 4 and 5. It serves both.

| Item | Use |
|---|---|
| Magnifier with lamp | Inspection |
| Isopropyl alcohol, small bottle with a pump | Cleaning |
| Lint-free swabs, two sizes | Thread and contact surface |
| Can of dry gas for dust | Loose parts only, see section 4.3 |
| Torque wrench with a blue handle | SMA nuts |
| Torque wrench with a black handle | N nuts |
| Open-end spanner, 8 mm | Holds the body of an SMA adapter |
| Second open-end spanner, 8 mm | Loosens SMA nuts |
| Large open-end spanner | Loosens N nuts |
| Plastic caps | Each open connector |
| Red bags | Connectors that failed the inspection |

If an item is missing, tell the duty technician and do not improvise. A cotton bud from a first-aid box leaves fibres, and an ordinary spanner has no limit.

### 1.5 Words used in this procedure

| Word | Meaning |
|---|---|
| Mating | One connection that has been closed and opened again |
| Reference plane | The flat ring of the outer contact, where two connectors touch |
| Centre contact | The pin or the slotted socket in the middle |
| Connector saver | A short adapter that stays on an instrument or a cable and takes the wear |
| Fixed connector | A connector that is part of an instrument |

## 2 Connector types

### 2.1 The four types in the lab

| Type | How to recognise it | Highest frequency in the lab | Where |
|---|---|---|---|
| N | Large nut, about 20 mm across, air around the pin | 6 GHz | Front of SPA-01 and SIG-01, N kit |
| SMA | Small nut of 8 mm, white plastic up to the reference plane | 6 GHz | Most projects, adapters, small cables |
| 3.5 mm | Looks like SMA, but with air around the pin | 6 GHz | Test cables and kit of VNA-01 |
| BNC | Two studs and a ring that turns by a quarter | 1 GHz | Signals of low frequency, 10 MHz reference |

The frequencies are the limits for use at the three instruments of this procedure. The part itself may be made for more. The label on a cable or adapter can give a lower limit, and then the label applies.

### 2.2 Male and female

The centre contact decides. A male connector has a pin, and a female one has a socket with slots. Do not judge by the nut alone.

Look before you try. Two male connectors pushed together bend both pins, and two female ones scratch both reference planes.

### 2.3 SMA and 3.5 mm together

An SMA connector and a 3.5 mm connector fit each other. The pair is allowed if the SMA side has passed the inspection in chapter 4. It is a common source of damage for one reason: the pin of a cheap SMA cable is often the cut end of the cable's own wire. It can be too long or have a sharp edge, and it then spreads the thin socket of the 3.5 mm connector.

> **Warning:** Never connect an SMA part that you have not inspected to a standard of the calibration kit or to a test cable of VNA-01. One pin that is too long can destroy the socket at the first contact.

If you do not trust the part, put a connector saver between it and the test cable. The saver is easy to replace.

### 2.4 Pairs that do not fit

| Pair | What happens | What to do |
|---|---|---|
| N with 75 Ω and N with 50 Ω | The thin pin of one type makes no contact; the thick pin of the other breaks the socket | Read the marking. The lab has only 50 Ω; do not connect a 75 Ω part directly |
| SMA and the same thread with reversed contacts | A pin meets a pin, or nothing meets nothing. Common on radio modules for data networks | Look for the pin in both halves; ask for the special adapter |
| Any connector with a different thread | The nut stops after half a turn | Stop. Do not try with more force |

### 2.5 Choosing an adapter

Use the smallest number of adapters. One good adapter is better than two very good ones, because each junction reflects. If you need to go from N to SMA and from male to female, look for the single part in the box first.

Choose by these questions, in this order:

1. Does the adapter have the right type and sex on both sides?
2. Is its highest frequency above yours?
3. Has it matings left on its card? Section 6.1 explains the card.
4. Can the adapter carry the power? The adapters of the lab carry 1 W. For more, ask the duty technician.

If the parts on a fixed connector weigh more than about 200 g, support them with foam, or use a short cable in between.

## 3 Power limits before connection

### 3.1 The general limit

> **Warning:** The average RF power into a connector of SPA-01, VNA-01 or SIG-01 is at most +20 dBm, unless a stricter limit below applies. The limit counts for all signals together, also those outside the range on the screen.

This is a limit of the lab. It is lower than the level at which most of the instruments fail, because sources overshoot, attenuators are forgotten and nobody can see a front end that is slightly burnt. For SIG-01, it applies to power that comes back into its output from outside.

### 3.2 Where a stricter limit applies

Two cases have a lower limit than section 3.1, and the lower one always wins:

| Case | Where to find the limit |
|---|---|
| Both ports of VNA-01, in every setting | MAN-VNA-01, chapter 3 |
| Input of SPA-01 with the preamplifier on | MAN-SPA-01, chapter 3 |

The damage levels in a manual are never a permission. They tell the duty technician what the hardware may have survived. For the DC voltage at a connector, the manual of each instrument has the limit in chapter 3.

### 3.3 Calculating the level

Add the numbers in decibels. Subtract each attenuator and the loss of the cable, and add each gain. This table helps with the conversion:

| Level | Power |
|---|---|
| 0 dBm | 1 mW |
| +10 dBm | 10 mW |
| +20 dBm | 100 mW |
| +30 dBm | 1 W |
| +33 dBm | 2 W |
| +37 dBm | 5 W |

Two equal signals together have 3 dB more than one of them. For every plan at SPA-01, VNA-01 or SIG-01, keep a reserve of 6 dB below the limit. The reserve covers the error of your estimate and the overshoot of an amplifier when it starts.

**Example.** A transmitter gives +33 dBm. You want to see it on SPA-01 with the preamplifier off. With the reserve, the input may get 6 dB less than the general limit, thus +14 dBm. You need 19 dB, so you take the attenuator with 20 dB. The input gets +13 dBm. The attenuator turns nearly the full 2 W into heat.

### 3.4 Attenuators and their heat

An attenuator has two numbers: its loss and its power. People read the first and forget the second. A small attenuator with 0.5 W burns out at 2 W within seconds, and it can then let the full power through.

- For every RF setup, choose an attenuator that is rated for at least two times the power that enters it.
- An attenuator for more than 1 W gets hot. Keep it free on all sides, and let it cool before you touch it.
- With two attenuators in a chain, the one next to the source takes nearly all the heat. Put the strong one there.
- Some power attenuators have a direction. The side marked "IN" belongs towards the source.

### 3.5 Checks before the connection

1. Find the highest output of the source in its data sheet. Use the maximum and not the usual value.
2. Calculate the level at the instrument, with the reserve.
3. Measure the DC voltage of the line with DMM-01. If there is one, use a DC block that is rated for it.
4. Check that the output of the source is off.
5. Join the centre contact and the shell of a long loose cable for a moment. This removes a charge. The source must not be connected.
6. Attach the attenuator or the DC block to the instrument first, then the cable, and the source last.

If you cannot find the maximum of the source, do not guess. MAN-SPA-01, chapter 5 describes a safe first look at an unknown source.

## 4 Inspection and cleaning

### 4.1 Preparing the workplace

> **Warning:** Switch the RF output off and disconnect the cable at the source before you look into a connector. RF power from an open connector can injure your eyes, and you cannot feel it in time.

1. Switch off the output of the source, and disconnect the cable from it.
2. Put a clean lint-free cloth on the bench. A part that rolls then stays on it.
3. Touch the metal shell of the instrument before you touch a centre contact. The input stages do not tolerate a static discharge. SOP-03, chapter 4 describes the protection for open assemblies.
4. Take off the caps and put them into the lid of the box, open side down.

### 4.2 Inspection

Inspect each RF connector at 10 times magnification, both halves, before the first connection of the session. Without the magnifier you see a missing pin, but no metal chip and no bent finger of a socket.

1. Hold the connector so that the lamp shines in at an angle. Flat light hides scratches.
2. Look at the **centre contact**. The pin must be straight and in the middle. The fingers of a socket must be complete and equally spaced.
3. Look at the **reference plane**. It must be flat and clean over the full ring.
4. Look at the **thread**. Look for metal chips in the first two turns.
5. Look at the **plastic** of an SMA connector. It must not stand out above the reference plane.
6. Turn the connector by half a turn and look again.

Compare what you see with this table:

| What you see | Decision |
|---|---|
| Dust, fibres, a dull film | Clean, then inspect again |
| Fine circles on the reference plane | Normal wear; use it |
| A scratch across the reference plane, from the inside to the outside | Red bag |
| A dent at the edge of the outer contact | Red bag |
| Pin bent, off centre or broken | Red bag |
| Finger of the socket missing or pushed inwards | Red bag |
| Pin that stands out beyond the reference plane of an SMA or 3.5 mm connector | Red bag; do not try it |
| Gold worn away in one place, brown metal visible | Tell the duty technician; use only for a rough test |
| Metal chips in the thread | Clean; if they appear again, red bag |

A fixed connector cannot go into a red bag. If one of them fails, stop, put the cap on and follow section 7.3.

### 4.3 Cleaning

Clean only what is dirty. Each contact with a swab also puts a small load on the socket. If the inspection shows a clean connector, go on to chapter 5.

> **Warning:** Isopropyl alcohol burns easily. Use it only with the source off, away from hot parts, soldering irons and sparks, and close the bottle before you clean. Wear safety glasses when you use the can of gas.

1. Remove loose dust from a loose part with short bursts of dry gas. Hold the can upright and at a distance of about 15 cm. Do not blow into a fixed connector, because the dust goes into the instrument.
2. Put one pump of alcohol on a swab, never directly on the connector. The swab must be damp and not dripping.
3. Clean the thread. Turn the swab in the direction of the thread.
4. Take a new swab. Clean the reference plane with a light circular movement.
5. Clean the plastic or the inner wall. Move around the centre contact and do not push it sideways.
6. For a socket, do not put a swab into the slots. The fibres stay there.
7. Let the cleaned connector dry for 60 seconds with its open end down. This applies to every RF connector that has met alcohol.
8. Inspect again at the same magnification.

If a connector is still dirty after two rounds, do not scrape. Give it to the duty technician in a red bag with the note "dirt stays".

### 4.4 Why the drying time matters

Alcohol that is closed into a connection changes the insulation between the contacts. The first measurement then shows a slightly higher loss, which gets better over some minutes. On VNA-01, a correction made with a damp connector is wrong as soon as the connector has dried. You would find a filter that "drifts" and look for the reason in the filter.

Do not shorten the waiting time by blowing with your mouth; breath is warm and wet. Use the time to inspect the other half.

### 4.5 What never touches an RF connector

| Material | Reason |
|---|---|
| Contact spray and oil | Leaves a film that collects dust and changes the contact |
| Acetone and other strong solvents | Attack the plastic around the pin |
| Water, glass cleaner | Corrosion under the gold |
| Metal brush, needle, sandpaper | Remove the gold |
| Tape, glue, thread seal | Fills the thread and falsifies the torque |

The general rule for cleaning surfaces in P7, chapter 4 is for cases and screens. For RF connectors, only this chapter applies. Put used swabs into the metal bin with a lid, and see P10, chapter 7 for the waste.

### 4.6 Caps

Put a cap on each RF connector that is open for more than a few minutes. Look into the cap first. A dirty cap brings back what you have just removed.

## 5 Connection and torque

### 5.1 Why torque

A nut that is too loose leaves a gap at the reference plane. The current of the signal must jump over it, and the result changes each time you touch the cable. A nut that is too tight presses the plastic, stretches the thread and pushes the pins against each other. The wrench gives the value between the two, and it gives the same value to each member.

### 5.2 Values

| Connection | Torque | Tool |
|---|---|---|
| SMA nut at SPA-01, VNA-01, SIG-01 and their adapters | 0.56 N·m | Blue handle |
| 3.5 mm nut at the free end of a test cable, also with a standard of the kit | Same as SMA | Blue handle |
| 3.5 mm nut directly at a test port of VNA-01 | See MAN-VNA-01, chapter 10 | See there |
| N nut | 1.36 N·m | Black handle |
| BNC | No torque; turn the ring until it locks | Hand |

The general rule: at every RF instrument, tighten an SMA connection to 0.56 N·m. The exception is a connection directly at the test ports of VNA-01, which have steel connectors of 3.5 mm and their own value and wrench.

An N connector with a smooth round nut has no flats for the wrench. Close it by hand, as firmly as two fingers and the thumb can. Do not use pliers.

### 5.3 Steps for a screwed connection

> **Warning:** Check that the source is off before you close or open an RF connection. A connection that opens under power can burn your skin and can destroy the output stage of an amplifier.

1. Hold both halves in one line. Support the cable, so that its weight does not pull to one side.
2. Push the pin straight into the socket. You feel little resistance. If it does not go in, stop and look again.
3. Turn **only the nut**, with your fingers. Hold the body of the part still. If the body turns, the pin turns in the socket like a drill.
4. Go on until the nut stops. It must run freely for at least two full turns. If it is stiff from the start, the thread is crossed: open it and begin again.
5. If the other half is an adapter, hold its body with the open-end spanner.
6. Put the torque wrench on the nut. Hold it at the end of the handle and at a right angle to the connector.
7. Pull slowly until the wrench gives way for the first time. Stop there. A second pull adds torque.
8. Move the cable gently near the connector. Nothing may turn or click.

The angle between the wrench and the second spanner should be less than 90 degrees. Then both hands work against each other, and the instrument feels no force.

### 5.4 Opening a connection

1. Switch the source off, and then the supply of your circuit.
2. Hold the body of the part, and loosen the nut with the open-end spanner for it by a quarter of a turn, never with the torque wrench.
3. Open it with your fingers. Turn only the nut.
4. Pull both halves apart in a straight line. A sideways pull bends the fingers of the socket.
5. Put a cap on each half at once.

At VNA-01, the test cables stay on the ports. At SPA-01, the connector saver stays on the input. These two are not removed during ordinary work.

### 5.5 BNC connections

Push the plug on, turn the ring clockwise until it locks, and pull at the plug. It must stay. A BNC connection has no defined force at the reference plane, so the level at 1 GHz can change by some tenths of a decibel when the cable moves. Do not use BNC for a level that you report above 300 MHz. Use N or SMA in its place.

### 5.6 Checking a connection

Not every session needs this check. Do it if your result depends on less than 0.5 dB, or after a repair of a cable.

1. Set SIG-01 to 1 GHz and 0 dBm, and connect it to SPA-01 with your cable. The preamplifier stays off, and the attenuator of SPA-01 is at 20 dB.
2. Put a marker on the signal and note the level.
3. Bend the cable gently near each connector, one after the other. Keep the limits of section 6.4.
4. Watch the marker. In this cable check, a change of up to 0.1 dB is good. A change of more than 0.2 dB means a bad connection or a bad cable.
5. Clean, connect again and repeat. If the change stays, exchange the cable.

At VNA-01, the same test with a through connection is faster and shows more. See MAN-VNA-01, chapter 7.

## 6 Life of adapters and cables

### 6.1 The card of an adapter

Each adapter of the lab has a number on its body, for example "A17", and a card with the same number in the lid of the connector box. The card shows the type, the date of the first use and the sum of the matings. An adapter without a number belongs to nobody. Give it to the duty technician.

### 6.2 Counting

One mating is one closed and opened connection at the more worn side of the adapter. If you change the part on one side six times and the cable on the other side once, write six.

1. Write the number of each adapter that you used into the session log F-11, with its matings, for example "A17: 6".
2. Write the connections at the free ends of the VNA-01 test cables in the same way: "cable 1: 9, cable 2: 8".
3. Leave the card alone. The duty technician adds the matings to the cards once a week from the logs.

If you forgot to count, write a high estimate and a question mark.

### 6.3 End of the life of an adapter

> **Warning:** A lab RF adapter goes out of use after 300 matings, also if it still looks perfect. The gold is then thin, and the socket has lost part of its spring force.

The duty technician removes the adapter, cuts it so that nobody can use it again, and closes the card. An adapter can fail earlier. Take it out of use at once if it fails the inspection, if it fell onto a hard floor, or if a level changes by more than 0.2 dB when you move it.

**Example.** Card A17 shows 276 matings. Your session at SPA-01 needs an adapter for eight filters, so 8 matings. The sum will be 284, and you can use it. A colleague plans a series of 25 parts on the next day. For this work, A17 is not enough, because the sum would be 309. Ask for a new adapter before the series and not in the middle, since a change of the adapter moves all results by up to 0.2 dB.

The connector savers of SPA-01 and VNA-01 count in the same way. Only the duty technician exchanges them. The standards of the calibration kits have no card. The calibration coordinator checks them with the gauge, together with the calibration of the kit.

### 6.4 Cables

A cable wears by bending more than by mating. The first damage is a crack in the shield directly behind the connector, where you cannot see it.

| Rule for every RF cable of benches 4 and 5 | Value |
|---|---|
| Smallest bend radius | 10 times the outer diameter of the cable |
| Straight length behind each connector | At least 3 cm |
| Check of the loss | After 200 matings, by the duty technician |
| Out of use | Loss at 3 GHz more than 0.5 dB above the value on its label |

A cable with a diameter of 5 mm therefore needs a radius of 5 cm, which is a loop as wide as a hand. The armoured test cables of VNA-01 have their own bend radius in MAN-VNA-01, chapter 3.

Hang the cables on the rail between the benches. Do not coil them around your hand or elbow, because each turn twists the inner wire.

### 6.5 Your own adapters and cables

You may use your own RF parts under these conditions:

1. They pass the inspection of section 4.2 on the day of use.
2. Your own RF parts connect to a connector saver or to a lab cable, never to a fixed connector or a standard of a kit.
3. They have a tag with your name, so that they do not get into the box.
4. Their impedance is 50 Ω.

For a reported result, use a part from the box.

### 6.6 Storage

Adapters lie in the foam of the box, each in its own hole and with both caps on. Terminations lie in the row with the green mark. The standards of the kits never lie in the connector box.

## 7 Problems and exceptions

### 7.1 A connection does not close

| What you notice | Likely cause | What to do |
|---|---|---|
| The nut stops after half a turn | Crossed thread, or a different thread | Open; align; compare with section 2.4 |
| The nut turns but never gets tight | Damaged thread, or the nut lacks its ring | Red bag |
| Resistance when you push the pin in | Pin off centre, or two equal sexes | Stop; inspect both halves |
| The wrench gives way, but the cable still turns | The body of the cable is loose in its connector | Red bag; the shield may be broken |
| The nut does not open with the spanner | It was closed with too much force | Stop, and ask the duty technician |

Never use a longer lever for a stuck nut on a fixed connector.

### 7.2 The result points to a connector

| What you see | Look at |
|---|---|
| Level jumps when you touch the cable | Torque, then the shield behind the connector |
| Loss rises with the frequency more than usual | Worn adapter, dirt on the reference plane |
| Regular waves over the frequency | Two poor connections with a cable between them |
| Level gets better during the first minutes | Connector closed while it was damp; open it and let it dry |
| Everything is 10 dB too low | Pin does not reach the socket: wrong pair, or a broken pin |

Exchange one part at a time and note the result. Otherwise, the bad part goes back into the box.

### 7.3 A connector is damaged

1. Switch the source off, and leave the connection as it is if it is stuck.
2. For a loose part, put it into a red bag. Write what you saw, the instrument and the last partner of the connector.
3. Inspect that partner too. A bent pin has often damaged the other half.
4. For a fixed connector, put the cap on and stop the work at this instrument. Report it as P7, chapter 5 describes. SOP-09 describes what follows.
5. For a standard of a kit, tell the calibration coordinator. Do not put it back into the kit.
6. Write the event into the session log.

Report your own mistake as well. Only you know which other parts met the damaged one.

### 7.4 Too much power has reached an input

1. Switch the source off. Do not try "if it still works" with the same signal.
2. Write down the level, the frequency, the time that it lasted and the setting of the instrument.
3. Let a hot attenuator cool. Smell it. A burnt attenuator goes into a red bag, also if its resistance still seems right.
4. Do the short check from the manual of the instrument: MAN-SPA-01, chapter 7 or MAN-VNA-01, chapter 7.
5. Tag the instrument and report the overload by P7, chapter 5, also if the check is good.

With smoke or a strong smell, do not continue with step 2. Follow SOP-10, chapter 4.

### 7.5 Exceptions

| Case | What is allowed | Condition |
|---|---|---|
| Rough test: is there a signal at all? | Closing by hand without the wrench | No reported value; inspection still needed |
| Connector on a thin circuit board that bends | Hold the connector body with the spanner; hand-tight if the board still moves | Note "hand-tight" in the log |
| Part with a maker's torque below the lab value | Use the lower value | Write the value into the log; ask for a suitable wrench |
| Series of more than 20 equal parts | Inspect each part, clean the lab side after every tenth part | Connector saver on the lab side |

There is no exception from three rules for the RF instruments: the power limits in chapter 3, the inspection of an unknown part before it meets a kit or a test cable, and the source being off while a connection is opened.

### 7.6 Records

| Record | Content | Who |
|---|---|---|
| Session log F-11 | Adapter and cable numbers with matings, events, "hand-tight" notes | Member |
| Adapter card | Sum of matings, first use, end of use | Duty technician |
| Label on a cable | Loss at 3 GHz when new, date of the last check | Duty technician |
| Note in the red bag | Finding, instrument, partner | Member |

Before you leave the bench, check the connector box: both wrenches back, bottle closed, each adapter in its hole.
