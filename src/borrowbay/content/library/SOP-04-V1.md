# SOP-04-V1 Care of RF connectors

Version 1, effective 2025-06-02. This procedure applies to the RF connectors, adapters and cables that are used with SPA-01, VNA-01 and SIG-01. The duty technician owns it.

## 1 Purpose and scope

### 1.1 Why connectors need a procedure

RF connectors look simple, but the contact inside is made to a few hundredths of a millimetre. Dust from a thread, a bent pin or a loose nut is enough to spoil a measurement. The instruments show no code for this. You see a trace that looks normal and is wrong.

A damaged connector also damages its partner. The partner then damages the next part, and after some weeks nobody knows where it began. Three minutes of care in each session break this chain.

### 1.2 Scope

The procedure is for the work at bench 4 and bench 5. Use it:

- before the first connection of a session;
- when you connect a part that comes from your project or from another bench;
- when a level jumps, drifts or shows waves without a reason;
- after a connector fell down or a connection was forced.

The BNC connectors of OSC-01 are outside this procedure. They have no nut, and they work at lower frequencies.

### 1.3 Tasks

| Task | Who |
|---|---|
| Inspection, cleaning, connection | Each member who may use the instrument |
| Taking an adapter or a cable out of use | Duty technician |
| Measuring the length of a pin with the gauge | Calibration coordinator |
| Repair of a connector on an instrument | Nobody in the lab; the duty technician arranges it |

Are you new at an RF instrument? Then ask the duty technician for an introduction. You practise with worn parts, which may break. The training level is a separate question; see P6, chapter 3 and the manual of the instrument.

### 1.4 The connector box

One box between benches 4 and 5 serves both. It contains:

- a hand magnifier;
- a small bottle of isopropyl alcohol with a pump;
- lint-free swabs in two sizes;
- a can of dry gas for loose parts;
- a torque wrench with a blue handle for SMA nuts;
- a torque wrench with a black handle for N nuts;
- an open-end spanner of 8 mm, which holds the body of an SMA adapter;
- a second open-end spanner of 8 mm, which loosens SMA nuts;
- a large open-end spanner, which loosens N nuts;
- plastic caps;
- red bags for parts that failed the inspection.

Tell the duty technician if something is missing. Do not replace it by something similar. Cotton buds lose fibres, and a normal spanner does not know when to stop.

### 1.5 Terms

| Term | Meaning |
|---|---|
| Centre contact | The pin or the socket in the middle |
| Reference plane | The flat ring of the outer contact. Two connectors touch each other here |
| Fixed connector | A connector that belongs to an instrument |
| Connector saver | A short adapter that stays in place and takes the wear |
| Mating | One connection, closed and opened again |

## 2 Connector types

### 2.1 Overview

| Type | How it looks | Highest frequency in the lab | Where you find it |
|---|---|---|---|
| N | Large nut, about 20 mm across | 6 GHz | SPA-01, SIG-01, N kit |
| SMA | Nut of 8 mm, white plastic up to the reference plane | 6 GHz | Projects, adapters, thin cables |
| 3.5 mm | As SMA, but with air around the pin | 6 GHz | Test cables and kit of VNA-01 |
| BNC | Two studs, ring with a quarter turn | 1 GHz | 10 MHz reference, signals of low frequency |

If the label of a cable or an adapter shows a lower frequency, the label counts.

### 2.2 Pin or socket

A connector with a pin is male, and one with a slotted socket is female. The nut does not tell you this. Look into both halves before you bring them together. Two pins bend each other. Two sockets scratch their reference planes.

### 2.3 Parts that must not be joined

- **75 Ω and 50 Ω in type N.** The pins have a different thickness. One combination makes no contact, and the other breaks the socket. The lab works with 50 Ω only. Do not connect a 75 Ω part directly.
- **SMA with reversed contacts.** Many radio modules for data networks have the usual thread but exchanged pin and socket. Look for the pin. Ask the duty technician for the special adapter.
- **A foreign thread.** The nut stops after half a turn. Do not help with force.

### 2.4 SMA on a 3.5 mm connector

These two types fit each other, and the combination is allowed after the SMA side has passed the inspection of chapter 4. Be careful with cheap SMA cables. Their pin is often just the cut wire of the cable. It can be sharp or too long, and it opens the fine socket of the 3.5 mm side.

> **Warning:** Never connect an SMA part without inspection to a standard of the calibration kit or to a test cable of VNA-01. One pin that is too long can destroy the socket at the first contact.

If you have a doubt about the part, use a connector saver between the two. The saver is easy to replace, and a test cable is not.

### 2.5 Adapters

Each adapter adds a reflection and a possible bad contact. Use one adapter in place of a chain of two, if the box has the right one. Before you take it, check four things:

1. The type and the sex are right on both sides.
2. The highest frequency is above yours.
3. The card shows that it has matings left (section 6.2).
4. It can carry the power. The adapters of the lab carry 1 W. Ask the duty technician if you need more.

Do not hang heavy parts on a fixed connector. If the parts have more than about 200 g, put foam under them or use a short cable.

## 3 Power limits before connection

### 3.1 The limit of the lab

> **Warning:** The average RF power into a connector of SPA-01, VNA-01 or SIG-01 is at most +20 dBm, unless a stricter limit below applies. All signals count together, also those that you do not see on the screen.

Most of the instruments survive more than this. The lab limit is lower on purpose, because an attenuator can be forgotten and a source can overshoot. A front end that is slightly burnt looks as before and measures wrong. For SIG-01, the limit is for power that comes back into the output.

### 3.2 Stricter limits

At two places a lower limit applies, and it goes before the general one:

- Both ports of VNA-01, in every setting: see MAN-VNA-01, chapter 3.
- The input of SPA-01 with the preamplifier on: see MAN-SPA-01, chapter 3.

A manual can also name a damage level. This is information for the duty technician and not a permission for you. For DC voltage, the limit is in chapter 3 of the manual of each instrument.

### 3.3 How to calculate

Work in decibels. Begin with the highest output of the source, subtract the loss of cables and attenuators, and add each gain.

| Level | Power |
|---|---|
| 0 dBm | 1 mW |
| +10 dBm | 10 mW |
| +20 dBm | 100 mW |
| +30 dBm | 1 W |
| +33 dBm | 2 W |

Keep a reserve of 6 dB below the limit in every plan. An estimate is seldom exact, and many amplifiers give a short peak when they start.

**Example 1.** An amplifier gives at most +27 dBm, which is 0.5 W. You want to see its harmonics on SPA-01, with the preamplifier off. The general limit less 6 dB is +14 dBm. You need at least 13 dB. The box has 10 dB and 6 dB, so you take both and get 16 dB. The input receives +11 dBm. The first attenuator takes most of the 0.5 W and must be rated for at least 1 W.

**Example 2.** Two generators with +10 dBm each feed one line through a combiner without loss. Together they have 3 dB more than one of them, so +13 dBm. This is still below +14 dBm. A real combiner has some loss, which makes the case safer.

### 3.4 Attenuators

An attenuator turns power into heat. Read both numbers on its body: the loss and the power.

- Its rated power is at least two times the power that enters it.
- In a chain, the strong attenuator is next to the source, since it takes nearly all the heat.
- Above 1 W, it gets hot. Leave air around it, and do not touch it before it has cooled.
- Some attenuators have a side marked "IN". It belongs to the source.

A small attenuator that gets too much power burns out in seconds. Afterwards it may let the whole signal pass.

### 3.5 Before you connect

1. Look up the maximum output of the source.
2. Calculate the level at the instrument, with the reserve.
3. Measure the DC voltage of the line with DMM-01. If there is a voltage, use a DC block that is rated for it.
4. Check that the output of the source is off.
5. Take a long loose cable that is connected to nothing, and join its centre contact and its shell for a moment. This removes a charge.
6. Begin at the instrument: first the attenuator or the DC block, then the cable, and the source at the end.

No data sheet and no maximum? Then do not guess. MAN-SPA-01, chapter 5 has a safe first step for an unknown source.

### 3.6 A plan on paper: receiver module with a supply on its output

A module for a sensor has an SMA socket. Its data sheet says "output -5 dBm, 5 V DC for an external amplifier on the same line". A member wants to see the signal on SPA-01 with the preamplifier off.

| Question | Finding | Decision |
|---|---|---|
| Highest RF level? | -5 dBm, far below the limit less the reserve | No attenuator needed for the power |
| DC on the line? | 5 V, confirmed with DMM-01 | DC block rated above this voltage |
| Which connectors? | SMA at the module, N at SPA-01 | One adapter from N to SMA with matings left |
| Could the level be higher at the start? | Not stated | Begin with 20 dB in the analyzer |

The DC block goes onto the saver of SPA-01, then the cable, and the module comes last. The member switches the module on only when all three connections are closed. This order needs no extra time and protects the analyzer from a peak while the block is not yet there.

## 4 Inspection and cleaning

### 4.1 Before you look

> **Warning:** Switch the RF output off and disconnect the cable at the source before you look into a connector. RF power from an open connector can injure your eyes, and you cannot feel it in time.

Put a clean lint-free cloth on the bench, so that small parts do not roll away. Touch the metal shell of the instrument before you go near a centre contact, because the input stages are sensitive to static discharge. SOP-03, chapter 4 has the protection for open assemblies. Put the caps into the lid of the box, open side down.

### 4.2 What to look for

Inspect each RF connector with the hand magnifier at 3 times magnification, both halves, before the first connection of the session. Go to a bright place, and tilt the connector until the light comes from the side.

1. **Centre contact.** Is the pin straight and in the middle? Has the socket all its fingers, with equal gaps?
2. **Reference plane.** Is the ring flat and clean all the way round?
3. **Thread.** Are there metal chips in the first turns?
4. **Plastic.** In an SMA connector, the white plastic must not stand out above the reference plane.
5. Turn the connector by half a turn, and look at everything once more.

### 4.3 What your finding means

| Finding | Decision |
|---|---|
| Dust, fibres or a dull film | Clean it, then inspect again |
| Fine circles on the reference plane | Normal wear; use it |
| Scratch across the reference plane | Red bag |
| Dent at the edge of the outer contact | Red bag |
| Pin bent, broken or not in the middle | Red bag |
| Pin stands out beyond the reference plane of an SMA or 3.5 mm connector | Red bag; do not try it |
| Finger of the socket missing or pushed inwards | Red bag |
| Metal chips in the thread | Clean it; if chips appear again, red bag |
| Gold worn through at one place | Tell the duty technician; only for a rough test |

You cannot put a fixed connector into a bag. If a fixed connector fails, close it with a cap, stop, and go to section 7.3.

### 4.4 Cleaning

A clean connector needs no cleaning. Each swab puts a little load on the socket, so clean only after a finding.

> **Warning:** Isopropyl alcohol burns easily. Use it only with the source off, away from hot parts, soldering irons and sparks, and close the bottle before you clean. Wear safety glasses when you use the can of gas.

1. Blow loose dust off a loose part with short bursts from the can. Hold the can upright, about 15 cm away. Never blow into a fixed connector: the dust would go into the instrument.
2. Give one pump of alcohol to a swab. It should be damp and must not drip. Do not pour alcohol on the connector.
3. Clean the thread along its direction.
4. Use a new swab for the reference plane. Move it in light circles.
5. Clean the plastic or the inner wall around the centre contact. Do not push the contact to the side.
6. Leave the slots of a socket alone. A swab leaves fibres in them.
7. Let the cleaned connector dry for 20 seconds with its open end down.
8. Look at it again with the magnifier.

Two rounds are enough. If the dirt is still there, put the part into a red bag with the note "dirt stays". Do not scrape.

### 4.5 Drying

Alcohol between the contacts changes the insulation, and the first readings show a loss that is slightly too high. At VNA-01 this is worse, because a correction with a damp connector is wrong as soon as the connector is dry. Keep the drying time of section 4.4 also when you are in a hurry. Do not blow with your mouth, because breath brings water. Inspect the other half in the meantime.

### 4.6 What stays away from a connector

| Material | What it does |
|---|---|
| Contact spray, oil | Leaves a film that collects dust |
| Acetone and other strong solvents | Attack the plastic |
| Water, glass cleaner | Corrosion below the gold |
| Metal brush, needle, sandpaper | Take the gold off |
| Glue, tape, thread seal | Fill the thread and change the torque |

P7, chapter 4 has the general cleaning rule for cases and screens. It is not made for RF connectors; for them, use this chapter. Used swabs go into the metal bin with a lid. P10, chapter 7 has the rules for this waste.

### 4.7 Caps

Close a connector with a cap if it stays open for more than a few minutes. Look into the cap before. If it is dirty, it brings the dust straight back.

## 5 Connection and torque

### 5.1 The right force

A loose nut leaves a gap at the reference plane, and the reading changes whenever the cable moves. A nut that is too tight presses the plastic and stretches the thread. Fingers cannot feel the difference well enough. A torque wrench can, and it gives every member the same result.

### 5.2 Torque values

This is the general rule for the RF instruments: tighten an SMA connection to 0.45 N·m.

| Connection | Torque | Tool |
|---|---|---|
| SMA nut at SPA-01, VNA-01, SIG-01 and their adapters | As in the general rule above | Blue handle |
| 3.5 mm nut at the free end of a test cable or at a standard of the kit | Same as SMA | Blue handle |
| 3.5 mm nut directly at a test port of VNA-01 | Own value; see MAN-VNA-01, chapter 10 | See there |
| N nut with flats | 1.36 N·m | Black handle |
| N nut without flats | By hand, firmly, with two fingers and the thumb | None |
| BNC | None; turn the ring until it locks | Hand |

The ports of VNA-01 are an exception from the general rule. They have steel connectors with their own value and their own wrench. Never use pliers at any RF connector.

### 5.3 Closing a connection

> **Warning:** Check that the source is off before you close or open an RF connection. A connection that opens under power can burn your skin and can destroy the output stage of an amplifier.

1. Bring both halves into one line. Hold the cable, so that its weight does not pull.
2. Push the pin straight into the socket. This needs hardly any force. If it does, stop and look.
3. Turn the nut with your fingers, and **only the nut**. If the whole body turns, the pin works in the socket like a drill.
4. The nut must run freely for at least two full turns. If it is stiff from the beginning, open it and start again; the thread is crossed.
5. Hold the body of an adapter with the open-end spanner.
6. Set the torque wrench on the nut. Take the end of its handle and pull slowly at a right angle.
7. Stop when the wrench gives way for the first time. Do not pull again.
8. Move the cable a little near the connector. Nothing may turn or click.

Keep the angle between wrench and spanner below 90 degrees. Your hands then work against each other, and the instrument stays without load.

### 5.4 Opening a connection

1. Switch the source off, then the supply of your circuit.
2. Hold the body and loosen the nut by a quarter of a turn with the open-end spanner for it, never with the torque wrench.
3. Go on with your fingers, and turn only the nut.
4. Pull the halves apart in a straight line.
5. Close both halves with caps at once.

Two parts stay where they are during ordinary work: the test cables on the ports of VNA-01 and the connector saver on the input of SPA-01.

### 5.5 BNC

Push, turn clockwise until it locks, and pull once to test it. The force at the contact is not defined in this type, and the level near 1 GHz moves by some tenths of a decibel with the cable. Do not use BNC for a level that you report above 300 MHz; use N or SMA.

### 5.6 Mistakes that happen often

| Mistake | What it does | Better |
|---|---|---|
| Turning the cable and not the nut | Grinds the pin and twists the wire inside the cable | Hold the cable still with one hand |
| Pulling the wrench until it clicks three times | Adds torque with each pull | Stop at the first click |
| Holding the wrench close to its head | The torque is no longer the value on the handle | Hold it at the end |
| Closing the nut with the pin beside the socket | Bends the pin or a finger of the socket | Push straight first, turn afterwards |
| Letting a heavy filter hang on the connector while you look for the wrench | Loads the connector to the side | Lay it on foam |
| Using the blue wrench for everything | An N nut stays too loose | Black handle for N |

### 5.7 Test of a connection

You need this test only if your result depends on less than 0.5 dB, or if a cable was repaired.

1. Connect SIG-01 to SPA-01 with the cable. Set 1 GHz and 0 dBm. At SPA-01, switch the preamplifier off and set the attenuator to 20 dB.
2. Note the level at the marker.
3. Bend the cable gently near one connector, then near the other. Keep the bend radius of section 6.4.
4. A change of up to 0.1 dB is good in this test. More than 0.2 dB shows a bad connection or a bad cable.
5. Clean the connectors, close them again and repeat. If nothing gets better, use another cable.

MAN-VNA-01, chapter 7 describes a faster way with a through connection at VNA-01.

## 6 Life of adapters and cables

### 6.1 How to count

One mating is one connection that was closed and opened again, counted at the more worn side of the adapter. If you change the filter at one side five times and leave the cable at the other side, write five.

Write the number of each adapter and its matings into the session log F-11, for example "A09: 5". Do the same for the free ends of the VNA-01 test cables: "cable 1: 4, cable 2: 4". You do not change the cards. The duty technician adds the numbers from the logs once a week. If you forgot to count, write a high estimate with a question mark.

### 6.2 The card and the end of life

Each adapter of the lab has a number on its body and a card in the lid of the box. The card shows the type, the first use and the sum of the matings. An adapter without a number does not belong to the box. Give it to the duty technician.

> **Warning:** A lab RF adapter goes out of use after 500 matings, also if it still looks good. By then the gold is thin and the socket has lost part of its spring.

The duty technician cuts the old adapter, so that it cannot come back, and closes its card. Some adapters end earlier. Take one out of use at once if it fails the inspection, if it fell onto a hard floor, or if the level changes by more than 0.2 dB when you move it.

**Example.** The card of A09 shows 462 matings. You want to test 12 filters. The sum will be 474, so you can use it. On the next day, somebody plans a series of 40 filters. The sum would be 502 by then even without your 12, and A09 must not begin this series. The member asks for a new adapter before the first filter. A change in the middle would shift the results by up to 0.2 dB.

### 6.3 Savers and standards

The connector savers of SPA-01 and VNA-01 have cards too, and the same end of life applies. Only the duty technician exchanges them. The standards of the calibration kits have no cards. The calibration coordinator checks them with the gauge when the kit is calibrated.

### 6.4 Cables

The enemy of a cable is the bend. The shield breaks first, directly behind the connector, and from outside you see nothing.

| Rule for the RF cables of benches 4 and 5 | Value |
|---|---|
| Smallest bend radius | 10 times the outer diameter of the cable |
| Straight length behind each connector | At least 3 cm |
| Check of the loss | After 200 matings, by the duty technician |
| Out of use | Loss at 3 GHz more than 0.5 dB above the value on its label |

**Example.** A cable of 4 mm needs a radius of 4 cm, so its smallest loop is 8 cm wide. The armoured test cables of VNA-01 follow MAN-VNA-01, chapter 3.

After use, hang the cables on the rail between the benches. Do not wind them around your hand, because this twists the inner wire.

### 6.5 Parts of your own project

You can use your own adapters and cables if they are 50 Ω parts, pass the inspection on the day of use and have a tag with your name. Connect them to a connector saver or to a lab cable, and never to a fixed connector or to a standard of a kit. If you want to report the result, use a part from the box.

### 6.6 Back into the box

Each adapter has its own hole in the foam and lies there with two caps. The terminations are in the row with the green mark. The standards of the kits have their own case and never lie in the connector box.

### 6.7 Choosing a cable from the rail

Take the shortest cable that reaches without a tight bend. A long one adds loss, and its loops move when somebody passes. Read the label first: it shows the highest frequency and the loss at 3 GHz. Then slide two fingers along the cable. A soft place or a dent means that the shield is damaged. Look at the last centimetre behind each plug, where the outer cover may have moved back.

A cable that fails this look goes to the duty technician with a note. Do not hang it back on the rail, because the next member would take it in good faith. If you need two equal cables for a comparison, take two with nearly the same loss on their labels, and write both numbers into your log.

## 7 Problems and exceptions

### 7.1 The connection does not close well

| Sign | Cause | What to do |
|---|---|---|
| The nut stops after half a turn | Crossed or foreign thread | Open it, bring it into line, compare with section 2.3 |
| The nut turns without end | Damaged thread or missing ring | Red bag |
| The pin does not go in | Pin not in the middle, or two equal sexes | Stop, inspect both halves |
| The wrench gives way, but the cable turns | Loose body of the cable plug | Red bag |
| The nut does not open with the spanner | Closed with too much force | Stop, and ask the duty technician |

Do not make a lever longer to open a nut at a fixed connector.

### 7.2 The trace points to a connector

| Trace | First place to look |
|---|---|
| The level jumps when you touch the cable | Torque, then the shield behind the plug |
| The loss grows faster with the frequency than usual | Dirt on the reference plane, worn adapter |
| Regular waves over the frequency | Two poor connections and the cable between them |
| The level improves in the first minutes | The connector was damp; open it and let it dry |
| All levels are 10 dB too low | Broken pin or wrong pair |

Change only one part, look at the trace, and write down what happened. If you change three parts at once, the bad one goes back into the box with the two good ones.

### 7.3 Damage

1. Switch the source off. Leave a stuck connection as it is.
2. Put a loose part into a red bag. Write on the note what you saw, at which instrument, and with which partner the part was last connected.
3. Inspect the partner as well.
4. If a fixed connector is damaged, close it with a cap and stop the work at this instrument. Report it by P7, chapter 5. SOP-09 says what happens then.
5. Give a damaged standard to the calibration coordinator, and not back into the kit.
6. Write the event into the session log.

Report it also if it was your own mistake. You are the only person who knows which parts met the damaged one.

### 7.4 Too much power

1. Switch the source off. Do not test the instrument with the same signal.
2. Note the level, the frequency, the duration and the settings.
3. Let the attenuator cool. If it smells burnt, put it into a red bag.
4. Do the short check in MAN-SPA-01, chapter 7 or MAN-VNA-01, chapter 7.
5. Tag the instrument and report the overload by P7, chapter 5, also after a good check.

If you see smoke or notice a strong smell, go to SOP-10, chapter 4 directly after step 1.

### 7.5 Exceptions

| Case | Allowed | Condition |
|---|---|---|
| You only want to know if a signal is there | Closing by hand without the wrench | Inspection done, no reported value |
| Connector on a thin board that bends | Hold the body with the spanner; close by hand if the board still moves | "Hand-tight" in the log |
| The maker of a part gives a lower torque | Use the lower value | Value in the log; ask for the right wrench |
| Series of more than 20 equal parts | Inspect each part, clean the lab side after every tenth part | Connector saver on the lab side |

Three rules have no exception: the power limits of chapter 3, the source that is off when you open a connection, and the inspection of an unknown part before it meets a kit or a test cable.

### 7.6 A session from beginning to end

A member wants to compare three low-pass filters with SMA connectors at SPA-01, with SIG-01 as the source.

1. She sets SIG-01 to its lowest level and leaves the output off. The plan is 0 dBm at the filter, so the power is far below the limit.
2. She inspects the two cables, one adapter and the six connectors of the filters. One filter has a dull film. She cleans it, waits for the drying time and looks again. A second filter has a pin that stands out. It goes into a red bag, with a note for its owner.
3. She connects the cable to the connector saver of SPA-01, and closes each SMA nut with the blue wrench.
4. She measures the two cables without a filter first. This is her reference.
5. For each filter, she switches the output off, changes the filter, switches it on and stores the trace.
6. One trace shows waves of 1 dB. She opens the connection, finds that one nut was only hand-tight, and closes it with the wrench. The waves disappear.
7. At the end, she writes "A12: 3" into the log, for the reference and two filters. She adds the red bag and hangs the cables on the rail.

The work took a quarter of the session. The waves alone would have taken longer to explain if she had blamed the filter.

### 7.7 Records

| Record | What goes in | Who |
|---|---|---|
| Session log F-11 | Adapters and cables with matings, events, "hand-tight" notes | Member |
| Card of the adapter | Sum of the matings, first and last use | Duty technician |
| Label of the cable | Loss at 3 GHz when new, date of the last check | Duty technician |
| Note in a red bag | Finding, instrument, partner | Member |

Look into the box before you leave the bench. Both wrenches are back, the bottle is closed, and every adapter lies in its hole.
