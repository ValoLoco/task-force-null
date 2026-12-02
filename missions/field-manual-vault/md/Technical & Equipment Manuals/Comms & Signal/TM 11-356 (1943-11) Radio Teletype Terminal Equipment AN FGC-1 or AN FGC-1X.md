---
id: "tm_11-356_1943-01"
designation: "TM 11-356"
title: "Radio Teletype Terminal Equipment AN/FGC-1 or AN/FGC-1X"
edition_date: "1943-11-05"
status: "superseded"
branch: "army"
pub_type: "TM"
collection: "historic"
family: "Technical & Equipment Manuals"
group: "Comms & Signal"
category: "comms-signal"
distribution_statement: "Public domain (U.S. Government work)"
source_url: "https://archive.org/details/tm11356technical00unse"
pdf: "https://files.trex-arms.com/pdf/army/legacy/tm/tm_11-356_1943-01.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=tm_11-356_1943-01"
---

> Text-only Markdown of *TM 11-356 Radio Teletype Terminal Equipment AN/FGC-1 or AN/FGC-1X*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=tm_11-356_1943-01

# TM 11-356 — Radio Teletype Terminal Equipment AN/FGC-1 or AN/FGC-1X

CLASSIFICATION Removed par W. J. SIF Dac, 1, 1949

WAR DEPARTMENT

RADIO TELETYPE TERMINAL EQUIPMENT AN/FGCI OR AN/FGC-IX

This Technical Manual published by Western Electric Company on Order No. 15752 Phila.-43 is furnished for the information and guidance of all concerned.

## RESTRICTED

This document contains information affecting the national defense of the United States within the meaning of the Espionage Act, 50 U.S.C., 31 and 32, as amended. Its transmission or the revelation of its contents in any manner to an unauthorized person is prohibited by law.

The information contained in restricted documents will not be communicated to the public nor to the press, but it may be communicated to any person known to be in the service of the United States and to persons of undoubted loyalty and discretion who are cooperating in Government work. (AR 380-5).

\[A.G. 300.7 (6 Dec. 1943).\] By Order of the Secretary of War:

G. C. MARSHALL, Chief of Staff

Official: J. A. ULIO, Major General The Adjutant General

Distribution: "X" (For explanation of symbols see FM 21-6)

## 0. TM 11-056. RESTRICTED

### RADIO TELETYPE TERMINAL EQUIPMENT AN/FGC1 OR AN/FGC-1x

- a\. The strength of signals received over a short-wave radio circuit varies many db due to fading. To compensate for this, a limiter is inserted in the circuit, which has the property of delivering a substantially constant output for wide variations in the input level. Atypical input-output characteristic is given in figure 8.
- b\. A front view of the current limiter panel is shown in figure 9 and a schematic drawing of the circuit is shown in figure 10, on the following page. The signals are amplified by the first tube which is designated IN.

[Figure, page 43]

Figure 9 - Current-limiter Panel, Front View

[Figure, page 43]

Figure 10 - Current Limiter Circuit

A 0.5-megohm resistor is in series with the control grid of this tube. -If Signals are strong enough to cause this grid to become positive, grid current will flow, producing a voltage drop in this resistor. Therefore, though this tube for ordinary signals acts solely as an amplifying tube, it has some limiting action for strong signals. The output of this tube is connected to the second tube, designated LIM, through a single-section low-pass filter which excludes high frequencies. A 2-megohm resistor is in series with the control grid of the LIM tube and it is this tube that acts as a limiter for weaker signals. When the grid becomes positive, the voltage drop through this resistor will be sufficient to limit the grid potential to a value only slightly positive with respect to the cathode. Thus a definite upper limit

[Figure, page 44]

Figure 11 - Detector Panel, Front View is imposed on the positive portion of the a-c wave. A definite limit is imposed on the negative portion by the cutoff of the tube characteristic. Therefore, the output will have a substantially constant value if the input exceeds -40 dbm. The third tube, designated AMP, amplifies the output from the second tube. The output coil of this tube has two secondary windings, one of which is connected to the detector circuit and the other to the frequency indicator. A potentiometer in the first of these outputs is used to adjust the signal level to a value of about -6 dbm.

## 16. PAD.

Between the limiter and the detector a 9-db pad is inserted in the circuit by means of the ADJ REC GAIN button. This is used for adjusting the gain of the detector circuit and is not in the circuit during operation.

## 17. DETECTOR.

A front view of the detector panel is shown in figure 11 and a schematic drawing of the circuit in figure 12, on the following page. This circuit contains two similar branches, one for marking signals and the other for spacing. The marking and spacing signals are separated from each other by the M CH and S CH FILTERS and the signal levels at the outputs of these filters are each approximately -8 dbm. From the output of the M CH FILTER, the marking signals pass through an input coil which is designed to operate most efficiently between impedances of 600 and 25,000 ohms, as indicated in the figure. Following the coil is a potentiometer and amplifier tube MVA. The

[Figure, page 45]

Figure 12 - Detector Circuit

[Figure, page 45]

Figure 13 - Receive Relay Panel, Front View output of this tube is rectified in a full-wave copper-oxide rectifier, most of the high-frequency components of the wave passing through a .025-microfarad capacitor across this rectifier. The rectifier current, which has a wave shape similar to the envelope of the a-c wave, is impressed on the control grid of tube MVB in which it is amplified. The amplified envelope from the plate of tube MVB passes through the marking winding of receiving re-

[Figure, page 46]

Figure 14 - Receive Relay and Loop Circuit lay REC. Spacing signals are amplified and rectified similarly in the spacing detector and the rectified spacing signals pass from the plate circuit of tube SVB to the spacing winding of the receiving relay. With a steady marking signal, the normal current in the marking winding of the relay is 15 milliamperes from each channel and in the spacing winding zero milliamperes; with a steady spacing signal these currents are interchanged. When only one channel is connected to the relay, for some tests, the above currents are 30 and zero milliamperes, respectively, since in this case the noise-suppression circuit is disconnected, as explained in paragraph 20.

## 18. RECEIVE RELAY CIRCUIT.

a\. A front view of the receive relay panel is shown in figure 13 and the relay and loop circuits are shown in the upper part of figure 14. When the receiving relay is operated to its marking contact by a marking signal from the detector circuit, it connects the negative pole of the regulated tube or disc-type rectifier through 124 ohms to the loop, which leads to the receiving telegraph equipment; when operated to its spacing contact it connects the positive pole of this 130-volt supply through 124 ohms to the same loop. The loop current returns to the midpoint of a potentiometer which is across the same voltage either metallically or through ground. This arrangement is electrically equivalent to that shown in the lower part of figure 14. The 130-volt power and 7000-ohm potentiometer produce the same loop currents as would two 65-volt batteries acting through 1750 ohms. It is evident that marking signals will cause current to flow through the receiving loop in one direction and that spacing signals will cause an equal current to flow in

[Figure, page 47]

Figure 15 - Monitoring Circuit the opposite direction. Thus the transmission to the subset will be polar, and practically independent of ordinary variations in rectifier voltage or loop current.

b\. An 88D filter REC is connected in the contact circuits to prevent interference inneighboring circuits, and spark-killers are provided to protect the contacts. The marking and spacing relay currents can be measured by connecting a meter to the REC REL CURR jack. The current inthe receiving loop can be measured by connecting a meter to the CURRENT LOOP jack. Jacks associated with the circuit of REL 1 or REL 2 are designated 1 or 2, respectively.

c\. The marking and spacing relay windings are also connected to the plate circuits of the IIVB and SVB tubes of channel B. Thus if signals are being received over both channels, the rectified currents from each will add in the receiving relay windings. The noise-suppression circuit, described below, reduces the rectified current from a channel when the noise becomes excessive.

d\. The spare relay circuit, REL 2, may be patched in place of the regular circuit. When plugs are inserted in the REC REL IN CKT 2 jacks, contacts transfer the 130-volt power connection from circuit 1 to circuit 2; thus only one circuit is energized at a time.

### 6. Monitoring Circuit.

\(1\) The purpose of the monitoring circuit is to prevent the operation of the receiving printer equipment by noise when the radio receivers are connected to one or two radio circuits on which the distant transmitters are not energized or when the receiving circuit is disabled because the local transmitter is sending the frequencies to which the receivers are tuned. When the distant transmitter sends a marking signal for more than about 1/4 second, the monitoring circuit automatically restores the loop circuit to its normal receiving condition and the monitoring circuit itself is restored to its nonnonitoring condition. If two radio circuits have been monitored Simultaneously, the receivers must be disconnected fromthe idle circuit before messages are received. To set up the monitoring condition, relay contacts are closed in the radio-receiver cabinet for at least 0.1 second. These relay contacts are closed for more than 0.1 second during the switching operations which change from the receiving to the sending condition or which connect two antennas in parallel for monitoring. They are permanently closed while signals are being sent in simplex operation. Note that the monitoring - condition cannot be set up While the distant transmitter is sending a steady mark.

- \(2\) Figure 15 shows a monitoring circuit in schematic form. When the relay contacts in the radio-receiver cabinet are closed, they connect the negative terminal of the telegraph rectifier -TB to the winding of relay A, operating it. Relay B is normally operated. The top upper contacts ¢ (fourth and third) of relay A ground the spacing winding of the receiving relay through 6905 ohms, thus tending to hold it on the spacing contact. Noise may cause it to leave this contact momentarily but this will have no effect as long as it does not touch the marking contact for more than about 1/4 second. The first and second top contacts of relay A operate relay C. The bottom contacts of A connect -TB through 1400 ohms to the loop, thus holding the loop relay in the subset steadily on its marking contact and so preventing the operation of the printer equipment due to noise. The operation of the left hand contacts of relay C disconnect the winding of relay B from the positive terminal of the telegraph rectifier +TB, which has held it operated, and connect it to the armature of the REC relay. As noted above, this armature is held on the spacing contact which also is connected to +TB and so relay B, which is slow releasing, remains operated. The right-hand contacts of relay C connect -TB to the winding of relay A, through contacts of B, holding A operated.
  - \(3\) When a distant transmitter is energized for over 1/4 second with the frequency which corresponds to a marking signal, the REC relay operates to its marking contact, causing relay B to release. The release of relay B releases relay A which in turn releases relay C. Relay B thereupon operates again.

  <!-- -->

  - \(4\) Connections from the telegraph rectifier to either REC relay circuit pass through contacts of the REC REL IN CKT 2 jacks. When no plugs are in these jacks, the circuit of REL 1 is energized; when plugs are in, circuit 2 is energized.

## 19. NOISE-SUPPRESSION CIRCUIT.

- a\. If a signal in one of the channels is decreased in amplitude due to fading, that channel may receive considerably more noise or static energy than the other. The noise-suppression circuit reduces the strength of signals into the receiving relay windings from a channel when it is noisier than the other and at the same time increases the strength of signal from the quieter channel. This circuit is mounted on the detector panel.
- \<u\>b.\</u\> When a steady marking signal is being received, the rectified voltage on the control grid of tube MVB is about +15 or +16 volts with respect to ground; it will be assumed to be +16 volts for the purpose of description. At the same time the voltage on the control grid of tube SVB will be zero volts if the circuit is not noisy. When a steady spacing signal is received, the above voltages are interchanged. A point which is electrically one-half way between these two grids, therefore, will normally be at a potential of +8 volts with respect to ground. Such a half-way point is the junction between the two one-megohm resistors ME and SE, designated P in figure 16. This junction point is connected to the control grids of tubes VC and VB in the noise-suppression circuit. Point P is not stamped on the equipment.
- c\. When a channel is noisy, some of the noise currents will be rectified in the spacing detector while marking current is being rectified in the marking detector and vice versa. Thus the potential at the control grids of the tube MVB or SVB which is not carrying signal is raised above zero and so P has a potential greater than +8 volts. This potential on the grids of tubes VC and VB causes the plate currents in these tubes to increase above their normal values of about 1 and 0.5 milliamperes respectively. This increased current in tube VC, flowing through the 6000-ohm resistor H, causes the voltage on the screen grids of tubes MVB and SVB to decrease and so the current from the plate of MVB or SVB into the receiving relay winding decreases.
- d\. The increased plate current in tube VB, flowing through the 30,000-ohm resistor N, causes the plate voltage to decrease. A potentiometer consisting of resistors P and R maintains the potential on the control grid of tube VA at one-third of that on the plate of tube VB, and so when the plate voltage of VB decreases due to noise, the grid of tube VA becomes less positive and its plate current decreases. The sum of the plate currents in tubes VC and VA remains practically constant at 9 milliamperes. The plate current of tube VA in channel A passes through the resistor H of channel B. Consequently, when its current decreases, the voltage on the screen grids of tubes MVB and SVB in channel B increases and so the plate current increases. The relay current is thus maintained at a nearly constant value of 30 milliamperes, but the portion of it contributed by the noisy channel is reduced,

[Figure, page 50]

Figure 16 - Noise-suppression Circuit and that contributed by the quiet channel increased. In extreme cases the current from the noisy channel may be as low as 5 milliamperes.

- e\. When both channels are equally noisy, the potentials of point P in both channels A and B are raised equal amounts above 8 volts and, though the plate currents in VC and VA depart from their normal values, the two channels change symmetrically. Thus the sum of the VC plate current in one channel plus the VA plate current in the other remains constant at 9 milliamperes and no voltage change will occur on the screen grids of MVB and SVB tubes in either channel.
- $\underline{\mathbf{f}}$ . If the noise-suppression circuits are disabled, for instance, by plugging open-circuit plugs into DET OUT CH A M & S jacks, the drain through the 6000-ohm resistors H due to tubes VC and VA is removed and so the potential of the screen grids of tubes MVB and SVB rises. This causes the cur-

[Figure, page 51]

Figure 17 - Frequency-control Circuit

[Figure, page 52]

Figure 18 - Frequency Control Panel, Front View rent from channel B through the marking or spacing winding of the REC relay to increase. If the CH B mark and space jacks had been opened instead, the current from channel A would have increased. Thus the relay current is substantially constant at about 80 milliamperes, regardless of whether one or two channels are connected.

## 20. FREQUENCY-CONTROL CIRCUIT.

a\. A view of the frequency-control panel is shown in figure 18 and the circuit in figure 17. This circuit is designed to. keep the marking audio frequency delivered to the AN/FGC1l equipment by the radio receivers within +50 cycles of 2125 cycles. If the frequency deviates from 2125 cycles, a d-c voltage appears in the output of this circuit which causes a compensating change in the frequency of the radio-receiver output. The marking frequency passes through the IN filter to the control grid of tube V2 which amplifies it and it is further amplified in tube V3. The output of V3 contains two branches, In one branch a portion of the output passes through a Q.l-microfarad capacitor and a potentiometer which impresses one-half of the output voltage on the plates of double diode V4. The cathode of V4 is biased about +23 volts by means of the 130-volt supply acting through a potentiometer. If the peak voltage of the a-c output of tube V3 exceeds about 46 volts, therefore, pulses of current will pass to ground through V4, increasing the charge of the 0.1-microfarad capacitor. As in other similar AVC circuits, the resulting current through the resistor-capacitor network which is connected between the plates of V4 and ground impresses a negative potential on the grid of tube V2. This is a variable gain tube, and so its gain is reduced. Thus tube V4 and its associated circuit acts as an automatic volume control and maintains the output of V3 substantially constant with a peak voltage somewhat greater than 46 volts. A negative potential is impressed on the control grid of tube V1 by the AVC circuit, which is twice the value impressed on V2. When V3 has its above normal output, this potential is sufficient to disable V1.

\<u\>b.\</u\> If the radio receivers are so far out of tune that the received frequency will not pass through the IN filter, i.e., if it is outside the limits of about 1600-2600 cycles, tube Vl will be active. This tube acts as a bypass of the IN filter and the circuit constants are such that the loss through this bypass is greater than the loss in the pass band of the filter. The automatic-frequency control, responding to this frequency, will bring the received frequency within the pass band of the filter and Vl will then be disabled, as explained above.

- c\. The second output of V3 is impressed on a high-pass and a low-pass filter in parallel, which act as a discriminator. These filters are adjusted to have the same losses at 2125 cycles by the FREQ ADJ knob. The outputs of the two filters are rectified in V5, which is a double diode connected to form two half-wave rectifiers. When the frequency is 2125 cycles, equal currents pass through the two diodes and so no voltage exists across the output terminals. If the frequency is lower than 2125 cycles, it passes freely through the upper filter to the upper diode whereas the lower filter allows little or no current in the lower diode. Thus the upper output terminal has a positive potential with respect to the lower terminal. Similarly, if the frequency is higher than 2125 cycles, the lower terminal is positive with respect to the upper. Since the latter is grounded, the upper in this case will be negative with respect to ground.
- d\. The output delivered to the controlled oscillator is ±1 volt for a frequency departure of about ±60 cycles from 2125 cycles. This control voltage acts upon the tuning of the intermediate frequency oscillator of the radio receivers to keep the marking frequency approximately 2125 cycles and it is expected that the maximum deviation from this value will be approximately 50 cycles. If one volt in the control pair causes a change in frequency of 1000 cycles in the radio receivers, and if the uncontrolled frequency is 2125 + 1060 cycles the control voltage tends to increase to a value much greater than -1 volt. But as it increases, the intermediate oscillator changes

frequency in the direction to decrease the output frequency. When the control voltage reaches -1 volt, the output frequency will have decreased 1000 cycles, establishing equilibrium, and so the controlled frequency will remain 2185 cycles (2125 cycles plus the 60 cycles necessary to make a 1000-cycle correction). The circuit controls the marking frequency in the range 2000 cycles below to several thousand cycles above 2125 cycles. The maximum voltage in the control pair is about 8 volts.

- e\. The automatic-frequency-control circuit will tune the receiver in 1 or 2 seconds if the transmitter is energized after being "off the air" for over 10 seconds. If under operating conditions, however, the frequency should suddenly be changed several hundred cycles, it would take about 10 seconds for the receiver to be retuned, because the delay circuit associated with the control grid of tube Vl must discharge before this tube can become active. A steady spacing signal lasting about 5 seconds can be sent without causing the received frequencies to depart excessively from the correct value. If this signal is prolonged about 10 seconds, the receiver tuning will be changed so that this space becomes approximately 2125 cycles. It will then require a steady mark of 10 seconds for the correct tuning to be re-established. A steady spacing signal lasting over 5 seconds, therefore, should be avoided.
- $\underline{\mathbf{f}}$ . The circuit is connected to both Channels A and B at the radio receiver outputs. The circuit can be made inoperative by turning the AFC knob to OFF. The DISCHG button is provided to short-circuit the output momentarily when testing, in order to save the time which would otherwise be required for the 32-microfarad capacitance to be discharged.

## 21. REGULATED TUBE RECTIFIER.

- \(1\) All a-c heater current for tubes and all 130-volt d-c power, except that used in the circuits associated with the contacts of the receiving relay, are furnished by either the X-61680B or X-61680C Rectifiers. They are identical except as pointed out herein and will be referred to as the B and C rectifiers. A front view of the rectifier B is shown in figure 19. For this application, these rectifiers will operate satisfactorily on input voltages of 103 to 127 or 207 to 253 volts alternating current in temperatures from -20F to +120F. The rectifier B is for 50-60 cycles and the rectifier C is for 25-60 cycles.
- \(2\) These rectifiers should not be used to float a storage battery unless means are provided externally to prevent the output current from exceeding the rated value when the rectifier is started while battery voltage is low.

[Figure, page 55]

Figure 19 - Rectifier B Panel, Front View

- \(3\) The wiring, tubes, terminal strips, etc., are on the front of the rectifier panel and are protected by a cover with a cover switch to kill high d-c voltages when the cover is removed.
- \(4\) Output d-c voltage is regulated and may be adjusted with a screwdriver or coin applied to a slotted shaft which extends through the cover or can be reached through a hole in the cover. The a-c outputs of all rectifiers are unregulated.
- \(5\) The transformer coils are cross-connected at terminal strip AC for 115- or 230-volt input as per the. instruction plate located below the terminal strip. (The instruction plate designations are respectively 120 and 240 volts.)
- \(6\) Input fuses are located on the subpanel with terminal strip AC and the rating of the fuses (3 amperes) is stamped on the subpanel, The fuses are removed by unscrewing the fuse mounting cap. Spare fuses are mounted in fuse holders at the top of the bay. :

### b. Rectification,

\(1\) A functional diagram of the rectifier circuit is shown in fig= ure 20. In AN/FGCl equipment, the cutout relay, shown connected to lugs 4 and 6, is omitted and therefore negative potential must not be connected to

[Figure, page 56]

Figure 20 - Regulated Tube Rectifier Circuit the output of the rectifier (or to the loop circuits of the AN/FGC1 equipment), as the electrolytic capacitors would be damaged when the rectifier power was shut off.

\(2\) The rectifier circuit uses two gas-filled, 3-element rectifier tubes, one of which conducts during the positive half cycle and the other during the negative half cycle to give full-wave output. The filaments are directly heated by secondary windings 11-12 and 10-11 of transformer T1. Plate voltage is supplied from secondary windings 6-7 and 7-8 for d-c output of 120 to 130 volts.

### c. Regulation.

- \(1\) The regulator for the d-c output is composed of three parts: The potentiometer consisting of fixed resistors A and B, and rheostat R, the reference voltage circuit described in paragraph $\underline{d}$ below, and varistor H which furnishes line voltage compensation.
- \(2\) Resistors A and B, and rheostat R are connected across the d-c output so that the current in them is proportional to the output voltage.

21 SIGNAL CORPS

Resistor A, the 2-3 section of rheostat R, the reference voltage across capacitor F, and the output of varistor H are connected in series between the filaments and the grids of the tubes, resulting in a grid bias of about -3 volts.

- \(3\) Rheostat R can be adjusted by trial so that the grid voltage is just enough negative to cause the tubes to fire over enough of each a-c cycle to maintain the desired voltage. When output voltage increases, the current in resistor A and rheostat R also increases to make the grid bias more negative, which decreases the firing time and the output voltage to bring it back to the regulated value. A decrease in output voltage has the opposite effect.
- \(4\) As mentioned above, the output of varistor H is in the grid-control circuit. Its input is connected to the 15-16 secondary coil of transformer Tl so that its supply voltage varies with changes in the applied a-c power. Its output variation is just sufficient to change the grid bias voltage as required to compensate for the change in plate voltage due to line voltage variations.
- \(5\) There is a common grid circuit for the two tubes, and resistors E and F isolate one grid from the other and limit the grid currents.
- \(6\) A time-delay timer TD, is provided to delay firing of the tubes until the filaments of the tubes have heated to operating temperature. When power is first connected to the rectifier, the tube plates are energized but the timer is closed through contact C, thereby omitting the reference voltage circuit and connecting the grids through varistor H direct to rheostat R, to leave the grid too negative for the tube to fire. When power is connected to the rectifier, a snall motor in the timer starts to rotate and, after the delay interval, operates the timer contacts to open C and close O. This switches in the reference-voltage circuit and normal operation begins, as evidenced by a glow from the tubes and output from the rectifier.

### d. Reference Voltage.

- \(1\) A reference voltage of constant value is required. In these rectifiers, the reference voltage is furnished by an auxiliary regulated rectifier supplied as part of the main rectifier and connected in the grid-control circuit so that its voltage opposes the voltage from the potentiometer and varistor H. The auxiliary rectifier consists of secondary 13-14 of transformer Tl, varistors A and B connected as a full-wave rectifier, resistors D and J in series with the varistor input and a constant voltage shunt (thermistor T in series with resistor C) across the d-c output of the auxiliary rectifier.
- \(2\) An increase in current through thermistor T causes a decrease in the voltage drop across its terminals and the same current flowing through

resistor C causes an increase in the voltage drop across its terminals. A decrease in current would have the opposite effect. T and C have been selected so that the increase in drop across one compensates for the decrease across the other, and the total voltage drop across the two in series as well as the output voltage of the auxiliary rectifier remains practically constant.

\(3\) As the current in T and C changes with line voltage variations, there is a corresponding change in the current through the input resistors D and J. The resulting voltage drops across the input resistors assist in compensating in the auxiliary rectifier for line voltage changes and maintaining a constant reference voltage.

### BAe at Lhe Ys ,

- \(1\) Retardation coils L3 and L4 with capacitors H and Hl suppress radio-frequency noise generated inthe tubes. Capacitors Dl, Dé, and I, together with the electrostatic shield in transformer Tl, keep carrier and radio-frequency noise originating within the rectifier from being carried out of the rectifier case over either the a-c or d-c leads.
- \(2\) The ripple in the d-c output is suppressed by a 2-stage filter. The first stage consists of retardation coil L and a set of capacitors. On the rectifier B this set consists of six capacitors CltoC6 with a combined capacitance of 750 microfarads. Onsthe rectifier, Co this).set". consists jof seven capacitors Cl to 07 with a combined capacitance of 1400 microfarads. The second stage consists of retardation coil L2 and two capacitors C'7 and C8 onthe rectifier B with a combined capacitance of 20U microfarads and three capacitors C8 to 010 on the rectifier C having a combined capacitance of 600 microfarads. The coil L2 is omitted when only telegraphis supplied but, when used, it is in the ungrounded output lead. On combined plate and telegraph, the telegraph output is taken off between the filter stages so that noise from the telegraph will not be applied to the plate output.
- \(3\) Capacitor B effectively by-passes the potentiometer for sudden changes in output voltage, thereby making the grid-control circuit more re-Sponsive to rapid changes in load.
- \(4\) Capacitors A and F with resistor G filter the ripple introduced by varistors A, B, and H, thus preventing it from being applied to the grids of the tubes.

### f. Tube Operation.

\(1\) Fhe tubes are of the 3-element, gas-filled type and the point in the a-c cycle at which they start firing (conducting current) is controlled by the negative grid bias or difference between the voltage of the grid and the filament. In general, the greater the negative grid bias the higher the plate voltage must be before the current starts to flow, but for any tube there is a critical grid negative bias beyond which the tube will not fire. After starting to fire, a tube continues to conduct current for the rest of the a-c half-cycle and the output current, and therefore the maintained voltage, depends on how much of each half-cycle each tube is firing. Vl fires during one half-cycle and V2 during the other, which gives full-wave rectification. Changes in output voltage are reflected through the grid-control circuit to change the output and return the voltage to the regulated value.

- \(2\) At light loads it is not necessary for the tubes to fire every cycle as the electrolytic capacitors carry the load for a few cycles during which time the grid bias is enough to prevent firing of the tubes. When the output voltage decreases below the regulated value, the tubes fire again for a few cycles to recharge the capacitors. This type of operation is evidenced by a flicker in the glow within the tubes and vibration of the needle of the voltmeter. At extremely light loads, firing of one tube only is sufficient to maintain the output voltage at regulated value. Even at heavy load, and with the tubes loaded approximately equally, the glow from the tubes will not necessarily be uniform, due to variations in temperature and physical characteristics of the tubes.
- \(3\) Cathode trouble usually consists of open filament or low emis-Sion. With low emission the tube will glow and appear normal but still be unsatisfactory. Grid trouble may be high firing point or grid emission. High firing point is the condition where too high plate voltage is necessary to fire the tube. While this can be compensated to some extent by changes in the setting of rheostat R, the tube is inclined to be unstable at light loads and high line voltages. It should be replaced if causing erratic operation. Grid emission sometimes occurs due to cathode material which has been carried over to the grid. The effect of this is negligible until thempem. perature of the tube becomes high enough to cause this active material on the grid to give off electrons which causes thé 'grid to lose control, re-= sulting in high output voltage. This effect disappears as the tube cools so that satisfactory operation may be possible at light loads when it is not possible at full load.

### gs Auxiliary Filament Supply.

\(1\) Alternating current is also Supplied, as follows, to heat filaments and heaters of tubes in the associated equipment:

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Tl Secondary</th>
<th>Terminals<br />
"on</th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>Coil</td>
<td>8-point<br />
Strip</td>
<td>Volts</td>
<td>*Anperes</td>
</tr>
<tr>
<td>20-17</td>
<td>PAE aaa</td>
<td>LOR</td>
<td>a</td>
</tr>
<tr>
<td>19-17</td>
<td>4&amp;6</td>
<td>6.6</td>
<td>10</td>
</tr>
<tr>
<td>18-17</td>
<td>&gt; &amp; 16</td>
<td>6.4</td>
<td>10</td>
</tr>
</tbody>
</table>

<sup>\*</sup> Note that full ampere rating can be taken from only one a-c output at a time.

### h. Cover Switch.

\(1\) When the rectifier cover is removed, a cover switch SWl opens one side of the line to protect operating personnel from the relatively high plate voltages within the rectifier. The cover switch does not remove power-supply voltage from the 2-point input terminal strip A and if the a-c line lead connected to terminal 10 of this terminal strip is ungrounded, the fuses, terminal strip AC, transformer Tl primary terminals, and a-c wiring to timer TD will be alive even when the cover switch is operated. To avoid shocks and also destructive short circuits, disconnect the a-c supply before working on the rectifier unless a live circuit is necessary, as when taking point-to-point voltages.

[Figure, page 60]

Figure 21 - Disc-type Rectifier Panel, Front View, Cover Removed

## 22. DISC-TYPE RECTIFIER.

a\. The KS-5844 Power Unit which supplies 130-volt d-c power to the contacts of the receiving relay and to the receiving loop, is a full-wave, selenium-disc rectifier for changing nominal 115- or 230-volt, 25-60-cycle, a-c supply into 130±3 volt direct current, with maximum output 0.24 ampere. Figure 21 shows a front view of the disc-type rectifier panel.

[Figure, page 61]

Figure 22 - Disc-type Rectifier Circuit

[Figure, page 61]

Figure 23 - Receiving Relay

- \<u\>b.\</u\> A simplified schematic circuit is shown in figure 22. A single-pole, double-throw lever, accessible through a small hinged door at the control panel, permits the rectifier to be operated from either a 115- or a 230-volt a-c power supply. The rectified output voltage can be adjusted manually by turning the two knobs designated ADJ VOLTS located on the control panel, one controlling coarse and the other fine voltage adjustments by means of taps in the secondary winding of transformer T.
- \<u\>c.\</u\> The line-supply fuse, mounted on the control panel, can be readily replaced by removal of the cap over the fuse holder. A spare fuse is located in a holder adjacent to the working fuse.
- d\. The rectifier is provided with a 24-inch 2-conductor, a-c input cord, equipped with a polarized cap. A 4-point terminal plate for the above input leads and for the two d-c output leads is accessible at the front and left side of the rectifier when the cover is removed.
- e\. The selenium varistor Al-A4, having four stacks wired as a bridge, acts as a full-wave rectifier. Its output is filtered by a retardation coil L and two electrolytic capacitors Cl and C2. Resistor R3, bridged across the output terminals, serves as an artificial load for the rectifier to reduce the light-load voltage.

## 23. RECEIVING RELAY.

- a\. The receiving relay, shown in figure 23, is polar-type, i.e., it operates to one contact for one polarity of current through a winding and to the other contact for current in the other direction. The windings surround a permalloy armature, to one end of which contacts are fastened. The armature projects between two pole pieces, one of which is made a north pole, and the other a south pole by means of a permanent magnet. A rough explanation of the operation of the relay is as follows: Current through a winding in one direction magnetizes the armature, causing the end which passes between the pole pieces to become a north pole and the other end a south. The north pole is attracted toward the south pole piece. Current in the opposite direction magnetizes the armature in the opposite direction, causing it to be attracted toward the north pole piece. In the telegraph terminal, marking current flows through one winding to cause the relay to operate to the marking contact, whereas spacing current flows through an equal and opposite winding to operate the relay to its spacing contact.
- $\underline{\mathbf{b}}$ . If the permanent magnet is removed from the relay and replaced, its magnetic strength is weakened. Though the relay can usually be given an operating adjustment after that, the gaps between the armature and pole pieces will have to be made considerably smaller and more trouble will be experienced from magnetic particles in the gaps. Therefore do not remove the mag-

[Figure, page 63]

Figure 24 - Frequency-indicator Panel, Front View

[Figure, page 63]

Figure 25 - Frequency-indicator Circuit net unless necessary. Also do not place any magnetic metal across the magnet, as it may permanently alter its magnetization; this caution applies only to the magnet proper, not to other parts of the magnetic circuit.

c\. The contact screws are set sufficiently close together, relative to the pole pieces, so that the armature does not normally strike the latter. A flexible spring structure of the armature contacts tends to prevent chattering when it strikes the contact screws. There are two windings, each having 3200 turns and a resistance of approximately 135 ohms. An insulated shell or cover clamps over the base to protect the operating parts of the relay. Its use is essential to prevent magnetic dust and other particles from upsetting the relay adjustment.

The pole-piece screws project to either side of the armature through iron brackets and their distance from the armature is adjustable. A brass knob assembly (the brass may be replaced by some other material in later models) fits over these pole-piece screws and exerts a longitudinal tension on them which may be regulated in amount by turning the knurled heads. The clamping device consists of a spring disc with a conical rim which rests against a conical seat in the bracket. Its deformation ensures enough friction with the pole-piece screw so that the latter will retain whatever adjustment is made in turning it by means of a no. 340 tool. It further serves to keep the pole-piece screw in axial adjustment at all times. Use the fingers only in tightening the brass knob. If tightened with a tool, the seat may be damaged. If this seat should become damaged, as indicated by the failure of the relay to hold its adjustment, and no replacement part is available, thereafter tighten the knob firmly with pliers. Relay operation will be satisfactory but readjustment somewhat more difficult. The contact screws are also adjusted by means of the 340 tool.

## 24. FREQUENCY-INDICATOR CIRCUIT.

a\. A front view of the frequency-indicator panel is shown in figure 24, and a schematic drawing in figure 25. In this circuit, the marking and spacing carrier frequencies from an output branch of the limiter in channel A are modulated by a frequency of 2550 cycles. These are normally 2125 and 2975 cycles, respectively, and the difference product, normally 425 cycles, is separated from other products by a filter and passed through an inductance, the voltage drop across which is proportional to the frequency. This voltage is amplified and rectified, resulting in a direct current which is proportional to the frequency, and the indication of a d-c meter in the path of this current is a measure of the frequency. If the marking and spacing frequencies are normal, the center-zero meter will indicate zero. If they are symmetrically located about 2550 cycles and do not differ by 850 cycles, the meter deflection will be steady but will be negative (to the left of zero) if the frequency separation is less than 850 cycles, positive if greater. If the frequencies are not symmetrically located, the meter indications will be unsteady. The radio receiver is tuned to make the meter indication steady; if it then indicates more than ±15, the transmitter station should be notified that the frequency separation is wrong. The frequencies of channel B can be measured by patching its CURR LIM B jack to the FREQ IND IN jack, but this is not necessary, since the oscillators are common to the two receivers and ensure that the audio frequencies will be identical.

[Figure, page 65]

Figure 26 - Fuse Panel, Front View

[Figure, page 65]

Figure 27 - Outlet and Heater Box, Front View

[Figure, page 65]

Figure 28 - Outlet and Heater Box, Rear View

- \<u\>b. Oscillator.\</u\>—Referring to figure 25, the cathode of tube VA is connected to terminal 2 of the winding of an autotransformer OSC, and the full winding 1-3 is connected from the grid of the tube to ground. An alternating voltage existing in the cathode circuit, therefore, will cause an emf between terminals 1 and 3 of the transformer. Since this is impressed upon the control grid of the tube, this circuit forms an oscillator. The frequency is adjusted to be 2550 cycles at the factory by a capacitance of approximately 0.15 microfarad connected to the coil terminals.
- c\. Modulator.—The marking and spacing currents of about 2125 and 2975 cycles respectively pass from the CURR LIM A jack through a filter which attenuates frequencies above about 4000 cycles and a ZERO ADJ potentiometer to grid 8 of the tube VA. The modulation resulting from the interaction of these frequencies with the 2550-cycle oscillator frequency produces in the output:

2550-2125 = 425 cycles

2975 - 2550 = 425 cycles

A filter consisting of two coils with associated capacitors passes any frequency below about 1000 cycles and attenuates higher frequencies.

- d\. Discriminator.—From the output of the filter mentioned above, the 425-cycle current is connected to coil D through 30,000 ohms. The 30,000-ohm impedance is large compared to that of the 3.1 henrys in coil D and so the current will be substantially independent of frequency. Coil D acts as a discriminator, since the voltage drop across it will be directly proportional to the frequency; this proportionality is made more constant by a small bridged capacitance. It will be recalled that the output of the limiter is constant except during deep fades and is independent of frequency; the output of the oscillator too is substantially constant; and so the resulting modulation product will be substantially constant in amplitude. Therefore, the voltage drop across the discriminator is directly proportional to frequency and may be used to measure it. This voltage is applied to the control grid of tube VB.
- e\. Calibration.—When the CAL button is depressed, the grid of tube VB is connected to a potentiometer which is in parallel with the discriminator; the voltage then does not vary with frequency. This potentiometer is adjusted at the factory so that the voltage applied to the grid is the same as that across the discriminator coil for 425 cycles, and so causes the frequency indicator meter to indicate zero. The process of calibration, then, consists in depressing the CAL button and adjusting the ZERO ADJ potentiometer until the meter indicates zero.
- f\. Meter Circuit.—The 425-cycle current in the output of amplifier tube VB is rectified in a half-wave copper-oxide rectifier and the resulting

d-c voltage amplified by tube VC. The plate circuit forms one arm of a Wheat-stone bridge, the other arms consisting of resistances of 40,000, 200, and 200 ohms respectively, and the meter is connected across one diagonal. In the calibration process, the circuit has been adjusted to balance this bridge at 425 cycles; if the frequency is lower, the bridge will be unbalanced and the meter indication will be negative (to the left); for higher frequencies it will be positive. The deflections will be nearly proportional to the departure from 425 cycles and will be full scale for a departure of about 300 cycles. The frequency-indicator meter is sometimes located in the bay with the radio receivers to aid in tuning them. Frequencies may be measured at the telegraph bay by patching the D-C METER jack to FREQ IND OUT and turning the METER knob to D-C.

g\. Alarm Circuit.—The cathode of tube VC is connected to the control grid of tube VD through a one-microfarad capacitor. So long as the voltages from the discriminator due to marking and spacing signals are alike, they do not affect tube VD. When they differ, an impulse will pass through the capacitor to the control grid of VD at each transition between mark and space. Tube VD amplifies these impulses and they cause the ALM bell to sound if the frequency difference exceeds the allowable limit. The output potentiometer OUT can be adjusted so that the bell will respond at any desired departure from the correct frequency.

h\. Fuse Panel. - Figure 26 shows a front view of the fuse panel.

i\. Outlet and Meater Box.—Figure 27 shows a front view of this box and figure 28 a rear view.

## SECTION IV MAINTENANCE

## 25. GENERAL.

Service failures will be kept to a minimum by careful handling of the equipment during installation and operation and by exercising care in making field repairs and adjustments on the apparatus. Do not disturb the wiring any more than is necessary in testing or inspecting for troubles and, if a soldering iron is used, take care to prevent dropping splashes of solder on apparatus parts or wiring terminals. Keep the parts as free from dirt as possible by keeping the can covers on apparatus except when it is necessary to remove them for maintenance purposes. Also, do not keep open the doors of the cabinet unnecessarily.

## 26. TROUBLE ANALYSIS.

$\underline{a}_{\cdot}$ When trouble develops, and from a preliminary analysis of the condition, it appears that a particular item of equipment may be at fault, make the tests in paragraph 9 for that item in an attempt to find the cause of trouble.

\<u\>b.\</u\> In determining what item of equipment is at fault, it will be helpful to keep in mind the symmetry of this telegraph system. It contains two receiving channels which have identical electric circuits. Furthermore, each of these channels has marking and spacing branches which are similar except that they pass different frequencies. A convenient method for determining what item of equipment is causing the trouble is to "frog" the two channels at the various jacks, in turn, where this is practicable. For example, if there is reason to suspect that the trouble is in a detector, patch it into the good channel and patch the detector from the latter into the bad channel. If the trouble changes to the other channel, it is an indication that the suspected detector is in trouble.

- \<u\>c.\</u\> A suggested procedure in locating trouble follows. It need not be adhered to rigidly if experience or some clue as to the location of the trouble suggests a short cut. Before following this procedure, test the receiving relay or replace it by a spare, and make any simple tests which the nature of the trouble suggests.
- \(1\) If practicable, obtain printer signals or reversals, depending on the nature of the trouble, from the local transmitter and observe them in a printer, typing reperforator, or on the meter which measures loop current,

respectively. If the trouble is not present, it was probably at the transmitting end or due to unusual radio conditions. There is a possibility however, that it is in the radio receivers, since they will usually be receiving local signals at a much higher level than signals from the distant transmitter.

- \(2\) Patch DET OUT CH A jacks to REC REL IN CKT 1 jacks and repeat the tests. Repeat with DET OUT CH B jacks patched to REC REL IN CKT 1 jacks. This will determine whether the trouble is in channel A or B. If the trouble has disappeared, it is probably in the noise-suppression circuits or the wiring associated with these jacks. These patches disable the noise-suppression circuits. If the trouble is in both channels, it is presumably in the receiving relay circuit, the loop, or the substation equipment. To see if it is in the receiving relay circuit, patch in the no. 2 circuit by patching DET OUT CH A to REC REL IN CKT 2 and REL OUT 2 to REC LOOP jacks. Record the results of tests.
- \(3\) Frog the circuit by patching from PAD OUT of CHANNEL A to CH FILTS IN of channel B and PAD OUT of channel B to CH FILTS IN of channel A. Repeat the tests in paragraph (2) and record the results. If the trouble is in the same channel as it was before, it is behind the frogging point; if the trouble has changed channels, it is ahead of the frogging point. Remove all patches.
- \(4\) If the results obtained in paragraph (3) indicate that the trouble is ahead or behind the frogging point, frog at other points in turn which precede or follow, respectively, the PAD OUT jacks in the circuit, and repeat the tests in paragraph (2) recording the results, until the trouble is located. The patches required to frog at various jacks are given in the table below. Keep in mind that if the trouble changes from one channel to the other when the channels are frogged, as compared with the channel in which the trouble was located in paragraph (2), the trouble is ahead of the frogging point.

|                       |                  |                |
|-----------------------|------------------|----------------|
|                       | Patch From Jacks | To Jacks       |
| Frogging Point        | Channels A & B   | Channels B & A |
| Limiter input         | INP FILT OUT     | CURR LIM IN    |
| Limiter output        | CURR LIM OUT     | PAD IN         |
| Receiver output       | RAD REC OUT      | INP FILT IN    |
| Marking filter output | M CH F OUT       | ' M DET IN     |
| Spacing filter output | S CH F OUT       | S DET IN       |

\(5\) When the trouble has been located in an item of equipment, make a check test by patching that item into the good channel and replacing it by the corresponding item from the good channel, if jacks are available. For instance, if the trouble located in a limiter, interchange the two limiters by frogging at both input and output of the limiters according to the table in paragraph (4). If the trouble has now changed channels, it is in the equipment patched.

## 27. TROUBLE LOCATION.

- \<u\>a.\</u\> When it has been determined that there is trouble in a particular item of equipment, either by the nature of the trouble indication or by the procedures in paragraph 26, the next step is to determine the actual cause of the trouble such as a defective tube, wiring trouble, etc. To do this, make check tests, such as measuring the voltage from each vacuum tube terminal to ground or as specified otherwise, according to the table in paragraph 34. Test the vacuum tubes. Inspect the wiring and make continuity tests with an ohmmeter.
- \<u\>b.\</u\> A Western Electric Co. KS-8295 volt-ohmmeter or its equivalent, for voltage and resistance measurements, will probably be sufficient for most trouble location tests. This volt-ohmmeter may be used for measuring either a-c or d-c voltages or resistances and for checking capacitors for short circuits or grounds any other available volt-ohmmeter having an internal resistance of at least 1000-ohms per volt may be used.
  - CAUTION: Do not use a buzzer or other insensitive device for continuity tests as it may harm a coil. Safe direct current through any coil winding is the amount passed by 6 volts in series with 1000 ohns, connected to the winding. Do not send direct current through the 716C Receiver.

To check the loss in a pad, measure each component resistance and compare with values in the list of parts.

- c\. If a cathode-ray oscilloscope is available, it will be a useful testing tool for locating trouble. When similar items of equipment are available, for instance, those of channels A and B, the indications on the oscilloscope screen when connection is made to various parts of the good and defective equipment, in turn, and they are energized by steady signals or reversals, will usually show whether an item of equipment is in trouble.
  - d\. Trouble in Power-supply Units.

  <!-- -->

  - CAUTION: To avoid shocks and also destructive short circuits, disconnect the rectifier cords from the RECTIFIER outlets before working on the rectifiers, unless a live circuit is necessary, as when making point-to-point voltage measurements.
- \(1\) Tables in paragraph 33 give a list of indications of trouble in the power-supply units and the possible cause and remedy. When a-c supply to the rectifier is available but there is no d-c output, the fuses and tubes

are the first items to check. If the line fuse in the disc-type rectifier (KS-5844) is blown, attempt to find the cause of the failure before inserting a new fuse. If the input supply is 230 volts, see whether the toggle switch is in the right position. If the trouble is not found by inspecting the items given in the trouble location and remedy tables, check the point-to-point voltages in accordance with paragraph 33a or b.

- \(2\) When trouble is present and its cause has not been located by other checks, it may be desirable to make circuit continuity checks and check the resistance of the transformer, resistors, and retardation coils. D-c resistance values and in some cases tolerances are given in the list of parts (see par. 35). Tubes should be removed and a-c power disconnected before making resistance measurements. In some cases where parallel paths are present, it may be necessary to disconnect a lead before making resistance measurements.
- e\. Wiring Diagrams .- In locating trouble it may be necessary to refer to the wiring diagrams. In these diagrams (see List of Illustrations for fig. numbers) each piece of apparatus has the same designation as that stamped on the equipment, and the wiring terminals on each piece of apparatus are shown in their proper relative location as viewed from the wiring side. Some wiring diagrams employ the "airline" system of showing connections. With this system, each piece of apparatus is arbitrarily numbered and lines, called feed lines, representing the individual wires are carried a short distance and terminated at a common or base line running at right angles to the feed lines. These feed lines are marked with the color of the wire and have a number near the base line which is the same as the number of the piece of apparatus to which the other end of the wire connects. If two figure numbers appear on a feed line, it means that there are two wires one from each of the indicated figures. If the number "2" precedes the color code, both wires are of the same color. It is not necessary to trace a connection through the common or base line and no provision is made for doing so. By observing the color and identification number, it is possible to move directly to the other end of the wire. In addition to obvious color abbreviations, the following are used: BL for blue, BK for black, G for green, and S for slate or gray.

## 28. FUSE ALARMS.

When a fuse on the fuse-alarm panel blows, the buzzer sounds. The blown fuse is indicated by its glass bead being out of line with the beads of the other fuses. When the fuse is removed, the buzzer stops. In replacing a fuse, make sure that it is put in place right side up, otherwise the buzzer will not sound when the fuse blows. The color of the glass bead indicates the current rating of the fuse. This rating is also stamped on one terminal. The fuses in the rectifiers are not of the alarm type and the buzzer will not sound when one of these fuses blows.

[Figure, page 72]

[Figure, page 72]

U-type Relay, Top View

Y-type Relay, General View

Figure 29 - U- and Y-type Relays

## 29. RELAYS A, B, AND C.

- \(1\) These relays are in the receive relay circuit, figure 33. Relays A and C are U-type and relay B is a Y-type. U- and Y-type relays are of the same general type and the same class of mechanical requirements and methods of adjustment apply to both. Figure 29 shows typical relays of this type.
- \(2\) For field maintenance, no tests or inspection of these relays is recommended and the procedures and requirements covered in this paragraph need be used only if a relay fails to function properly in the circuit.
- \(3\) Relay maintenance involves cleaning of the relay parts and contacts, adjustment to meet mechanical requirements, and the further refinement of some of the adjustments if necessary to neet the electrical requirements. The electrical requirements are shown on the circuit requirement table in figure 34. An explanation of the information shown on the circuit requirement table is covered in paragraph b on the following page. In most cases, the electrical and mechanical requirements are specified under two headings, test and readjust. If a relay meets its test requirements, it is satisfactory for service. If, however, on investigation it is found that certain of the test requirements which may affect the performance of the relay in the circuit

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>NICH S</th>
<th></th>
<th colspan="2">REMARKS</th>
<th colspan="4">"BA"- BATTERY AND GROUND BOTH HAVE TO BE FURNISHED OVER TESTING LEADS. "BAT" BATTERY ALONE MUST BE FURNISHED OVER TESTING LEADS "CRO." GROUND ALONE MUST BE FURNISHED OVER TESTING LEADS "NGB" NON-GROUNDED BATTERY REQUIRED TO REVERSE DIRECTION OF CURRENT FLOW</th>
</tr>
&#10;<tr>
<td>TITLE</td>
<td>FLOW AUD</td>
<td>READJ.</td>
<td>MA</td>
<td>MAGNITUDE OF READJ CURRENT IN MILLIAMPERES</td>
<td>, F</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td>TEST</td>
<td>MA</td>
<td>MAGNITUDE OF TESTING CURRENT IN MILLIAMPERES</td>
<td>TEST NOTE NO." THEY CIVE SPECIAL NOTE NUMBER APPEARS.</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>CURRENT</td>
<td>SOAK</td>
<td>MA</td>
<td>STRENGTH OF CURRENT TO BE PASSED THROUGH WINDING TO ESTABLISH DEFINITE MAGNETIC CONDITION IMMEDIATELY BEFORE TEST OR READJUST</td>
<td>GIVE<br />
FIS.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>5</td>
<td>HECT</td>
<td>TTEST</td>
<td>FOR</td>
<td>FUNCTION OF RELAY TO BE TESTED. O=OPERATE; R=RELEASE; NO= NON-OPERATE</td>
<td>THE</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>ä</td>
<td>E TEST</td>
<td></td>
<td>INDICATES WINDING OF RELAY TO WHICH CURRENT FLOW REQMT. APPLIES</td>
<td>ER.</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>SEE</td>
<td>NOTE</td>
<td>5</td>
<td>REFERENCE TO TEST NOTES AT BOTTOM OF THIS TABLE</td>
<td>OTE</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>TEST</td>
<td>PREP</td>
<td></td>
<td>DESIGNATES WAY IN WHICH TEST SET IS TO BE APPLIED TO CIRCUIT. SEE NOTES IN "REMARKS" COLUMN FOR EXPLANATION OF SYMBOLS.</td>
<td>ST NG</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>PREPARATION</td>
<td>TEST CLIP DATA</td>
<td>E CONN. BAT. CONN GRD.</td>
<td>THE POINT OR POINTS IN THE CIRCUIT UNDER TEST TO WHICH BATTERY OR GROUND IS TO BE CONNECTED IN MAKING THE SPECIFIED ELECTRICAL TESTS. THESE POINTS OF CONNECTION ARE USUALLY THE WINDINGS OF THE FELTER. LETTERS IN PARENTHESES INDICATE APPARATUS TO WHICH CONNECTION IS REQUIRED.</td>
<td>HEADED "SEE<br />
WHICH TEST</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>CIRCUIT</td>
<td>BLOCK</td>
<td>INSULAT</td>
<td>BLOCK THE ARMATURE OF DESIGNATED RELAYS IN THE CIRCUIT IN EITHER AN OPERATED (6) OR NON-OPERATED (NO) POSITION.</td>
<td>AYS GFFG</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td>RM.</td>
<td>RVL</td>
<td>GAP BETWEEN CORE AND ARMATURE (OR NEAREST STOP PIN) GIVEN IN THOUSANDTHS OF AN INCH.</td>
<td>RED</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>MECH. REQ.</td>
<td>BSP CONT. ARM.</td>
<td></td>
<td>INFORMATION IN THESE COLUMNS MAY BE DISREGARDED SINCE THE INFORMATION IS GIVEN UNDER THE REQUIREMENTS FOR THE INDIVIDUAL RELAYS.</td>
<td>ST NOTES:<br />
THESE NOTES ARE REFERRED TO IN COLUMN<br />
CONDITIONS FOR TESTING RELAYS DEPOSITE</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>APPARATUS</td>
<td>11000</td>
<td>1000</td>
<td>MANUFACTURERS CODE NUMBER OF RELAY</td>
<td>NOTES:</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>TEST</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

Figure 30 - Explanation of Circuit Requirement Tables are not met, then the relay should be readjusted to meet the readjust requirements. The readjust requirements are more severe than the test requirements.

b\. Explanation of Circuit Requirement Table.—Figure 30 illustrates the headings of the circuit requirement table and explains the meaning of the usual entries in each column. The winding and spring numbers which appear in the "circuit preparation" columns in figure 34 correspond to the numbering of the terminals shown on the circuit and wiring drawings and an explanation of this numbering is described in paragraph c below.

### c. Winding and Spring Designations of U- and Y-type Relays (See Fig. 31).

\(1\) The contact springs and winding terminals are numbered consecutively from right to left facing the terminal side of the relay. The spring assembly of the top and bottom sides of the relays are each numbered in this sequence. On the schematic and wiring drawings, the top and bottom relay spring pileups are shown in this relative position with respect to the relay winding. The relay winding terminals on the drawings are followed by the letter T or B to indicate whether these terminals are aligned with the top or bottom spring terminal pileups.

### d. Cleaning Relays and Contacts.

\(1\) It is essential that relay parts and contacts be kept clean, since failure of the circuit is often traced to particles of dirt or lint between the contacts or to dirty parts. Covers are provided to reduce as far as possible the entry and accumulation of foreign materials to the working parts of relays. It is important that relay

[Figure, page 74]

Figure 31 - Winding and Spring Terminal Arrangement as Viewed From the Rear (Terminal Side), U- and Y-type Relays covers be kept in place except when necessary to remove them for maintenance purposes. When covers are replaced on relays they should be replaced right side up, as determined by the designations on the covers, in order to avoid depositing dirt and lint from the bottom of the cover on the relay contacts and parts. When relays are cleaned, the inside of the cover should be wiped clean, using a lint-free cloth.

\(2\) If there is evidence that a relay contact is not properly closed, this condition may be checked by bridging a test receiver (such as the 67B test set) across the springs of the contact through which current should be flowing. Absence of clicks or fluttering in the test receiver is evidence of a satisfactory contact. If the contact is unsatisfactory and on inspec-

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Ft<br />
RELAY</th>
<th>fo</th>
<th>8<br />
RELAY)</th>
<th>BF?</th>
<th>——<br />
y7——— RELAY<br />
C</th>
</tr>
&#10;<tr>
<td>TOP</td>
<td>BOTTOM</td>
<td>TOP</td>
<td>BOTTOM</td>
<td>TOP and BOTTOM</td>
</tr>
<tr>
<td>1/234<br />
fh</td>
<td>123<br />
7c<br />
38H</td>
<td>Aoi<br />
,<br />
J<br />
s<br />
'apie</td>
<td>wi<br />
3-9</td>
<td>f 23%.<br />
fit<br />
Spoolhead<br />
Springs<br />
iJ<br />
~3BR<br />
|</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Tension,<br />
Grams</td>
</tr>
</tbody>
</table>

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Requirements<br />
Spring<br />
Tension</th>
<th>Test</th>
<th>Readjust</th>
</tr>
&#10;<tr>
<td>springs<br />
be tensioned<br />
toward<br />
armature.<br />
shall<br />
All<br />
the<br />
gauge so that<br />
Apply the<br />
tip engages<br />
prongs<br />
both<br />
its<br />
of forked<br />
springs.<br />
springs<br />
apply<br />
On solid<br />
tip<br />
the<br />
of contact.<br />
of the gauge<br />
in front<br />
just<br />
Use<br />
the<br />
70J<br />
gauge.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>is measured<br />
Tension<br />
of springs<br />
marked<br />
with<br />
ARM OPR<br />
armature<br />
operated<br />
position;<br />
tension<br />
the<br />
in the<br />
of<br />
springs<br />
is measured<br />
armature<br />
other<br />
with<br />
all<br />
the<br />
in<br />
nonoperated<br />
position.<br />
the</td>
<td></td>
<td></td>
</tr>
<tr>
<td>The minimum<br />
armature<br />
tension<br />
measured<br />
back<br />
the<br />
as<br />
armature<br />
its back-stop.<br />
leaves</td>
<td>:<br />
18</td>
<td>Pa</td>
</tr>
<tr>
<td>designated A<br />
definite<br />
tension<br />
springs<br />
The<br />
have<br />
no<br />
requirement,<br />
the combined<br />
pressures<br />
other<br />
than that<br />
top and bottom A springs which produce<br />
pres<br />
of the<br />
against<br />
the armature<br />
(together<br />
with<br />
the<br />
D<br />
ure<br />
spring<br />
of relay A) shall<br />
be sufficient<br />
to meet<br />
the<br />
armature<br />
back tension<br />
requirement<br />
above.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Minimum<br />
measured<br />
tension<br />
of D springs<br />
spring<br />
the<br />
as<br />
leaves<br />
stud.<br />
the</td>
<td>8)</td>
<td>6</td>
</tr>
<tr>
<td>measured as<br />
Minimum tension ofB springs<br />
the contacts<br />
break.</td>
<td>18</td>
<td>20</td>
</tr>
<tr>
<td>Minimum<br />
tension<br />
of C springs<br />
measured<br />
spring<br />
the<br />
as<br />
spoolhead.<br />
tang leaves<br />
the</td>
<td>20</td>
<td>30</td>
</tr>
<tr>
<td>tension ofE springs measured as the<br />
Minimum<br />
contacts<br />
break.</td>
<td>28</td>
<td>30</td>
</tr>
</tbody>
</table>

Figure 32 - Spring Arrangements and Spring Tension Requirements tion it is found to be in mechanical adjustment, it should be burnished in accordance with paragraphs (3) and (4) below.

- \(3\) Contact Burnishing.—When necessary to clean the contacts, burnish them using a clean no. 266 blade of the no. 265C contact burnisher. It is very important to keep clean the blades of the contact burnishers and any thickness gauges which are used on the contacts. These should be wiped off with a clean dry cloth before being placed against each contact and frequently wiped with a clean cloth dampened with carbon tetrachloride.
- \(4\) In burnishing normally-open contacts, place the blade of the burnisher between the contacts, and operate the relay nlanually giving a slight pressure against the blade of the burnisher, at the same time moving the blade back and forth. The desired result is usually obtained by rubbing the burnisher between the contacts two or three times. In the case of nornally-closed contacts, the tension of the springs themselves will usually furnish sufficient pressure against the burnisher. On springs having heavy tension, lift one of the springs away to insert the burnisher.

### e. Mechanical Requirement.

\(1\) Tools and gauges referred to in the requirements for U- and Y-type relays in this paragraph are tabulated below. All codes are Western Electric Co. codes unless otherwise specified.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Tools</th>
<th colspan="2">Description</th>
</tr>
&#10;<tr>
<td>ATAA</td>
<td>hexagonal<br />
3/16"<br />
x 1/4"<br />
closed<br />
off-set<br />
wrench<br />
end</td>
<td></td>
</tr>
<tr>
<td>OOQ5A</td>
<td>adjuster<br />
thin<br />
Spring<br />
for<br />
springs<br />
(,.018")</td>
<td></td>
</tr>
<tr>
<td>OO7A</td>
<td>adjuster<br />
Spring<br />
springs<br />
for</td>
<td></td>
</tr>
<tr>
<td>required)<br />
(two</td>
<td>other<br />
than<br />
.013"</td>
<td></td>
</tr>
<tr>
<td>265C</td>
<td>burnisher<br />
Contact<br />
[see para<br />
graph<br />
29a(3)|</td>
<td></td>
</tr>
<tr>
<td>Gauges</td>
<td></td>
<td></td>
</tr>
<tr>
<td>70J</td>
<td>0-150<br />
gram<br />
gauge</td>
<td></td>
</tr>
<tr>
<td>131A</td>
<td>Thickness<br />
(consists<br />
gauge<br />
nest<br />
182-type<br />
gauges)<br />
a nest<br />
of<br />
of</td>
<td></td>
</tr>
<tr>
<td>Test<br />
Sets</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

Test Set I-181) or 85D Test Set and adjusting relays.

D-162269 Test Set (Signal Corps Current flow test set for testing <sup>(2)</sup> The spring arrangements and spring tension requirements are shown in figure 32.

- \(3\) Armature Travel.—To adjust the armature travel, insert the proper 132-type gauge between the armature and core with the long axis of the gauge parallel to the axis of the core. Turn the adjusting nut with the 474A wrench until friction is felt against the gauge.
- \(4\) Stud Gaps.—Stud gaps labeled T shall be a mininun of .006 inch. Stud gaps labeled S shall be a slight clearance when the armature is in the electrically-operated position \[see par. 29f(5)\] .
- \(5\) Contact Separation.—The minimum separation between each pair of contacts normally open or between each pair of contacts that are opened when the relay is electrically operated shall be .005 inch, except for the contact labeled U (see fig. 32) which shall be minimum .010 inch.
- \(6\) Contact Lake.—All normally-open contacts shall make when the relay armature is electrically operated against a gauge of .008-inceh thickness (132A gauge) placed between the armature and the core. All nornallyclosed contacts shall close before the relay armature has completed its backward travel toward the adjusting nut.

### f£. Adjustment of Springs.

- \(1\) Use the 505A spring adjuster for thin springs andthe 507A spring adjuster for the thick springs.
- \(2\) To adjust the position of springs to meet the contact separation, Stud gap, and contact make requirements, adjust the spring tang resting against the spoolhead. To do this, hold the spring with one 50%A spring adjuster placed above the spring tang and adjust the tang to the right or left as required with another 507A adjuster.

### (3) Spring Tension.

- \(a\) Spring tensions are specified in figure 32 on a mininum basis. They have, however, in the case of moving springs (springs which do not rest against the spoolhead) a direct bearing on the electrical performance of the relay and if they are greatly in excess of the specified mininum, the relay may fail to meet its electrical requirements, in which case the tension will have to be reduced. In readjusting, it is desirable to have as much tension in the moving springs as is consistent with meeting the other requirements. Attempt to distribute the tension of the moving springs proportionately between the top and bottom spring combinations.
- \(b\) If a spring is excessively bowed or bent or if there is not a noticeable clearance between springs, straighten the spring before adjusting to meet the spring tension requirement. To straighten a spring, span it with the slotted end of the proper spring adjuster just back of the bow or bend and while exerting pressure to the right or left, as required, draw the Spring adjuster forward the length of the bow. Repeat this operation as

required until the spring is approximately straight. Take care when making this adjustment to avoid tilting the spring.

- \(c\) To adjust a spring for tension, span it with the slotted end of the proper spring adjuster just back of the stud and slide the adjuster to the base of the spring. Adjust the spring by applying at the handle end of the tool, slight sidewise pressure to the right or left as required, thus tending to bend the spring at its base. Exercise care not to disturb adjacent springs and avoid twisting the spring.
- \(d\) If the desired tension cannot be obtained by adjusting as outlined in paragraph $(\underline{c})$ above, without bowing the spring too much, apply the proper spring adjuster to the spring just back of the stud and slide it back to the base of the spring. Then, draw the adjuster forward the length of the spring, meanwhile applying pressure as required so that the spring is formed into a slight gradual bow with its concave surface facing the armature. Then move the adjuster to the base of the spring and adjust as covered in paragraph $(\underline{c})$ . The magnitude of the bow to be formed in the spring must be learned by experience and should be such that when the final tension adjustment is made at the base the spring will be approximately straight.
- \(4\) Adjustment For Pressure of Armature Against Adjusting Nut.—If the armature is not held against the adjusting nut with the pressure specified in figure 32, increase the tension of the D and A springs which are tensioned against the armature as outlined in paragraph (3)(c) above. In making this adjustment, increase the tension of the spring farthest from the armature first and if the desired pressure cannot be obtained by adjusting this spring alone, adjust the other springs which hold the armature against the adjusting nut as required. It is not necessary to distribute the tension of all A and D springs in any particular combination equally. However, take care in making the adjustment that the combined pressure of the A and D springs of the top combination is approximately equal to that of the bottom combination. To check this, block the armature unoperated and place the tip of the 70J gauge against the spring nearest the armature. Read the tension when a clearance is noticeable between the stud and the armature.
- \(5\) \<u\>Buffer Springs.\</u\>—The buffer springs labeled X on relay B perform no useful function for this application. The spring tang of each of these springs should be so adjusted that there is a slight clearance between the stud and the spring when the relay armature is electrically operated.
- g\. Electrical Requirements.—When a relay has been adjusted mechanically, it should be checked with a current flow test set to make sure that it meets the electrical requirements. To do this, connect a current flow test set as indicated in the circuit requirement table and apply the current flow values. If the relay fails to meet the electrical check, adjust as

follows: To meet the operate requirement, decrease the tension of moving springs toward the minimum. If the requirement cannot be met in this manner, increase the stud gaps. To meet the release requirement, increase the tension of the moving springs. In all cases, however, keep the tensions within the requirements specified in figure 32.

## 30. RELAYS T AND P.

- a\. These relays are in the alarm circuit which is shown on the application schematic, figure 36. They are R-type relays of the same code and have a single make contact on the top and bottom. They should require little maintenance and need not be tested or readjusted unless trouble is suspected. If it becomes necessary to clean the contacts, follow the procedures outlined in paragraph 29d.
- b\. The following are the requirements to be used if it is necessary to adjust these relays.
- \(1\) The armature travel is shown on the circuit requirement table. To adjust the armature travel, insert the67A gauge between the armature and core and turn the adjusting nut with the 474A wrench until the gauge fits snugly. \|
- \(2\) Adjust the tension of the top and bottom springs resting against the armature stud with a 507A spring adjuster so that the pressure of the armature against the adjusting stud is about 10 grams.
- \(3\) The separation between the contacts when the armature is in the normal (unoperated) position should be a minimum of .005 inch.
- \(4\) The contact follow (the further movement of the springs after the ¢contacts have closed) should be about .004 inch.
- \(5\) Adjust the tension of the springs resting against the spoolhead with a 507A spring adjuster so that the tension measured with a 50J gauge is not less than 20 grams just as the spring tang leaves the spoolhead.
- \(6\) Check that the relay meets the electrical requirements, using a current flow test set.

### 3l.: RECEIVE RELAY.

a\. Polar Receive Relay (255A Relay) and Bell ALM.—The necessary information for adjusting this relay is given in the instruction book acconpanying the polar relay test set referred to in paragraph 10¢(3). The stmene required are included in the test set.

### b. Requirenents and Adjusting Procedures for Bell ALM.

\(1\) The following procedures assume that the bell is in the position it normally occupies on the panel, that is, gong to the right and clapper uppermost and that the cover has been removed. If the bell is removed from the panel for convenience in adjusting, spring tensions in paragraphs (5) and (6) below shall be measured with the bell in its normal position.

- \(2\) Tighten the flathead screws inthe terminal strip and temporarily renove the terminal connection screw D.
- \(8\) Examine the armature assembly for looseness of rivets which hold the armature spring to the armature proper. If these appear to be loose, renove the armature and tighten these rivets so that the springs are firmly held to the armature. The armature contact spring should be approximately parallel to the surface of the armature. ;
- \(4\) Replace the armature if it has been removed. With two roundhead armature mounting screws loosened, and with a .005-inch thickness gauge between the armature and the left pole face, hold the armature fully operated by applying pressure to the armature on a line midway between the two pole faces and tighten the armature mounting screws. Replace terminal screw D.
- \(5\) Adjust the armature tension spring with long-nose pliers until the pressure at the end of the spring is 150 +25 grams.
- \(6\) Adjust the tension of the spring which holds the armature in place by means of the long-nose pliers applied at the bend of the spring, so that the armature is tensioned away from the coils with a pressure of 20 to 00 grams measured at a point opposite the center of the right pole face.
- \(7\) Adjust the armature back stop bracket (opposite right pole face) until there is a .010-inch (+.001 inch) clearance between the armature stop pin and the right pole face with no current flowing in the coils.
- \(8\) Adjust the position of the gong and bend the armature extension if necessary, until the following requirement is met: With the armature fully operated and the gong screw tightened, the clapper should just clear the gong at a point about 1/16 inch from the open side of the gong.
  - \(9\) Repeat the test in paragraph 9m and make slight adjustment ofhe gong poSition and armature spring tension to obtain the most satisfactory sound of the bell.

## 32. POWER RECTIFIERS.

### a. Regulated Tube Rectifier.

\(1\) Timer.—The reset timer in the X-61680B rectifier is arranged for adjustment of the time of operation but this adjustment should not be changed. The timer requires no lubrication or contact maintenance. It should be replaced if its switch does not operate in normal operation time 'see par. 8e(4). after connecting the power and restore within 5 seconds after power is disconnected. Release time is 0.2 to 0.5 second. Operation and release are indicated by a slight click in the contact box. Restore time is the time required for the rotating disc to return to normal after power is disconnected. The amount of travel of the spring arm after operation of the switch, and measured at the end of the switch box, should be approximately 1/8 inch. This travel controls the release time and permits instantaneous operation of the rectifier after power failures of such short duration that filaments have not cooled. It need not be checked if the rectifier seems to be operating satisfactorily. Travel can be adjusted by loosening the lock nut on the stop screw on the spring arm and turning the screw, as required. The above also applies to the reset timers used on X-61680C rectifiers except that neither the operation time nor the travel of the spring arm after operation of the switch are adjustable.

- \(2\) Varistor Replacement.—Failure of a varistor may be caused by high voltage or a prolonged overload. Replace if the voltage readings are less than 8 volts for varistor H, less than 42 volts for varistors A and B, or less than 4.5 volts for varistor C used in rectifiers C.
- \(3\) Thermistor and Associated Resistor.—When thermistor T or resistor C is replaced, select the C resistor tap that agrees with the resistance value stamped on the thermistor being used.

<!-- -->

- \(1\) When the rectifier is connected to either a 115- or 230-volt a-c input power supply and there is no d-c output as indicated by the equipment neter, check for a blown line fuse. Should the fuse be blown, ascertain the cause of its failure before inserting a new one. If the input power supply is 230 volts, check the position of the toggle lever. If fuse and lever are satisfactory, check point-to-point voltage readings given in paragraph 33 to locate part of circuit not functioning. Check circuit continuity to locate a defective piece of equipment for replacement.
- \(2\) When making a continuity test, disconnect the input power from the rectifier, and where parallel paths are present in the rectifier circuit it may be necessary to disconnect one of the leads.
- \(3\) Replacement of Varistor.—Failure of the varistor may be caused by a high input voltage or by a prolonged overload on the rectifier. The varistor should be replaced when the d-c output voltage approaches the low voltage limit with the two adjusting switches turned to the extreme right or high-voltage position.
- c\. Electrolytic Capacitors.—Replace electrolytic capacitors in the power-supply units with new ones about 3-1/2 years after the date on the capacitor. If the rectifiers are not in use, operate them temporarily for 1/2 hour every 18 months to restore the film on the electrolytic capacitor

plates. These capacitors are marked Cl ito C8, Cl to Cl0, and Cl and C2, respectively, in rectifiers X-61680B, X-61680C, and KS-5844. Connect spare electrolytic capacitors to the positive 130-volt supply for 1/2 hour every 18 months. To do this, disconnect the power from the AN/FGCl equipment (dial 02 and check that the heater lamps light); connect the + terminal of the capacitor to the output of the regulated tube rectifier (not the KS-5844) through one of the 35R or 85S fuses. or 74E heat coils, and a mounting lug (negative terminal) to ground; connect power to the bay (dial 01) and leave for 1/2 hour; then disconnect the power again and wait a few seconds for the capacitor to discharge before removing the connections to the capacitor.

## SECTION V SUPPLEMENTARY DATA

## 33. POWER-SUPPLY UNITS.

### a. Regulated Tube Rectifiers (X-61680B and K-61680C).

Trouble Possible Cause (1) Trouble Location and Remedy.—If any of the following troubles are indicated itis suggested that the possible causes be checked in the order listed below: If trouble isnot found, check point-to-point voltages. (See paragraph (2) on the following page.)

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td>output<br />
voltage<br />
No</td>
<td>supply<br />
(no power<br />
interrupted<br />
supply<br />
may<br />
be<br />
A-c<br />
or<br />
fuse<br />
blown).</td>
</tr>
<tr>
<td></td>
<td>possibly<br />
because<br />
Cover<br />
switch<br />
open,<br />
cover<br />
can<br />
screws<br />
tight.<br />
not<br />
are</td>
</tr>
<tr>
<td></td>
<td>Grid<br />
of tube<br />
open.<br />
cap</td>
</tr>
<tr>
<td></td>
<td>capacitor<br />
Failure<br />
filter<br />
a main<br />
of<br />
Cl to<br />
08 or<br />
by shorting.<br />
C10<br />
Cl<br />
to</td>
</tr>
<tr>
<td></td>
<td>possibly<br />
Failure<br />
filament<br />
lighted<br />
of tube,<br />
but<br />
emission<br />
Replace<br />
from<br />
tube.<br />
tube.<br />
no</td>
</tr>
<tr>
<td></td>
<td>in telegraph<br />
operated.<br />
Relay,<br />
leg not<br />
if any,</td>
</tr>
<tr>
<td></td>
<td>operated.<br />
Timer<br />
TD not</td>
</tr>
<tr>
<td>output<br />
voltage<br />
Low</td>
<td>voltage<br />
supply<br />
may<br />
low.<br />
A-c<br />
be</td>
</tr>
<tr>
<td></td>
<td>[See par.<br />
21a(1)| :<br />
Load current may be too high.</td>
</tr>
<tr>
<td></td>
<td>emission in tube<br />
though<br />
lighted.<br />
still<br />
Low<br />
Re<br />
place.</td>
</tr>
<tr>
<td></td>
<td>Regulating<br />
circuit<br />
in trouble.<br />
may<br />
Try to<br />
be<br />
voltage<br />
rheostat<br />
raise<br />
lower<br />
with<br />
and<br />
R.</td>
</tr>
<tr>
<td></td>
<td>| See par.<br />
reference voltage.<br />
2ldand 32a(2)|<br />
Low<br />
é</td>
</tr>
<tr>
<td>voltage<br />
High<br />
output</td>
<td>voltage<br />
supply<br />
high.<br />
A-c</td>
</tr>
<tr>
<td></td>
<td>|<br />
emission.<br />
gif (anle<br />
Rheostat<br />
Grid<br />
par.<br />
R<br />
See<br />
control.<br />
has<br />
no</td>
</tr>
<tr>
<td></td>
<td>Regulating<br />
circuit<br />
in trouble.<br />
may<br />
Try to<br />
be<br />
voltage<br />
by moving<br />
rheostat<br />
change<br />
R.</td>
</tr>
</tbody>
</table>

Trouble

Possible Cause

Erratic output voltage

Tube has high firing point, \[see par. 21f(3)\] or there is other trouble in tube. Replace.

Trouble in reference voltage circuit.

Loose connections, probably at one of the capacitors.

### (2) Point-to-point Voltage Table.

- \(a\) These typical point-to-point voltages are based on the use of a Weston 772 analyzer which has 20,000 ohms per volt. If the high-resistance instrument is not available, a 1000-ohms per volt instrument may be substituted, using the largest scale that gives a good reading. They are also based on an a-c input voltage of 115-volts, 60-cycles, a 130-volt d-c load from output terminals 1 and 3 of 0.3 ampere and an a-c output at zero. Such voltages vary not only with input voltage and load but also with different apparatus such as tubes, varistors, capacitors, etc. Low resistance in the analyzer due to use of wrong scale or wrong instrument affects some readings materially.
- $(\underline{b})$ The cover switch SWl must be held closed while the voltages are being checked. A convenient way to do this is to make up locally a 1-5/8-inch C clip from light metal and insulate it with friction tape. The clip should be slipped over the end of the operated plunger and the rear of the switch box. Be sure to remove this C clip before replacing the cover and putting the rectifier back into service.

\<u\>VARNING:\</u\> DO NOT TOUCH LIVE TERMINALS WITH THE HANDS AS HIGH VOLTAGES ARE PRESENT. DO NOT ALLOW A TEST PICK TO TOUCH TWO METAL PARTS AT THE SAME TIME OR DESTRUCTIVE AND DANGEROUS SHORT CIRCUITS MAY OCCUR.

### (c) A-c voltages.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Reading</th>
<th>Connect A-c Terminals of Analyzer to Terminal</th>
<th>Use<br />
Analyzer<br />
Scale</th>
<th>Typical A-c Volts</th>
</tr>
&#10;<tr>
<td>Rectifier input.</td>
<td>l and 3 on AC terminal strip</td>
<td>250</td>
<td>115</td>
</tr>
<tr>
<td>Varistor A &amp; B input</td>
<td>2 of varistor A and 2 of varistor B</td>
<td>250</td>
<td>54</td>
</tr>
<tr>
<td>Varistor H input</td>
<td>15 and 16 transformer Tl</td>
<td>50</td>
<td>15</td>
</tr>
<tr>
<td>A-c output</td>
<td>6 and 5 of 8-point termi-<br />
nal strip 2 and 7 of tube</td>
<td>10</td>
<td>6.4</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Reading</th>
<th>Terminals<br />
Connect<br />
of<br />
A-c<br />
Terminal<br />
Analyzer<br />
to</th>
<th>Use<br />
Analyzer<br />
Seale</th>
<th>Typical<br />
A-c<br />
Volts |</th>
</tr>
&#10;<tr>
<td>Filament</td>
<td>2eand<br />
Ve<br />
sbiubeeVl<br />
7 0ot<br />
or</td>
<td>10</td>
<td>2.4</td>
</tr>
<tr>
<td>Varistor<br />
C input<br />
(rectifier<br />
C only)</td>
<td>transformer<br />
12<br />
and<br />
20<br />
on<br />
Tl</td>
<td>50</td>
<td>10</td>
</tr>
</tbody>
</table>

### (d) D-e Voltages.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Reading</th>
<th>of Analyzer<br />
+<br />
to Terminal</th>
<th>of analyzer<br />
-<br />
Terminal<br />
to</th>
<th>Use<br />
Analyzer<br />
Scale</th>
<th>Typical<br />
Dee<br />
Volts</th>
</tr>
&#10;<tr>
<td>Grid<br />
bias</td>
<td>capacitor<br />
of<br />
C3<br />
+</td>
<td>terminal<br />
Rear<br />
of<br />
capacitor<br />
A</td>
<td>20</td>
<td>2-4</td>
</tr>
<tr>
<td>Reference<br />
voltage</td>
<td>terminal<br />
Rear<br />
of<br />
capacitor<br />
F</td>
<td>terminal of<br />
Front<br />
capacitor<br />
F</td>
<td>50</td>
<td>42-50</td>
</tr>
<tr>
<td>Resistor<br />
A</td>
<td>capacitor<br />
C3<br />
of<br />
+</td>
<td>rheostat<br />
3,of<br />
R</td>
<td>50</td>
<td>31</td>
</tr>
<tr>
<td>Yaristor<br />
H out-<br />
put</td>
<td>O of timer<br />
TD</td>
<td>terminal<br />
Rear<br />
of<br />
capacitor<br />
A</td>
<td>10)</td>
<td>Lies</td>
</tr>
<tr>
<td>Resistor<br />
G</td>
<td>timer<br />
TD<br />
O of</td>
<td>terminal<br />
Rear<br />
of<br />
capacitor F</td>
<td>10</td>
<td>1.4</td>
</tr>
<tr>
<td>Retardation<br />
fo<br />
Bo ite</td>
<td>l of retardation<br />
Conte)</td>
<td>2 of retardation<br />
COl<br />
wid</td>
<td>10</td>
<td>3.8</td>
</tr>
<tr>
<td>Varistor<br />
C out-<br />
(recti<br />
put<br />
C only)<br />
fier</td>
<td>3 of varistor<br />
©</td>
<td>l of varistor<br />
¢</td>
<td>10</td>
<td>aes</td>
</tr>
</tbody>
</table>

### b. Disc-type Rectifier (KS-5844),

<sup>(1)</sup> Trouble Location Chart.—Should any of the following troubles develop, it is suggested that the possible causes be checked in the order listed. If trouble is not found, check point-to-point voltages.

|     |     |     |     |     |     |     |
|-----|-----|-----|-----|-----|-----|-----|
| Ţ   | 1   | 1\. | \_  | Ð   | U   | C   |
|     | 3   | 3   |     |     |     |     |

Trouble Possible Cause No d-c output voltage Blown line fuse. Failure of power supply. Open in line cord orin rectifier wiring. 115/230V AC switch or one of the voltage adjusting switches may not be making contact. Shorted electrolytic capacitor Cl or C2. Opened winding in transformer Torin retardation coil L. Low d-c output voltage Low a-c line voltage. 115/230V AC switch may be on 280-volt po-Sition when inputis ll5-volts alternating current. Rectifier discs may. be aging. High d-c output voltage High a-c line voltage. 115/280V AC switch may be on 115-volt po-Sition when input is 2380-volts alternating current. Resistor R may be opened. (High voltage will appear at light or no load only.) Erratic d-c output voltage Loose connection in rectifier wiring. Excessive noise on d-c \| Electrolytic capacitor Cl or C2 may be output too old. '(See par. S2c,) .

### (2) Point-to-point Voltages.

- \(a\) These voltage measurements vary not only with input voltage and load but also with different specimens of apparatus such as transformers, varistors, capacitors, etc.
- \(b\) All measurements are withthe rectifier operating at 1380-volts, 0.24-ampere, d-c output from a 115-volt a-c input.
- \(c\) To make measurements, remove the grilled cover secured at the front of the rectifier frame by two screws.

WARNING: DO NOT TOUCH LIVE TERMINALS WITH THE HANDS AS HIGH VOLTAGES ARE PRESENT. DO NOT ALLOW A TEST PICK TO TOUCH TWO METAL PARTS AT THE SAME TIME OR DESTRUCTIVE AND DANGEROUS SHORT CIRCUITS MAY OCCUR.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>A-c Voltages</th>
<th>Connect Voltmeter</th>
<th>Typical A-c Volts</th>
</tr>
&#10;<tr>
<td>Input voltage to transformer T</td>
<td>Across primary winding of transformer T</td>
<td>115</td>
</tr>
<tr>
<td>Input voltage to varistor</td>
<td>Across a-c input terminals of varistor</td>
<td>170</td>
</tr>
<tr>
<td>Varistor output</td>
<td>+ and - terminals of var-<br />
istor</td>
<td>133</td>
</tr>
<tr>
<td>Rectifier output</td>
<td>+ and - output terminals</td>
<td>130</td>
</tr>
<tr>
<td>Voltage drop across<br />
retardation coil L</td>
<td>Negative voltmeter lead to - terminal on varistor, positive voltmeter lead to - rectifier output terminal</td>
<td>3</td>
</tr>
</tbody>
</table>

## 34. VACUUM TUBE SOCKET VOLTAGES.

- \(1\) The voltages in the table in paragraph $\underline{b}$ below, are based on the use of a Western Electric Co. KS-8295 volt-ohmneter (resistance, 1000 ohms per volt). Due to allowable tolerances in the electrical constants of the apparatus, reasonable deviations from the values shown in the table may be expected.
- \(2\) When making some of the measurements, the initial indication on the meter will be higher than the steady state. In such cases, wait for a steady indication.
- \<u\>b. Preparation for Test.\</u\>—Adjust the rectifier voltage to 130 volts. Make all measurements with no input signal.

### c. Voltage Measurements.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Voltage<br />
Measured</th>
<th>Tube</th>
<th>Measure<br />
Between<br />
Terminals</th>
<th>Use VoltmeterScale</th>
<th>Approximate Voltage</th>
</tr>
<tr>
<th>Current Limiter</th>
<th>(See Fig.</th>
<th>42)</th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>Heater</td>
<td>IN</td>
<td>2-7</td>
<td>0-15 a-c</td>
<td>6.3</td>
</tr>
<tr>
<td>Plate</td>
<td>· IN</td>
<td>8-Grd</td>
<td>0-150 d-c</td>
<td>27</td>
</tr>
<tr>
<td>Screen</td>
<td>IN</td>
<td>6-Grd</td>
<td>0-150 d-c</td>
<td>23</td>
</tr>
<tr>
<td>Cathode</td>
<td>IN</td>
<td>5-Grd</td>
<td>0-15 d-c</td>
<td>.1.1</td>
</tr>
<tr>
<td>Heater</td>
<td>LIM</td>
<td>7-8</td>
<td>0-15 a-c</td>
<td>6.3</td>
</tr>
<tr>
<td>Plate</td>
<td>LIM</td>
<td>2-Grd</td>
<td>0-150 d-c</td>
<td>50</td>
</tr>
<tr>
<td>Cathode</td>
<td>LIM</td>
<td>3-Grd</td>
<td>0-15 d-c</td>
<td>16</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Voltage<br />
Lleasured</th>
<th>Tube</th>
<th>Measure<br />
Between<br />
Terminals</th>
<th>Voltmeter<br />
Use<br />
Seale</th>
<th>Approximate<br />
mov Oebaz es</th>
</tr>
&#10;<tr>
<td>Current<br />
Limiter</td>
<td>(Cont'd.)</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Cathode</td>
<td>AXP<br />
AMP<br />
AMP</td>
<td>2-7<br />
8-Grd<br />
5-Grd</td>
<td>O-15<br />
a-e<br />
0-150<br />
d-c<br />
0-15<br />
d-c</td>
<td></td>
</tr>
<tr>
<td>Detector<br />
(See</td>
<td>Fig.<br />
48)</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen<br />
Cathode<br />
Heater<br />
Plate<br />
Screen</td>
<td>SVA<br />
MVA<br />
or<br />
SVA<br />
MVA<br />
or<br />
MVA<br />
SVA<br />
or<br />
SVA<br />
MIVA<br />
or<br />
SVB<br />
or<br />
LIVB<br />
MVB<br />
SVB<br />
or<br />
SVB<br />
or<br />
MiVB</td>
<td>2-7<br />
8-Grd<br />
6-Grd<br />
o-Grd<br />
2-7<br />
3-Grd<br />
4-Grd</td>
<td>0-15<br />
a-e<br />
0-150<br />
d-e<br />
0-150<br />
a<br />
0-15<br />
d<br />
O-15<br />
a-e<br />
0-150<br />
d-c<br />
O-150<br />
d-e</td>
<td></td>
</tr>
<tr>
<td>Cathode<br />
Heater<br />
Plate<br />
Screen<br />
Grid<br />
Cathode</td>
<td>MVB<br />
SVB<br />
or<br />
VA<br />
VA<br />
VA<br />
VA<br />
VA</td>
<td>8-Grd<br />
2-7<br />
8-Grda<br />
6-Grd<br />
4-Grd<br />
5-Grd</td>
<td>O-15<br />
d-c<br />
Q-15<br />
a-c<br />
d-c<br />
QO-150<br />
0-150<br />
d-c<br />
d<br />
0-380<br />
0-150<br />
d</td>
<td></td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen<br />
Cathode<br />
Heater</td>
<td>VB<br />
VB<br />
VB<br />
VB<br />
VC</td>
<td>2-7<br />
8-Grd<br />
6-Grd<br />
o-Grd<br />
2-7</td>
<td>0-15<br />
a<br />
Q-150<br />
d<br />
0-150<br />
d<br />
0-150<br />
d<br />
QO-l5<br />
a</td>
<td></td>
</tr>
<tr>
<td>Plate<br />
screen<br />
Cathode<br />
Frequency</td>
<td>VC<br />
VC<br />
vc<br />
Indicator</td>
<td>8-Grd<br />
6-Grd<br />
o-Grd</td>
<td>0-150<br />
d-c<br />
O-150<br />
d-c<br />
0-150<br />
d-c</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Fig.<br />
(See</td>
<td>45)</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen<br />
Grid<br />
Cathode</td>
<td>VA<br />
VA<br />
VA<br />
VA<br />
VA</td>
<td>2-7<br />
3-Grda<br />
4-Grd<br />
o-Grd<br />
6-Grd</td>
<td>O-15<br />
a-c<br />
0-150<br />
d-c<br />
0-150<br />
d-c<br />
0-30<br />
d-ec<br />
O-15<br />
d-c</td>
<td></td>
</tr>
<tr>
<td>Heater<br />
Plate</td>
<td>VB<br />
VB</td>
<td>2-7<br />
8-Grd</td>
<td>O-15<br />
a-c<br />
0-150<br />
d-c</td>
<td></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Voltage<br />
=<br />
_liessured</th>
<th></th>
<th>Measure<br />
Between<br />
Tube' «| 'Terminals</th>
<th>Voltmeter<br />
Use<br />
Scale.»</th>
<th>of<br />
103<br />
Approximate</th>
</tr>
&#10;<tr>
<td>Frequency<br />
Indicator</td>
<td>(Cont'd.)</td>
<td></td>
<td></td>
<td>a</td>
</tr>
<tr>
<td>Screen<br />
Cathode</td>
<td>VB<br />
VB</td>
<td>6-Grd<br />
5-Grd</td>
<td>0-150<br />
d-c<br />
0-15<br />
d-c</td>
<td>6<br />
bers</td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen<br />
Cathode<br />
Suppressor<br />
Heater<br />
Plate<br />
Screen<br />
Cathode<br />
Automatic<br />
Frequency</td>
<td>vce<br />
VC<br />
VC<br />
VC<br />
VC<br />
VD<br />
VD<br />
VD<br />
VD<br />
Control</td>
<td>2-7<br />
8-Grd<br />
6-Grd<br />
5-Grd<br />
3-Grd<br />
2-7<br />
3-Grd<br />
4-Grd<br />
8-Grd<br />
(See Fig.<br />
49)</td>
<td>O-15<br />
a-c<br />
0-150<br />
d-c<br />
O-150<br />
d-c<br />
G-15<br />
d-c<br />
0-150<br />
d-c<br />
0-15<br />
a-c<br />
0-150<br />
d-c<br />
0-150<br />
d-c<br />
0-15<br />
d-ce</td>
<td>6.2<br />
130<br />
130<br />
One<br />
:<br />
130<br />
Geass<br />
Lay<br />
130<br />
60</td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen</td>
<td>V1<br />
V1<br />
Vl</td>
<td>2-7<br />
|<br />
8-Grd<br />
6-Grd</td>
<td>O-15<br />
a-c<br />
0-150<br />
d-c<br />
O-150<br />
d-c</td>
<td>Bo<br />
94<br />
18</td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen</td>
<td>V2<br />
V2<br />
Wire</td>
<td>2-7<br />
8-Grd<br />
6-Grd</td>
<td>O-15<br />
a-c<br />
0-300<br />
d-c<br />
0-300<br />
d-c</td>
<td>566<br />
24<br />
20</td>
</tr>
<tr>
<td>Heater<br />
Plate<br />
Screen<br />
Cathode</td>
<td>V3<br />
V3<br />
V3<br />
V3</td>
<td>2-7<br />
8-Grd<br />
6-Grd<br />
5-Grd</td>
<td>O-15<br />
a-c<br />
0-150<br />
d-c<br />
0-150<br />
d-c<br />
0-15<br />
d-e</td>
<td>06<br />
122<br />
130<br />
3.6</td>
</tr>
<tr>
<td>Heater<br />
Cathode<br />
Heater</td>
<td>V4<br />
V4<br />
any cs<br />
Ce</td>
<td>2-7<br />
8-Grd<br />
2-7</td>
<td>0-15<br />
a-c<br />
0-150<br />
d-c<br />
0-15<br />
a-c</td>
<td>3.6<br />
22<br />
ee 5</td>
</tr>
</tbody>
</table>

## 385. TABULAR LIST. OF REPLACEABLE PARTS.

### a. General.

\(1\) The table in paragraph 35¢c lists the replaceable parts for the Radio Teletype Terminal Equipment in nine groups according to the major components as follows:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>Corps<br />
Stock<br />
bie.<br />
No.</th>
</tr>
&#10;<tr>
<td>Automatic<br />
Frequency<br />
Control<br />
Unit</td>
<td>4TW61789-F1</td>
</tr>
<tr>
<td>Frequency<br />
Indicator<br />
Panel</td>
<td>4TW61789-Bl</td>
</tr>
<tr>
<td>Receive<br />
Relay Panel</td>
<td>ATW61789-E1</td>
</tr>
<tr>
<td>Detector<br />
Panel</td>
<td>ATW61789-D1</td>
</tr>
<tr>
<td>Current<br />
Limiter<br />
Panel</td>
<td>ATW61789-Cl</td>
</tr>
<tr>
<td>Rectifier<br />
Panels<br />
X-616808B</td>
<td>3H4956-10</td>
</tr>
<tr>
<td>X-61680C</td>
<td>3H4956-11</td>
</tr>
<tr>
<td>Dise-type<br />
Rectifier,<br />
Volts<br />
1380</td>
<td>3H4956-24</td>
</tr>
<tr>
<td>Equipment<br />
Cabinet<br />
'</td>
<td>~</td>
</tr>
<tr>
<td>Spare<br />
Fuse<br />
Panel</td>
<td>~</td>
</tr>
<tr>
<td>Terminal<br />
Strips</td>
<td>-</td>
</tr>
<tr>
<td>Strip<br />
Jack</td>
<td>-</td>
</tr>
<tr>
<td>Panel<br />
Fuse</td>
<td>-</td>
</tr>
<tr>
<td>Alarm<br />
liiscellaneous<br />
and</td>
<td>-</td>
</tr>
<tr>
<td>Utility<br />
Heater<br />
Panel<br />
Outlet<br />
and</td>
<td>-</td>
</tr>
<tr>
<td>liiscellaneous</td>
<td>-</td>
</tr>
<tr>
<td>Maintenance<br />
Tools<br />
liaterials<br />
and</td>
<td>~</td>
</tr>
</tbody>
</table>

- \(2\) The reference designations shown inthe first column of the List of Replaceable Parts (par. 35c) correspond to the designations shown in the schematic circuits. These designations are also stamped on the equipment or on the mounting adjacent thereto.
- \(8\) The explanation of the symbecls shownin the manufacturer's column (par. 35¢c) are explained in full together with the manufacturers! address in paragraph 35b, List of Manufacturers.

### b. List of Manufacturers.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Abbreviation<br />
35¢<br />
in Par,</th>
<th>Name<br />
|</th>
<th>Address</th>
</tr>
&#10;<tr>
<td>Alden</td>
<td>Products<br />
Alden<br />
Co.</td>
<td>Brockton,<br />
Mass.</td>
</tr>
<tr>
<td>Appleton</td>
<td>Appleton<br />
Electric<br />
Co,</td>
<td>Chicago,<br />
Ill.</td>
</tr>
<tr>
<td>Buss</td>
<td>Bussman<br />
lianufacturing<br />
Co.</td>
<td>Lous,<br />
ob.<br />
Mo.</td>
</tr>
<tr>
<td>C-H</td>
<td>Cutler-Hammer<br />
Inc.</td>
<td>Wisc.<br />
iiillwaukee,</td>
</tr>
<tr>
<td>Cinch</td>
<td>Lianufacturing<br />
Cinch<br />
Corp.</td>
<td>Chicago,<br />
ral,</td>
</tr>
<tr>
<td>US papa 38</td>
<td>Raynolds<br />
Devoe<br />
and<br />
Co., Inc.</td>
<td>uhh.<br />
Moric<br />
Hew.</td>
</tr>
</tbody>
</table>

|      |       |      |
|------|-------|------|
| Abbr | eviat | cion |
| in   | Par.  | 35c  |

Name

Address

Eby G-E H & H Hubbell IRC Jones K-K Kennedy Littel Mal Micro Ohmite Pwr Eq RCA Simplex W. E. Co. Y.E.&M.

H. H. Eby, Inc. General Electric Co. Arrow-Hart & Hageman Elec. Co. Harvey Hubbell, Inc. International Resistance Co. H. B. Jones Co. Kurz-Kasch. Inc. Kennedy Mfg. Co. Littelfuse, Inc. P. R. Mallory & Co., Inc. Micro Switch Corp. Ohmite Manufacturing Co. Power Equipment Co. R.C.A. Manufacturing Co. Simplex Wire and Cable Co. Western Electric Co. Westinghouse Electric & Mfg. Co.

Philadelphia, Pa. Schenectady, N. Y. Hartford, Conn. Bridgeport, Conn. Philadelphia, Pa. Chicago, Ill. Dayton, Ohio Van Wert, Ohio Chicago, Ill. Indianapolis, Ind. New York, N. Y. Chicago. Ill. Detroit, Mich. Harrison, N. J. Boston, Mass. New York, N. Y. East Pittsburgh, Pa.

### c. List of Replaceable Parts.

\(1\) Automatic Frequency Control Unit.

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>Х-61789F1</th>
<th>580<br />
580<br />
580<br />
580<br />
580<br />
580<br />
580<br />
580<br />
580<br />
580</th>
<th>231A</th>
<th>350C</th>
<th>231A</th>
<th>229c</th>
<th>231A</th>
<th>2.54.D</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th></th>
<th>ε</th>
<th>E</th>
<th>E</th>
<th>E</th>
<th>=</th>
<th>E</th>
</tr>
<tr>
<th>Function</th>
<th>This unit automatically restores the frequency to the proper limits in case it should deviate from these limits.</th>
<th>Blocking capacitor for control grid of vacuum tube Vi.</th>
<th>With especitor C reduces the ripple of the AVC potential applied to vacuum tube VI and with resistance W delays the action of AVC. With especitor B reduces the ripple of the AVC potential applied to vacuum tube VI.</th>
<th>Blocking capacitor in control grid circuit of vacuum tube Vi. Blocking capacitor in control grid circuit of vacuum tube V2.</th>
<th>Reduces the ripple of AVO potential applied to vacuum tube V2 and with resistor T delays action of AVC.</th>
<th>Screen grid by pass capacitor for vacuum tube V2.</th>
<th>By-pass capacitor to prevent inter-<br />
action between plate circuits of<br />
vacuum tubes VI and VC.</th>
<th>Blocking capacitor between plate circuit of vacuum tube V2 and grid circuit of V3.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>ATTOMATIC FREQUENCY CONTROL UNIT: An assembly unit which occupies the space of four mounting places and includes among choir items an 1700-2550-cycle bend-pass filter, its vectom tubes, output transformer, potentiometry, and two keys. All but one of the resistors and several of the capacitors are of the pigital type, (6-31/2" wide x 19" long.)</th>
<th>CAPACITOR: Fixed, paper laff 115% 250 w-v d-c at 25F to 100 manharet, toperature. Hermattally seemed in a wax-filled rectangular moth case lx <em>λ</em> − 1/<em>e</em><sup>−<em>κ</em></sup> × 5 − 1/<em>e</em><sup><em>κ</em></sup> . Two, 1/<em>e</em><sup><em>κ</em></sup> mounting substance of 1 × 1 − 1/<em>e</em><sup><em>κ</em></sup> × 5 − 1/<em>e</em><sup><em>κ</em></sup> . Two, 1/<em>e</em><sup><em>κ</em></sup> inconting above on 1 × 1/<em>e</em><sup><em>κ</em></sup> with berinable of terminals at same end of case. Same as 𝔽<sub><em>r</em></sub> I.</th>
<th>CAPACTURE: Fixed, paper, 3,4f ±15# 250 w-v d-c at 0°F to 150F anhiest temperature. Hermet-cally sealed in a war-filled becaugalar metal case 1-1/2° x 1-21/3° x 5-1/2° . Tro 11/3° wouthing studs on 1" centers and 7/8" insulated terminals at same and of case. Seem as E, G.</th>
<th>C.P.CITOR: Fixed, paper two units (0.6)<em>μ</em><em>μ</em> minimum to 0.6<em>μ</em><em>μ</em> maximum) 290 w-w d-c at ambient themperature of 2<em>π</em> to 1.5<em>μ</em> s. Hermographic of 1.2<em>π</em> to 1.5<em>μ</em> s. Hermographic metal case 4.5<em>μ</em> s. 1.1<em>μ</em> ? 1.1<em>μ</em> s. Two 1.4<em>μ</em> s mounting studs on 1<sup><em>n</em></sup> centers and 1.5<em>μ</em> ff remuining at amms end of case.</th>
<th>CAPACTIOR: Same as B.</th>
<th>CAPACITOR: Same as A.</th>
<th>CAPACITOR: Same as B.</th>
<th>CAPACHOR: Fixed, paper, 0.4524.136.50 w-v d-c at 22F to 150F and can temperature. Hermetically scaled in war-filled rectingular meth. ces 5-5/16.* L-1/2* 12/92*. Single mounting stat 15/32* long and 7/8* rabberinelized terminals at same and of case.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>4TW61789-F1</th>
<th>5DB1,229C</th>
<th>3DB3.13</th>
<th>3DA750-1</th>
<th>30B3.13</th>
<th>3DB1.229C</th>
<th>3083.13</th>
<th>3DA455</th>
</tr>
&#10;<tr>
<td>Reference<br />
Designation</td>
<td></td>
<td>⋖</td>
<td>д О</td>
<td>D1 20</td>
<td>βA</td>
<td>ßzq</td>
<td>O</td>
<td>ш</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manuiecturer's</th>
<th>2284</th>
<th>5463</th>
<th><strong>ે</strong> લ્ટર</th>
<th>401C<br />
1703µn£</th>
<th>4023<br />
65004F</th>
<th>401C<br />
1700mi</th>
<th>293A</th>
<th>4,010</th>
<th>269 <strong>4</strong></th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th>ž</th>
<th>ε</th>
<th>±</th>
<th>;</th>
<th>÷</th>
<th>e e</th>
<th>r.</th>
<th>÷</th>
</tr>
<tr>
<th>Function</th>
<th>Cathode by-pass capacitor for vacuum tube V3.</th>
<th>Blocking capacitor in AVC circuit.</th>
<th>With resistors U and V forms a timing circuit in the AVC.</th>
<th>Part of Migh page branch of discriminator.</th>
<th>Part of low-pass branch of dis-<br />
criminator.</th>
<th>Part of high-pass branch of dis-<br />
criminator.</th>
<th>With resistor AF alova the response of the control voltage to charges in current through the high-pass branch of the discriminator</th>
<th>With resistor AG slows the response of the control voltage to changes in current through the low-mass branch of the discriminator.</th>
<th>With resistor AH prevente hunting of "AFC circuit.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>CAPACITOR: Same as B except 2<em>μ</em>ℓ 115%.</th>
<th>CAPACITOR: Same as H except 0.1Af 115%.</th>
<th>CAPACITOR: "Same as A.</th>
<th>CAPACITOR: Fixed, stivered mice, 1700 <em>μ</em> c + 1/5 + 1 <em>μ</em> d) 500 wer date at allow to +165g and each transcretter. Recompliar molder phenol plants ( (−1)/<sup>4</sup> " x 27/52" x 9/52") with 1-1/2" tinned wire terminals at each end. See as P.</th>
<th>CiPACITOR: Fixed, silvered mice, 6500 <em>μ</em> uf ± (1% + 1 <em>μ</em> uf) 300 w-v d-c et = 40 <em>μ</em> to -16/ <em>μ</em> g ambient Semperature. Rectangular molded plant plantic (1-7/ <em>θ</em> " x 1=1/ <em>θ</em> " x 9/ <em>θ</em> 2") with 1-1/ <em>θ</em> " thined wire terminals at each and,</th>
<th>CAPACITOR: Same as M.</th>
<th>CARACTION: Fixed, paper Light 115%, however, de at -40% to 135% and the the compensature. Oil impressible and behavior and in rectangular metal case 4-23/52" x 4-15/46" x 4-12/5" x 70% to manufacting study as 3/4" x 4" centers. 77% to translate final attention of 3/4" x 4" phonol plastic. Same as 8, T, and U.</th>
<th>CAPACITOR: Same as Q.</th>
<th>CARACHOR: Fixed, paper, 7 <em>μ</em> f ±15 <em>μ</em> 400 w-v d-c at -40 <em>π</em> to +165 <em>π</em> anitan temperature. Oll imprepared and harmsteally sealed in a rectangular metal case 4-2 <em>π</em> /5 <em>π</em> ° x <em>k</em><sub>−1</sub> /5 <em>π</em> /5 <em>π</em> x <em>k</em><sub>−1</sub> /5 <em>π</em> /5 <em>π</em> x <em>k</em><sub>−1</sub> /5 <em>π</em> /5 <em>π</em> /7 verm monthing stude on 3/<em>μ</em> " x <em>k</em><sub>−1</sub> /7 <em>π</em> /4 <em>π</em> /7 receives. 7/8<sup>∘</sup> terminals insulated with phenol plastic</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>3DB2-7</th>
<th>3DA100-136.1</th>
<th>3DB1-229c</th>
<th>3DA1.700</th>
<th>3DA6.500</th>
<th>3DAL.700</th>
<th>53816-1.1</th>
<th>3DB16-1.1</th>
<th>3DB7-1.1</th>
</tr>
&#10;<tr>
<th>Reference<br />
Designation</th>
<td>در.</td>
<td>¥</td>
<td>- 1</td>
<td>×</td>
<td>Z</td>
<td></td>
<td>ø</td>
<td>æ</td>
<td>'n</td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>401C</th>
<th>D-166003</th>
<th>D-166130</th>
<th>D-165627</th>
<th>552 <strong>A</strong></th>
<th>547A</th>
<th>KS-8680</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>#. B. CO.</th>
<th>-</th>
<th>в.</th>
<th></th>
<th>±</th>
<th>×</th>
<th>=</th>
</tr>
&#10;<tr>
<td>Function</td>
<td>Slove the response of the control voltage to frequency changes, also roduces the effect of any interference in the frequency-control lead to the redio receiver.</td>
<td>Part of low-pass branch of dis-<br />
oriminator.</td>
<td>Part of Migh-pass branch discriminator.</td>
<td>Prevents interference outside of the band 1700 to 2500 ups from affecting the operation of the frequency control.</td>
<td>In off position disables the frequency-control circuit.</td>
<td>Discharges capacitors T and U.</td>
<td>Adjusts the loss of the low-pass branch of the discriminator to be the same as the high-pass loss at 2125 cps.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>CAPACITOR: Same as Q.</td>
<td>MINISTRABUTION: Inductance between terminals 1 and 4 with 2 connected to 3 and 4.01 ampers at 1000 ope frontein oil 1s 2.4cl houries maximum and 2.3f henries maximum, effective resistance 44.03, decreasistance at 68F 2640, Toroidal-type coil, permello, core, hermetically sealed in a rectanguar metal case 1 x 1-1/2 x 2-3/8". Two mounting stude on 1" contest and 7/8" terminals at same and of case.</td>
<td>COLL, RETARBATION: Inductance between texminals 1 and 4 with 2 connected to 5 and . On Ampers at 1000 cps through coll 1s 1 herry and resistance 142°, de-resistance 121°, Tycotala-Lype coll, permitted the restricted as 1 × 1 − 1/2<sup><em>n</em></sup> × 2 − 5/6<sup><em>n</em></sup> . Two mounting study on 1 centers and 7/6<sup><em>n</em></sup> the remainals at same end of case.</td>
<td>FILTR: Frequency band 1770 to 2480 ops, unbalanced to ground, designed to opsure between 6000 terminations. Retwirthin constant and capacitors enclosed in a rectangular motal case 1.5/81 × 6.41/516 × 5.41/61 with two mounting studie on 5.5/4 centres and 1.5/16<sup>4</sup> terminate at same end of case. Moisture-resistant.</td>
<td>KEY: Two transfer contacts, Black turnbottom type. Fits 13/50<sup>∘</sup> drilling. Single mounting lug 9/16<sup>∘</sup> x 13/16<sup>∘</sup> x 5 − 7/8<sup>∘</sup> oversil.</td>
<td>KEY; Single-wake contect. Nonlocking push-burton type. Fits 29/64" drilling. Single mounting lug. 9/16" x 13/16" x 5-41/64" over-ell.</td>
<td>POTENTIOMETER: 20,000 <sup>40</sup> ±105, 5 watts. Wire-vound, phenold insulating material, silver plate finish on contact shoe. Round metal case 1-11/5° diameter x 11/16° thick, 1/2" x 1/4" shaft and 7/16° terminals.</td>
</tr>
<tr>
<td>Steek No.</td>
<td>50816-1,1</td>
<td>301987-03</td>
<td>311987-30.1</td>
<td>321892-3.24</td>
<td>4c5105-52A</td>
<td>4c5105.47A</td>
<td>227281.1</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>H D</td>
<td>√ d M</td>
<td>8</td>
<td>NI</td>
<td>OFF-ON</td>
<td>DISCHG</td>
<td>Ą</td>
</tr>
</tbody>
</table>

\(1\) Automatic Frequency Control Unit. (Cont'd.)

<table style="width:100%;">
<colgroup>
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's</th>
<th>IS-8056B<br />
10,000</th>
<th>KS-8058B<br />
1000W</th>
<th>KS-8058B<br />
4700W</th>
<th>K.3-8056B<br />
1000</th>
<th>KS-8058B<br />
680W</th>
<th>K3-8056B<br />
2200 <sup>©</sup></th>
<th>KS-8058B<br />
h7,000</th>
<th>KS-8058c<br />
10,000W</th>
<th>KS-8058B<br />
10,000@</th>
<th>KS-8058B<br />
47,0000</th>
<th>KS-8059R<br />
15,000</th>
<th>KS-8058B<br />
12,0000</th>
<th>KS-8058B<br />
h7,000@</th>
</tr>
<tr>
<th>Manifactines</th>
<th>W. E. Co.</th>
<th>2</th>
<th>E</th>
<th>=</th>
<th>z</th>
<th>e</th>
<th>E</th>
<th>z</th>
<th>r</th>
<th>=</th>
<th>=</th>
<th>=</th>
<th>*</th>
</tr>
&#10;<tr>
<td>Function</td>
<td>Limits the shunting effect of the fre-<br />
quency-control circuit on Channel A<br />
receiver output,</td>
<td>Forms correct input impedance for IN</td>
<td>With resistor D forms a potentiometer to reduce the input voltage of vacuum tube VL.</td>
<td>With resistor C forms a potentiometer to reduce the input voltage of vacuum tube V1.</td>
<td>Supplies correct output impedance for IN filter.</td>
<td>Decresses the loss in the output circuit of vacuum tube VI through the shunt path to ground.</td>
<td>Reduces the output of vacuum tube <em>V</em><em>Δ</em><sub>•</sub></td>
<td>Crid leak resistor for vacuum tube V2.</td>
<td>With resistor K reduces the voltage on<br />
the screen grid of vacuum tube VI.</td>
<td>With resistor J reduces the voltage on the screen grid of vacuum tube ${\rm VI}_{\star}$</td>
<td>Plate circuit resistor of vacuum tube V1.</td>
<td>With resistor M reduces the voltage on the screen grid of vacuum tube W2.</td>
<td>With resistor M reduces the voltage on the screen grid of vacuum tube V2.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>RESISTOR: Fixed, 10,0000 <sup>4</sup> +54, -104, 1/2 watt, cylindrola glass filament resistance unit moided in phenol plastic compound. 3/16" diameter x 5/8" long. 1-1/6" axial wire lead at each end. Same as J, Z, AJ</td>
<td>RESISTOR: Same as A except 1000<sup>30</sup> +5%, −10% , 1/2 watt. Same as D.</td>
<td>RESISTOR: Same as A except 47000 45%, -10%, 1/2 watt.</td>
<td>FERISTOR: Same as B.</td>
<td>RESISTOR: Same as A except 680<sup>43</sup> +5%, -10%, 1/2 watt. Same as R.</td>
<td>RESISTOR: Same as A except 22000 45%, -10%, 1/2 watt.</td>
<td>RESISTOR: Same as A except h<sub>7, 000</sub><sup>40</sup> +5%, -10%, 1/2 watt. Same as K and N.</td>
<td>RESISTOR: Same as A except 10,0000 ±10%, $1/2~{\rm watt.}$</td>
<td>RESISTOR: "Same as A.</td>
<td>RESISTOR: Same as G.</td>
<td>RESISTOR: 'Same as A except 15,000 <sup>(3)</sup> +5%, -10%, 1/2 watt.</td>
<td>RESISTOR: Same as A except 12,000 <sup>4.5</sup>K , <sup>−10%</sup> , 1/2 watt. Same as AG.</td>
<td>RESISTOR: Same se G.</td>
</tr>
<tr>
<td>Stock No.</td>
<td>226610-7</td>
<td>326100-9</td>
<td>326470-12</td>
<td>326100-9</td>
<td>326068</td>
<td>326220</td>
<td>326647</td>
<td>324529</td>
<td>526610-7</td>
<td>226647</td>
<td>326615-46</td>
<td>526612-6</td>
<td>226647</td>
</tr>
<tr>
<td>| erence</td>
<td>4</td>
<td>ф</td>
<td>U</td>
<td>А</td>
<td>덜</td>
<td>Pe <sub>4</sub></td>
<td>ಲ</td>
<td>izi</td>
<td>Fo</td>
<td>4</td>
<td></td>
<td></td>
<td>K,</td>
</tr>
</tbody>
</table>

|               |
|---------------|
| (Cont'd.)     |
| Control Unit. |
| Frequency     |
| Automatic     |

\(1\)

<table style="width:100%;">
<colgroup>
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>K3-8058c<br />
0.1 megoim</th>
<th>KS-8058c<br />
0.47 megohm</th>
<th>KS-8058B<br />
680W</th>
<th>D-161699DB</th>
<th>KS-8058c<br />
0.18 megohm</th>
<th>KS-8058C<br />
0.1 megolm</th>
<th>KS-8058c<br />
1.5 megolm</th>
<th>KS-8058c<br />
0.15 megohm</th>
<th>KS-8058B<br />
10,000W</th>
<th>KS-8058C<br />
47,000</th>
<th>KS-8058B<br />
22,000W</th>
<th>KS-80583<br />
12,000 W</th>
</tr>
&#10;<tr>
<td>Manufacturer</td>
<td>W. E. Co.</td>
<td>=</td>
<td>=</td>
<td>E.</td>
<td></td>
<td>÷</td>
<td>=</td>
<td>· .</td>
<td>Ξ</td>
<td>=</td>
<td>=</td>
<td>E</td>
</tr>
<tr>
<td>Function</td>
<td>Plate circuit resistor for vacuum tube 72.</td>
<td>Grid leak resistor for vacuum tube V7.</td>
<td>Cathode bias resistor for vacuum tube V3.</td>
<td>Reduces the interaction between vacuum tubes TL, V2, and V3.</td>
<td>With capacitor E delays action of AVC.</td>
<td>With resistor V forms a potentiometer to reduce the AVV voltage applied to vacuum tube V2.</td>
<td>With capacitors B and C reduces the ripple of AVO potential applied to vacuum tube VI.</td>
<td>With resistor Y forms a potentiometer to reduce the signal voltege on the plates of Vacuum tube V4. With resistor X forms a potentiometer to reduce the signal voltege on the plates of Vacuum tube V4.</td>
<td>Cathode-bias resistor of vacuum tube 74.</td>
<td>Limits the positive cathode bias of vacuum tube <em>Ψ</em><sub>4</sub>,</td>
<td>Provides correct input impedance for low-pass branch of discriminator.</td>
<td>Provides correct input impedance for high pass branch of discriminator.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>RESISTUR: Same as A except 0.1 megoim ±10%, 1/2 watt. Same as U and V.</td>
<td>RESISTOR: Same as A except 0.47 megolm ±10%, $1/2~\rm watt.$ Same as AH.</td>
<td>RESISTOR: Same as E.</td>
<td>RESISTOR: Fixed, flat type, 3000 to ±5%, 5 watts. Wire-wound on core of hest-resisting material. Two momutaing studs on 1-15/16" centers. 1-1/2" x 15/6" x 4-21/2" verall. (Same as W.E.C., 16DB except it is moisture-resistant.)</td>
<td>RESISTOR: Same as A except 0.18 megohm ±10%, 1/2 watt.</td>
<td>RESISTER: Same as P.</td>
<td>RESISTOR: Same as A except 1.5 megolm #10%, 1/2 watt.</td>
<td>RESISTOR; Same as A except 0.15 megohm ±10%, 1/2 watt.</td>
<td>-RESISTOR: Same as A.</td>
<td>RESISTOR: Same as A except $\rm h_{7,000^{40}\pm10\%}$ , $\rm 1/2$ watt.</td>
<td>RESISTOR: Same as A except 22,000045%, -10%, 1/2 wait. Same as AD and AE.</td>
<td>RESISTOR; Same as M.</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>326700-72</td>
<td>325974</td>
<td>326068</td>
<td>526300-43</td>
<td>325971-1</td>
<td>326700-72</td>
<td>325991-14</td>
<td>325971</td>
<td>326610-7</td>
<td>326647-3</td>
<td>326622</td>
<td>326612-6</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>μ</td>
<td>্র</td>
<td>ρq</td>
<td>w</td>
<td>€-1</td>
<td>2 &gt;</td>
<td>æ</td>
<td>××</td>
<td>Ø</td>
<td>AA</td>
<td>AB</td>
<td>AC</td>
</tr>
</tbody>
</table>

\(1\) Automatic Forques, Control Wast. Cont'd.

<table style="width:99%;">
<colgroup>
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
</colgroup>
<tbody>
<tr>
<th>Nanwfacture<br />
Par' No.</th>
<th>KS-80-5B</th>
<th>0000,23</th>
<th>K3-8056C<br />
0.22 meec</th>
<th>K2058c</th>
<th>KS-8056c<br />
0.47 megc</th>
<th>KS-6058B<br />
10,000</th>
<th>D-263397</th>
<th>. D-166220</th>
<th>D-163145</th>
<th>687</th>
</tr>
&#10;<tr>
<td>Met til s toor t</td>
<td></td>
<td></td>
<td>F</td>
<td>F</td>
<td>F</td>
<td>=</td>
<td>ε</td>
<td>z.</td>
<td>, e</td>
<td>RCA</td>
</tr>
<tr>
<td>Function</td>
<td>Provides correct output impedence for low-pass branch of discriminator.</td>
<td>Provides correct output impedance for high-pass branch of discriminator.</td>
<td>With capacitor Q slows the response of<br />
the control voltage to changes in<br />
current through the high-pass branch<br />
of the discriminator.</td>
<td>With capacitor R slows the response of<br />
the control voltage to changes in<br />
current through the low pass branch of<br />
the discriminator.</td>
<td>With capacitor S prevents hunting of AFC circuit.</td>
<td>Limits the shunting effect of the fre-<br />
quency-control circuit on channel B<br />
receiver output.</td>
<td>For mounting resistons.</td>
<td>For connections between internal and<br />
external wiring of unit.</td>
<td>Connects the discriminator to the output of vacuum tube V3.</td>
<td>By-passes IN fliter when the signal<br />
frequency is owneide of 1700-2500<br />
cps.</td>
</tr>
<tr>
<td>Neme and Description</td>
<td>RESISTOR: Same at AB.</td>
<td></td>
<td>RECESTOR: Same as A except 0.22 megolm #10%, 1/2 watt. Same as AG.</td>
<td>FEGUROR: Same as AF.</td>
<td>RESISTOR: Same as Q.</td>
<td>RESISTOR: Same as A.</td>
<td>RESISTOR MOUNTING ASSEMBLY: 3 − 7/8<sup>∘</sup> x 3 − 7/16<sup>∘</sup> over-all. Seven eyelet terminals on each 5 − 7/16<sup>∘</sup> side. Two steel angle mounting brackets with mounting centers 3 − 1/2<sup>∘</sup> .</td>
<td>TEMMINAL STRIP: 1.9/32" x 1.15/32" x 1.9/16" over-all. Eight double-end terminals staggered on 5/32" centers, molded in blocks, phenol plastic base.</td>
<td>TRANST CRACE: Impedance ratio 50,000;150,000 between vindings (1-2) and (3-4). Winding (3-4) is designed to operate with approximately, on ameree d-c. With 3v at 200 cps across output, indexignee 1. Is hearife infinitum. Parasicoparation ratio between windings (3-4) and (1-2) is 1.77: maximum. 1.71 and imam. 2.71 and imam. 2.72 and (1-2) is 1.77: maximum. 1.72 and imam. 2.74 and (1-2) is 1.77: and (1-2) is 3</td>
<td>VACUON TUBE: Partode, sharp cutoff, c-prong metal tuke, 2<em>π</em><em>s</em>/<em>e</em><sup>−<em>χ</em></sup> × 1 − <em>ϵ</em>/18<sup><em>n</em></sup> diameter. Same as VE and V3.</td>
</tr>
<tr>
<td>Stock No.</td>
<td>),20v.E.E</td>
<td></td>
<td>325972</td>
<td>35000</td>
<td>125974</td>
<td>326610-7</td>
<td>229416</td>
<td>229408.4</td>
<td>$************************************</td>
<td>ZIIIo</td>
</tr>
<tr>
<td>reference<br />
Lectementon</td>
<td>9</td>
<td>킞</td>
<td>EV.</td>
<td>οχ</td>
<td>मु</td>
<td>Αŭ</td>
<td>,</td>
<td>ı</td>
<td>2720</td>
<td>τ <sub>λ</sub></td>
</tr>
</tbody>
</table>

|           |
|-----------|
| (Cont'd.) |
| Unit.     |
| Control   |
| Frequency |
| Automatic |

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>6537</th>
<th><strong>9</strong> #9</th>
<th>, 9н9</th>
<th>EXP-7086 <strong>b</strong></th>
</tr>
<tr>
<th>Manufacturer</th>
<th>RCA</th>
<th><strong>=</strong></th>
<th>=</th>
<th>CINCE</th>
</tr>
<tr>
<th>Function</th>
<th>Variable gain ampliffer vacuum tube. Ampliffer vacuum tube.</th>
<th>Rectifier tube in AVC circuit.</th>
<th>Rectifies the cutput of the discriminator.</th>
<th>Sockets for vacuum tubes.</th>
</tr>
&#10;<tr>
<td>Name and Description</td>
<td>VACULM TUBE: Pentode, sharp cutoff, 4-prong metal tube, 2-5/8" x 1-5/16" diameter, same as VI and VZ.</td>
<td>VACUNT TUBE: Twin dlode, o.5 filament voltage, 5 amperes filament current, 420v maximum inverse peak, .048 ampere par plate, d-o heater to achtede potential 350 maximum e-o plates voltage or plate RMS 150v maximum d-o cutinnt.</td>
<td>current per plate .008 ampere maximum 1-3/4" high x 1-5/10" diameter. Metal shell, seven prongs, used in octal socket.</td>
<td>VACUUM-TUBE SOCKET: 1-1/2" x 1-1/6" elliptical x 3/4" thick over-all, socket for 6-prong vecture tibe made of middled insulating material 1-1/8" diameter x 5/6" thick, two metal months lugs on opposite side of socket, serve holes in 10;8 on 1-1/4" centers, terminal extends approximately 1/4" beyond insulating material.</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>Tilo</td>
<td></td>
<td>OHO.</td>
<td>2200/5-10</td>
</tr>
<tr>
<td>erence</td>
<td>A 22 A</td>
<td>7A</td>
<td>- SA</td>
<td>,</td>
</tr>
</tbody>
</table>

### (2) Frequency Indicator Panel.

|  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|
| Manufacturer's | 7A | 553 **c** | 2343 | D-162051 |  | 402D 0.02 M.f | 402D 0.01 Mf | 402D 0,004 Af | 402D 0.003 Af |
| Manufacturan | W. E. CO. | Ε | E | E |  | ŧ | z | E | = |
| Throught on | Rings if difference between marking and spacing frequency is excessive. | Blocking capacitor for a-c meter circuit. | Limit amplitude of oscillation for vacuum tube VA. | Tuning capacitor for cacillator. | Tuning expectors for Sectifator, kequired number selected to tune Oscillator to proper frequency. |  |  |  |  |
| Mama ani Daamintin | MEXI.: Operating voltage d-c l4 volts to 40 volts, operating voltage a-c 29 volts to 50 volts, 50-60 top, d-resistance is approximately 2460 sfootive d-c resistance on a-c impedance during operation is approximately 752 u, 3-1/2 x 5-1/2 vev-all bank finished case with 3 black finished gong, equipped with retractile paring and seep, surface mounted, intended for d-c or a-c operation. | CAPACITOR: \$L\_{\rm A}\$ f ±15 \$\xi\_{\rm b}\$ , 250 w-v d-o at +32F to +150F annion: temperature. \$l^{\rm a}\$ x l-1/2" x 3-1/2" rottagolar metal case, hormosteally sealed, 15/16" rubbe-insulated terminals, wax-filled paper dislocatio, two 1/2" long mounting studs on \$l^{\rm a}\$ wax-filled horizontal conters, and staggered on $3/6$ " horizontal conters, studs and terminals on same ond of case. Same as \$E\_{\rm c}\$ and M. | CAPACITOR: 0.1Mf \$5%, 650 w-v d-c at +3cm to +150F annulum temporature. 3-9/16"x 1-1/2"x 1-1/2"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5"x 1-1/5 | CARACITOR: 0.1Af \#1/24 250 vv d-o at -log to +150F ambient temperature. 1-31/32" x 2-1/2" x 2-1/2" x 1/16" reconsequer metal case, normestend 3/8" seedled, slivered mice, mounting luge extend 3/8" from 11/6" sides and wer flumb with 11/5" x 2-1/4" side, terminals are pubber insulated and extend 25/32" beyond 11/15" x 2-1/4" side. | CAPACTICN: 1-7/8' x 1-1/8" x 9/32" rectangular, moided in plastic, slivered mica laminations, 1-1/2" tinned wire terminals at each end, | 0.02µf ±(5% + 1µµf) 300 w-v d-c at -40% i. +167F ambient temperature. | 0.01Af $\pm (5\% + 1\mu \text{Af})$ 300 w-v d-c at -40F to +16FF ambient temperature. | 0.004 Af $\pm (5 \% + 1 \mu \mu f)$ 300 w-v d-c at -407 to +1677 ambient temperature. | 0,003 $\mu$ f ± (5% + 1 $\mu\mu$ f) 300 w-v d-c at -40F to +16F ambient temperature. |
| S18. | 4C31OD | 3081.229C | 3DA100-135.1 | 32499,400 |  | 3DA20-51 | 3DA10-157 | 3DA4-31 | 3DA3-32 |
| Reference | AIM | Ą | д | U |  | c1, c2, c3, | 3 | 8 | G G |

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference<br />
Designation</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td></td>
<td></td>
<td>CAPACITOR: $1-7/8" \times 1-1/8" \times 9/32"$ rectangular, molded in plactic, silvered mice laminations, 1-1/2" tinned wire terminals at each end,</td>
<td>Tuning capacitors for oscillator, Required number selected to tune oscillator to proper frequency.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>8</td>
<td>3DA2-93</td>
<td>0,002 <em>μ</em> I ±(5% + 1<em>μ</em><em>μ</em> f) 300 W-V d-c at -hOF to +157F ambient temperature.</td>
<td></td>
<td>₩. छ. Co.</td>
<td>402D 0.002 ME</td>
</tr>
<tr>
<td>8</td>
<td>3DA1-94</td>
<td>0,001 <em>μ</em> f ±(5% + 1 <em>μ</em><em>μ</em> f) 300 w-v d-c at -h0F to +15TF ambient temperature.</td>
<td></td>
<td>z</td>
<td>402D 0.001, M.F.</td>
</tr>
<tr>
<td>010</td>
<td>5DA400-19</td>
<td>bOOμμε 1(5% + 1μμε) 300 w-v d-c at -hOF to +107F ambient temperature.</td>
<td></td>
<td>£</td>
<td>402D 400 MRS</td>
</tr>
<tr>
<td>C11</td>
<td>3DA300-11</td>
<td>300μμε 1(56 + 1μμε) 300 w-v d-c at .40F to +167F ambient temperature.</td>
<td></td>
<td>ŧ</td>
<td>402D 300 UME</td>
</tr>
<tr>
<td>CL2</td>
<td>3DA200-40</td>
<td>200, <em>μ</em> l 2(5% + 1 <em>μ</em> <em>μ</em> f) 300 W-V d-c at -h0 F to +15TF ambient temperature,</td>
<td></td>
<td>E</td>
<td>402D 200 MM F</td>
</tr>
<tr>
<td>C13</td>
<td>3DA100-93</td>
<td>100,442 1(9$ + 1441) 300 w-v d-c at -40F to +167F ambient temperature.</td>
<td></td>
<td>E</td>
<td>402D 130µµ €</td>
</tr>
<tr>
<td>A</td>
<td>3083.13</td>
<td>CAPACITOR: 3,4F 1154, 250 W-v d-c at +32F to +150F ambient temperature, 5-11/2" x 1-1/2" x 1-1/2" x x 1-1/2" x x 1-11/2" x tilled, paper dielectric, stud mounted. Same as F, G, and L.</td>
<td>Cathode by-pass capacitor for vacuum tube VA.</td>
<td></td>
<td>251A</td>
</tr>
<tr>
<td>Ы</td>
<td>30B1.229C</td>
<td>CAPACINUR: Same as A.</td>
<td>Blocking capacitor between output of vecum tube VA and grid circuit of vacuum tube V3.</td>
<td>Ε</td>
<td>55 <strong>3C</strong></td>
</tr>
<tr>
<td>[Ed</td>
<td>- 3083.13</td>
<td>CAPACITOR: Same as D.</td>
<td>Screen grid by-pass capacitor. With resistor G forms filter in screen grid circuit.</td>
<td>z</td>
<td>231A</td>
</tr>
<tr>
<td>Ö</td>
<td></td>
<td></td>
<td>Cathode by-pass capacitor of vacuum tube VA.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Ħ</td>
<td>30A200-5</td>
<td>CARACTIOR: 0.2 Af ±4%, 650 w-v d-c at +32F to +150F ambient temperature. 5-9/16" x 1-1/2" x 1-3/2" to +30F ambient temperature. 5-9/16" x 1-1/2" ax 1-3/2" to +150F ambigular machal case, hermically sendid, wax filled, paper disloctric, single mounting et al 13/5" long, 7/6" rubber insulated terminals on same and of case.</td>
<td>Blocking capacitor in plate circuit of vacuum tube VB.</td>
<td>ž.</td>
<td>2.34.A</td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>23kD</th>
<th>229c</th>
<th>251A ·</th>
<th>2290</th>
<th>364A</th>
<th>402D 0.012Mf</th>
<th>402D 0.2MI<br />
402D 0.008MI</th>
<th>401D 0.004 AF</th>
<th>401D 0.003,ME</th>
<th>401D 0.002 Af</th>
<th>401D 0.002 µt</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. B. Co.</th>
<th>t</th>
<th>:</th>
<th>r</th>
<th>E.</th>
<th>z.</th>
<th>± =</th>
<th>±</th>
<th>£</th>
<th></th>
<th>=</th>
</tr>
<tr>
<th>Function</th>
<th>By-pass a-c components of rectified currents from varistor A.</th>
<th>Blocking capacitor in test level circult.</th>
<th>Cathode by-pass capacitor of vacuum tube VA.</th>
<th>Blocking capacitor between vacuum tubes VC and VD.</th>
<th>Improve transmission of low-frequency impulsor through Off transformer.</th>
<th>Filter capacitor in output circuit of vacuum tube VA.</th>
<th></th>
<th>Files especieor in ouque carear or</th>
<th>Make voltage across retardation coll D proportional to frequency.</th>
<th>Filter capacitor in input circuit of<br />
frequency indicator.</th>
<th>Filter capacitor in input circuit of<br />
frequency indicator.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>CUPACITOR: 0.455 $\mathrea{\pi}$ = 2$\mathrea{\pi}$ = 0.9$\mathrea{\pi}$ = 1$\mathrea{\mathrea{\pi}$ = 1$\mathrea{\mathrea{\pi}$ = 1$\mathrea{\mathrea{\pi}$ = 1$\mathrea{\mathrea{\pi}$ = 1\( \mathrea{\ma</th>
<th>CAPACITOR: Same as A.</th>
<th>CAPACITOR: Same as D.</th>
<th>CAPACITOR: Same as A.</th>
<th>CAPACITOR: 0.38 Mt 410% -20%, 230 w-w d-c at O'T to 1.00 maintent remperature3-9/16' x 1-1/2' x 19/32" roctaggilar metal case, hermotically sealed, wax filled, paper distanceric, 9/16' rubber insulated terminals, single menting stud 12/32" long, stud and terminals on same end of case.</th>
<th>CAPACITOR: 0.012 <em>μ</em>ℓ ± (5# + 1 <em>μ</em><em>μ</em>ℓ ) 300 w-w d-c at +00F to +16/F ambient temperature. 1-7/8" x 1-1/8" k 1-1/8" hannestione, 1-4/2" timed whre terminals at each end, bracket mounted.</th>
<th>CAPACITOR: Same as P except 0.02 A.f. CAPACITOR: Same AA P except 0.008 A.f.</th>
<th>CAPACITOR: 0.004,Af ±(5$ + 1,4,4) 300 w-w d-c at 40gr to 4.5/ff ambient temperature. 1-1,4,4 x = 1,6,2 x 9/32", rectangular, molded phonol, x=1,5,2 x 9/32", rectangular, molded phonol, the serminals at each end.</th>
<th>CAPACITOR: Same as S except 0.003 <em>μ</em> S.</th>
<th>CAPACITOR: Same as S except 0.002 <em>μ</em> f.</th>
<th>CAPACITOR: Same as S except 0.002 Af.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>3DA455</th>
<th>3DB1.229C</th>
<th>3083.13</th>
<th>3DB1.229C</th>
<th>3ла400-5</th>
<th>3DAI2-4</th>
<th>5DA20-51<br />
3DA8-9</th>
<th>3Da4-32</th>
<th>3DA5-33</th>
<th>3DA2-94</th>
<th>3DA2-94</th>
</tr>
&#10;<tr>
<th>Reference</th>
<td>. حا</td>
<td></td>
<td>ij</td>
<td>×</td>
<td>N</td>
<td>Ω4</td>
<td>O' K</td>
<td>ഗ</td>
<td>E4</td>
<td>ħ</td>
<td>&gt; 3</td>
</tr>
</tbody>
</table>

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>P-164711</th>
<th>216A</th>
<th></th>
<th></th>
<th>218A</th>
<th></th>
<th>223A</th>
<th>2.38A</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th>ŧ</th>
<th></th>
<th></th>
<th>Е</th>
<th></th>
<th>F</th>
<th></th>
</tr>
<tr>
<th>Function</th>
<th>Oscillator tuning coil.</th>
<th>Jack for patching frequency<br />
indicator output of current<br />
limiter A.<br />
Jack for patching input of</th>
<th>frequency indicator.</th>
<th>Jack for patching frequency that-<br />
cator output of current limiter B.</th>
<th>Jack for patching approximately -6 dbm test level of 2550 cps.</th>
<th>Jack for patching approximately -50 dbm test level of 2550 cps.</th>
<th>Jack for patching a-o meter.</th>
<th>Jack for patching d-c meter.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>IMPUT TRANSPORMER: Autobransformer, impedance ratio between windings (1-3) and (2-3) is 75:1 and the inductance of winding (1-3) and (2-3) is 75:1 matchy 66 millihenries, der presidence of winding ling. 1-3 at 68ft sankimm 4.7 " ratio of transformation windings (1-2) (2-3) maximm 4.1 and 1.3 in x 1-1/8" x 5-3/8" reconsidiate metal case, hermetically seeled, motisture resistant, three 7/6" terminals on 1/2" centers, who mounting stude on 1 centers, toroidal type, malydenam permalioy core, toroidal type, malydenam permalioy core, terminals and stude on eams end of case, nuts and lockwashers furnished for mounting.</th>
<th>JACK: Five terminals viz. tip, alseve break contact on tip and extra set of break contacts. 9/16' x 1/3/6' x 1-5/5/2' over-all, mounts in 29/6' drilling, heavily insulated, singly mounted. Single amounts He is, mounting error furished, mounting centers horizonted 5/6' vertical 7/6', terminal of tip spring and one that makes contact with it exace two no. 16 Res Vires, other terminals take two no. 10 Res Vires, used with now. H7, 116, 116,</th>
<th>144, and similar plugs.</th>
<th>JACK: Three terminals as follows: one tip, one sleeve and one contact connected to tip which there are not not as the sear of far and the search of far and the search of far an</th>
<th>preass when plug is in jacks. 7) at 1,710 at 5-15/32" over-all, heavily insulated, singly mounted. Perminal of tip spring and of spring which makes contact with it are arranged to</th>
<th>accommodate two no. 16 B&amp;S gauge wires, one mounting lug, provided with mounting screws.</th>
<th>JACK. Two conductors, viz. tip and eleeve. 9/16" x 13/16" x 3-15/20" over-all, leavily inmulated, singly accurate arranged to accommodate two no. 15 MES gauge viros and aleave terminal arranged to accommodate two no. 19 MES gauge viros, single mounting lug, mounting sorev furnished, fits in 29/64" drilling, arranged to mount on 5/8" vertical and 7/8" horizontal conters, may be used with W.E.Co. nos. 47,116, and similar plugs.</th>
<th>JACK: Three terminals viz. tip, ring, and eleeve. 9/16" x 15/16" x 5-23/64" over-all, mounts in 23/64" drilling, leavily thandlaced, singly mounted. Single mounting lag, mounting erree furilehed, mounting centers 5/6" horizonta, 7/6" westen, terminals accommodate two no. 19 28.8 gauge wires,\nused with nos. 110, 150, 184, 202, 207, and 213 plugs.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>223647.5</th>
<th>. 404716a</th>
<th></th>
<th></th>
<th>- 225524</th>
<th></th>
<th>4.04823A</th>
<th>225582</th>
</tr>
<tr>
<th>Reference<br />
Designation</th>
<th>980</th>
<th>CURR<br />
LIM A<br />
FREC IND</th>
<th>NI</th>
<th>CURR<br />
LIM B</th>
<th>NORMAL<br />
TEST LEVEL</th>
<th>LOW TEST<br />
LEVEL</th>
<th>A-0 METER</th>
<th>D-C MEPER</th>
</tr>
&#10;</tbody>
</table>

### (2) Frequency Indicator Panel. (Cont'd.)

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>D-161700PS</th>
<th>D-161703WT</th>
<th>D-161700W</th>
<th>1-161700NS</th>
<th>KS-8060C<br />
10,000W</th>
<th>107A<br />
30,000 <sup>(3)</sup></th>
<th>107A<br />
20,000 <sup>(3)</sup></th>
<th>106 <strong>A</strong><br />
600'3</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>4. B. Co.</th>
<th>ε</th>
<th>÷</th>
<th>=</th>
<th>E</th>
<th>**</th>
<th>z.</th>
<th>z</th>
</tr>
<tr>
<th>Function</th>
<th>Same as A</th>
<th></th>
<th>- Same as A.</th>
<th></th>
<th>Mith capacitor F forms filter for acreen grid of vacuum tube VA.</th>
<th>Makes a-c voltage across coil D cause correct frequency indication.</th>
<th>Reduces voltage across resistors<br />
A, B, C, D, E, F, and G.</th>
<th>With resistor L, makes LOW TEST<br />
LEVEL about -50 dbm.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTOR: Two windings, wire wound on core of heat resisting material. Fixed resistances 1200°4.1% and 160°4.1%, 5 watte atther winding or both windings. 1-1/2" x 15/6" x 1-21/2" (including 1-1/2") centrals), flat type, two mounting studs on 1-5/16" centers, three terminal on 21/32" centers. Moisture resistant W.E.Co. no. 19 FS.</th>
<th>RESISTOR: Two windings, wire wound on core of heat resistant material. Fixed resistances 40.9<sup>40</sup> and 80.0<sup>40</sup> and 8.5<sup>4</sup> white either winding or both windings. 1 − 1/2<sup>4</sup> x 1.5/6<sup>4</sup> x 4 − 21/3<sup>2</sup> " (including 1 − 5/3<sup>2</sup> terminals of list type, two manufung stude on 1 − 5/3<sup>4</sup> centers, fitnes terminals on 21/3<sup>4</sup> conters. Molsture resistant W.E.Co. no. 19 NT.</th>
<th>RESISTOR: Two windings, wire wound on core of heat resisting auterial. Fixed resistances 100<sup>9</sup> and 200<sup>9</sup> 11/8, 5 watte either winding or both windings. 1 − <em>λ</em>/2<sup>9</sup> [earning] 11/9; 1 − <em>λ</em>/2<sup>9</sup> [earning] of the type, two mounting entudes on 1 − 5/<em>λ</em><em>ζ</em> [centers, fixed efeminas of 2<em>λ</em>/2<sup>9</sup> centers. Moisture resistant W.E.Co. no. 19 NU.</th>
<th>REMISTOR: Two windings, wire wound on core of heat revolating material. These resistance, 25 0.13 and 500 11%, watts either winding or both windings. 1.1/2" x 13/4" x 4.21/2" (including 1.5/2" teaminals, 11st v.ps. two mounting studs on 1.5/12" centers, three teaminals on 2/3" centers. Moisture resistant W.E.Co. no. 19 NS.</th>
<th>RESTRUCE: Metallized glass tube filament resistance element. Fired resistance 10, 000<sup>10</sup> + 10% , 2 watte. 1 − 5/4<sup>10</sup> × 5/16<sup>10</sup> dismeter, moided in phemol plastic compound, cylindrical, 1 − 1/2<sup>10</sup> axial wire lead at each and.</th>
<th>RESISTOR: Wire wound on bakelite core. Fixed resistance 50, 000<sup>40</sup> + 15 , 1/2 wett, low resistance. 1 − 1/2<sup><em>n</em></sup> x 1/2<sup><em>n</em></sup> diameter, phenol fibre outer tube with 2<sup><em>n</em></sup> axial lead at each end.</th>
<th>RESISTOR: Same as H except 20,00000.</th>
<th>RESISTOR: Wire wound on bakelite core, 600<sup>10</sup> a.5, <sub>1</sub>/<em>h</em> watt, low reactance, l' x 5/16<sup>∘</sup> diameter, phenol fibre outer tube with ${\rm c}^{\circ}$ axial lead at each end.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>326160-5</th>
<th>326080-22</th>
<th>326020-33</th>
<th>326005-38</th>
<th>326610-16</th>
<th>326620-55</th>
<th>326620,56.1</th>
<th>326060-23</th>
</tr>
<tr>
<th>Reference</th>
<th>O</th>
<th>А</th>
<th>ļц</th>
<th>f5e <sub>4</sub></th>
<th>O</th>
<th>缸</th>
<th>מ</th>
<th>м</th>
</tr>
&#10;</tbody>
</table>

|       |
|-------|
| \_    |
| d\.   |
| 13    |
| 0     |
| Ö     |
| 0     |
| \-    |
| m     |
| Ð     |
| S     |
| 20    |
| è     |
| Q     |
| at    |
| 2     |
| \*    |
| 0     |
| E     |
| Pro-c |
| b     |
| 0     |
| \- 8  |
| 36    |
| 15    |
| \$    |
| 54    |
| 24    |

<table style="width:96%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>107A<br />
0.1 megokm</th>
<th>106A<br />
500 W</th>
<th>KS-8058C<br />
20,000</th>
<th>106 <strong>A</strong><br />
2000°</th>
<th>Ks-8059B<br />
15,000''</th>
<th>KS-8058c<br />
10,000 0</th>
<th>Ks-8058c<br />
1500w</th>
<th>KS-8056c<br />
0.5 megohm</th>
<th>KS-8059 <strong>C</strong><br />
50,000 <sup>00</sup></th>
<th>KS-2069B<br />
10,000 W</th>
<th>107A<br />
h0,000'n</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>₩. E. Co.</th>
<th>÷</th>
<th>·</th>
<th></th>
<th></th>
<th>£</th>
<th>ε</th>
<th>ŧ</th>
<th>±</th>
<th>F</th>
<th>÷</th>
</tr>
<tr>
<th>Function</th>
<th>With resistor K makes LOW TEST<br />
LKVE, about -50 dbm.</th>
<th>Makes NORMAL, TEST LEVEL about -6 dbm.</th>
<th>Grid leak for vacuum tube VA.</th>
<th>Cathode bias resistor for vacuum tube VA.</th>
<th>Linte the amplitude of oscillation by reducing the plate potential of vacuum tube VK.</th>
<th>Terminating resistance for filter.</th>
<th>Cathode bias resistor for tube VB.</th>
<th>Presents proper output impedance to veristor A.</th>
<th>Prevents interaction between circuits of screen grid and plate of vacuum tube VB.</th>
<th>Cathode bise resistor of vacuum tube .VC.</th>
<th>With plate ctrcuit of tube VC forms a wheatstone bridge. Current due to unbalance is a messure of the departure of the signal frequencies from their normal values.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RVSISTOR: Same as H except O.1 megolm.</th>
<th>RESISTOR: Same as K except 5000.</th>
<th>REMITTOR: Metallized glass tube fillament resistance olsewert, 20, 000<sup>10</sup> +105, 1/2 vest, 20, 70<sup>10</sup> + 1/6 vest, 1/2 plants compound, cylindrical in phenol lead at each end,</th>
<th>RESISTOR: Wire wound on bekelite core, 2000 115, 1/4 west, low reactance. 1" x 5/16<sup>∘</sup> diameter phenol fibre outer tube with 2" exist leaf at each end. Same as X and X.</th>
<th>RESISTOR: Metallized glass tube fillament resistance alement. Fixed resistance 15,000°0 <sup>56</sup> 0%, a test1.4/ <sup>14</sup> x 1/<sup>14</sup> moled in phenol plastic compound in cylindrical form, 1-1/ <sup>2</sup> ; xial lead at each end.</th>
<th>RESISTOR: Same as N except 10,00000.</th>
<th>RESISTOR: Same as N except 1500 <em>ω</em><sub>*</sub></th>
<th>RESISTOR: Same as N except 0,5 megohm.</th>
<th>RESISTOR: Metallized glace tube filament resistance element. First resistance 50,000 M 1.055, J.W. 1.1.4. L.1.4. X. 1/4. Stameter moided in piecol plastic compound in cylindrical form, 1.1/2" axial leed at each end.</th>
<th>PETSTOR: Metallized glass tute filament resistance element. Fixed resistance 10, 000<sup>∘</sup> +5%, −10% , 2 watta. 1.5/4<sup>∘</sup> × 5/10<sup>∘</sup> diameter, molded in phenol plastic compound in cylindrical form, 1.1/6<sup>∘</sup> axial lead at each end.</th>
<th>RESISTOR: Same as H except Mo,00000.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>320700-75</th>
<th>326050-60</th>
<th>326620-60</th>
<th>326020-51</th>
<th>32vó15-4ó</th>
<th>324529</th>
<th>326150-20</th>
<th>320750-30</th>
<th>326630-28</th>
<th>326610-18</th>
<th>326640-19</th>
</tr>
&#10;<tr>
<th>ence</th>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

G 9 (C 20

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>106A<br />
2000</th>
<th>KS-8055c</th>
<th>KS-8058c<br />
0.1 megotm</th>
<th>106A<br />
1000 ω</th>
<th>D-163764</th>
<th>D-164625</th>
<th>D-166003</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>¥. E. Co.</th>
<th>ŧ.</th>
<th>=</th>
<th>:</th>
<th>=</th>
<th>ŧ</th>
<th>r</th>
</tr>
<tr>
<th>Function</th>
<th>With plate circuit of vacuum tube<br />
W forms a wheetstone bridge.<br />
Ourrent due to unbelance is a<br />
measure of the departure of the<br />
signal frequencies from their<br />
normal values.</th>
<th>Cathode bias resistor for vacuum tube VD.</th>
<th>Grid resistance for vacuum tube VD.</th>
<th>Determines sensitivity of a-c meter.</th>
<th>Filter coil input circuit of frequency indicator.</th>
<th>Filter coil in output circuit for vacuum tube VA. Same as C.</th>
<th>Sque as B.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTUR: Same as P.</th>
<th>RESISTOR: Same as N except 700'0.</th>
<th>RESISTOR: Same as N except O.1 megohm.</th>
<th>RESISTOR: Same as P except 100000.</th>
<th>FETAPDATION COLL: Inductance tested between terminals 1 and 2 with 0.042 empere at 500 ops 0.44 heary maximum of 44 heary miximum est-fective resistance 750 d. d.c. resistance at 62F 550. e. 1 km. 1.1/2" x 2.5/3" hermatically assaled rectangular metal case, two 7/8" terminals on 1" restrers, two mounting stude on 1" centers, two mounting stude on 1" centers, troublad type coll, malloy core, mounting stude and terminals on exame and of case, mounting muts and terminals on the ferminals of turnished.</th>
<th>RETARDATION COLL: With 0.002 empere at 1800 opa through two windings in sories measured between terminals 1 and 4 thit evernials 2 and 5 conrected together, the inductance is minimum 5.059 henrys and meximum 5.1.31 herrys and the resistance is 794 °°. The d-c resistance at 655 measured between terminals a nad 5 with terminal 2 connected to terminal 4 is 490 °°. × 2-5/6" rectangular metal can, herratically seeled four 7/6" rubber insulated terminals, two mounting studie on 1 centrers, terminals and studie on same end of case, toroilal coil, molybdenum permalloy powder cord, two Individual windings.</th>
<th>REWARDWING COIL: Inductance measured between terminals I and 4 with terminal 2 connected to terminal 5 and 6.001 ampers at 1000 ops through coll 2.424 henrys maximum and 2.776 henrys minimum effective resistence to 658 7240 . In X 1-1/2" X 2-3/6" rectangular metal case, hermetically seeded, two mounting studs on 1" centery. four 7/8" terminals, torodial type coll, molybecomm permalicy core, mounting muts and lockwashers furnished.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>. 326020-31</th>
<th>526030-40</th>
<th>324550</th>
<th>326100-76</th>
<th>301987~8 <sup>4</sup></th>
<th>30,987-25</th>
<th>;c1987-05</th>
</tr>
&#10;<tr>
<th>eference</th>
<td>**</td>
<td>2</td>
<td>AA</td>
<td>AB</td>
<td>⋖</td>
<td>д</td>
<td>O</td>
</tr>
</tbody>
</table>

### Frequency Indicator Panel. (Cont'd.)

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference<br />
Designation</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td>А</td>
<td>301987-25</td>
<td>RETARDATION COIL: Same as B.</td>
<td>Discriminator coil.</td>
<td>W. E. Co.</td>
<td>D-164625</td>
</tr>
<tr>
<td>VΑ</td>
<td>21150</td>
<td>VACUUM TUEE: Pentagrid convertor, heater type tibe, heater voltage 6.3v heater current 0.3 ampere. 2-5/8" x 1-5/16" over-all, metal tube elght prongs.</td>
<td>Oscillator.</td>
<td>RCA</td>
<td>6sa7</td>
</tr>
<tr>
<td>A A A</td>
<td>2T116</td>
<td>VACUM TUEE: Pertode, sharp cutoff, 2-5/8" x 1-5/16" over-all, metal tube, eight prongs.</td>
<td>A-c ampliffer tube.<br />
D-c ampliffer tube.</td>
<td>Ξ</td>
<td>6877</td>
</tr>
<tr>
<td>Q.A</td>
<td>2V6VGT</td>
<td>VACULM TUBE: Pentode, beampower amplifter, heater type tube, heater voltage, 6.3v, heater current 0.45 ampere. 5 − 5/16<sup>∘</sup> x 1-5/16" over-all, glass tube, seven prongs.</td>
<td>Amplifies impulses passing through capacitor M.</td>
<td>÷</td>
<td>6V6GT</td>
</tr>
<tr>
<td>≪.</td>
<td>3π <sup>4</sup> 997 − 1</td>
<td>VARISTOR, When connected as a full wave bridge rectifier at an ambient temperature of 105% its maximum continuous output resting will be 0.015 ampere d-c at <em>b</em><em>y</em> and the maximum a-c input voltage should be <em>G</em>(<em>y</em> rms. 1 − 9)<em>x</em><sup>0</sup> , <em>x</em> = 1 − 1/2<sup><em>n</em></sup> , vectangular motal case, contains two units of thirty <em>y</em>/<em>L</em><sup>0</sup> comparable of the centers, <em>y</em>/<em>u</em><sup><em>n</em></sup> terminals, nuts and lockwashers for mounting are furnished.</td>
<td>Rectifier output tube TB.</td>
<td>M. 18.</td>
<td>A 4 &amp;</td>
</tr>
<tr>
<td>×</td>
<td>584956-8</td>
<td>WRISTOR: Used as bridge type rectifier, maximum input <em>μ</em><sub>1</sub><em>β</em><em>x</em> rms, maximum continuous output <em>β</em><em>x</em> at <em>β</em><em>x</em> militamperes, d-c, maximum pover output 0.024 watt <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> <em>λ</em><sup>∥</sup><em>x</em> 1 − <em>λ</em><sup>∥</sup>/<em>k</em><sup>∥</sup> rectangular metal case containing assembly of four <em>β</em>/<em>k</em><sup>∥</sup> copper oxide rectified islay, over-all including teaminals and mounting lugs <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> 1 − <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> 1 − <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> , 1 − <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> , and mounting lugs at right anches to each <em>β</em>/<em>k</em><sup>∥</sup> side and flush with bottom of case and staggered so that mounting screws are on vertical and horizontal centers of <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> and 1 − <em>β</em>/<em>k</em><sup>∥</sup><em>x</em> , if <em>x</em>/<em>k</em><sup>∥</sup><em>y</em> is the reminals.</td>
<td>Full-wave rectifier in a-c meter circuit.</td>
<td></td>
<td>97966</td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>227A</th>
<th></th>
<th>888<br />
0</th>
<th>552A</th>
<th><em>1950</em></th>
<th>11.59</th>
<th>92110</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>₩. E. Co.</th>
<th></th>
<th>F</th>
<th>E</th>
<th>=</th>
<th>F</th>
<th>ε</th>
</tr>
<tr>
<th>Function</th>
<th>With resistance E provides spark<br />
protection for S contact of the<br />
REC relay.</th>
<th>To mount REC relay.</th>
<th>Provents interference to radio receivers.</th>
<th>Opens holding circuit of relay REC.</th>
<th>Operated by the closure of a contact in the radio receiver cabinet, th accurate the muniforing circuit, operating relay C and connecting holding circuits to the relay EEC and the loop.</th>
<th>Released by a steady marking signal and releases relays A and B.</th>
<th>Transfers the control of relay B to the armsture of relay REC.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>CARACITOR: 0.5 <em>μ</em> f #15 <em>μ</em> 650 v-v d-c at 0°F to 150F ambient temperature, 1" x 1-1/2" x 3-1/2" rectuplation materials are series at the x 3-1/2" rectuber insulated terminals, wax filled, paper disloctric, two 1/2" mounting stude on 1" vertical centers and staggered on 3/8" horizontal centers.</th>
<th>CONNECTING BLOCK: 2-31/64" x 2-1/52" x 1-25/52" , over-all, eight terminals arranged to engage with guide posts and terminals of relay and hold relay in position by spring tension, furnished with mounting screws, arranged to mount 255A relay or other similar relay.</th>
<th>FILTR: Will suppress redio frequencies by 50 db or more from 500 kc to 5000 kc, 2.1.27 x 2.11/16" x 2.11/16" x 2.11/16" for order the consistent of two 560x retextuation coils, two KS-8058 resistents, (400.0<sup>4</sup>) and one 31% capacitor normated nemedal headers, 0.136-22 appeared notes in bracket on 1.57 centers for mounting, serves for mounting furnished.</th>
<th>KEM: Two transfer contacts, 9/16" x 13/16" x 2-7/8" over-all, including terminals and mounting lag, turn button, black button, mounts at 13/52" drilling, single mounting lag, mounting screw furnished, mounting centers 5/8" bortzontal, 7/8" vertical.</th>
<th>NEMAY: Single winding, 2000 "AlOg, two make con-<br />
teste top, one set make before break contacts<br />
bottom, alow acting, 1-7/16" x 1-3/16" x 4-17/32"<br />
(including 3/4" berminals) flat type, round core,<br />
paladdim twin contactes, mounts by ecrews in tapped<br />
mounting plate.</th>
<th>REANY: Single winding 1300 <sup>40</sup> ±105, one make contact one set of transfer contects, slow release. 1-7/16" x 1-3/56 x 4-1/7(2" (including 5/4" ferminals) flat type, round core, heavy paliatism twin contacts, mounts by screws in tapped holes, mounting screws, parings on top and one bufter spring on bottom set of springs.</th>
<th>RE.AY: Single winding 2000.09.5%, two sets of transfer contacts, slow acting, 1 − 7/16<sup><em>n</em></sup> × 1 − 1/16<sup><em>n</em></sup> × 4 − 17/5<sup>2</sup> , (including 3/4 reminals) Tate type, round core, palladium with contacts, mounts by screws in tapped holes, mounting strews furnished, insulated from mounting plate buffer springs top and bottom.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>3DA500-81</th>
<th>4 <u>83181</u></th>
<th>3 <u>2</u> 1892-5</th>
<th>4C5105.52A</th>
<th>4c8920,567</th>
<th>4c8939.159</th>
<th>408920,1129</th>
</tr>
<tr>
<th>Reference</th>
<th>¥</th>
<th></th>
<th>REC<br />
88D FILTER</th>
<th>TSI</th>
<th>Ą</th>
<th>м</th>
<th>O</th>
</tr>
&#10;</tbody>
</table>

|              |                                 |
|--------------|---------------------------------|
| (Cont'd.)    | \- Contraction of the last of t |
| Relay Panel. |                                 |
| 3\) Receive  |                                 |

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Fact</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td>EEE NATURE TO THE PARTY OF THE</td>
<td>with the present of the state</td>
<td>Operated by adjustic from the detectors, sends de-polar signals into loop circuit.</td>
<td>¥. %<br />
%</td>
<td>255 <strong>A</strong></td>
</tr>
<tr>
<td>N N N N N N N N N N N N N N N N N N N</td>
<td>REMISTOR: Two windings, three terminals, wire wound on core of heat reststing material, 1705°0 $\pm 1 \frac{1}{N}$ , 3 wates 500°0.1 $\frac{1}{N}$ , 5 wates both windings 5 wates maximum, 1-1/2° $\pm 1 \frac{1}{N} \left( \frac{1}{N} + \frac{1}{N} \right) \left($</td>
<td>Controls holding current to correct value in relay REC.</td>
<td>=</td>
<td>D-161700TJ</td>
</tr>
<tr>
<td>照当れたまだ</td>
<td>REMETOR: Wire wound on core of heat resisting material, 2998 01%, 5 wates 1-1/2" x 13/54" factorials the L-1/2" incominals flat type, mounting stude on 1-5/15" centers, mounting weakers 5/5" dismeter. Moisture resistant 4.5.00, no. 18 EX.</td>
<td>With resistor C forms meter shunt.</td>
<td>F</td>
<td>D-161599EK</td>
</tr>
<tr>
<td>RE</td>
<td>RENIBURY: Summ as A except 620°114 each winding, 5 wetts either winding or maximum both windings.</td>
<td>With resistance B forms meter<br />
shurt.</td>
<td>÷</td>
<td>D-161700PN</td>
</tr>
<tr>
<td>SE M</td>
<td>RESISTOR: Same as B except 12000±5%. Same as<br />
E and M.</td>
<td>Limits meximum current from disc-type rectifier.</td>
<td>z</td>
<td>D-161699D</td>
</tr>
<tr>
<td>RES</td>
<td>RESISTOR: Same as D.</td>
<td>Limits maximum current from disc-type rectifier.</td>
<td>z</td>
<td>D-161599D</td>
</tr>
<tr>
<td>RES</td>
<td>RESISTOR: Same as B except 3000 042%.</td>
<td>To give correct value of operating current for relay A.</td>
<td>=</td>
<td>р-161599нс</td>
</tr>
<tr>
<td>RESS<br />
Sun</td>
<td>RESISTOR: Some as A except 1000-215, 1 watt and 130000-115, 5 watte, maximum both winding 5 watte.</td>
<td>To give correct value of holding current in loop circuit.</td>
<td>±</td>
<td>D-161700RB</td>
</tr>
<tr>
<td>A TI</td>
<td>RESISTOR: Same as A except 1600 <sup>0.4</sup>5% each winding. I watte either winding or both windings.</td>
<td>With capacitors A and B forms spark protection for contacts of relay REC.</td>
<td>Ξ</td>
<td>D-161700JE</td>
</tr>
<tr>
<td>RES</td>
<td>RESISTOR: Same as A except $1100^{40} \pm 1 \frac{2}{8}$ , watts and $2400^{40} \pm 1 \frac{2}{8}$ , watts or both windings 5 watts maximum.</td>
<td>Forms return path to disc-typo rectifier for marking loop signals.</td>
<td>£</td>
<td>D-151700SN</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>D-161700SW</th>
<th>D-161700PC</th>
<th>D-161699D</th>
<th>D-161699EB</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th>=</th>
<th>ŧ</th>
<th>r</th>
</tr>
&#10;<tr>
<td>Function</td>
<td>Forms return path to disc-type rectifier for spacing loop signals.</td>
<td>To give correct value of operating current for relay C.</td>
<td>Limits current from disc-type<br />
rectifier which may be caused<br />
by trouble condition.</td>
<td>Limits current through winding of relay B to give correct current value for operation.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>RESISTOR: Same as J.</td>
<td>RESISTOR: Same as A except 102.6 041/2% 1 watt and 55050 11/2% 5 watts, both windings 5 watts maximum.</td>
<td>К: Зашо дз D.</td>
<td>RESISTOR: Same as B except 2200 <sup>th</sup> ; 5 watts.</td>
</tr>
<tr>
<td></td>
<td>RESISTO</td>
<td>RESISTOR:<br />
and 3509<br />
maximum.</td>
<td>RESISTOR:</td>
<td>RESISTO</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>326240-10</td>
<td>326350-9</td>
<td>326012-6</td>
<td>326220-9</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>M</td>
<td>н</td>
<td>×</td>
<td>z</td>
</tr>
</tbody>
</table>

\(5\) Receive Relay Panel. (Cont'd.)

\(4\) Detector Panel.

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>0.003 µ €</th>
<th>or<br />
hold<br />
0.003µ f</th>
<th>228A</th>
<th>D-159526</th>
<th>228A</th>
<th>D-159526</th>
<th>D-165627</th>
<th>D-165628</th>
</tr>
&#10;<tr>
<td>Manufacturer</td>
<td>W. E. Co.</td>
<td></td>
<td>E</td>
<td>-</td>
<td>Ξ</td>
<td>=</td>
<td></td>
<td>E</td>
</tr>
<tr>
<td>Function</td>
<td></td>
<td>With resistors ME and SE controls speed of response of noise-auppression circuit.</td>
<td>Cathode by-pass capacitor for vacuum tube MVA.</td>
<td>Forms a shunt path for a-c component from varietor M DET.</td>
<td>Cathode by-pass capacitor for vacuum tube 3VA.</td>
<td>Forms a shunt path for a-c components from S DET variator.</td>
<td>Passes marking signals from current<br />
limiter to marking detector.</td>
<td>Passes spacing signal from current</td>
</tr>
<tr>
<td>Mame and Description</td>
<td>CAPACITOR: Mineral oil impregnated, paper dielectric 0.003, £265, 800 w-v d.c at -40F to 185F ambient temperature. 13/16" x15/16" thick, rectangular, molded plactic, 1-5/16" wire terminals at ear end.</td>
<td>Or GARATIOR: Silvered mice, 0.005 <em>μ</em> f ± (5% + 1 <em>μ</em><em>μ</em> f) 500 w-v d-c at +40% to +16/% ambient temperature, 1-1/ <em>μ</em> " x Z7/32" x 9/32", reotungular, moded plastic 1-1/2" timed wire terminals at each end.</td>
<td>CAPACITUR: Paper dielectric, wax filled, 2<em>μ</em>(<em>t</em>115<em>f</em>, 250<em>w</em>-v<em>d</em>-c at 0°F to 150g ambient temperature. 1-1/2" x 1-21/32" x 3-1/2" rectangular matal case, hermetically sealed, two rubber insulated 7/3 " terminals, two 1/2" mounting stude on 1" centere. Same as 3A.</td>
<td>CAPACITOR: Paper dielectric, wax filled, 0.025 <em>μ</em> f +2 <em>ξ</em> -1 <em>ξ</em> -1 <em>ξ</em> -650 w-v d-c at 0°F to +150° ambient temperature. 5 -9/ 16 " x 1-1/2" x 19/52" rectangular metal case, hermetically sealed, single mounting stud 15/52" long, 7/6" rubber finsulated terminals.</td>
<td>CAPACITOR: Sume as MA.</td>
<td>CAPACITOR: Same as MB.</td>
<td>FILTR: Frequency band 1770 to 2480 ops unbalanced to ground, operates between 600° terminations. 1.5 <em>β</em> (% x 6.15 <em>β</em> (% x 5.1/8) rectangular metal case enclosing retardation coils and especifors, 15/16" terminals, two mounting studs on 5-5/4" centers, moisture resistant.</td>
<td>FILTER: Same as M CH except frequency band 2620 to</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>3DA3=34</td>
<td>3DA-33</td>
<td>3DB2-7</td>
<td>3DA25-8</td>
<td>3002-7</td>
<td>3DA25-8</td>
<td>3 <u>21892-3.24</u></td>
<td>321892-3.25</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td></td>
<td>4</td>
<td>MA</td>
<td>WB</td>
<td>SA</td>
<td>SB</td>
<td>M CE</td>
<td>S</td>
</tr>
</tbody>
</table>

|           |
|-----------|
| (Cont'd.) |
| Panel.    |
| Detector  |

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>,</th>
<th>547B</th>
<th>V 858</th>
<th>D-163145</th>
<th>%3-8680<br />
20,000</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>об<br />
В</th>
<th></th>
<th></th>
<th colspan="2">E</th>
</tr>
<tr>
<th>Function</th>
<th>For patching current limiter output. For patching to input of 9 db pad. For patching to inputs of M CH and S CH filters in parchial. For patching to output of 9 db pad. For patching to the output of S CH filter. For patching to input of space detector. For patching to output of M CH filter. For patching to output of M CH filter. For patching to input of marking filter.</th>
<th>Inserts 9 th pad for teeting and adjusting.</th>
<th>Connects output of M CH filter to input circuit of vacuum tube M VA. Connects output of S CH filter to input circuit of vacuum tube S VA.</th>
<th>Connects vacuum tube M VA to var-\nistor M DET. Connects vacuum tube S VA to var-\nistor S DET.</th>
<th>To adjust spacing detector sensitivity. To adjust marking detector sensitivity.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>JACE: Twin jacks with single frame and two slewers. They for twin jacks connected together connected fram each other with plug in either or connected fram each other with plug in either or both jacks, sleeves permanently electrically connected together. 9/16' x 1-1/16' x 5-15/5' over-all, heavily insulated, singly mounted, will mount on 5/6' horizontal centers and 1-3/4" vertical centers.</th>
<th>KEY: Two sets of transfer contacts, 9/16" x 13/10<sup><em>n</em></sup> x 3-41/64" nonlocking push button, fitte 29/64 " drilling, single mounting lug.</th>
<th>INPUT TRANSPORMER: Two windings with electrostatic field between them, impecance ratio 600:25,000 between windings (1-2) and (3-4), frequency range 25 to 3145 ops. dec resistance of winding (1-2) 50 and (3-4) 7700. 1-111,67% z 2-17(2% x 3-17) field of (3-4) 7700. 1-111,67% z 2-17(2% x 3-17) field on 1-3/4" centers, five 3/4 " norming sinds on 1 − 3/4 " centers, five 3/4 " terminals, shell type oull with silicon steel core.</th>
<th>OUTPUT TRANSTORMER: Impedance ratio 50,000;150,000 between windings (1.2) and (5.4), ratio of transmassion between windings (5.4) and (1.2) 1.77;1 maximum, 1.70;1 minimum, door resistance of winding (1.2) 659 <sup><em>o</em></sup> , rading (5.4) 15000. 1.21/fc <sup>o</sup> x 2.17/5° x 5.7/fc <sup>o</sup> rectangular matal case, two mounting stude on 1.5/4° centers, 3/4 ° terminals, moisture resistant, shell type, silicon steel core.</th>
<th>POTENTIOMETER: 20,000 <sup>th</sup> ±108, 3 watts. 1-17/32" dismeter x 11/16' thick, round metal case, 77/16" terminals, 1/6" long 1/4" dismeter shaft, wire wound, sliver plate finish on contact shoe, phonolic insulating material.</th>
</tr>
<tr>
<th>Sig. C.<br />
Stock No.</th>
<th>- 404904.10A</th>
<th>4C5105.47B</th>
<th>- 229647.4</th>
<th>- 229648.3</th>
<th>- 227281.1</th>
</tr>
&#10;<tr>
<td>Reference</td>
<td>CUTR LIM OUT PAD IN CH FILLTS IN PAD OUT S CH F OUT S DEF IN M CH F OUT M DEF IN</td>
<td>ADJ REC<br />
GAIN</td>
<td>M N N N N N N N N N N N N N N N N N N N</td>
<td>M OUT</td>
<td>ADJ S REC<br />
GAIN<br />
ADJ N REC<br />
GAIN</td>
</tr>
</tbody>
</table>

\(4\) Detector Panel. (Cont'd.)

<table style="width:96%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>NJC02170</th>
<th>D-161703GD</th>
<th>D-161699AS</th>
<th>D-161700W</th>
<th>D-161699BM</th>
<th>D-161700W</th>
<th>D-161700GC</th>
<th>D-161700RP</th>
<th>KS-8050B<br />
15,0000</th>
<th>K3-8058B<br />
600 <sup>M</sup></th>
<th>KS-8058B<br />
2000</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. B. CO.</th>
<th>=</th>
<th>ŧ</th>
<th>=</th>
<th>=</th>
<th><strong>±</strong></th>
<th>ŧ</th>
<th>τ</th>
<th>E</th>
<th>÷</th>
<th>=</th>
</tr>
<tr>
<th>Punction</th>
<th>Series mamber of 9 db pad.</th>
<th>Shunt member of 9 db pad.</th>
<th></th>
<th>Resistors C, D, E, F, and C</th>
<th>form cathode bias circuits<br />
for vacuum tubes MVB, SVB,<br />
VC, and VB.</th>
<th></th>
<th></th>
<th>Varies the potential on the screen grids of those MVB and SVB under the control of vacuum tubes in the noise-suppression circuits.</th>
<th>Limits voltage on screen grid of vacuum tube VA.</th>
<th>Cathode bise resistor for vacuum tube VB.</th>
<th>Cathode bias resistor for vacuum tube VA.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTOR: Two windings, three terminals, wire wound on core of heat resisting material, each winding SBMO-115, 5 watts either winding or both windings. 1-1/6" x 15/6" x 4-21/5" long (including 1-5/72" forminals) flat type mounting atula on 1-5/16" centern, stud washer 5/6"</th>
<th>RESISTOR: Same as A except 2400 if and 250<em>ω</em> 11%, 5 watts either Winding or both windings.</th>
<th>RESISTOR: Wire wound on core of heat resisting material, 550<sup>10</sup> ± 1% , 5 watta 1 − 1/2<sup>11</sup> × 1/5/6<sup>11</sup> x 1 − 5/2/2<sup>11</sup> to and (fincing 1 − 5/22<sup>11</sup> terminals) flat type, mounting studs on 1 − 6/16<sup>11</sup> centers stud washer 3/8<sup>11</sup> diameter.</th>
<th>RESISTOR: Same as A except 10° 15% each winding, 5 watts either winding or both windings. Same as F.</th>
<th>RESISTOR: Same as C except 10000 ±1% 5 watts.</th>
<th>RESISTOR: Same as D.</th>
<th>RESISTOR: same as A except 75<sup>∘0</sup> 11% and 110021%, 5 watts either winding or both windings.</th>
<th>RESISTOR: Same as A except each winding 30000 11%.</th>
<th>RESISTOR: Metallized glass tube fillment resistance element, 15,0000 +5# -10f, 2 watts. 15,4/x 5,16" diameter, cylindrical malded in plenol prestic compound, 1-1/2" exist lead at each end.</th>
<th>RESISTOR: Metallized glass tube filament resistance element, 600 00 +5% -10%, 1/2 watt. 5/6" &amp; filameter, cylindrical molded in phenol plastic compound, 1-1/2" exist lead at each end.</th>
<th>RESISTOR; Same as L except 20004.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>326028D4</th>
<th>326025-30</th>
<th>326035-10</th>
<th>326001-23</th>
<th>32/200-89</th>
<th>326001-23</th>
<th>526011-3</th>
<th>326300-30</th>
<th>726615-47</th>
<th>326060-34</th>
<th>324526</th>
</tr>
<tr>
<th>Reference</th>
<th>⋖</th>
<th>щ</th>
<th>v</th>
<th>А</th>
<th>M</th>
<th>Ĵ2∉</th>
<th>ප</th>
<th>Þ</th>
<th>د.</th>
<th><strong>₊</strong> 4</th>
<th>×</th>
</tr>
&#10;</tbody>
</table>

\(4\) Detector Panel. (Cont'd.)

<table style="width:99%;">
<colgroup>
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
<col style="width: 9%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>КS-8060В<br />
30,000 W</th>
<th>KS-8056B<br />
2 megohms<br />
KS-8058B<br />
1 megohm</th>
<th>106A<br />
5000 ₩</th>
<th>KS-8058c<br />
600 <sup>th</sup></th>
<th>107A<br />
50,000ω</th>
<th>KS-8058D<br />
0.1 megohm</th>
<th>KS-8058A<br />
l megohm</th>
<th>106A<br />
5000 W</th>
<th>28588€<br />
500 <strong>6</strong></th>
<th>107A<br />
50,000</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. B. Co.</th>
<th>± .</th>
<th>=</th>
<th>·</th>
<th>z</th>
<th><strong>*</strong></th>
<th>#</th>
<th>÷</th>
<th>z</th>
<th>±</th>
</tr>
<tr>
<th>Function</th>
<th>Plate current of vacuum tube VB<br />
through variator N reduces the<br />
potential of the control grid<br />
of vacuum tube VA.</th>
<th>Resistors P and R form a potentionable in supply circuit to control grid of vacuum tube VA.</th>
<th>With ADJ M REC GAIN potenticameter forms the correct impedance termination for SH transformer and results in a feworeble sensitivity adjustment of the marking detector.</th>
<th>Cathode bise resistor for vacuum tube MV4.</th>
<th>Forms correct impedance termination<br />
for varistor M DET.</th>
<th>Limits plate current in vacuum tube MTB when the signal makes the control grid positive.</th>
<th>Controls potential from marking detector to input of noise-suppression circuit.</th>
<th>With the ADN S REC GAIN potenticmeter forms the correct impedance termination for transformer SM and results in a feroreshe semaitirity adjustment of the spacing detector.</th>
<th>Cathode bias resistor for vacuum tube SVA.</th>
<th>Forms correct impedance termination for S DET variator.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTOR: Same as J except 30,0000</th>
<th>RESISTOR: Same as L except 2 megohms. RESISTOR: Same as L except 1 megohm.</th>
<th>RESISTOR; Mire wound on bakelite core, 5000 00 11%, 1/<em>k</em> watt, low reactance, $1" \times 5/16"$ plenol. Fine outer tube with 2" axial lead at each end, Sume as SA.</th>
<th>RESISTOR: Metallized glass tube filament restricture element, 60<sup>10</sup> ± 10<sup>4</sup> , 1/2 watt, 5/8<sup>1</sup> x 3/16<sup>1</sup> dlamete, 60<sup>10</sup> ± 10<sup>4</sup> , 1/2 watt, 5/8<sup>1</sup> x 1/6<sup>1</sup> dlameter, cylindrical, molded in planol plants compound, 1-1/6" axial lead at each end. Same as SB.</th>
<th>RESISTOR: Wire wound on behelite core 50,000 <sup>40</sup> ±15, 1/2 watt, low reactance. 1-1/2, x 1/2, diameter phenol fibre conter tube with 2" axial lead at each end. Same as SC.</th>
<th>RESISTOR: Same as MB except 0.1 megoim ±20%.<br />
Same as SD.</th>
<th>RESISTOR: Same as MB except 1 megoùm 45%.<br />
Same as SE.</th>
<th>RESISTOR; Same as MA.</th>
<th>RESISTOR: Same as MB.</th>
<th>RESISTOR: Same as MC.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>324540</th>
<th>326802-12</th>
<th>326500-77</th>
<th>326060-34</th>
<th></th>
<th>326700-72</th>
<th>326801-1</th>
<th>326500-77</th>
<th>326060-34</th>
<th>326650-60</th>
</tr>
<tr>
<th>Reference<br />
Designation</th>
<th>×</th>
<th>A 04</th>
<th>MA</th>
<th>WB</th>
<th>MC</th>
<th>Ð</th>
<th>ME</th>
<th>SA</th>
<th>83</th>
<th>SS</th>
</tr>
&#10;</tbody>
</table>

|          |                             |
|----------|-----------------------------|
| t, d.,)  | \-                          |
| (Con     | THE RESIDENCE AND RESIDENCE |
| Panel.   | \-                          |
| Detector |                             |
| \(4\)    |                             |

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference<br />
Designation</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td></td>
<td>326700-72</td>
<td>RESESTOR: Same as MD.</td>
<td>Limits plate current in vacuum tube SVD when the signal makes the centrol grid positive.</td>
<td>¥, № Co.</td>
<td>KS-8058D<br />
0.1 megohm</td>
</tr>
<tr>
<td></td>
<td>326801-1</td>
<td>RESISTUR: Same as ME.</td>
<td>Controls potential from spacing detector to input of noise-suppression circuit.</td>
<td>z</td>
<td>KS-8058A<br />
1 megotm</td>
</tr>
<tr>
<td></td>
<td>. 2T176</td>
<td>7ACUM TUBE: Pentode, sharp cutoff.<br />
2-5/8" x 1-5/16", metal tube, eight<br />
prongs. Same as VC, WW, and SVR.</td>
<td>The plate current of vacuum tube VA in the noise-suppression circuit of one channel jule the juste current of vacuum tube VC in the noise-suppression circuit of the resistor H controls the proteintres of controls the proteintal of the control grids of vacuum tubes MVB and SVB in the second channel.</td>
<td>ВСА</td>
<td>T.c.</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Controls plate current of vacuum<br />
tible VA to make the sum of the<br />
plate currents in vacuum tibles<br />
VA and VC nearly constant,</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>- 2TIT6</td>
<td>VACUUM TUBE: Same se VA.</td>
<td>See VA.<br />
Amplifies marking eignals.<br />
Amplifies spacing signals.</td>
<td>ŧ</td>
<td>6suT</td>
</tr>
<tr>
<td></td>
<td>- 2Vévégi/G</td>
<td>VACUN TUBE: Peatode, beam power amplifier, heater type tabe, backer voltage 6.3 volta, heater current 0.45 ampere. 3 − 5/16<sup>∘</sup> x 1 − 5/16<sup>∘</sup> , glass tube, seven prongs.</td>
<td>Amplifies rectified output of varietor M DET.</td>
<td>ε</td>
<td>CV6GT</td>
</tr>
<tr>
<td></td>
<td>228678.10</td>
<td>VACUM TURE SOCKET: 1.1/2" x 1/8" oval, 3/4 " thick, for 8-prone tube, made of molded insulating material 1.1/8" diameter x 5/6" thick, two motel mountains holes on opposite a sides of societ, exrew holes in luge on 1.1/4 " ostrore, terminals extend approximately 1/4 " beyond insulating material.</td>
<td>Sockets for watum tube VA, VB, VC, MVR, SVA, SVB, and MVB.</td>
<td>Cincb</td>
<td>ZR-7086-B</td>
</tr>
<tr>
<td></td>
<td>- 5E4957-1</td>
<td>WRISTUR: When connected as a full wave bridge rectifier at an emblant temperature of 105<em>F</em> , the maximum continuous cuptur traited will be 0.015 ampere dec at 49 <em>r</em> and the maximum accinut voltage should be (7<em>r</em> rms. −19/2<sup>∘</sup> x funt voltage should be (7<em>r</em> rms. −19/2<sup>∘</sup> x contains two units of thirty 3/16<sup>∘</sup> copperation dues to write, two (7/16<sup>∘</sup> monuting and lower or in conterns 3/4<sup>∘</sup> terminals, into and lowershors for mounting are furnished.</td>
<td>Rectifies marking signals.<br />
Rectifies spacing signals.</td>
<td>И, №. Со.</td>
<td>&gt;4A</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>D-159526</th>
<th>231A</th>
<th>KS-8951</th>
<th>404A<br />
0.006με</th>
<th>or<br />
401D<br />
0.004με</th>
<th>KS-8951</th>
<th>251A</th>
<th>234C</th>
<th>231A</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th>ғ</th>
<th>e</th>
<th>=</th>
<th></th>
<th>=</th>
<th>ŧ</th>
<th>=</th>
<th>ε</th>
</tr>
<tr>
<th>Function</th>
<th>Cathode bias capacitor for LDA vacuum tube.</th>
<th>With resistor R formsa filter for the plate supply of the LIM vacuum tube. With resistor P forms a filter for the plate supply of AMP vacuum tube.</th>
<th>With coll A forms a filter to remove<br />
high frequencies.</th>
<th>Bloking especitor to keep plate</th>
<th>vacuum tube.</th>
<th>Attenuates high frequencies.</th>
<th>Cathode by-pass for vacuum tube IN.</th>
<th>Screen grid by-pass capacitor for vacuum tube IN.</th>
<th>Prevents interaction between the plate and screen grid of vacuum tube IN.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>CAPACITOR: 0.029 AI +2% +4% 650 w.v d-c at 0°% to +150° ambient temperature, 3-9/16" x 1.1/2" x 19/3". rectangular metal case, hermetchally sealed vax filled, paper distoctic, sincle mounting stud 15/2" tong, 7/2" rubber insulated terminals.</th>
<th>CAPACITOR: 3<em>μ</em>ℓ + 15% , 250 w-v d-c at 0% to 150% aminimate temperatures. 5-1/2" x 1-1/2" x 1-21/32" rectangular metel cases, hermatically seeled, wax filled, paper disjectific, two 1/2" mounting studes on 1" centers two 7/2" rubber insulated terminals. Same as AA, AC.</th>
<th>CAPACITOR: 150, put, ±5 put, 500 v-v d-c. 1-19/64" x $/16" diameter, oylintrical, 1-1/2" axial wire leads at each end, silver plates with coramic dislectric and ceramic outer case. Same as G.</th>
<th>OAPACITOR: 0.006 AF #20% war dec 800 at alor to +157s. 12/16" x 13/16" x 19/64", rectangular molder plastic, paper dielectric, mineral 011 impregnated.1-5/16" wire terminal at each end. Or.</th>
<th>CAPACITOR: 0.004 <em>μ</em> f <em>t</em>(5% + 1<em>μ</em><em>μ</em> f), 300 w-v d-c at -40% to 167% emblent temperature, 1-1/4" x 27/32" x 9/32", rectangular, molded phenol plastic, silvered mica, 1/12" thined wire terminals at each end.</th>
<th>CAPACITOR: Same as E.</th>
<th>CAPACITOR: Same as B.</th>
<th>CARACITUR: 0.1 <em>μ</em> f ±15%, 650 w-v d-c at +35% to +150% mathemet temperature, 5-9/16" x 1-1/2" x 15/2" roctangular metal case, hormetically sealed, war filled, paper delectric, single mounting stud 15/32" long, 7/8" rubber insulated terminals.</th>
<th>CAPACITOR: Same as B.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>3DA25-8</th>
<th>3083,13</th>
<th>319150-17</th>
<th>3DA6-49</th>
<th>3DA4-32</th>
<th>309150-17</th>
<th>5005-15</th>
<th>3DA100-136.1</th>
<th>3085-13</th>
</tr>
&#10;<tr>
<td>Reference<br />
Designation</td>
<td>Ą</td>
<td>m 0</td>
<td>ÞQ</td>
<td>[F4</td>
<td></td>
<td>ţ</td>
<td>AA</td>
<td>УB</td>
<td>AC</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
</colgroup>
<tbody>
<tr>
<th>Wenufacturer's</th>
<th>Part No.</th>
<th>100β<br />
0.003μf<br />
0.003μf<br />
0.002μf</th>
<th>D-165626</th>
<th>626A</th>
<th>223A</th>
<th>hloA</th>
</tr>
<tr>
<th></th>
<th>Manufacturer</th>
<th>°0<br />
សំ<br />
*</th>
<th>ŧ</th>
<th>F</th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th>Function</th>
<th>Keeps plate potential from grid of vacuum tube LDM.</th>
<th>To attenuate undestred currents that are outside 1700 ope to 3500 ope.</th>
<th>Stops up signal voltage and connects input filter to control grid circuit of vacuum tube IN.</th>
<th>To provide convenient means for monitoring the input to the current limiter.</th>
<th>For connecting to the input of the input filter. For connecting to the output of the read or receiver. For connecting to the input of the current limiter. For connecting to the output of the input filter.</th>
</tr>
<tr>
<th>(Cour.de)</th>
<th>Name and Description</th>
<th>ORPACITUR: 0.003/xf ±20%, 800 w-w d-o, ambinat temperature -40% to +15%. 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13/16" x 13</th>
<th colspan="2">impregratory paper introduction. CRACTICR: 0.002 /r f(5# + 1 ) yil) 300 v-v d-c at -log to -log ambient temperature. 1-1/4" at 2/52" x 9/52", rectangular, moded plastic allored allor, 1-1/2" timed wire terminals at\neach end. Figure: Frequency band 1700 to 5400 cps, un- balanced to ground, designed to operate ba- balanced to ground, designed to operate ba- 5-1/6" rectangular metal case emolosing re- 5-1/6" rectangular metal case emolosing re- minals, two mounting studs on 7-1/2" ter- minals, two mounting studs on 7-1/2" centers,</th>
<th>JACK: 9/16" x 13/16" x 3-15/30" over-all, hearly insulated, single mounted two terminals that, the deal of sleevy, by the reminal accommodates two 16 MSS gauge wires and aleave terminal accommodates two 19 MSS gauge wires a single mounting law, mounting errew furnished, its a syle, "think arranged to mount on 5/8" wertical and 7/8" horizontal centers, used with W.E.Co. U7, 116, 137, and similar type plugs.</th>
<th>JACK: Twin jacks with single frame and two sleeves, the of twin jacks connected together abetracely with no plage in either jack and disconnected from each other with plug in either or both jacks, alevere permanently a territoally connected together. 9/ 16<sup>∘</sup> x 1-11/ 16<sup>∘</sup> x 5-15/ 9<sup>∘</sup> over-all, heavily insulated, singly mounted, will maune on 5/6<sup>∘</sup> korizontal centers and 1- 5/4<sup>∘</sup> verticel centers and 1- 5/4<sup>∘</sup></th>
</tr>
<tr>
<th>(5) Current Limiter Panel. (Cont.d.)</th>
<th>Sig. C<br />
Stock No.</th>
<th>5DA3-54<br />
5DA2-94</th>
<th>321892-3,23</th>
<th>229651.23</th>
<th>404823A</th>
<th>- hC4904,10A</th>
</tr>
&#10;<tr>
<th>(5)</th>
<th>Reference</th>
<td>Ä</td>
<td>INFUL</td>
<td>ñ</td>
<td>MON</td>
<td>INP FILT IN RADIO REC OUT CURR LIM IN INP FILT OUT</td>
</tr>
</tbody>
</table>

|     |
|-----|
| P   |
| 42  |
| ä   |
| Ö   |
| \_  |
| 굯  |
| 2   |
| af  |
| щ   |
| er  |
| \#  |
| E   |
| \+  |
| \-  |
| +2  |
| 100 |
| i\. |
| B   |

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>1270</th>
<th>KS-8680<br />
500 <sup>M</sup> 1/2"<br />
shaft length</th>
<th>D-161700LE</th>
<th>D-161699KC</th>
<th>D-161700FW</th>
<th>D-161700DA</th>
<th>D-161699AC</th>
<th>D-161700AN</th>
<th>D-161699BA</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>о<br />
м<br />
ж</th>
<th>F</th>
<th>E</th>
<th>E</th>
<th>π</th>
<th>F</th>
<th>te</th>
<th></th>
<th>t</th>
</tr>
<tr>
<th>Function</th>
<th>Provides outpute from wacum tube<br />
AMP to detector and frequency<br />
indicator circuits.</th>
<th>With variator D provides correct impedance termination for winding (1-2) of output transformer.</th>
<th>With resistor B forms 7 db pad to<br />
provide correct impedence termin-<br />
stions for input filter.</th>
<th>With resistor A forms 7 db pad to provide correct impedance terminations for input filter.</th>
<th>For balancing plate impedance of vacuum tube AME.</th>
<th>With potentiometer OUI provides correct impedance termination for winding (1-2) of output transformer.</th>
<th>Provides correct impedance termination for detector circuit.</th>
<th>Provides correct impedance termina-<br />
tion for winding (6-5) of OUT<br />
transformer.</th>
<th>Protects input to detector circuit<br />
against accidental short circuits.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>OUTUT TRANSTERMER: Four windings on shell type core, swereage do resistance of windings (1-2) (5-6) in series spiroximetely 690 and of windings (5-4) (7-8) in series spiroximetely 690 and of windings (5-4) (7-8) and (1-2) (5-6). Frequency range 60 pps to 5000 pps. 2-5/6" x 3-25/2" if you case, rectangular rounded at corners, four holes for no. 8 mounting screes on 2-7/8" vortical and 2-5/16" horizontal</th>
<th>POTENTICMETER: 3000 110%, 3 watte. 1-17/32" di-<br />
ameter x 11/16" thick round metal case, 7/12"<br />
terminals, wire wound, phenolic insulating material,<br />
silver plated contact shoe.</th>
<th>RESISTOR: Two windings, three terminals, wire wound on core of near resisting material, each winding 2000 ±15, 5 wates either winding or both windings, 1-1/2" x 13/64" x 4-21/32" long (including 1-5/15 contrors, stud washer 3/8" diameter. Moisture resistant W.E.Co. no. 19 IE.</th>
<th>RESISTOR: Whre wound on core of heat resisting material, 670<sup>30</sup> sig. 5 watts. 1.1/2" x 13/6" x 4-21/2" tout (including 1-5/32" terminals) flat type, counting stud on 1-5/16" conters, stud weaher 3/8 " diameter. Molecure resistant W.E.Co. no. 18 EC.</th>
<th>RESISTOR: Same as A except 2600 11% and 29000</th>
<th>RESISTOR: Same as A except 2320 ±5%, 2700 ±5%.</th>
<th>RESISTOR: Same as B except 500th ±5%.</th>
<th>RESISTOR: Same as A except each winding 2600 ± 5% .</th>
<th>RESISTUR: Same as B except 20000 15%.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>229648,2</th>
<th>2ZI218•2</th>
<th>326024-2</th>
<th>3260 <em>6</em> 7</th>
<th>326029-1</th>
<th>326025-5</th>
<th>326050-62</th>
<th>326026-1</th>
<th>326200-55</th>
</tr>
<tr>
<th>Reference<br />
Designation</th>
<th>TA</th>
<th>OUT.</th>
<th>¥</th>
<th>д</th>
<th>U</th>
<th>Д</th>
<th>Þά</th>
<th>fæ <sub>4</sub></th>
<th>t</th>
</tr>
&#10;</tbody>
</table>

|         |
|---------|
| 1       |
| 7       |
| 4       |
| Con     |
| $\sim$  |
| Panel.  |
| Limiter |
| Current |
| \(5\)   |

<table style="width:96%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>K.S-8058c<br />
0,2 megoim</th>
<th>XS-8058c<br />
2 megolms</th>
<th>KS-8058C<br />
22,000 <strong>0</strong></th>
<th>KS-8058C<br />
0.2 megohm</th>
<th>KS-8058C<br />
0.4 megolm</th>
<th>2858-83</th>
<th>KS-8059C<br />
30,000</th>
<th>KS-8059C<br />
20,000</th>
<th>KS-8058c<br />
≥000</th>
<th>KS-8058c<br />
0.1 megoùm</th>
<th>KS-8058c<br />
1250 W</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>₩.<br />
M.</th>
<th>ε</th>
<th>Ŧ</th>
<th>÷</th>
<th>÷</th>
<th>z</th>
<th>e.</th>
<th>ŧ</th>
<th>÷</th>
<th>F</th>
<th>m4 14.04 cm.d. 40.00.01.10.1</th>
</tr>
<tr>
<th>Function</th>
<th>Coupling resistor between vacuum tubes IN and LIM.</th>
<th>Grid lesk resistor for LIM vacuum tube.</th>
<th>Grid bias resistor for LIM vacuum tube.</th>
<th>Plate resistor for LIM vacuum tube.</th>
<th>Coupling resistor between LIM and ARF vacuum tubes.</th>
<th>Grid bias resistor for AMP vacuum tube.</th>
<th>Part of plate circuit filter for AMP vacuum tube.</th>
<th>Plate battery filter resistor for<br />
LIM vacuum tube.</th>
<th>To reduce effect of monitoring circuit on input current level.</th>
<th>IN transformer terminating resistance.</th>
<th>Crid bias.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTOR: Metallized glass tube filament restators element 0.2 megohm ±10%, 1/2 watt. 5/6" x 5/16" diameter moded in phenol plastic compound, cylindrical, 1-1/2" axial leads at each end.</th>
<th>RESISTOR: Same as H except 2 megolms.</th>
<th>RESISTOR: Same as H except 22,0000.</th>
<th>RESISTOR: Same as E.</th>
<th>RESISTOR: Same as H except O.4 megoim.</th>
<th>RESISTOR: Same as H except 900<sup>40</sup> .</th>
<th>RESISTOR: Metallized glass tube filament resistance element, 90,000 <sup>3</sup> ±10 <sup>4</sup> , 11 <sup>4</sup> H. * 11 <sup>4</sup> (america molded in phenol plastic compound, orlindrical, 1-1/2" axial leads at each end.</th>
<th>RESISTOR: Same as P except 20,000 <sup><em>t</em><em>o</em></sup> .</th>
<th>RESISTOR: Same as H except 5000 0.</th>
<th>RESISTOR: Same as H except 0.1 megolms.</th>
<th>RESISTOR: Same as H except 125000.</th>
</tr>
<tr>
<th>S16. C<br />
Stock No.</th>
<th>SUBSTITUTE* 326720</th>
<th>SUBSTITUTE*</th>
<th>326622-19</th>
<th>SUBSTITUTE*</th>
<th>SUBSTITUTE*<br />
326740</th>
<th>SUBSTITUTE*<br />
3Z5090-2</th>
<th>326630-28</th>
<th>SUBSTITUTE*<br />
326620-12</th>
<th>SUBSTITUTE*</th>
<th>SUBSTITUTE*<br />
324550</th>
<th>326125-1</th>
</tr>
<tr>
<th>Reference<br />
Designation</th>
<th>щ</th>
<th>٦</th>
<th>м</th>
<th>н</th>
<th>×</th>
<th>N</th>
<th>ρ,</th>
<th>œ</th>
<th>ω</th>
<th>AA</th>
<th>AB</th>
</tr>
&#10;</tbody>
</table>

\*Note: "Substitute (Stock No.)" indicates a similar unit stocked by signal corps depot on max. - min. list and is equal to described item in value, tolerance, and mechanical details.

|           |
|-----------|
| (Cont'd.) |
| Panel.    |
| Limiter   |
| Current   |

AC

ð

AE

AF

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>KS-8058C<br />
0.5 megohm</th>
<th>KS-8058C<br />
0.33 megolm</th>
<th>KS-8058c<br />
0.1 megolm</th>
<th>KS-80590<br />
20,000 <strong>0</strong></th>
<th>200X</th>
<th></th>
<th>65.77</th>
<th>6SL7CF</th>
<th>EXP-7086B</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>₩, E. Co.</th>
<th>± .</th>
<th>2</th>
<th>=</th>
<th>E</th>
<th></th>
<th>RCA</th>
<th>E .</th>
<th>Cinch</th>
</tr>
<tr>
<th>Function</th>
<th>Grid leak for IN vacuum tube</th>
<th>Screen grid resistor for IN<br />
vacuum tube.</th>
<th>Plate circuit resistor for IN vacuum tube.</th>
<th>Plate battery filter resistor for<br />
IN vacuum tabe.</th>
<th>With capacitor E forms a filter to remove high frequencies.</th>
<th>Amplifies signal currents and limits strong signals.</th>
<th>Limits peaks of polarity opposite those limited by LIW vacuum tube to obtain a square and symmetrical output wave.</th>
<th>Limits peaks of polarity opposite those limited by AMP vacuum tube to obtain a square and symmetrical output wave.</th>
<th>For vacuum tubes III, AMP, and LIM.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RESISTOR: Same as H except 0.5 megchm.</th>
<th>REGISTOR: Same as H except 0.35 megohm.</th>
<th>RESISTOR: Same as H except 0.1 megohm.</th>
<th>RESISTOR: Same as P except 20, 000<sup><em>t</em><em>o</em></sup> .</th>
<th>REVARACION COLL: Inductance 108 to 115 millienries mariamm dec resistance 440.0. 1-7/16 x 1-5/20 x 1 "ever-all, molded black phenol plastic spool on which is a ductateral wound coll with cellulose acctate cover.</th>
<th></th>
<th>VACUM TIBE: Periods, sharp cutoff, 2-5/8" x 1-5/16", metal tube, eight prongs.</th>
<th>VACUUM TUBE: Twin bricds amplifier, fil-<br />
ment voltage 6.3% filtment current 5 amperes.<br />
3-5/16" tover-all length x 1-5/16" diameter,<br />
glass tube, intermediate shell, octal, eight<br />
promgs.</th>
<th>WACHIN TUBE SOCKERS: 1-1/4" x 1-1/6" oval, x 3/4 " thick, sockee for 9-prong vacuum tube, moleda Inmulating material with two metal mounting lugs on opposite sides of socket, mounting sorew holes on 1 − 1/4 " centers, terminals approximately 1/4 " neyond insulating material.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>326750-30</th>
<th>SUBSTITUTE* 3Z67.53</th>
<th>324550</th>
<th>SUBSTITUTE*<br />
326620-12</th>
<th>301988-1</th>
<th></th>
<th>21116</th>
<th>2V6SL7GT</th>
<th>228678,10</th>
</tr>
&#10;</tbody>
</table>

\*Note: "Substitute (Stock No.)" indicates a similar unit stocked by signal corps depot on max. - min. list and is equal to described item in value, tolerence, and mechanical details.

Ä

AMP

LIM

|           |
|-----------|
| x-61680c. |
| and       |
| X-61680B  |
| Panels    |
| Rectifier |

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer Part No.</th>
<th>. W. E. Co. X-616808</th>
<th>X-61680C</th>
<th>**</th>
<th>" D-162003</th>
<th>"</th>
<th>" ISS-8665</th>
<th></th>
</tr>
<tr>
<th>Function</th>
<th></th>
<th>•</th>
<th>Suppress ripple in regulating circuit.</th>
<th>Suppress ripple in regulating circuit.</th>
<th>Ripple feedback.</th>
<th>Load filter.</th>
<th>Load filter. °</th>
</tr>
&#10;<tr>
<td>Name and Description</td>
<td>RECIPER: Regulated tube type, input 120v or 240v 50-60 cps, output d-c 120-150v, 0.8 or 0.5 amperes and a-c 10.2v 5 amperes, 6.6v 10 amperes, or 6.4v 10 amperes.</td>
<td>RECIFIER: Same as B except input 25 cps to 60 cps, and d-c output 0.6 ampere or 0.5 ampere.</td>
<td>CATACITUR: 2 Af $15%, 250 w-w d-c at +32F to +150F ambient temperature. 1-1/2" x 1-21/32" x 3-1/2", rectangular metal case, paper dislocutio, wax filled, 7/8" terminals, stud mounted. Moisture resistant W.E.Co. 2269A Same as F*.</td>
<td>CAPACITOR: Same as A* except 4 µf. Same as F**.<br />
Moisture resistant W.E.Co. no. 287A.</td>
<td>OAPACHOR: Sealed, oil filled, paper dielectrio, 0.75 <em>μ</em>ℓ ±75, 400 w-v d-c at -40% to 155% ambient temperature. 5-1/2" x l" x 1-1/2" rocetanglar metal can, terminals extend 15/1" above the top, neopreme insulated terminals, stud mounted.</td>
<td>CAPACITOR: 129 at minimum, at 120 cps 350 w-v d-c electrolytic, temperature range - 407 to 4,607, impedance et -407,127 maximum polarited, mounting lugs negative, single terminal positive, 1.5/6" x 3" cylindrical metal contains 1/2" terminal, mounted by means of four mounting lugs which extend through panel and are twisted to hold capacitor in place.</td>
<td>CAPACITOR: Same as C1 to C5* except 200 p.f.</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>3H4956-10</td>
<td>3H4956-11</td>
<td>30B2-7</td>
<td>3D4-52</td>
<td>`3DA750</td>
<td>3DB125-1</td>
<td>3DB200-1</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>Fi.</td>
<td>U</td>
<td>*&lt;</td>
<td>**<br />
**</td>
<td>д</td>
<td>20, 62, 64, 63, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64</td>
<td>4.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0</td>
</tr>
</tbody>
</table>

\*Provided only on rectifier X-61680B. \*\*Provided only on rectifier X-61680C.

### Rectifier Panels X-61680B and X-61680C. (Cont'd.)

\(9\)

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>esignation</th>
<th>Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td>å</td>
<td>3181.306A</td>
<td>CAPACHUGH: Paper dielectric, eroclor impregnated, lef #1256, 950 wer dec40g to #150g ambient comporture, -4.25/20 (finituling TVG "reminale) X -1./2" x 121/20" rectangular metal can, two mounting gruds. Molsume resistant W.E.Co. 306A.</td>
<td>Carrier and radio-frequency</td>
<td>以<br />
(20°。</td>
<td>D-162400</td>
</tr>
<tr>
<td>* *</td>
<td>3m2.860</td>
<td>CAPACITOR: Same as E* except 2 µ.f. Moisture resistant W.E.Co. no. 288A.</td>
<td>Carrier and redio-frequency<br />
filter.</td>
<td>±</td>
<td>D-162860</td>
</tr>
<tr>
<td>ž,</td>
<td>3m2-7</td>
<td>CAPACITOR: Seme as A*.</td>
<td>Ripple filter.</td>
<td>=</td>
<td>D-163135</td>
</tr>
<tr>
<td>**</td>
<td>31084-52</td>
<td>CAPACITOR: Same as A**.</td>
<td>Ripple filter.</td>
<td>ŧ</td>
<td>D-162003</td>
</tr>
<tr>
<td>HH</td>
<td>3DALD-1.52</td>
<td>GARATTOR: Paper dialectric 0.01 µf ±10%, 1500 u-v d-o at -40% to +187g. 2-5/8" high not in-gluiding terminals 2-5/8" wide over mounting lugs, 1 deep, rectangular steel can, terminals project 5/8" above top, 0.1 filled, hermetically sealed, two mouled terminals, two mounting lugs soldered to narrow side and flush with top.</td>
<td>. Radio-frequency filter.</td>
<td>E</td>
<td>D-164763</td>
</tr>
<tr>
<td>AC2<br />
AC2</td>
<td>322603.2</td>
<td>FUSES: 1/<em>k</em><sup><em>n</em></sup> × 1 − 1/<em>k</em><sup><em>n</em></sup> glass tube with fuse enchosed, 5 amperes.</td>
<td>Input fuses.</td>
<td>Littel<br />
or<br />
Buss</td>
<td>1043<br />
3AG-3 -</td>
</tr>
<tr>
<td>AC2</td>
<td>323275-1<br />
323285-2</td>
<td>FUSE MOUNTING: Terminal at end, cylindrical, molded black bakelite, finger operated knob, mounts in 1/2" knote in panel by threads on body. Littel2-1/8" x 7/16" with 1/4" terminal and 0. Busaman - 2" x 7/16" with 3/8" terminal and 11/16" diameter knob.</td>
<td>To mount Littel 1045 on Busaman<br />
3AC-3 fuse.</td>
<td>Littel or Or Buss</td>
<td>1075A<br />
HGM</td>
</tr>
<tr>
<td></td>
<td>L+8+Z9</td>
<td>GRIP, CORD: Fits 1/2" diameter hole, provided with nut to hold it in hole, 17/5<sup>∘</sup> " diameter oved hole, suitable for cord 1/4<sup>∘</sup> to 1/2<sup>∘</sup> ".</td>
<td>Output cord.</td>
<td>н % н</td>
<td>7327</td>
</tr>
<tr>
<td><strong>*</strong></td>
<td>2 <u>z</u> 7693-6</td>
<td>RELAY: Coll voltage rating 6.3y, range 5.5 to 7.5y, 0.5 ampere 60 ops, impedance 1999, der resistence 5.150, contact current 5 amperes at 1.15y single-pole double-throw. 1-5/ <em>β</em>‴ x 1-3/ <em>β</em>⁗ x 15/ <em>β</em>⁗ single-octol, from core, magnetic yake which also forms support and pivot for the armsture as well as a support for the stationary contacts, moving contacts attached to springs supported by armsture, arranged for front of optings supported by armsture, on a base for panel mounting.</td>
<td>Open telegraph output lead when rectifier is not operating. (B only).</td>
<td>¥, E, Co.</td>
<td>KS-5819-101</td>
</tr>
<tr>
<td>* DwO</td>
<td>*Droutded only on sectables we will no</td>
<td>2000 A 636000</td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

\*Provided only on rectifler X-61680B. \*\*Provided only on rectifler X-61680C.

\(6\) Rectifier Panels X-61680B and X-61680C (Cont'd.)

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>KS-5819-LO <sup>4</sup></th>
<th>3600 d</th>
<th>K3-8060C<br />
8200 W</th>
<th>KS-8060C<br />
9100</th>
<th>KS-8060C<br />
11,000</th>
<th>xs-8060c<br />
12,000</th>
<th>D-162813A</th>
<th>D-163016</th>
<th>22,000 22,000</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>w. bis. Co.</th>
<th>E</th>
<th>2</th>
<th>£</th>
<th>r</th>
<th>z.</th>
<th></th>
<th>e e</th>
<th>ŧ</th>
</tr>
<tr>
<th>Function</th>
<th>Open telegraph output when rectifier is not operating. (C only)</th>
<th>In control potentiometer.</th>
<th>In control potentiometer.</th>
<th>In control potentiometer.</th>
<th>In control potentiometer.</th>
<th>In control potentiometer.</th>
<th>In reference voltage circuit.</th>
<th>In reference voltage circuit.</th>
<th>Grid current limiter.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>REMAY: Same as R* except, coll voltage rating 5.6v, range 4.4 to 7.0v, 0.22 ampers d.c. 51w contact current 0.1 ampers at 115v, equipped with shading coll for paisating d.c.</th>
<th>RESISTOR: Metallized glass tube filament resistence element. Fixed resistance, 5600<sup>4</sup> +10%, <em>L</em> wett, <em>L</em> 1/ <em>μ</em> " <em>L</em> 1/ <em>μ</em> " diameter moulded in phenol plastic compound, cylindrical, <em>L</em> 1/ <em>L</em> 2" axial lead at each end.</th>
<th>RESISTOR: Metallized glass tube filament resistance element. Fixed resistance 6200° alog., 2 water. 1-25/4 x 5/45 diameter, molded in phenol plastic compound, cylindrical, 1-1/2" axial wire lead at each end.</th>
<th>RESISTOR: Same as B above except 91000,</th>
<th>RESISTOR: Same as B above except 11,00000.</th>
<th>RESISTOR: Same as B above except 12,0000.</th>
<th>REJISTUR: Fixed resistance total 700 <sup>th</sup> 12 <sup>th</sup> , 2 watts sotal. Wade up of one 520 <sup>th</sup> 12 <sup>th</sup> and three 600 12 <sup>th</sup> windings connected in saries. 3, x 1/2 <sup>th</sup> identical at side, wire wound on phenol fabric tube, four windings consecutively connected in saries, mounted by phenol fabric sorev incounted to possessial the sorev incounted to four Moistureproof coating.</th>
<th>RESISTOR: Fixed resistance 4/50°x1% 5 watts. 5.1/2" x 1.1/2" x 1.3/6" fat type, stud mounted 1.5/5" eneminals Wire wound on a core of heat resisting material. Moisture resistant W.E.Co. 18 type. Same as J.</th>
<th>RESISTOR: Metallized glass tube filament resistance element. Fixed resistance, 22,000°0 $\pm 206_{\rm A}/2$ watt (formerly 25,000°0), 5/6″ x 5/16″ diameter, molded in phenol plastic compound, cylindrical, 1-1/2' exist wire lead at each one.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>. 227693-10</th>
<th>326360-3</th>
<th>326582-4</th>
<th>326591-2</th>
<th>326611-3</th>
<th>326612-16</th>
<th>7-010325</th>
<th>326475</th>
<th>326622-16</th>
</tr>
&#10;<tr>
<td>Reference<br />
Designation</td>
<td>* * *</td>
<td>⋖</td>
<td>B<br />
(V Wiring)</td>
<td>B<br />
(W Wiring)</td>
<td>B<br />
(S Wiring)</td>
<td>B<br />
(R Wiring)</td>
<td>υ</td>
<td>А</td>
<td>54<br />
6청<br />
121</td>
</tr>
</tbody>
</table>

\*\*Provided only on rectifier X-61680C.

|           |     |
|-----------|-----|
| (Cont'd.) |     |
| x-61680c. |     |
| and       | ı   |
| X-61680B  |     |
| Panels    |     |
| ctifier   |     |

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>K3-8059D<br />
22,000 <sup>©</sup></th>
<th>D-166102</th>
<th>D-163016</th>
<th>D-1661C2</th>
<th><strong>3-</strong> 162825</th>
<th>D-162824</th>
<th>KS-55-63-L5<br />
2200 <sup>©</sup></th>
<th>YZ-RÇI</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th>E</th>
<th>E</th>
<th>=</th>
<th>=</th>
<th>E.</th>
<th>E</th>
<th>Mcro</th>
</tr>
<tr>
<th>Function</th>
<th>Filter of reference voltage circuit.</th>
<th>In timer supply.</th>
<th>In reference voltage circuit.</th>
<th>In timer supply.</th>
<th>Ripple suppression.</th>
<th>Ripple suppression.</th>
<th>Adjusteble part of control potentioneter.</th>
<th>Cover switch.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>RENISTOR: Same as A except 22,000 0 120%,<br />
1 watt.</th>
<th>RESISTOR: Fixed resistance, 1650 45% howetts. 29/2<em>e</em><sup>−<em>κ</em></sup> × 3 − 1/<em>e</em><sup><em>κ</em></sup> , tubular, 5/<em>e</em><sup><em>κ</em></sup> terminals at each and at right angles to axis, wire wound, vitroous ename, conting. Mounts by screw through center of core, same as <em>K</em> .</th>
<th>RESISTOR: Same as D.</th>
<th>RESISTOR: Same as H.</th>
<th>REFARMATION COLL: D.c resistance of winding (1-2) 12.20 mars man at 65% effective inducance of winding (1-2) with 100 22%, 650 cps applated to winding 5.20 henrys with 0.11 campere d-c in winding and 0.45 henry with 0.6 mapere d-c in winding, 5-7/16" x 4-5/8" x 0.6 mapere d-c in winding, 5-7/16" x 4-5/8" x 0.7 mounted, nuts and washers for mounting are furnished.</th>
<th>REMARMATION COLI. De resistance windings (1-2) 1.62 marium et 68 findetance .07 herry with 0.6 maper et -65 tindetance .07 5- <em>M</em><sup>4</sup> rectangular match cases, shall type, 5- <em>M</em><sup>4</sup> rectangular match cases, shall type, 3- <em>M</em><sup>4</sup> rectangular match cases, shall type, 3- <em>M</em><sup>4</sup> rectangular match cases, shall type, 3- <em>M</em><sup>4</sup> rectangular properties of the second cases, and the second of the same 1- <em>M</em><sup>4</sup> x 1- <em>M</em><sup>4</sup> aide, and tapped holes on same 1- <em>M</em><sup>4</sup> x 1- <em>M</em><sup>4</sup> aide.</th>
<th>RHEOSTAT: 2200 <sup>3</sup> 1.0%, 2 wetts, 1.27/32" diameter x 3.1/72" thick, 17/32" shaft with screenfarter stope, three 5/3" terminals, mounts by 3/6" diameter x 1/2" bushing which is furnished with look mut and look wesher, equipped with aust cover. Moisture resistant.</th>
<th>SWITCH: A-c rather 10 amperes 125v, 7 amperes 25v, 7 amperes 50v, ver-all size 1-15/16" long, 11/16" wide, 1-5/4" high, normally open contacts, existite enclosed, panel mounted, 15/2" 72 threaded bushing and two lock mate for mounting on meximum 3/6" thick panel.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>326622-16</th>
<th>326016 <strong>E-1</strong></th>
<th>326475</th>
<th>526016E-1</th>
<th>301,987-23</th>
<th>, 12-1267-24<br />
,</th>
<th>227288-6</th>
<th>329558</th>
</tr>
<tr>
<th>Reference</th>
<th>ಅ</th>
<th>*<br />
*<br />
III</th>
<th>م</th>
<th>K**</th>
<th>ជ</th>
<th>12" "Y" ("X" &amp; "Y" Viring only)</th>
<th>ρι</th>
<th>T#S</th>
</tr>
&#10;</tbody>
</table>

\*\*Provided only on rectifier X-61680C.

### (6) Rectifier Panels X-61680B and X-61680C. (Cont'd.)

<table style="width:100%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Manufacturer's<br />
Part No.</th>
<th>3+141 .</th>
<th>s, co. p-166266</th>
<th>D-166220</th>
<th>n-160956</th>
<th>" KS-6706-12</th>
<th>KS-5839-L01</th>
</tr>
<tr>
<th>Manufa</th>
<th>James</th>
<th>på<br />
på</th>
<th></th>
<th>reuit.</th>
<th>ament hesting.</th>
<th>ament heating.</th>
</tr>
&#10;<tr>
<td>Function</td>
<td>Change from 120 to 240v.</td>
<td>A-c input.</td>
<td>Output.</td>
<td>In reference voltage circuit.</td>
<td>Provides delay for filament heating.</td>
<td>Provides delay for filament hesting.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>TERNIMAL STRIP: Three double screw terminals, 6-32 x $J/\mu^{\rm U}$ brass midsel-plated screws in bactulate base with bekelite barriers between terminals, $1-J/\delta^{\rm U}$ wide x $J/\delta^{\rm U}$ Mpp x $2^{\rm U}$ inde, terminals on $T/J/\delta^{\rm U}$ conters, surface mounted, two screwholes at each end for mounting.</td>
<td>TERRITAL STRIP: 1-3/8" long, 1-3/8" wide (in- cluding terminals) 3/52" high, consists of two 1-5/4" into 0.04" high, consists of two 1-5/4" into 0.04" high, consists of two first of the solder the finish, two hard rubber strips and con brack maple block are each 1-3/8" tought x 1/2" wide and way only in thickness, terminals mounted in 11/10" thick on 15/32" centers and bealf in place by 13/6" thick hard rubber hlock, tiese two blocks are assembled with a hard maple base block 3/8" Moisture resistant W.E.Co. 250A.</td>
<td>TERMINAL STRIP: 1-9/32" x 1-15/32" x 1-9/16" over-all eight double end terminals staggered and on 5/32" centers, molded in black phenol plastic base. Moisture resistant W.E.Co. 700A.</td>
<td>THERMISTOR: 0.025 ampere d-c through tharmistor produces a voltage drop of approximately 50v. 1" (4.95/52" luge) x 3/4" x 1-1/4" (-9)10" terminals rectangular metal can, surface mourted by mounting lugs flush with bottom, consists of two directly abeated leads individually seeled in helium filled glass envelopes, potted in metal can motature resistant finish.</td>
<td>THER: 110v, 60 ops. 3-3/8" x 3-1/16" x 2-13/32" over-all, 10" lead wires, motor-operates, spring reset, time adjustable, set for 15 seconds operate, 2 seconds restore.</td>
<td>TIMES: IT to 2 Lv, 60 gas or 105 to 126v 25-50 cps when in series with 3900. 4-5/4" x 3-5/16" x 2-7/8" over-all, with tearminals barting 0.0655" hole or lead connection. Notor-speried spring reset SPIM. Set for 15 to 18 seconds operate at</td>
</tr>
<tr>
<td>Stock No.</td>
<td>2z940 <strong>3.6</strong></td>
<td></td>
<td>. 229408.4</td>
<td>326926</td>
<td>4.DM8708</td>
<td>4 <strong>.DW</strong> 5839</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>AC</td>
<td>4</td>
<td>щ</td>
<td>E4</td>
<td>*01</td>
<td>**</td>
</tr>
</tbody>
</table>

\*Provided only on rectifier X-61680B. \*\*Provided only on rectifier X-61680C.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>P-164688</th>
<th>D-165675</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>°00<br />
ស្តី<br />
**</th>
<th>=</th>
</tr>
&#10;<tr>
<td>Tunction</td>
<td>Changes line voltage to voltage required by rectifier and auxiliary tube filtaments. Rectifier B only.</td>
<td>Changes line voltage to voltage required by rectifier and auxiliary</td>
</tr>
<tr>
<td>Name and Description</td>
<td>THANGECHARS: With 120v 50-60 ops applied to terminals I and 2, with terminal I connected to terminals I and 2 connected to terminal 4, or with 26v, 50-60 ops applied to terminal 5, winding (10-11) and (11-12) each delivers 5 amperes at approximately 2.5v, winding (15-14) delivers 0.03 amperes at approximately 2.5v, winding (15-16) delivers 0.05 amperes at approximately 10-2 or winding (17-19) delivers 10 amperes at 6.4v and either winding (17-18) delivers 10 amperes at 6.4v and either winding (17-18) delivers 10 amperes at 6.4v and either winding (19-90) or winding (16-90) working into venum tutes operating as a full-wave rectifier, inductively terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s amperes at 6.8v and (10-12) terminately delivers 0.4s and (10-12) terminately delivers 0.4s and (10-12) terminately delivers 0.4s and (10-12) terminately delivers 0.4s and (10-12) terminately delivers 0.4s and (10-12) terminately delivers prominately delivers prominately delivers 0.8v and (10-12) terminately delivers 0.</td>
<td>TRANSFORMER: With 120v, 50-60 ope applied to terminals 1 and 2 with terminal 1 connected to ter-</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>229623.1 ·</td>
<td>229623.3</td>
</tr>
<tr>
<td>Reference</td>
<td>*4</td>
<td>11*</td>
</tr>
</tbody>
</table>

Trianglauskar; with the Lovy, 50-EO gas applied to Perminals 1 and 2 with terminal 1 connected to terminals 2 and terminal 2 connected to terminal 4 minals 2 and terminal 2 connected to terminal 4 or with 240v, 50-EO gas applied to terminals 1 and with terminal 2 connected to terminals 1, whidings (10-11) and (11-12) each delivers 3 amperes 0.05 sampre at approximately 2.7v, winding (12-14) delivers 0.05 sampre at approximately 2.7v, winding (12-15) delivers 10 amperes at 5.6v, or winding (17-12) delivers 10 amperes at 5.6v, or winding (17-12) delivers 10 amperes at 5.6v, or winding (17-12) delivers 10 amperes at 5.6v, or winding (17-12) delivers 10 amperes at 6.5v, or winding (17-12) delivers 10 amperes at 5.4v, or winding (17-12) allivers 10 amperes at 6.5v, or winding (17-12) allivers 10 amperes at 6.5v, or winding (17-12) allivers 10 amperes at 6.5v, or winding (17-12) allivers 10 amperes at 6.5v, or winding (17-12) allivers 10 amperes at 6.5v, or winding (17-12) allivers proximately (10-12) Terminals 7 and 11 are the center taps of winding 6.9c) and (10-12) respectively. 8.5v = 11/72° respectively. 8.5v = 11/72° respectively. 8.5v = 11/72° respectively. 9.5v = 11/75° respectively. 9.5v = 11/75° respectively. 9.5v = 11/75° respectively. 9.5v = 11/75° respectively. 10.5v

\*Provided only on rectifler X-61680B. \*\*Provided only on rectifler X-61680C.

|           |                                |
|-----------|--------------------------------|
| (Cont'd.) | and contraction of the last of |
| x-61680c. | The second second second       |
| and       |                                |
| X-61680B  |                                |
| Panels    |                                |
| Rectifier |                                |

|  |
|----|
| Name and Description AGUUM TUBE: Thyratron, filament voltage 2-1/2, filament amperes 3-1/4, maximum peak voltage between anode and grid 1250, maximum swarage |
| anode current the ampere. J=Jlto Loug, 1-25/22 diameter. TACUN TER SOCKET: 2" x 1-5/3" elliptical base 1/4" high 1-5/4" diameter x 7/1.6" high sound part on top of base, over-all height 11,16", maniled baseltte, ordel socket for S-proop ver- mental socket for S-proop ver- mental socket for socket ver- mental socket for S-proop ver- mental socket for S-proop ver- mental socket for S-proop ver- mental socket for S-proop ver- |
| mounting centers 1-11/16" 1-17/8" x 1-/5" x 1/5" thick, votul TUBE CLAMP: 2-16" x 1-/5" x 1/5" thick, oval steel with hole in center to fit around and grip a vacuum tube, sorew holes 1-11/16" centers. |
| ACCUM TURE CAP: 19/32" x 21/32" timed phospher bronze citp enclosed in black molded insulating material, fits $23/64$ " tube cap, 6" Alden glass vire lead. |
| TARISTER, Assembly of Wo copper-oxide discs. Two of these varistors required to make a bridge connocted full-wave receiffer with an output rathing of 0.050 augment receiffer with an output rathing of 0.050 augment at 50 d.c. at an ambient camperature of 1.050 maximum 3.1/4" long x 13/16" diameter. Inlas at each side, four nuts and four lockwashers are furnished for mounting, has enveloping gray lacquer finish over black saphalt varnish, same as W.E.Co. 59A except it has mounting studs at both ends instead of one and only and is moleture re- |
| VARISTOR: Consists of 16, $3/4$ " diameter oxidized copper dises with an enveloping lacquer finish. 0.075 ampere 4- maximum continuous output at 12 dec, maximum continuous output at 12 dec, maximum ambient temperature 10.5% dises arranged electrically to form a bridge. $2-7/16$ " long $11$ -cluding $11/6$ " long mounting end, $21/36$ " diameter, oliminal at side. Moisture resistant W.E.Co. 17A varistor. |
| WRISTOR: Four 1-3/8" dismoter selentum rectifier discs. D-c output 0.137 ampers at \$\mu\_{\rm t}\$ we d-c ambient comparature -0.57 ampers at \$\mu\_{\rm t}\$ we d-c ambient comparature -0.57 cupset 0.13/6" in the four containing stud x 1-3/6" dismoter, no. 6 mounting stud x/3" none, 5/6" terminate on side, moisture resistant lacquer finish. |

\*\*Provided only on rectifier X-61680C.

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td></td>
<td>12-956-E4</td>
<td>POWER UNIT: This equipment consists of a trens-<br />
former to the primary of which is connected a<br />
artich for the selection of operation from 115<br />
or 250v a.c. service, a selection divide 115 and a.d. a tradraction out, especialization. The transformer also has two sets of taps,<br />
coarse and film on the secondary winding to<br />
which are connected tap switches for the con-<br />
trol of the output voltage. This apparatus is<br />
assembled on a resel monthing place? "Atde<br />
which is equipped with a removable cover and<br />
drilled for 19" relay rate. A 2"-0" coved with<br />
a polarized cap is provided for the input con-<br />
nection and a terminal block is provided for<br />
connecting the output leads.</td>
<td>Changee 115-230v a-c into</td>
<td>, in the state of</td>
<td>11st 01</td>
</tr>
<tr>
<td></td>
<td>32-930</td>
<td>CAP: (Extractor) Bakelite, part of fuse mounting HEM which holds thee and is used in connection with removing the fuse. 11/16" dismeter x 3/4 " long.</td>
<td>Part of fuse mounting.</td>
<td>Buss</td>
<td>9363 1/2</td>
</tr>
<tr>
<td>•</td>
<td>621727-1</td>
<td>FING CAP. Rolardised, 2-conductor, 10A 250v 15A 127v. i1/2" diameter, x i5/4" high over-all, armored, cord grip for cord 0.296" to 0.562" diameter, parallel blades.</td>
<td>Used on a-c line cord.</td>
<td>Hubbell</td>
<td>7059</td>
</tr>
<tr>
<td><strong>3</strong> 8</td>
<td>3m500-7</td>
<td>CAPACITOR: Electrolytic 500 Af +100$ -10$ at 120 ops; 200 w-v d-c, ambient temperature 40 to +85c. Cylindrical bakalite case, moisture-proofed, one positive and one negative, solder-type terminal at one end, mounted by means of a circular bracket. Approximately 2-1/10"</td>
<td>Load filter.</td>
<td>Me.</td>
<td>94748-04SP</td>
</tr>
<tr>
<td>βto <sub>ξ</sub></td>
<td>32-2601,16</td>
<td>FUSE: One ampere 250v fuse in a glass tube 1/4" disaster x 1-1/4" ong with nickel-plated caps at each and. Fuse has a thermal curous which operates on low overloads of long duretion and a fuse link which operates on high overloads of short duration.</td>
<td>Overcurrent protection.</td>
<td>Buse<br />
Littel</td>
<td>MDK-1<br />
1268</td>
</tr>
<tr>
<td>,</td>
<td>323285-2</td>
<td>FUSE MODERING: Molded black bakelite, cylindrical, terminal at est date, fitneer operated mod 11/16" diameter mounts in 1/2" hole in panel. Threads on body with mut and washer for mounting.</td>
<td>Holds fuse.</td>
<td>Buss</td>
<td>ЕОМ</td>
</tr>
<tr>
<td></td>
<td>225822-2</td>
<td>ENOB; Black insulating material, bar knob with pointer and white line on pointer, radius $3/4"$ , height $7/8"$ .</td>
<td>Used with voltage adjusting switches 212-6.</td>
<td>X-X</td>
<td>S-246-31</td>
</tr>
</tbody>
</table>

\(7\) Disc-type Rectifier, Manual Regulation, 0.24 Ampere Direct Current, 130 Volta. (Cont'd.)

<table style="width:96%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>PL238</th>
<th>RFTO</th>
<th>0211</th>
<th>3282</th>
<th>212-6</th>
<th>T2.fr</th>
<th>6RS5 <strong>E</strong> 4V</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>Par Eq</th>
<th>±</th>
<th>Ohmite</th>
<th>п-0</th>
<th>Ohmite</th>
<th>Put Bq</th>
<th>년<br />
전</th>
</tr>
<tr>
<th>Function</th>
<th>Input and output lead con-<br />
nection.</th>
<th>Voltage ripple suppression.</th>
<th>Voltage stabilizer at 11ght load.</th>
<th>A-c line transfer.</th>
<th>Voltage adjusting.</th>
<th>Changes input voltage to voltage required by rectifier.</th>
<th>Rectification.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>TERRINA PARE: "x 1-3/4" x 3/16" black bakelite with four E.B.Jones no. 59 screw terminals attached, two mounting holes 7/52" diameter on 3-1/4" centers.</th>
<th>REMCTUR-FILTER: Resistance 10.80°s ts 24°c. Inductions 5.5 hurrys with 0.25 agree dec, uncertured at 60 cps. 2-1/2" stack of iron 5-3/4" x 3-1/3", four 10-24 studs 5/8" long on 2-1/8" x 3-1/8" centers for mounting through 2-1/4" x 2-9/16 centers for mounting through 5-1/4" x 2-9/16 centers. Steel shell on rear. Solder terminals on front.</th>
<th>RESISTUR: Fixed, $40000 $10$, 310$ maximum 0.079 ampere maximum, 25 watte. Wire wound on tubular orerate orea, treoue emanded, 910 diameter x 2" long approximately. Radial terminals near each end and redial supporting lugs at each end.</th>
<th>SWITCH: STEI, toggle, rated one ampere 250°, 3 amperes 125°, solder lug type 1" x 17/32" x 1/2" over-all.</th>
<th>SWINCH: (TAP) Six tage, rotary motion 150 degrees, yarpares 1.9v −2.1/4<sup>4</sup> distancer x.1-7.10 <sup>4</sup> thick with 1.4v diameter each 7(0". long. 3/0"-2; threeded bushing and hexagonal nut for mounting.</th>
<th>TRANSPORMER: Continuous input rating 120 watts. Primary wound for 115/290 at 25-50 cps a-c., With 115/290 on primary and rated load on secondary. The secondary are stored at 22-70° at the secondary has five coarse steps of 19° each and five fine steps of 1.0° each of 1.5% x 2 − 1/4 ° etack of 10° each steps of 1.0° each 7 ° x 1 − 1/6 ° etack of 10° each steps at 10° each 7 ° x 1 − 1/6 ° etack of 10° each steps at 10° each each each each each each each each</th>
<th>VANISTOR: Full-wave bridge, Furnishes 0,24 ampere at 130v. Schenium disc type, Four 5-1/2" arms each equipped with twieve 1-1/2" diamster discs.</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th>42-6720</th>
<th>3C323-3A</th>
<th>32-6400-31</th>
<th>32-9849.31</th>
<th>328300-4</th>
<th></th>
<th>3 <strong>4</strong> 4956~19</th>
</tr>
<tr>
<th>Reference</th>
<th></th>
<th>r <del>1</del></th>
<th>В3</th>
<th>†MS</th>
<th>7.TWS</th>
<th>E4</th>
<th>Al-A4</th>
</tr>
&#10;</tbody>
</table>

|        |
|--------|
| 2      |
| al     |
| 8.1    |
| 51     |
| 71     |
| End!   |
| 63     |
| had \| |
| \*\*   |
| 91     |
| 44     |
| 0      |
| 40     |
| Oil    |
| \_     |
| m      |

<table style="width:100%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th>X-61789A-1</th>
<th></th>
<th>P-264138</th>
<th>ES-800238,<br />
G1</th>
<th>35M</th>
<th>25R</th>
</tr>
<tr>
<th>Manufacturer</th>
<th>W. E. Co.</th>
<th></th>
<th></th>
<th>=</th>
<th></th>
<th>ŧ</th>
</tr>
<tr>
<th>Function</th>
<th>Provides a housing for the following equipment panels and associated virths: Spare free holds</th>
<th></th>
<th>Holds four spare cartridge-type fuses.</th>
<th>Bolds seven spare W.E.Co. no. 35 type<br />
fuses or seven spare W.E.Co. no. 74<br />
type heat colls.</th>
<th>Overload protection.</th>
<th>Overload protection.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>OABINET: 7'-0" high, 1'-10-1/4" wide, 1'-5" deep, sheek steel cabined with from and rear door. Capacity of 45 mounting plates 1-74" x 19" Weight of complete cabinet approxi- matchy 425 pounds. List 1 Framarorit, assembly Wirling, and equipment for one complete case—\nince of Raid relative Ferminal Equipment of Raid relative Ferminal Equipment or 2'ory, 30-00 ps, (includes equipment per X-cir[89-zil, X-cir[80-zil, X-cir[</th>
<th>Spare Fuse Panel, X-61789A-1, Figure G.</th>
<th>FUSE MCHNTING: Oak block 1-5/8" long, 1-23/32" base and 1-23/32" high cut at angle of 60' from verifiest. Four holes 5/16" diameter x 3/4" deep, drilled in block for mounting eare cartridge type these. Boles in two rows centered 1/2" horizontally and 5/6" vertically. Top rows centered 11/16" from top edge. Boles 9/16" from ends.</th>
<th>FUSE BOLDER: Made up of a matal support and a flat spring, each with nickel plate finish 5 − 1/4 " long x 15/16 " high and 1/2 " wide.</th>
<th>FUSE: Indicator alam type. Rated 5 amperes 90-120v. Operates on <em>c</em> − 1/2 amperes in less than 5 minutes. Alam-type fuse with green bead on indicator and fuse wire in a porcelant back of prevents tile flash. Liy/ 64<sup><em>μ</em></sup> . X. Liy/ 2<sup><em>ν</em></sup> X. S/6 overall. Fits no. 6 sorew, mounting sorews on 1-5/ 16<sup><em>ν</em></sup> conteres.</th>
<th>FUSE: Indicator alarm type. Rated 0.18 ampere 90v operates on 0.77 ampere in less than 1-12 minutes. Alarm type fuse with pealow beed on indicator. 1145/64" x 13/32" x 3/6" over-all. Files no. 10 scree, mounting screes on 1-5/16".</th>
</tr>
<tr>
<th>Sig. C<br />
Stock No.</th>
<th></th>
<th></th>
<th>323285-7</th>
<th>322875-1</th>
<th>3221.55N</th>
<th>322135R</th>
</tr>
<tr>
<th>Reference</th>
<th>· ·</th>
<th>( <u>s</u> )</th>
<th>SPARE</th>
<th>SPARE</th>
<th></th>
<th>•</th>
</tr>
&#10;</tbody>
</table>

<table style="width:85%;">
<colgroup>
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
<col style="width: 5%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>Manufacturer's<br />
Part No.</th>
<th></th>
<th>74E</th>
<th></th>
<th>D-163568</th>
<th></th>
<th>2308</th>
<th></th>
<th></th>
<th>239A</th>
<th></th>
<th></th>
<th></th>
<th>2164</th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th>Manufacturer</th>
<th></th>
<th>₩. ₩.</th>
<th></th>
<th>ŧ</th>
<th></th>
<th>F</th>
<th></th>
<th></th>
<th>£</th>
<th></th>
<th></th>
<th></th>
<th>=</th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th>Function</th>
<th></th>
<th>Overload and sneak current<br />
protection.</th>
<th></th>
<th>Connecting point between equipment<br />
wiring and exterior cables.</th>
<th></th>
<th>For mounting test Jacks.</th>
<th>For measuring noise-suppression con-<br />
trol current of channel A.</th>
<th>For measuring noise-suppression control current of channel B.</th>
<th>For measuring receiving relay current of circuit 1.</th>
<th>For measuring receiving relay current of circuit 2.</th>
<th>For measuring current in receiving loop.</th>
<th>For patching the output of channel A marking detector.</th>
<th>For patching the output of channel A spacing detector.</th>
<th>For patching the output of channel B marking detector.</th>
<th>For patching the output of channel B spacing detector.</th>
</tr>
<tr>
<th>(Cont'd.)</th>
<th>Name and Description</th>
<th>Spare Fuse Panel, X-617894-1, Figure G. (Cont'd.)</th>
<th>HEAT COLL: Indicator alarm type, 5.50<em>t</em><em>o</em>80 , will carry 0.165 ampere for three hours, will operate in 3.1/2 minutes on a current of 0.265 ampere at 60<em>π</em> ambient temperature, 1.4%64<sup><em>μ</em></sup> x 1.5%2<sup><em>μ</em></sup> x 1.5%6<sup><em>μ</em></sup> over-all, Fits no. 6 screw mounting screws on 1.5%6<sup><em>μ</em></sup> centers.</th>
<th>Terminal Strips, X-617898-1, Figure B.</th>
<th>TEMINAL STRIP: 2-9/32" long x 1-3/4" wide x 2-5/6" deep, Four rows of eight terminals per row, Brass double ended solder terminals with solder dip finish, terminal mounting strips made of hard rubber. (Moisture resistant W.E.Co. no. 151A.)</th>
<th>994-1, Figure E.</th>
<th>JACK MOUNTING: 5/8" x 1-23/22" x 19" black insulating material reinforced by metal strips and equipped with mounting 149s. Four mounting screws on 1-1/4" x 18-1/4" centers. Drilled for 28 jacks. Number plates at each end. Designation etrips showe and below jacks.</th>
<th></th>
<th>JACK: Singly mounted, five terminals viz: tip,</th>
<th>file, sizer, item to the size of the size</th>
<th>x 3.23/64" over-all. Used with W.E.Co. no.<br />
110, 150, 184, 202, 207, and 213 plugs.</th>
<th></th>
<th></th>
<th>JACK: Singly mounted, five terminals wiz: tip, sleeve, break contact on tip and extra set of break contacts. Heavily insulated, single</th>
<th>mounting lug, mounts in 29/64" wittling. Terminals of the and tip break contact spring takes two 16 Res wires other terminals take two 19 B&amp;S</th>
<th>wires, 9/16" x 13/16" x 3-15/32" over-all. Used with W.E.Co. no. 47, 116, 144, 151, 153, 154, 217, 241, and 305 place.</th>
</tr>
&#10;<tr>
<td>Cabinet Equipment.</td>
<td>Sig. C<br />
Stock No.</td>
<td>Spare Fuse Panel,</td>
<td>30600</td>
<td>Terminal Strips,</td>
<td>4E9981A-1</td>
<td>Jack Strip, X-61789A-1, Figure E.</td>
<td>4c5723B</td>
<td></td>
<td></td>
<td>4C4839A</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>4c4716A</td>
<td></td>
</tr>
<tr>
<td>5 (8)</td>
<td>Reference</td>
<td>( <u>s</u> )</td>
<td></td>
<td>( <u>ā</u> )</td>
<td></td>
<td>(5)</td>
<td>,</td>
<td>CURRENT<br />
SPR A</td>
<td>SPR B</td>
<td>REC RET 1</td>
<td>REC REL 2</td>
<td>LOOP</td>
<td>DET OUT</td>
<td>CH A S</td>
<td>CH B M</td>
<td>S &amp; EO</td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>218A</th>
<th></th>
<th></th>
<th></th>
<th>226A</th>
<th>545</th>
<th>238A</th>
</tr>
<tr>
<th>Manufacturer</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>W. E. Co.</th>
<th></th>
<th></th>
<th></th>
<th>E</th>
<th>E</th>
<th>τ</th>
</tr>
<tr>
<th>Function</th>
<th></th>
<th>For patching the combined outputs of channels A and B marking detectors.</th>
<th>For patching the combined outputs of channels A and B spacing detectors.</th>
<th>For patching the input of relay circuit 1.</th>
<th>For patching the input of relay circuit 1.</th>
<th>For patching the output of receive relay circuit 1.</th>
<th>For patching the output of receive relay circuit 2.</th>
<th>For patching the receive loop.</th>
<th>For patching the input of relay circuit. A list when there is no plug. In the jacks it commetts the disc- type rectifier to receive relay circuit. When plugs are in the jacks the disc-type rectifier is connected to relay circuit.</th>
<th>Provides operating power for the 1-195 relay test set.</th>
<th>For measuring voltage of regulated tube rectifier, for measuring voltage of ilso-type rectifier.</th>
</tr>
&#10;<tr>
<td>Name and Description</td>
<td>94-1, Figure E. (Cont'd.)</td>
<td></td>
<td></td>
<td>JACK: Singly mounted, three terminals wiz: tip,</td>
<td>sulated, single mounting lug, mounts in 29/64" drilling. Terminal of alove spring takes two drilling. Terminal of alove spring takes two drilling.</td>
<td>15 Dec Wires, Outer committee care on it has wrees, 9/16" x 13/16" x 3-15/32" over-all. Used with same plugs as CH A M.</td>
<td></td>
<td></td>
<td>JACK: Singly mounted, five terminals vtz. tip, alseve, and one set of transfer contacts. Beavily insulated, single mounting lugs mounts in 29/6<sup>4</sup> drilling. Terminal of tip spring takes two 16 28.8 wires, other terminals take two 19 88.8 wires, 15/16<sup>6</sup> x 13/16<sup>6</sup> x 3.5/32<sup>6</sup> over-all. Used with same plugs as GR A M.</td>
<td>JACK: Singly mounted, three terminals vis: ttp, ring, and slowve Beavily insulated, single mounting lug, mounts in $2/64" drilling, Terminals take two ly Back strees, 9/16" x 13/16" x 3-15/26" cver-all. Used with log and similar type plugs.</td>
<td>JACK: Same as TEST SET BAT except for use with 110 and similar type plugs.</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>Jack Strip, X-61789A-1, Figure E.</td>
<td></td>
<td></td>
<td></td>
<td>. 55500#</td>
<td></td>
<td></td>
<td></td>
<td>225535</td>
<td>225523</td>
<td>- 225522</td>
</tr>
<tr>
<td>Reference<br />
Designation</td>
<td>(ō)</td>
<td>CH A&amp;B M</td>
<td>DET OUT</td>
<td>REC REL IN<br />
CKT 1 M</td>
<td>CKT 1 S</td>
<td>REL OUT</td>
<td>REL OUT</td>
<td>REC LOOP</td>
<td>CKT 2 M</td>
<td>ISI<br />
SEL BAT</td>
<td>V LIST TEST TEST TEST</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
<col style="width: 3%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>35N</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>35B</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Manufacturer</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>W. E. Co.</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>r</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Function</th>
<th></th>
<th>Protects filaments of tubes VI-3 of AFC.</th>
<th>Protects filements of tubes 74-5 of AFC.</th>
<th>Protects fuse alaım buzzer.</th>
<th>Protects buzzer when energized through relay contacts.</th>
<th>Protects the marking detector circuit channel A.</th>
<th>Protects the spacing detector circuit channel A.</th>
<th>Protects the noise-suppression circuit, channel A.</th>
<th>Protects the marking detector circuit, channel B.</th>
<th>Protects the spacing detector circuit, channel B.</th>
<th>Protects the noise-suppression circuit, channel B.</th>
<th>Protects filament supply to WA and VB tubes.</th>
<th>Protects filament supply to WC and WC tubes.</th>
<th>Protects current limiter A.</th>
<th>Protects current limiter B.</th>
<th>Protects automatic-frequency control.</th>
<th>Protects plate alarm relay.</th>
<th>Protects detector A.</th>
<th>Protects detector B.</th>
<th>Protects frequency indicator.</th>
<th>Protects current limiter A.</th>
<th>Protects current limiter B.</th>
<th>Protects receiving relay 1.</th>
<th>Protects receiving relay 2.</th>
<th>Protects power supply to test set battery jack.</th>
</tr>
&#10;<tr>
<td>("da.) Name and Description</td>
<td>Figure F.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>WSE: Indicator alaym type, Rated 5 amperes 90-150v. Operates on 6-1/2 amperes in less</td>
<td>than 5 minutes.<br />
Green bead on indicator and fuse wire in a<br />
noncellain tube to present side flash.</td>
<td>1-43/64" x 13/32" x 3/8" over-all. Fits no. 6 screw, mounting screws on 1-3/16" centers.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>3: Indicator alarm type. Rated 0.18</td>
<td>ampere 90v. Operates on 0.27 ampere in less than 1-1/2 minutes.</td>
<td>rellow bead on indicator. 1 − 45/64<sup>∘</sup> × 15/32<sup>∘</sup> × 5/8<sup>∘</sup> over-all. Fits no. 10 screw, mounting</td>
<td>screw on 1-3/16" centers.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>(3) Cabinet Equipment, (Cont'd, Reference Sig, C Designation Stock No.</td>
<td>(d) Fuse Penel, X-61789A-1, Figure F.</td>
<td>46.3V FIL. AFC VL-3</td>
<td>AFC V4-5</td>
<td>ALM-BUZ</td>
<td>ALM-REL</td>
<td>DET A M</td>
<td>Det a s</td>
<td>DET A MS FUSE 90-</td>
<td>DET B M - 322135W Gre</td>
<td>DETRS</td>
<td>DET B NS</td>
<td>T ApB</td>
<td>FIC,D</td>
<td>LIM A</td>
<td>LDM B</td>
<td>+130V PLT<br />
ARC</td>
<td>ALM</td>
<td>DET. A</td>
<td>DET B</td>
<td></td>
<td>LINA A SZZ155R Yell</td>
<td>LIM B</td>
<td>REC R 1</td>
<td>REC R 2</td>
<td>TST SET</td>
</tr>
</tbody>
</table>

<table style="width:100%;">
<colgroup>
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
<col style="width: 7%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th></th>
<th>35S</th>
<th></th>
<th>五九人</th>
<th>BW 1/2</th>
<th></th>
<th>7.8</th>
<th><strong>4</strong></th>
<th></th>
<th>R291</th>
<th>RI</th>
<th>D-161699EK</th>
</tr>
&#10;<tr>
<td>Manufacturer</td>
<td></td>
<td>W. E. Co.</td>
<td></td>
<td>:</td>
<td>IRC</td>
<td></td>
<td>₩. B. Co.</td>
<td>=</td>
<td></td>
<td></td>
<td>=</td>
<td>r</td>
</tr>
<tr>
<td>Function</td>
<td></td>
<td>To be used in place of W.E.Co.<br />
no. 74E heat coils if available.</td>
<td>For protection of. P and T relay</td>
<td>circuits. For protection of receive relay circuit.</td>
<td>When fuse operates it prevents adjacent fuses from operating.</td>
<td></td>
<td>Operates when frequency is outside of predetermined limits,</td>
<td>Indicates that fuse is operated.</td>
<td></td>
<td>Operates when a FIF thas operates thereby<br />
closing circuit to energize buzzer,<br />
Operates when a TELEC fuse operates thereby<br />
closing circuit to energize buzzer,</td>
<td>Cover for P and T relays.</td>
<td>With resistor B1 causes the meter to indicate full scale with a 50 milliamere loop current.</td>
</tr>
<tr>
<td>Name and Description</td>
<td>04-1, Figure F. (Cont'd.) FUSE: Indicator slarm type, Rated 0.25 ampere. Ess nickel chromium iron flue wire.</td>
<td>Operates on <em>ν</em><sub>1, 1</sub> /c maper in test cannot number of leave glass bead on indicator. 14/5/64" x 13/56" x 3/8" over-all. Fits no. 10 screws, mounting screws on 1-3/16" centers.</td>
<td>HEAT COLL: Indicator alarm type, 6.5 to 8 will carry 0.185 ammere for 3 hours, will operate in</td>
<td>3 − 1/2 minutes on a current of 0.265 ampere at 668 ampere at -1-3/15" x minist themperature 1 − 43/64<sup>∘</sup> x 13/32<sup>∘</sup> x 1 − 3/16<sup>∘</sup> vorex.all. Fits no. 6 screw, mounting screws on 1 − 3/16<sup>∘</sup> centers.</td>
<td>RESISTUR: Fixed cylindrical 5<sup>10</sup> ±10% 1/2 watt. Wire wound, molded in phenol placefor, compound, 5/16<sup>∘</sup> diameter x 5/6<sup>∘</sup> long.</td>
<td>Alarm and Misc. X-61789A-1, Figure D.</td>
<td>EMII. D-o l4 to 40v, a-c 25 to 50v 50-60 ops; coll resistence 20k8 <sup>0</sup> , indexnor 72 <sup>3</sup> , 3-1/2", x 5-1/2" over-all, black case 3" black gong, heavy allver contacts, reed mounted armature, flat retractible spring, surface mounted.</td>
<td>BUZZER: Operates on 2-6v d-o or 1-9v, 60 ops, a-c, approximate resistant ol.5.5 <sup>∘</sup> . Effective d-o resistance or 60 ops, a-c, impedance is approximate 510°, 2-10° x 1-51/5° x 1-1/6" black case enclosing buzzer equipped fifth heavy sliver contacts with rest mounted armsture with</td>
<td>a flat retractible spring and stop.</td>
<td>RELAY: Flat type, single winding 5000 <sup>30</sup> 5%. Operate 0.0066 ampere. One set of make contacts on top and bottom. Semiallybical core. h-1/16" x 1-3/8" x Z7/32" over-all.</td>
<td>REAN COVER: 1-9/16" x 1-5/32" x 3-51/64" overall. Rectangular metal cover for "R" type relays.</td>
<td>RESISTOR: Fixed, flat type, 28980 11%, 5 watts. Mire wound on core of heat resisting attested. Notice stude on 1 − 5/16<sup>∘</sup> conters, 1 − 1/2<sup>∘</sup> . 1/5/64<sup>∘</sup> + +21/5<sup>∘</sup> conters, 1 − 1/2<sup>∘</sup> with. W.E.Co. no. 15 Ex.)</td>
</tr>
<tr>
<td>Sig. C<br />
Stock No.</td>
<td>Fuse Panel, X-61789A-1, Figure F. FUSE: Indicat ampere. Ess</td>
<td>322135s .</td>
<td></td>
<td>30600</td>
<td>325995-8</td>
<td>llarm and Misc. X-6</td>
<td>421107A</td>
<td>4c17o7B</td>
<td></td>
<td>4c8827.29</td>
<td>423501</td>
<td>326289H8</td>
</tr>
<tr>
<td>Reference</td>
<td>( <u>a</u> ) <u>F</u></td>
<td>ALM<br />
REC REL</td>
<td>+130V TLG</td>
<td>REC RET</td>
<td></td>
<td>(ē)</td>
<td>MIA</td>
<td>&lt; <strong>₹</strong><br />
[54</td>
<td></td>
<td>p4 E4</td>
<td></td>
<td>TF .</td>
</tr>
</tbody>
</table>

\(8\) Cabinet Equipment. (Cont'd.)

|            |
|------------|
| (Cont'd.)  |
| Equipment. |
| Cabinet    |
| \(8\)      |

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference<br />
Designation</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
<tr>
<th>(ē)</th>
<th></th>
<th>Alarm and Misc. X-61789A-1, Figure D. (Cont'd.)</th>
<th></th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>B1</td>
<td>32600312</td>
<td>RESISTOR: Fixed, flat type, two windings 28 − 1/2<sup>10</sup> ± 1% and 32<sup>10</sup> ± 1% , f watta either or both windings. Wire vound on once of heat resisting material, Wounting studs on 1 − 5/16<sup>10</sup> centers. 1 − 1/2<sup>10</sup> × 13/64<sup>10</sup> × 1 − 21/32<sup>10</sup> overall. Moistureproof W.S.Co. no. 1970.</td>
<td>With resistor Al causes the meter<br />
to indicate full scale with 50<br />
milliamperes loop current.</td>
<td>¥. E. 00°</td>
<td>D-161700FC</td>
</tr>
<tr>
<td>ี ฮ</td>
<td>326006=10</td>
<td>RESISTOR: Same as Al except 60 th, Moisture</td>
<td>With resistor ID, it causes the meter to indicate full scale with 20 mil-liamperes through the SFR A Jack.</td>
<td>×</td>
<td>016160an</td>
</tr>
<tr>
<td>8</td>
<td></td>
<td>resistant W.E.Co. no. 15BR.</td>
<td>With resistor IC, it causes the meter to indicate full scale with 20 milliamperes through the SPR B jack.</td>
<td></td>
<td>NACCO-COT</td>
</tr>
<tr>
<td>a</td>
<td>00092</td>
<td>RESERVICE: Same as Bl except 1910 41$ 2 watts,</td>
<td>With resistor Cl, it causes the meter to indicate full scale with 20 mil-<br />
limaperes through the SFR A Jack.</td>
<td>2</td>
<td>2010VV22476 W</td>
</tr>
<tr>
<td>8</td>
<td>250075</td>
<td>Notature resistant W.E.Co. no. 1940.</td>
<td>With resistor C2, it causes the meter<br />
to indicate full scale with 20 mil-<br />
liamperes through the SPR B jack,</td>
<td></td>
<td>NNOO J TOT-CT</td>
</tr>
<tr>
<td>[2]</td>
<td></td>
<td></td>
<td>With resistor F, it causes the meter to indicate full scale in FLF V TST lack for 200v plate voltage.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Seq.</td>
<td>70 OOL944</td>
<td>RESISTOR: Fixed, tubular, 100,000 (0.21%, 5/4 watt, low rescuence. Wire wound on bekelite</td>
<td>With resistor E, it causes the meter to indicate full scale in FLT V IST Jack for 200v plate voltage.</td>
<td>=</td>
<td>4 700.6</td>
</tr>
<tr>
<td>O</td>
<td></td>
<td>core, phenol fibre outer tube with 2" axial lead at each end, 1/2" diameter x 1-1/2" long.</td>
<td>With resistor H, it causes the meter to read full scale in TLG V TST jack for 200v telegraph voltage.</td>
<td></td>
<td>100,000</td>
</tr>
<tr>
<td>Ħ</td>
<td></td>
<td></td>
<td>With resistor G, it causes the meter<br />
to read full scale in TLG V TST jack<br />
for 200v telegraph voltage.</td>
<td></td>
<td></td>
</tr>
<tr>
<td>,</td>
<td>229408.10</td>
<td>RESISTOR MOUNTING ASSEREIT: 1/2" x 2-15/32" x 2-1,6" phenol fabric aheet with eight terminals (four one and 2-1,9% aide ) and two afteel brackets at each end for mounting. Breckets extend 1-1,16" from panol.</td>
<td>For mounting and connecting resistors 𝔼<sub><em>j</em></sub> 𝔽<sub><em>j</em></sub> <em>G</em><sub><em>j</em></sub> and ℝ .</td>
<td>e</td>
<td>P-263392</td>
</tr>
</tbody>
</table>

|     |     |
|-----|-----|
|     | н   |
|     | n   |
| 1.5 |     |

|            |
|------------|
| (Cont'd.)  |
| Equipment. |
| Cabinet    |
| \(8\)      |

<table style="width:100%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
<col style="width: 10%" />
</colgroup>
<tbody>
<tr>
<th>Manufacturer's<br />
Part No.</th>
<th></th>
<th>7160</th>
<th>D-161768</th>
<th>2PlB</th>
<th>2P1C</th>
<th>2P13D</th>
<th>3P7D</th>
<th>SJ-18</th>
<th>7059</th>
</tr>
<tr>
<th>Manufacturer</th>
<th></th>
<th>W. E. Co.</th>
<th>τ</th>
<th>E</th>
<th>÷</th>
<th>F</th>
<th>F</th>
<th>Simplex</th>
<th>Rubbell</th>
</tr>
<tr>
<th>Function</th>
<th></th>
<th>Used for monitoring on the telegraph circuit.</th>
<th>Receiver cord.</th>
<th>For use with W.E.Co. no. 215<br />
to 221 and similar type Jacks.</th>
<th>For use with W.E.Co. no. 215<br />
to 221 and similar type jacks.</th>
<th>For use with W.E.Co. no. 215<br />
to 221 and similar Jacks.</th>
<th>For use with W.E.Co. no. My and similar type Jacks.</th>
<th>A-c power supply for X.61680 rectifier.</th>
<th>A-c power supply for X-61680 rectifier.</th>
</tr>
<tr>
<th>Name and Description</th>
<th>789A-1. (Cont'd.)</th>
<th>RECKIVER: Watch case type, controlled dispirem magnetic type receiver unit, 2250° at 1000 cps. 2-3/8" diameter x 1-5/15" thick.</th>
<th>CGRD: 2-conductor, MO" long, tinsel with cotton covering, rubber insulation and outer cotton braid, aguipped with a W.B.Co. no. Mr plug at one end and W.E.Co. no. 129 cord tips at the other.</th>
<th>CORD: Patching, 2-conductor, waterproof 2'-0" long. Rubber insulated times, conductors with red glazed cotton covering and a red shall W.E.Co. no. 347A (2-conductor) plug at each end.</th>
<th>CORD: Same as 2PlB except 4'-0" long.</th>
<th>CORD: Patching, 2-conductor, moistureproof, 2"-0" long. Tinsel conductors with slate glazed cotton covering and a black shell W.E.Co. no. 2414 plug at each end.</th>
<th>CCRD: Patching, 3-conductor, waterproof, 21-0" long. Rubber insulated timed conductors with slate glazed cotton covering and a red shell W.E.Co. no. 310 (3-conductor) plug at each end.</th>
<th>CORD: Two stranded rubber conductors with outer rubber jacket. 18 AMG 2"-6" long.</th>
<th>PUIG - OAP: Parallal blades, polarized, 2-conductor, armored, grip for cords 0.296" to 0.562" diameter. Rated 10 amores 250r 15 amores 129r 1-1/2" diameter x 1-5/4" high conver-all.</th>
</tr>
&#10;<tr>
<td>Stock No.</td>
<td>Miscellaneous X-61789A-1.</td>
<td>282116</td>
<td>3E4055-14</td>
<td>SEZPLB</td>
<td>3E2P1C</td>
<td>3E2P13D</td>
<td>3E3P7D</td>
<td>1B7012-2</td>
<td>621727-1</td>
</tr>
<tr>
<td>Reference</td>
<td>( <u>8</u> )</td>
<td>,</td>
<td></td>
<td></td>
<td></td>
<td>•</td>
<td></td>
<td>•</td>
<td>,</td>
</tr>
</tbody>
</table>

|     |
|-----|
| 검  |
| Ę,  |
| 24  |
| 9   |
| ES  |
| Z   |
| 2   |
| ਛ   |
| \-  |
| -00 |
| 0   |
| 0   |
| Н   |
| 0   |
| O   |
| 9   |
| 원  |
| 6   |
| 42  |
| 8   |
| 60  |
| X   |

\(6\)

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>erence</th>
<th>Sig. C<br />
Stock No.</th>
<th>Name and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td></td>
<td>6011824</td>
<td>BOX: Metal, 16" x 7" x 7" over-all, hinged cover, two fasteners and lock.</td>
<td>Holder for tools.</td>
<td>Kennedy</td>
<td>B16</td>
</tr>
<tr>
<td>,</td>
<td>6 <strong>N</strong> 1624</td>
<td>CLOTH: White cotton twill approximately, 9" aquares.</td>
<td>For cleaning equipment.</td>
<td>W. E. Co.</td>
<td>KS-2423</td>
</tr>
<tr>
<td>,</td>
<td>3ELW13A</td>
<td>CGED: One conductor, 3'-0" long, tinsel, red cotton covered, W.E.Co. no. 560A tool at each end. Moistureproof W.E.Co. no. 1M3A cord.</td>
<td></td>
<td></td>
<td>D-165536</td>
</tr>
<tr>
<td>,</td>
<td>3.81.W1.3.B</td>
<td>CGED: One conductor, 6"-0" long, times, red cotton covered, W.E.Co. no. 360A tool at each end. Moistureproof W.E.Co. no. 1M138 cord.</td>
<td>For use with 364, 365, 419<br />
tools.</td>
<td>F</td>
<td>D-165537</td>
</tr>
<tr>
<td></td>
<td>3E2W27A</td>
<td>CORD: 2-conductor, 6'-0" long, times, slate glazed cotton outer covering. A W.E.Co. no. 310 lbug is at one end and one W.E.Co. no. 5608 and one 5600 tool at the orber end. Moistureproof W.E.Co. no. 2017A cord.</td>
<td></td>
<td>ŧ</td>
<td>D-162184</td>
</tr>
<tr>
<td></td>
<td>6840867A</td>
<td>GAUGE; Thickness 0.015".</td>
<td>For general use.</td>
<td>r</td>
<td>67A</td>
</tr>
<tr>
<td></td>
<td>6R40870J</td>
<td>GAUCE: Gram tension, 0-150,</td>
<td>For measuring relay spring tensions.</td>
<td>ŧ</td>
<td>703</td>
</tr>
<tr>
<td></td>
<td>6R40932A</td>
<td>GAUGE: Thickness 0.008".</td>
<td></td>
<td>E</td>
<td>132A</td>
</tr>
<tr>
<td></td>
<td>6R40932B</td>
<td>GAUGE: Thickness 0.010".</td>
<td></td>
<td>:</td>
<td>1328</td>
</tr>
<tr>
<td></td>
<td>6R40932С</td>
<td>GAUGE: Thickness 0.015".</td>
<td>For use with U-type relays.</td>
<td>:</td>
<td>132C</td>
</tr>
<tr>
<td></td>
<td>6R40932L</td>
<td>GAUGE: Thickness 0.035".</td>
<td></td>
<td>۲</td>
<td>1321</td>
</tr>
<tr>
<td></td>
<td>6M-750</td>
<td>PAPER: Bell seal bond, 1/4" x 2-1/2" strips.</td>
<td>For cleaning relay contacts.</td>
<td>æ</td>
<td>KS-7188</td>
</tr>
<tr>
<td>,</td>
<td>4073650</td>
<td></td>
<td>Used with jack that takes W.E.Co.<br />
no. 47 and similar type plugs.</td>
<td>E E</td>
<td>1650</td>
</tr>
<tr>
<td></td>
<td>ucoc)24</td>
<td>FLUC: Ked, insulating, dumny plug.</td>
<td></td>
<td></td>
<td>ucot .</td>
</tr>
<tr>
<td></td>
<td>3G2400-10</td>
<td>SLEEVING: Tubular, unbleached braided cotton fabric, 5/8" inside diameter.</td>
<td>For cleaning plugs.</td>
<td>=</td>
<td>AT-6839</td>
</tr>
<tr>
<td></td>
<td>384315</td>
<td>TEST SET; (Receiver) Consists of no. 509, receiver, no. 11A backband, no. 5604 tool, no. 1064 adapter assembled together with a no. 435 cord.</td>
<td>For general testing; continuity checking, testing for battery or ground; monitoring.</td>
<td>E</td>
<td>673</td>
</tr>
</tbody>
</table>

|       |     |
|-------|-----|
| \_    | 3   |
| d\.   |     |
| Cont  |     |
| Ĭ     |     |
| 181\. |     |
| ter   |     |
| ×     |     |
| and   |     |
| Tools |     |
| ance  |     |
| tene  |     |
| Main  |     |
| \_    |     |

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<tbody>
<tr>
<th>Reference</th>
<th>Stock No.</th>
<th>Mame and Description</th>
<th>Function</th>
<th>Manufacturer</th>
<th>Manufacturer's<br />
Part No.</th>
</tr>
&#10;<tr>
<td></td>
<td>6R40872</td>
<td>TOOL: Double socket wrench and screwdriver<br />
fits 5/32" and 3/16" hexagonal nuts.</td>
<td>For general use.</td>
<td>¥. № Co.</td>
<td>72</td>
</tr>
<tr>
<td></td>
<td>6R41006<br />
6R41007</td>
<td>TOOL: 30 degree offset screwdriver. 5" long. TOOL: 90 degree offset screwdriver. 5" long.</td>
<td>For adjusting relay spring<br />
pile-up screws, etc.</td>
<td>Ε</td>
<td>206</td>
</tr>
<tr>
<td></td>
<td>6R41164<br />
6R41165</td>
<td>TOUL: Spade tip for test cords. TOUL: Connecting clip for test cords.</td>
<td>Used WIEL D-165536, D-165537,</td>
<td>z</td>
<td>364</td>
</tr>
<tr>
<td></td>
<td>6R41219A</td>
<td></td>
<td>testing.</td>
<td></td>
<td>419</td>
</tr>
<tr>
<td></td>
<td>6.R41274A</td>
<td>TOOL: **rench, double end, enclosed, offset.<br />
Fits 1/4" and 3/16" haxagonal nuts.</td>
<td>For adjusting armature travel of flat-type relays.</td>
<td>±</td>
<td>474A</td>
</tr>
<tr>
<td></td>
<td>6R41305A</td>
<td>TOOL: Spring adjuster. Fits springe max-<br />
imum 0.014" thick.</td>
<td>For adjusting springs of U-type relays.</td>
<td>=</td>
<td>505A</td>
</tr>
<tr>
<td>,</td>
<td>6R41307A</td>
<td>TOOL: Spring adjuster. Fite springs max-<br />
imm 0.038" thick.</td>
<td>For adjusting springs of U-type relays.</td>
<td>±</td>
<td>507A</td>
</tr>
<tr>
<td>,</td>
<td>6R41308A</td>
<td>TOOL: Armature blocking, U-shape metal clip.</td>
<td>For blocking U-type relays either operated or unoperated.</td>
<td>£</td>
<td>508 <strong>A</strong></td>
</tr>
<tr>
<td>•</td>
<td>6R41353A</td>
<td>TOOL: Switchboard lamp extractor.</td>
<td>For removing no. 2-type lamps from sockets.</td>
<td>=</td>
<td>553A</td>
</tr>
<tr>
<td>,</td>
<td>32-1087-2</td>
<td>TOOL: 2" long steel alligator clip with screw connection.</td>
<td>General testing.</td>
<td>E</td>
<td>ITE-8507</td>
</tr>
<tr>
<td>,</td>
<td>69-28775</td>
<td>TOOL: Cord repair screedriver.</td>
<td>For use on assembly screws of plugs.</td>
<td>=</td>
<td>KS-2348</td>
</tr>
<tr>
<td>ı</td>
<td>6428775</td>
<td>TOOL; Conjecting clip, alligator type. Jaws 3/16 " wide and 1-5/64" long.</td>
<td>Used with D-165536, D-165537, and D-162184 cords.</td>
<td></td>
<td>KS-6278</td>
</tr>
<tr>
<td></td>
<td>092129</td>
<td>TOOL: Orange stick, 7/32" diameter x 6-7/8" long.</td>
<td>For general use.</td>
<td>±</td>
<td>KS-6320</td>
</tr>
<tr>
<td>•</td>
<td>6R25351</td>
<td>TOOL: Fibre spudger, 5/16" diameter x 5-1/2" long.</td>
<td>For general use.</td>
<td>=</td>
<td>R-1102</td>
</tr>
<tr>
<td></td>
<td>621565-1</td>
<td>TOOL; Sash brush, chisel edge, 15/16" wide, bristles 1-3/4" long.</td>
<td>For cleaning.</td>
<td>D&amp;R</td>
<td>5340 no. 5</td>
</tr>
<tr>
<td></td>
<td>999829</td>
<td>TOOTHPICKS: Stendard size, hardwood.</td>
<td>For general use.</td>
<td>¥. E. Co.</td>
<td>RM-717053</td>
</tr>
</tbody>
</table>

### d. RMA Standard Color Code for Resistors in Ohms and Capacitors in Microfarads.

[Figure, page 140]

- A Color for 1st significant figure.
- B Color for 2nd significant figure.
- C Color for number of ciphers or multiplier.
- D Gold or silver indicates tolerance, when applied.

|          |                    |                   |
|----------|--------------------|-------------------|
| COLOR    | SIGNIFICANT FIGURE | MULTIPLYING VALUE |
| Black    | 0                  | 1                 |
| Brown    | 1                  | 10                |
| Red      | 2                  | 100               |
| Orange · | · 3                | 1000              |
| Yellow   | 4                  | 10,000            |
| Green    | 5                  | 100,000           |
| Blue     | 6                  | 1,000,000         |
| Violet   | 7                  | 10,000,000        |
| Gray     | . 8                | 100,000,000       |
| White    | 9                  | 1,000,000,000     |
| Gold     | ±5% tolerance      | 0.1               |
| Silver   | ±10% tolerance     | 0.01              |
| No Color | ±20% tolerance     | \-                |

## EXAMPLES

|             |            |            |                |
|-------------|------------|------------|----------------|
| 43,000 ohms | Yellow (4) | Orange (3) | Orange (X1000) |
| 3000 ohms   | Orange (3) | Black (0)  | Red (X100)     |
| 3.3 ohms    | Orange (3) | Orange (3) | Gold (0.1)     |

## GLOSSARY OF TERLIS

### (Explanation of terms as used in this Book.)

- Bias If the average mark is lengthened by the circuit, the circuit is said to have marking bias; if shortened, spacing bias. When referring to tubes, "bias" usually designates a grid or cathode potential.
- Battery This term is sometimes used loosely to designate any source of direct current, particularly, in this book, a rectifier source.
- Channel In this book, "channel" designates the communication path or equipment in the receiving circuit from a radio receiving antenna to the receiving relay. With space diversity, the relay is common to two channels.
- Detector A device for changing a-c signals to d-c signals.
- Db Abbreviation for decibels: Two amounts of power differ by N decibels according to the relation N = $10 \log_{10} P_1/P_2$ . The number of decibels may be obtained from current ratios if the currents are measured in equal inpedances as follows: N = $20 \log_{10} I_1/I_2$ .
- Dbm Abbreviation for "db above or below one milliwatt"; positive sign indicates above, negative sign below.
- Frog A term derived from railroad designation of a track crossing. "To frog" two circuits means to transpose them so that each follows the path which the other followed previously.
- Loop A d-c extension line between a telegraph terminal and the printer and associated equipment.
- Mark A telegraph signaling interval during which current flows through the printer magnet. During this time, the circuit is said to be marking. The interval during which no current flows through the printer magnet is called a space.
- Polar operation Marking signals are formed by current pulses of one polarity and spacing signals by current pulses of equal magnitude but of opposite polarity.
- Rectifier A device for changing alternating current to direct current. In this book, it refers principally to the arrangements provided on the telegraph terminal bays for changing 50- to 60-cycles or 25- to 60-cycle a-c power to 130-volts d-c power; in the figures, the regular convention for a battery is used to indicate the rectifier.
- Reversals Repeated marks and spaces all of equal length.
- Space See Mark.
- Space diversity Refers to radio reception in which two or more receivers are connected each to a separate antenna and the outputs are combined.

Station --A printer and its associated equipment.

Telegraph terminal - This term usually designates one bay of AN/FGCl equipment.

Thermistor - A resistor whose resistance varies largely with temperature. Varistor - A copper-oxide rectifier.

[Figure, page 143]

[Figure, page 144]

[Figure, page 145]

[Figure, page 146]

[Figure, page 147]

[Figure, page 148]

[Figure, page 149]

[Figure, page 150]

[Figure, page 150]

Figure 34 - Receive Relay, Schematic Diagram

[Figure, page 151]

[Figure, page 152]

Fig. 35 Page 136

[Figure, page 153]

[Figure, page 154]

[Figure, page 155]

[Figure, page 156]

[Figure, page 157]

[Figure, page 158]

[Figure, page 158]

Figure 36 - Application Schematic Diagram

[Figure, page 159]

[Figure, page 160]

Fig. 37 Page 138

[Figure, page 161]

[Figure, page 162]

Figure 37 - Frequency Indicator, Schematic Diagram

[Figure, page 163]

[Figure, page 164]

[Figure, page 165]

[Figure, page 166]

2\. THIS LEAD SHALL BE RUN DIRECTLY WITH ONLY SUFFICIENT SLACK TO PERMIT REMOVAL OF TUBE CAP FROM TUBE.

[Figure, page 167]

[Figure, page 168]

Fig. 39 Page 140

[Figure, page 169]

## CIRCUIT NOTES:

- 101\. WORKING LIMITS; A-CINPUT. 108 TO 125 OR 216 TO 250 VOLTS 25 TO 60 CYCLE TEMPERATURE. -20°F TO+120°F AMBIENT. D-C OUTPUT. 120 TO 152 VOLTS 0.5 AMP. OR 120 TO 130 VOLTS 0.6 AMP. A-C OUTPUT. 6.4 VOLTS 10 AMP. OR 6.6 VOLTS 10 AMP. OR 10.2 VOLTS 5AMP.
- 102\. ADJUST THE RHEOSTAT (R) UNTIL THE OUTPUT VOLTAGE IS AT THE REGULATED VALUE.
- 103\. A TERMINAL ON RESISTANCE (C) SHALL BE SELECTED BY THE SHOP TO GIVE A TOTAL NOMINAL RESISTANCE EQUAL TO THE RESISTANCE STAMPED ON THE (T) THERMISTOR.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>APPARATUS &amp; WIRING OPTIONS</th>
<th>PROVIDE</th>
<th></th>
</tr>
&#10;<tr>
<td>FOR REL. WITH POSITIVE TELEG. ON</td>
<td>יו נונ</td>
<td></td>
</tr>
<tr>
<td>FOR REL. WITH NEGATIVE TELEG. ON</td>
<td>"K"</td>
<td></td>
</tr>
<tr>
<td>FOR COMBINED PLATE &amp; TELEG, USE T<br />
3 FOR POS.PLATE AND TERM.7 FOR PO<br />
TELEG. WITH GRD. ON TERM.1</td>
<td>"X"</td>
<td></td>
</tr>
<tr>
<td>FOR COMBINED TELEG.&amp; QUIET NEC. U<br />
TERM.7 FOR NEG.TELEG., TERM.I FOR C<br />
NEG.WITH GRD. ON TERM.3</td>
<td>"Y ii</td>
<td></td>
</tr>
<tr>
<td>FOR TELEG. ONLY, UNGROUNDED US<br />
TERM. 1 &amp; 3</td>
<td>"z"</td>
<td></td>
</tr>
<tr>
<td>FOR INTERNAL GROUNDING OF</td>
<td>NEG.</td>
<td>"M"</td>
</tr>
<tr>
<td>FOR 120 VOLT D-C OUTPUT</td>
<td>"V"</td>
<td></td>
</tr>
<tr>
<td>FOR 130 VOLT D-C OUTPUT</td>
<td>" W"</td>
<td></td>
</tr>
<tr>
<td>FOR 142 YOLT D-C OUTPUT</td>
<td>"S"</td>
<td></td>
</tr>
<tr>
<td>FOR 152 VOLT D-C OUTPUT</td>
<td>"R"</td>
<td></td>
</tr>
<tr>
<td colspan="2" rowspan="2">FOR AUX. A-C FILA- 10.2 VOLTS 5 AMP. MENT SUPPLY OUTPUT 6.6 VOLTS 10 AMP.</td>
<td>TERM. 2 ~ 6</td>
</tr>
<tr>
<td>TERM, 4-6</td>
</tr>
<tr>
<td>6.4 VOLTS 10</td>
<td>AMP</td>
<td>TERM. 5 - 6</td>
</tr>
<tr>
<td>FOR 120 VOLT A-C INPUT</td>
<td>" L"</td>
<td></td>
</tr>
<tr>
<td>FOR 240 VOLT A-C INPUT</td>
<td>"T"</td>
<td></td>
</tr>
<tr>
<td>FOR POS. TELEG. WITHOUT REL.</td>
<td>" G "</td>
<td></td>
</tr>
</tbody>
</table>

105\. TEST RELAY(R) COLD FOR OPERATE WITH 9 VOLTS A-C APPLIED TO TERMS.284 OF VARISTOR(C) READJUST ON 8,5 VOLTS A-C

## EQUIPMENT NOTES:

- 201\. UNLESS OTHERWISE SPECIFIED LEADS SHALL BE 20AS STRANDED WIRE, 16 GAUGE SHALL BE STRANDED TYPE AS WINE "CA" WIRING SHALL BE 16 RUN IN A SEPARATE FORM."DI" WIRING SHALL BE RUN IN THE SHORTEST POSSIBLE MANNER, LEADS MARKED "PT" ARE PART OF THE APPARATUS.
- 202\. THIS LEAD SHALL BE RUN DIRECTLY WITH ONLY SUFFICIENT SLACK TO PERMIT REMOVAL OF TUBE CAP
- 203\. DESIGNATIONS IN \[ \] ARE NOT STAMPED. TERM. I NEAREST PANEL.

[Figure, page 170]

Figure 39 - Regulated Tube Rectifier X-61680C, Schematic Diagram

[Figure, page 171]

[Figure, page 172]

[Figure, page 173]

[Figure, page 174]

[Figure, page 175]

[Figure, page 176]

Figure 41 - Receive Relay, Wiring Diagram

[Figure, page 177]

[Figure, page 178]

- I. WIRES NOT OTHERWISE SPECIFIED SHALL BE "OI"
- 2\. "DI" WIRING SHALL BE BK 22AM WIRE UNLESS OTHERWISE SPECIFIED RUN DIRECTLY FROM TERM. TO TERM. IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS,
- 3\. "D3" WIRING RUN LOOSE AND DRESSED BACK AGAINST THE MOUNTING UNIT IN THE MOST CONVENIENT MAINTER.
- 4\. "KI" TOP TERMINAL ON TERMINAL STRIP.
- 5 "PT' LEADS FURNISHED AS PART OF APPARATUS, AT LEAST YA" SLACK SHALL BE LEFT IN EACH "FT" LEAD.
- 6\. "P" DENOTES PAIR.
- 7\. ALL STRAPS SHALL BE BK 221M WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE.
- 8\. ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE EEGINNING OF EACH FEED LINE (ADJACENT TO THE COMMON OR "AIR LINE") CORRESPONDS TO THE LARGE DESIGNATION NUMBER OF THE PIECE OF APPARATUS TO WHICH THE FEED LINE RUNS, FOR EXAMPLE, THE FEED LINE NUMBERED 36 STARTING AT APPARATUS NUMBERED 24 CONNECTS TO THE APPARATUS NUMBERED 36, AT WHICH POINT THIS FEED LINE IS NUMBERED 24. THIS FEED LINE IS NUMBERED 24. THIS FEED LINE IS NUMBERED 24. THIS FEED LINE IS NUMBERED 24. THIS FEED LINE IS NUMBERED 24.
- 9\. D-164049 FILTER MAY BE USED UNTIL D-165626 FILTER BECOMES AVAILABLE.

[Figure, page 179]

[Figure, page 180]

[Figure, page 181]

[Figure, page 182]

[Figure, page 182]

- I. WIRES NOT OTHERWISE SPECIFIED SHALL BE DI
- 2\. "DI" WIRING SHALL BE BK 22AM WIRE UNLESS OTHERWISE SPECIFIED, RUN DIRECTLY FROM TERM, TO TERM. IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS.
- 3\. "P" DENOTES PAIR
- 4\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS AT LEAST 3/4" SLACK SHALL BE LEFT IN EACH "PT" LEAD. S. "KI" DENOTES TOP OR LEFT TERMINAL ON STRIP.
- 
- 6\. "J" TOP OR LEFT END OF KEY LOOKING AT TERM. SIDE.
- 7\. "D?" WIRING SHALL BE ZOAM UNLESS OTHERWISE SPECIFIED, AND GREEN UNLESS OTHERWISE SPECIFIED, AND GRUEN UNLESS OTHERWISE SPECIFIED, AND RUN LOOSE AND DRESSED BACK AGAINST THE MTG. UNIT IN THE MOST CONVENIENT MANNER. 8. (\_\_\_\_\_\_ Denotes SHIELD.
- 
- 9\. ALL STRAPS SHALL BE BK 22 AM WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE
- ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE BEGINNING OF EACH FRED LINE (ADJACENTTO THE THE COMMON OR "AIR" LINE) LORGE RESPONDS TO THE PARATUS TO WHICH THE FEED LINE ROWS FOR EXAMPLE, THE FEED LINE NUMBERED 13 STARTING AT APPARATUS NUMBERED 1, CONNECTS TO THE APPARATUS NUMBERED 13, THE APPARATUS NUMBERED 13, TA WHICH POINT THIS FEED LINE IS NUMBERED 15. THE COLORING SERVES AS FURTHUR IDENTIFICATION.
- D-164050 & D-164051 FILTERS MAY BE USED UNTIL D-165627 & D-165628 FILTERS RESP. ARE AVAILABLE.
- 12\. "GT" DENOTES GROUND TRACER UNDER AND PART OF SHIELD.
- 13\. "U" DENOTES 22 P SHIELDED WIRE.

[Figure, page 183]

[Figure, page 184]

- 1\. WIRES NOT OTHERWISE SPECIFIED SHALL BE DI
- 2\. "DI" WIRING SHALL BE BK 22AM WIRE UNLESS OTHERWISE SPECIFIED, RUN DIRECTLY FROM TERM, TO TERM. IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS.
- 3 "P" DENOTES PAIR.
- 4\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS, NT LEAST 3/4" SLACK SHALL BE LEFT IN EACH "PT" LEAD. S. "K!" DENOTES TOP OR LEFT TERMINAL ON STRIP.
- 
- 6\. "J" TOP OR LEFT END OF KEY LOOKING AT TERM. SIDE.
- 7\. "D3" WIRING SHALL BE 20AM UNLESS OTHERWISE SPECIFIED, AND GREEN UNLESS OTHERWISE SPECIFIED, AND FRUN LOSE AND DRESSED BACK AGAINST THE MTG. UNIT IN THE MOST CONVENIENT MANNER. 8. CITTO DENOTES SHIELD
- 

### 9. ALL STRAPS SHALL BE BK 22 AM WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE

- IO. ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE DEGINNING OF EACH FEED LINE (ADJACENT TO THE COMMON OF "LAR" LINE! (CORRESONDS TO THE APPARATUS TO WHICH THE FEED LINE BUYER FOR EXAMPLE, THE FEED LINE BUYER STARTING AT APPARATUS NUMBERED IS, CONNECTS TO THE APPARATUS MUMBERED IS, OWNECTS TO THE APPARATUS MUMBERED IS. AT WHICH POINT THIS FEED LINE IS MUMBERED IS. THE COLORING SERVES AS FURTHAR IDENTIFICATION.
- 1\. D-164050 & D-164051 FILTERS MAY BE USED UNTIL D-165627 & D-165628 FILTERS RESP. ARE AVAILABLE.
- 12\. "GT" DENOTES GROUND TRACER UNDER AND PART OF
- 13\. "U" DENOTES 22 P SHIELDED WIRE.

[Figure, page 185]

Fig. 44 Page 145

[Figure, page 187]

[Figure, page 188]

[Figure, page 189]

[Figure, page 190]

- I. WIRES NOT OTHERWISE SPECIFIED SHALL BE DI.
- 2\. "DI" WIRING SHALL BE 8K 22AM WIRE RUN DIRECTLY FROM TERMINAL TO TERMINAL IN THE SHORTEST POSSIBLE MANNER.
- 3\. "D3" WIRING NOT TO BE SEWED IN CABLE FORMS BUT RUN LOOSE AND DRESSED BACK AGAINST THE MOUNTING PLATE IN THE MOST CONVENIENT MANNER,
- 4."PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS, IT LEAST 24" SLACK SHALL BE LEFT IN ALL "FT LEAS" EXCEPT ITEMS IS 2 19. S. J." TOP OR LEFT SIDE OF KEY LOOKING AT TERMINAL SIDE.
- 
- 6\. ALL STRAPS SHALL BE BK 22 AM WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE.
- 7\. "BI" EDGE OF RESISTANCE MOUNTING HEAREST
- 8."P" DENOTES PAIR 9. THE OSCILLATOR SHALL BE EQUIPPED WITH THE MINIMUM NUMBER OF CONDENSERS REQUIRED TO TUNE TO 2550M THE APPROX. TUNING CAPACITY IS 0.15 MF.
- IO ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE BEGINNING OF EACH FEED LINE (ADJACENT TO THE COMMON OR "AIR" LINE CORRESPONDS TO THE LARGE DESIGNATION THE LINE CORRESPONDS TO THE LARGE DESIGNATION THE PROPERTY OF TH
- II\. RESISTANCES (B) TO (F) SHALL BE STRAPPED AS REQUIRED TO PROVIDE THE CORRECT CALIBRATION LEVEL.

[Figure, page 191]

[Figure, page 192]

Figure 45 - Frequency Indicator, Wiring Diagram

I. WIRES NOT OTHERWISE SPECIFIED SHALL BE DI.

- 2\. "DI" WIRING SHALL BE BK 22AM WIRE RUN DIRECTLY FROM TERMINAL TO TERMINAL IN THE SHORTEST POSSIBLE MANNER
- 3 "D3" WIRING NOT TO BE SEWED IN CABLE FORMS BUT RUN LOOSE AND DRESSED BACK AGAINST THE MOUNTING PLATE IN THE MOST CONVENIENT MANNER.
- 4\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS. AT LEAST SA'S SLAKE WHALL BE LEFT IN ALL TO TOP OR LEFT SUDE OF KEY LOOKING AT TERMINAL SIDE.
- 
- 6\. ALL STRAPS SHALL BE BK 22AM WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE
- 7\. "BI" EDGE OF RESISTANCE MOUNTING NEAREST
- 8\. "P" DENOTES PAIR 9. THE OSCILLATOR SHALL BE EQUIPPED WITH THE MINIMUM NUMBER OF CONDENSERS REQUIRED TO TUNE TO 2550Y THE APPROX, TUNING CAPACITY IS OLS ME
- 10 ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE BESINNING OF EACH FEED LINE (ADJACENT TO THE COMMON ON "ABLLINE COMPERANCE TO THE LARGE DESIGNATION NUMBER OF THE PIECE LARGE THE FEED LINE NUMBERS DESIGNATION NUMBERS OF THE PIECE LARGE THE FEED LINE NUMBERS DESIGNATION TO THE PIECE LARGE THE FEED LINE NUMBERS DESIGNATION TO THE PIECE LINE IN NUMBERS DESIGNATION OF THE PIECE LINE IN NUMBERS DESIGNATION TO THE PIECE LINE IN NUMBERS DESIGNATION TO THE PIECE LINE IN NUMBERS DESIGNATION TO THE PIECE LINE IN NUMBERS DESIGNATION TO THE PIECE LINE IN NUMBERS DESIGNATION TO THE COLORING SERVES AS
- II\. RESISTANCES (B) TO (F) SHALL BE STRAPPED AS REQUIRED TO PROVIDE THE CORRECT CALIBRATION

[Figure, page 193]

[Figure, page 194]

[Figure, page 195]

[Figure, page 196]

- I. WIRES NOT OTHERWISE SPECIFIED SHALL BE STRANDED ZOAS.
- "C.4" WIRING SHALL BE STRANDED 16AS UNLESS OTHERWISE SPECIFIED AND SHALL BE KEPT SEPARATE FROM ALL OTHER LEADS.
- 3\. "DI MIRING SHALL BE W STRANDED 20AS MRE UNESS STRENDSE SPECIFIES, NOT MICLUDED IN THE LOCASILE BUT NO DIRECTLY FROM TERMINAL TO TERMINAL IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS.
- 4\. "BZ" TERMINAL NEAREST PANEL
- 5 "BI" EDGE OF RESISTANCE MOUNTING NEAREST PANEL.
- G. A TERMINAL ON (C) RES. SHALL BE SELECTED BY THE SHOP TO GIVE A TOTAL NOMINAL RESISTANCE EQUAL TO THE RESISTANCE STAMPED ON THE THERMISTOR.
- 7\. STRAPPING SHALL BE MADE WITH W -BK- STRANDED 2005 WIRE EXCEPT WHERE BARE STRAPS ARE PERMISSIBLE
- 8\. THIS LEAD SHALL BE RUN DIRECT WITH ONLY SUFFICIENT SLACK TO PERMIT REMOVAL OF TUBE CAP FROM TUBE. PROVIDE 2" OF NO.6. INVO-LITE XTE 130 PLASTIC TUBING OVER TERM OF RET. COIL AND EXTENDING PARTLY ON LEAD.
- 9\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS
- 10\. "KI" LEFT TERMINAL ON TERMINAL STRIP.
- II\. ALL WIRING ON THIS DRAWING TO BE CONNECTED BY THE SHOP EXCEPT "AT" LEADS WHICH SHALL NOT BE CONNECTED TO GROUND UNTIL AFTER THE SHOP TEST.
- 12\. "S" LEADS SHALL BE FURNISHED WITH IRY-0-LITE CAT-NO 20 BLACK XT6-30 WIRE SLEEVING AS REQUIRED
- 13\. "83" TERMINAL AT END OF EXTRACTOR FUSE POST.
- 14\. FOR SHOP @ DENOTES LIVE LEADS AT APPARATUS 45 TO BE INSULATED IF NOT CONNECTED.
- 15\. COLORS SHOWN CROSSED AUT AT APPARATUS 20,59 AND 63 AND IN NOTE 7 WERE USED ON FIRST 20 UNITS.

[Figure, page 197]

[Figure, page 198]

- 1\. WIRES NOT OTHERWISE SPECIFIED SHALL BE
- 
- "DI" WIRING SHALL BE WHITE 20AS STRANDED WIRE UNLESS OTHERWISE SPECIFIED, RUN DIRECTLY FROM TERMINAL TO TERMINAL THE TRANSPORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEAST
- 4\. 81" EDGE OF RES. MTG NEAREST PANEL.
- S. "B2" TERMINAL NEAREST PANEL.
- "B3" TERMINAL AT END OF FUSE EXTRACTOR POST.
- 
- 
- 
- (\*\*) "TRANMAL AT END OF MISE ENTACON POST. 7. "BE" INP OF PAREL MEAREST MIG SCAS. 8. A TEAMING ON (C) RES. SMALL DE SELECTED BYTHE SMAP TO GIVE M TOTAL MENHALL RES. EQUAL TO THE RES. SMAPED ON THREMISELY. 9. STRAPPING SMALL DE MADE WITH WE ZOAS SOLID WHITE. 10. STRAPPING SMALL DE MADE WITH WE ZOAS SOLID WHITE. 10. STRAPPING THE BERNING BETTY HITH ONLY DE MAP PROOF THE PROOF DE TO ROS OF THE OLITICAL THE AND STRANDING PARELY THE CONTROL OF THE MADE STRANDING PARELY THE CONTROL OF THE
- 
- THE PLANTES (EMPS THEMSINES WITH APPRATUS ASSEMPTING OF THE SAME WING TO BE CONNECTED TO SHIP WITH A THEMSINES AS THE SAME WINCH SHOULD NOT BE CONNECTED TO SHUMD UNTIL ATTEMPT AS THE SHOP TEST. "S' LEAD'S MALL BE FUNDMENED WITH INVOLUTE CAT. W. SO BY XTE-30 WINE SLEWING AS ROUTED."
- 
- 14\. "KI" LEFT TERMINAL ON TERMINAL STRIP
- 15\. "CS" DENOTES SEPARATE CABLE FOR CUTOFF RELAY PROVIDED WITH LIST 7. "C5" CABLE SHALL BE SECURED TO D'C CABLE.
- 16\. DESIGNATIONS IN C.Z. ARE FOR WIRING INFOR-MATION ONLY AND SHALL NOT BE STAMPED.

[Figure, page 199]

[Figure, page 200]

I WIRES NOT OTHERWISE SPECIFIED SHALL BE

- 
- 
- 
- 4\. AT COGE OF RES. MTG NEAREST PANCE
- 5\. BE TERMINAL NEAREST PANEL.
- 
- 
- 
- 
- 
- 
- 
- "S" LEADS SHALL BE FURNISHED WITH "RY-O-LITE CAT ME SO BE FTE-30 WIRE SLEEVING AS PECULIECO 14 "KI LEFT TERMINAL ON TERMINAL STRIP
- 
- IS TES DENOTES SEPARATE CABLE FOR CUTOPF RELAY PROVIDED WITH LIST 7, "CS" CABLE SHALL BE SECURED TO DIC CABLE 16 DESIGNATIONS IN E 3 ARE FOR WIRING INFOR-MATION ONLY AND STOLL NOT BE STAMPED.

[Figure, page 201]

[Figure, page 202]

[Figure, page 202]

Figure 48 - Disc-type Rectifier KS-5844, Schematic and Wiring Diagram

[Figure, page 203]

[Figure, page 204]

- \|. WIRES NOT OTHERWISE SPECIFIED SHALL BE BLACK 22AM..AND SHALL BE DI WIRING.
- 2\. "DI" WIRING SHALL BE RUN DIRECTLY FROM TERMINAL TO TERMINAL IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS.
- \_"p" DENOTES PAIR.
- 4 4 "D3" WIRING SHALL BE 20AM RUN LOOSE AND 29. DRESSED BACK AGAINST THE MOUNTING rah UNIT IN THE MOST CONVENIENT MANNER.
- \(8\) 5, "U" TOP OR LEFT SIDE OF KEY LOOKING AT b 2314 0 TERMINAL SIDE.
  - 6\. "BI" EDGE OF RESISTANCE MOUNTING NEAREST PANEL.

  <!-- -->

  - 7\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS .

  <!-- -->

  - 8\. ON THIS DRAWING THE SMALL DESIGNATION NUMBER AT THE BEGINNING OF EACH FEED LINE (ADJACENT TO THE COMMON OR "AIR" LINE) CORRESPONDS TO THE LARGE DESIGNATION NUMBER OF THE PIECE OF APPARATUS TO WHICH THE FEED LINE RUNS. FOR EXAMPLE, THE FEED LINE NUMBERED 7 STARTING AT APPARATUS NUMBERED 10, CONNECTS TOTHE APPARATUS NUMBERED 7, AT WHICH POINT THIS FEED LINE 15 NUMBERED 10.
- 33 (Ad 9. "KV DENOTES TOP oR LEFT TERMINAL ON

[Figure, page 205]

[Figure, page 206]

. WIRES NOT OTHERWISE SPECIFIED SHALL BE BLACK 22AM AND SHALL BE DI WIRING.

2\. "DI" WIRING SHALL BE RUN DIRECTLY FROM TERMINAL TO TERMINAL IN THE SHORTEST POSSIBLE MANNER AND INDEPENDENT OF ALL OTHER LEADS.

3\. "P" DENOTES PAIR .

4\. "D3" WIRING SHALL BE ZOAM RUN LOOSE AND DRESSED BACK AGAINST THE MOUNTING UNIT IN THE MOST CONVENIENT MANNER.

5 "J" TOP OR LEFT SIDE OF KEY LOOKING AT TERMINAL SIDE.

6\. "81" EDGE OF RESISTANCE MOUNTING NEAREST PANEL.

7\. "PT" DENOTES LEADS FURNISHED AS PART OF APPARATUS.

ON THIS DAWING THE SMALL DESIGNATION IN THE COMMON OF "ALE "LINE" (ADJACENT TO THE COMMON OF "ALE "LINE") CORRESPONDS TO THE LARGE DESIGNATION. THE FORD THE COMMON OF "ALE "LINE" (ADJACENT TO THE CASE DESIGNATION OF "ALE "LINE") COMMON OF "ALE "ALE "ALE "ALE "ALE "ALE "ALE "ALE

9\. "KI" DEMOTES TOP OR LEFT TERMINAL ON STRIP.

[Figure, page 207]

[Figure, page 208]

[Figure, page 209]

# About this edition

TM 11-356 — TM 11-356 — Radio Teletype Terminal Equipment AN/FGC-1 or AN/FGC-1X

Public domain (U.S. Government work)

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/tm11356technical00unse
