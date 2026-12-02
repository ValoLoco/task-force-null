---
id: "tm_11-6660_1980-01"
designation: "TM 11-6660"
title: "Organizational, DS, and GS Maintenance Manual: Meteorological Data Processing Groups OL-192/GMD-1 and OL-192A/GMD-1"
edition_date: "1980-04-17"
status: "superseded"
branch: "army"
pub_type: "TM"
collection: "recent-archive"
family: "Technical & Equipment Manuals"
group: "CBRN"
category: "cbrn"
distribution_statement: "Public domain (U.S. Government work)"
source_url: "https://archive.org/details/tm11666026324300unse"
pdf: "https://files.trex-arms.com/pdf/army/legacy/tm/tm_11-6660_1980-01.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=tm_11-6660_1980-01"
---

> Text-only Markdown of *TM 11-6660 Organizational, DS, and GS Maintenance Manual: Meteorological Data Processing Groups OL-192/GMD-1 and OL-192A/GMD-1*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=tm_11-6660_1980-01

# TM 11-6660 — Organizational, DS, and GS Maintenance Manual: Meteorological Data Processing Groups OL-192/GMD-1 and OL-192A/GMD-1

PE 69) 1/1 8ET TM 11-6660-263-24-3

## TECHNICAL MANUAL

: ORGANIZATIONAL, DIRECT SUPPORT, AND GENERAL SUPPORT \| MAINTENANCE MANUAL FOR

METEOROLOGICAL DATA PROCESSING GROUPS — OL-192/6MD-1 (NSN 6660-01-065-4467) AND OL-192A /GMD-1 (NSN 6660-01-065-4466) READER-PERFORATOR RP-263 /GMD-1 (NSN 6660-01-068-8642) -- (REMEX MODEL RAB612XBA)

## FOR YOUR SAFETY \|

Before undertaking any maintenance procedure, whether it be a specific troubleshooting or maintenance procedure described herein or an exploratory procedure aimed at determining whether there has been a malfunction, read the applicable section of this manual and note carefully the WARNING § and

CAUTION \$3 contained therein.

The equipment described in this manual contains voltages hazardous to human life and safety and may contain mechanical components capable of inflicting personal injury. The cautionary and warning notes are included in this manual to alert operator and maintenance personnel to the electrical and mechanical hazards and thus prevent personal injury and damage to equipment.

TM 11-6660-263-24-3

} TecHNICAL MANUAL ) HEADQUARTERS DEPARTMENT OF THE ARMY No. 11-6660-263-24-3 } WASHINGTON, DC, /7 April 1980

Organizational, Direct Support, and General Support Maintenance Manual For

METEOROLOGICAL DATA PROCESSING GROUPS OL-192/GMD-1 (NSN 6660-01-065-4467) AND OL-192A/GMD-1 (NSN 6660-01-065-4466) READER-PERFORATOR RP-163/GMD-1 (NSN 6660-01-068-8642) (REMEX MODEL RAB612XBA)

## REPORTING ERRORS AND RECOMMENDING IMPROVEMENTS

You can help improve this manual. If you find any mistakes or if you know of a way to improve the procedures, please let us know. Mail your letter, DA Form 2028 (Recommended Changes to Publications and Blank Forms), or DA Form 2028-2 located in back of this manual direct to: Commander, US Army Communications and Electronics Materiel Readiness Command, ATTN: DRSEL-ME-MQ, Fort Monmouth, New Jersey 07703.

In either case, a reply will be furnished direct to you.

After every 6 to 8 hours of reader use, the operator should check the tape transport area of the reader for cleanliness. Dirtier environments may require more frequent cleaning of the tape transport area. This is extremely important since any dirt or foreign material covering the read head can cause readout errors. For general cleaning, use the bristle brush supplied. Cleaning of the photocell assembly is described in Section 5.3.1.1. Make sure the tape remains clean at all times since any residue picked up - by the tape can be deposited on the read head. It has been found in certain cases that residue picked up by the tape comes from soiled hands. It is important that care be exercised when handling tape especially in machining areas or other areas where grease, oil and sprays are present.

Table 3-3. Acceptable Tapes

REMEX has found the following tapes acceptable for use on the system.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<td>Paper, Unoiled or oiled<br />
(see note) except black<br />
carbon filled tapes</td>
<td>REMEX</td>
<td>1000 ft Roll, 715200-002<br />
100<br />
ft Fanfold, 715200-</td>
</tr>
<tr>
<td></td>
<td>|<br />
Inc.</td>
<td></td>
</tr>
<tr>
<td></td>
<td>[Bemis</td>
<td>Paper Tape Series</td>
</tr>
<tr>
<td></td>
<td>Crown Zellerbach</td>
<td>Paper Tape Series</td>
</tr>
<tr>
<td>et</td>
<td></td>
<td>Pr oat Gao</td>
</tr>
<tr>
<td>a<br />
Paper (roll<br />
onl</td>
<td></td>
<td>|<br />
Syntosil Machine Too! fase</td>
</tr>
<tr>
<td>Mylar, Paper-</td>
<td></td>
<td>2000</td>
</tr>
<tr>
<td>Fey<br />
es<br />
(roll only) or</td>
<td></td>
<td>WETS<br />
ANGE,</td>
</tr>
</tbody>
</table>

Sore: Oiled paper tapes may be used but with more frequent punch cleaning periods. ALSO ACCEPTABLE, BUT WITH REDUCED PUNCH LIFE: Black Carbon Filled Tapes. NOT ACCEPTABLE FOR THIS PUNCH ALT FICATION: Mylar-Foil, 2.6 mil, Arvey RVCP23, Numeridex \#0500, all vulcanized fiber tapes, Chase Foster, MFM~1535 15 and MFM~1035 15, and 3M Brand N/C Tape \#401 and \#301.

### 3.7 TAPE PREPARATION REQUIREMENTS

Proper tape reader operation requires that the maximum accumulated longitudinal error between feed hole centers in the punched tape be + 0.025 inch within any span of 5 inches, as specified in the American National Standards Institute Standard X3. 18- 1967 (ANSI: formerly United States of America Standards Institute). In the event a user has, because of punching problems, a number of tapes which do not conform to this specification by an amount consistently out of tolerance, the reader may be set up as in Section 5.7 using one of these tapes rather than the type specified.

A tape gauge is available from REMEX (part number 110597) so that the +0.025 tolerance specification can be checked. To use the gauge, place the feed hole of one end of a 5 inch span (50 characters) at the single cross hair and swing the other end of the 5 inch span in the are until one of the cross hairs is centered in the feed \_ hole. Read the measurement adjacent to that cross hair (plus tolerances to the right and minus tolerances to the left). A second 5 inch gauge is printed at the bottom to check both longitudinal and perpendicular transverse center line spacing. A metal tape gauge (part number 103569-4) is also available which will verify the longitudinal tolerance.

### 3.8 DUPLICATOR OPTION

Units equipped with the -017 or -018 Duplicator Option (see Section 1.6 and Table 1-3) require the following special instructions:

- a\. To operate the reader/perforator combination in the normal modes, connect the system as indicated in Section 2.4, and operate as described in Section 3.3 and 3.4.
- b\. To operate the reader/perforator as a duplicator, connect Pl to JI and P2 to J2 which is part of the harness assembly attached to control switches on the front panel. Load the tape to be duplicated into the reader by performing Section 3.4.1. Depress the DUP switch until the required amount of tape has been duplicated. The punch will duplicate the tape being read in the reader a fine at a time.

## SECTION IV — THEORY OF OPERATION

## 4.1\] BLOCK DIAGRAM DESCRIPTION

The REMEX tape reader/perforator system performs two basic functions: (1) controls the operation of the RPM 6120 punch mechanism in response to input control signals, and (2) reads small rolls (RAB and RAR units) or fanfolded (RAF units) tapes. Each function is described below in block diagram form and illustrated in Figures 4-1 and 4-2. See also the system schematics, Figures 8-1\] through 8-3. Electronic descriptions are given in Section 4.2.

## 4.1.1 SYSTEM OVERVIEW

Figures 8-1 through 8-3 give the complete signal and card interconnection for the system. All cards and electronically active components are tied to the Master Interconnect Card, Figure 8-4, which routes the various signals. Perforator input signals are applied to J\] on the Perforator Logic card where the timing and logic occurs. The output signals from this card are then routed through the Master Interconnect card to the Perforator Driver card where they are amplified and fused. The routing then returns to the Master Interconnect card and to the punch mechanism.

Reader inputs are applied to J2 on the reader card where the control of the reader occurs. Reader motor drive signals are output to the Master Interconnect card which routes them to the reader. All switch operations occuring in the reader are also routed through the Master Interconnect card to the Reader Driver card.

## 4.1.2 TAPE PERFORATION CONTROL

P.C. Card 111821 (schematic 111822) and 111831 (schematic 111832) are used to operate the punch mechanism by controlling (1) the logic and timing of the perforator and the direction of tape movement and (2) the data logic and solenoid driver amplifiers. Refer to Block Diagram, Figure 4-1.

Proper operation requires that the Direction (DIR) and Data (DATA) inputs be present when the Punch Command (PC) is given. Applying the PC signal triggers the clock pulse one-shot, SS1, which in turn triggers the punch delay one-shot, SS2 and the voltage doubler one-shot, SS7. In addition, SS1, also triggers the Damp Delay (DAMPD) one~shot SS5 and the motor control flip-flops FF9 and FF10. These flip-flops comprise a three stage counter which is advanced one count and causes the sprocket to move to its next position. SS1\* output also serves as the.data strobe which latches the input data ainZs1S.andeZilss

112670-052A 4-\]

[Figure, page 47]

UO1FD9S JOJOIOJ19q 'wWoIBDIG yO01g \*\|-% aunBiy

When SS2 times, the Punch Delay (PD\*) signal triggers the Punch Timer (PT) one-shot, \$S3, and the Punch Return one-shot, SS4, the PT (SS3) output is used to operate the punch solenoids. At the end of the SS3 time, the solenoids will start their return stroke while SS4 continues to hold the system in the punch cycle (PRDY still in inactive state) until the return stroke is completed. At the end of the S54 time, the clear one-shot, SS8, is triggered which clears the Feed and Delete circuits in the event they have been set. At this time the Punch Ready (PRDY) output goes to the active level.

Switch S3, FEED/DELETE, provides a second input to the perforator interface logic which also triggers SS1. An identical sequence is produced as previously described for the Punch Command except that in the FEED position, only the feed hole solenoid is energized. In the DELETE position all solenoids will be energized.

'Switch S7 (RAR and RAB units only) is provided as a Tape Error (TE) signal at J1-20. This signal is present when a supply error is present (supply tape too loose causing S7 to actuate). On RAR and RAB units, tape supply switch S6 is used as the servo control to unwind tape. S8, Tape Low switch provides an external indication that the amount of tape remaining is below a preset level. This is for informational purposes only and does not affect the operation of the system.

### Rel READER BLOCK DIAGRAM DESCRIPTION

Reader Card 110801 performs two basic functions: (1) it drives tape in either direction over the read station and (2) converts the tape information into electrical signals. These two functions are shown in block diagram form in Figure 4-2. The electronic details are described in Section 4.2.3.

The drive system consists of a four phase stepping motor which is directly coupled to the sprocket drive wheel. Two phases of the motor are energized at a time in a sequence which advances the sprocket and tape one line either to the left or right depending upon the sequence order of the phases. The tape then stops on character and waits for the energizing of the next two motor phases.

The required motor phase signals are generated in response to the drive inputs. A OV active drive signal or step pulse applied to the Drive Left (DL\*) or Drive Right (DR\*) input line or a drive command from the SLEW switch, S10, will set the direction memory, Z8, to the desired state and will generate the first system clock pulse, CP. The input signal also establishes the direction of rotation for the motor through the motor phase control circuit. The CP is used to advance the motor control circuit which steps the motor. A 1.5 ms single shot, SS2, is also triggered by the CP so that any initial jitter in the sprocket is locked out as the sprocket goes off character.

When the next sprocket hole is read (approximately 3 ms. after the drive command), the Sprocket Sensing flip-flop FF2 is set which (1) latches up the data (through FF2\* and the Data Ready line) and (2) triggers the 75 us single-shot, SS3. This allows the external equipment approximately 75 us (specified as 50 us max) to examine data and make the stop-go decision.

An additional function performed by the CP signal is to trigger the 15 ms delay SS4. This is a retriggerable type single-shot which is recycled by each CP pulse. S54 is used to program the step motor supply voltage, VMOT, up and down in order to reduce the

[Figure, page 49]

Dac Jappay 'wniBpig 4D0)g \*z-y ainBi4 motor power dissipation during inactive periods. In addition, if no new sprocket is sensed (i.e., FF2 isnot triggered) during the 15 ms, the Reader System Ready (RS YSRDY)\* signal goes false indicating the reader is at the end of tape (EOT) or broken tape.

The CP generator is inhibited by either the LOAD switch or a true OV (External Inhibit)\* signal. Either signal generates the (Step Inhibit)\* signal which clears and locks up SS1 and FF2, inhibits the Data Ready signal and places the (System Ready)\* in the inactive condition (system not ads).

The read head is located under the fiber optics and contains photovoltaic cells which are used to sense the tape perforations. As tape is advanced over the read head by the sprocket drive, the photovoltaic cells are energized by the light source when the corresponding holes are present in the tape. The outputs from the read head are then applied to the data track amplifiers and latch circuits on the card. A true, +5V, Data Ready signal locks up the two latch circuits, Z17 and Z20 storing that line of data and causing the Data Ready output signal to go true. The outputs of the latch circuits are applied to the Mode Select gates which produces either mode 5 or 6 outputs depending upon the mode selection made at the reader output select line.

[Figure, page 51]

[Figure, page 52]

[Figure, page 53]

[Figure, page 54]

\(1\) These test points show the inversion of the signal given in the waveform.

MMC 57)

Figure 4-3. Perforator Logic Timing Diagram

[Figure, page 55]

## . 4.2 CIRCUIT DESCRIPTIONS

This section describes the theory of operation and electronic details of the two circuit cards used in the tape perforator system.

## 4.2.1 PERFORATOR LOGIC CARD 111821

The logic card is used to contro! the punch timing and logic of the punch mechanism motor and solenoids. Punching is accomplished by using the following inputs: (1) the external Punch Command, Direction and Data Input signals, (2) the FEED switch to punch feed holes only, or (3) the Delete switch to punch the all hole delete code on the tape. In addition this card generates four output signals: (1) Tape Error, (2) Tape Low, (3) (Punch System Ready)\*, and (4) Punch Ready. During the following discussion, refer to Figure 4-3 which shows the waveforms at selected points on the Perforation Logie Card. Figure 8-5 contains the schematic for this card.

Mode selection is accomplished by applying OV or +5V to J1=-14 for the mode selection of the Punch Command and Data Inputs and to JI-15 for the mode selection of the Ready and Tape Error outputs. OV at these pins selects mode 5 (+5V active) while +5V selects mode 6 (OV active). A jumper is added between terminals G and H if it is required that the Tape Handling Error inhibit the punch ready signal (card assembly 111821-1). The jumper is removed if the inhibiting feature is not required (card assembly 111821=2).

### 4.2501 Punch Command Control

Before the Punch Command (PC) input signal can be applied, the following signals must be present as described in Sections 3.3.3 and 3.3.4: Ch} the Punch Ready (PRDY) and the Punch System Ready (SYSRDY\*) signals at JI-12 and J1-13 must be active indicating the punch is cleared and ready to accept data, (2) a +§V Direction signal (for forward direction) at J1-10, (3) the desired Data input signals at J1-1 through J1-8 and (4) the FEED/DELETE switch must be off. See Table 3-1 for the voltage levels of the input signals corresponding to the particular mode being used.

Applying the PC signal to JI-11 produces a +5V signal at Z9-3 since the active level of the PC signal is of the opposite polarity to that of the input mode select signal at Z9=-2. See Figure 8-5. As Z9-3 and 26-13 go to +5V, Z6=-11 (Punch Start, PSTRT) also goes to +8V which triggers the Clock Pulse (CP) one-shot, SS\]. The CP\* (SS1\*) signal is inverted at Z15-12 and is used as the Data Store Pulse (DATST) to lock the input data latches at Z13 and Z18. The CP (SS1) output is used to per form the following functions: (1) at Z6=2 it is used to hold the clear input (Z2-11) at +5V until SS1 times out, (2) to trigger the Punch Delay (PD) one-shot, \$S2, (3) to trigger the Voltage Doubler (VD) one-shot, SS7, (4) to trigger the Damp Delay (DAMPD) one-shot, SS5 and (5) to advance the motor phase counter, FF9 and FFIO, bye one. Each of these is discussed in detail in subsequent paragraphs.

The Punch Delay time (4.1 ms) is required to step the punch motor to advance the motor to the next character in preparation for the punch cycle. Flip-flops FF9 and FFIO are connected through Z9 and Z10 to form a three state counter which determines the energizing sequence of the punch step motor windings @ 1, M2 and @3. The direction of counting is determined by the Direction (DIR) line which places Z9-5 and Z9=13 at +5V for the forward direction (1, 2 and then D3 energizing sequence) or OV for reverse direction (1, G3 and then @2 energizing sequence), The outputs of

FF9 and FFIO are gated at Z7 and Z10 with the Damp (DAMP\*) signal to cause Q1,Q2 or Q3 to turn on depending upon the state of the counter. The DAMP signal is generated approximately \| ms after the step has started. When the DAMP D signal (SS5) has timed out, the DAMP\* turns on all three motor phases, for 1 ms, which minimizes the oscillations in the motor. At the same time the motor counter is updated, SS7 is triggered causing the VD and VD\* outputs to turn on the voltage doubler circuit contained on the Perforator Driver card. This circuit generates a 70V, 2 ms pulse which is applied as the motor supply voltage to increase the acceleration rate.

When SS2 times out, the positive going edge of SS2\* triggers SS3 and SS4. The Punch Time (PT) signal from SS3 is gated at Z10-4 with the DIR signal. If the direction signal is +5V (forward), Z10-6 is switched to OV which energizes the feed hole solenoid through Z15-8 and QI7 and Q8 on the Perforator Driver card. A OV DIR signal signal causes 210-6 to remain at +5V and no FH to be punched. The OV active signal at Z10-& is gated with an inverted OV signal from Z5~-11 (tape feed switch inactive), causing a OV active Punch Clock (PCHCLK\*) output at Z6-8. This signal is used by the data gates Z20 and Z21 to activate those solenoids which have their data lines active during SS3. When the feed switch is activated, Z6-10 is +5V, causing 26-8 to remain at t5V, thereby inhibiting data. The pulse width of SS3 is set to 1.9 ms when punching all holes and is adjusted by R17. SS3 time will vary between 1.6 ms when punching FH only and 1.9 ms when punching all holes. \|

SS4 time is set by R21 for a 4.1 ms time period which is approximately twice the time of SS3. This extra time is inserted to make sure the punch pins have returned and that the system is ready for the next punch command. When SS4 times out, the positive going 5S4\* signal is gated at Z3-13 causing Z3-11 and Z3-1 to rise to +5V (SS2 at Z3-12 is already at +5V). This causes Z3-3 to go to +5V which triggers the Clear (CLR) one-shot, SS8. The CLR output is used to unlatch the feed and delete circuits as described later. The punch ready output at 29-8 then becomes active (OV or +5V depending upon the selected © output mode) and indicates to the external equipment that the Punch System is ready for the next PC input. The logic card allows the mode of the PRDY and TE outputs to be selected by applying +5V (or open circuit) to J1-15 for mode 5 or OV for mode 6 when B and C are jumpered (normal condition). Inverted output logic can be obtained by jumpering A to C.

### 4.250 FEED/DELETE Switch Operation

Placing the FEED/DELETE switch into the FEED position generates almost the same sequence as described for the PC input. Actuation of the FEED switch places OV at Z5-12 which sets the flip-flop composed of Z5 pins 11-13 and Z5 pins 1-3 and places OV at Z10-2. This, in turn, causes both Z10-3 and Z6-11 to rise to +5V which triggers SS1. The same sequence as described for the PC signal occurs except only the feed hole is punched since the +5V signal at Z6-10 inhibits the PCHCLK\* signal. When SS4 has timed out and Z3-1 goes to t5V, Z3-3 also rises to +5V which triggers SS8. The resulting OV CLR\* pulse at Z5-2 resets the feed flip-flop. The cycle is then repeated, providing the FEED switch is still actuated. It is necessary when using the FEED or DELETE switch that the Direction input at J1-10 be +5V or open circuit to be able to feed the tape in the forward direction.

The DELETE switch is provided as a means of placing an all hole code on the tape manually. Actuating the DELETE places OV at Z5-9 which sets the flip-flop composed of Z5, pins 4-10 and places OV at Z5-6. This, in turn, causes both Z10-3 and Z6-11 to rise to +5V which triggers SSI. In addition, the +5V signal at Z5-8 is inverted at Z15-6 and applied to the data logic, Z14 and Z19, causing all holes to be punched. When SS4 has timed out causing Z3-1 to go positive, Z3\<-3 goes to tSV which triggers SS8. This places a OV 1.5 us pulse at Z5-5 which resets the delete flip-flop. If the DELETE switch is still actuated, the cycle is repeated. It is necessary when using the DELETE switch that DIR at J1=10 be +5V or open circuit to place the FF9-FFIO counter in the forward sequence of operation. \|

### al BR (System Ready)\* Signal Description

The System Ready (SYSRDY\*) signal indicates that the systern's voltages have reached the proper operating levels. When power is first turned on, C10 begins charging and continues charging until it reaches the level sufficient to switch the SYSRDY\* output at Z15=2 to OV. Before this level of voltage is reached,the SYSRDY signal at 215-10 begins at OV and is applied to the clear input of FF9 and FFIO to set the counter to zero. It also applied to Z5=-2 and Z5=5 through Z3, pins 5 and 6 to-place the feed and delete flip= flops in their reset states. S58 is also inhibited during this period of time. After C10 charges to a sufficient level, SYSRDY switches to +5V which enables SS8, FF9, FF8 and the feed and delete flip—flops. \|

### 4.2.1.4 Tape Handling Error Description

The Tape Handling Error Signal (THES) at its input (216-10) is normally OV. Activation of S7 removes the OV signal which places the Tape Error (TE) output at J1-20 at +5V for mode 5 or OV for mode 6. Optional mode jumpers for inverted mode selection are provided as discussed previously in Section 4.2.1.1. On systems requiring that the Tape Handling Error inhibit the PRDY output, the OV signal at Z16-8 is applied to Z3-2 through jumpered terminals G and H. The resulting OV output at 23-3 places the PRDY signal at OV and resets and holds SS1 in the cleared state. Systems which do not require the THE signal inhibit operation have the jumper between g and H removed.

### 4.2.1.5 Tape Low Signal Description

The Tape Low Signal (TLS) is normally OV when tape supply is sufficient. When the tape roll drops below a preset level (approximately 100 ft. remaining), S8 on the tape deck opens and removes the OV signal from Z6-4 and 5, causing Z6~6 and J1=21 to go to +5V. In addition, the actuation of S8 applies OV to J8/P8-5 causing the Perforator Status Lamp (PERF STATUS) to lite.

### Leer ee ewe Data Logic Control

Data to be punched is applied to JI, pins 1-8. The Input Mode Signal (IMS) at JI-14 allows the mode of the Data and PC inputs to be selected by applying +5V (or open circuit) to J1-14 for mode 5 or OV for mode 6 during normal operation (terminals E and F are jumpered). Inverted mode selection is accomplished by jumpering D to F. Because the operation of all eight tracks are identical, only Track 1 will be used in this discussion. Applying the active data 1 signal to Z12-5 switches Z12-6 to +5V since 212-4 is the opposite polarity to that of the required true data signal. The input to latch 213, then, is always +5V for an active data input, regardless of the mode. Latch Z13 stores the input information at input 1D and transfers it to the output 1Q\* at DATST time (see

112670-052A 4m\] \]

Section 4.2.1.1). The 1Q\* output will follow the data input at 1D as long as DATST remains high (approximately 1.7 us). When DATST goes to OV, the information is retained at 1Q\* until DATST again goes high. Thus with +5V at Z13~-2, the output at Z13-1 will be OV and remain OV until DATST drops to OV and clocks in the new input data. DATST occurs simultaneously with CP at Z2-5. It is therefore important that the \_ Data input be stable at the time DATST falls (approximately 1.5 usec after the leading edge of CP).

During the \$S3 time period, the OV PCHCLK\* is generated (See Section 4.2.1.1) and applied to Z20~3 for track 1. If data track \| is active, 214-6 will be OV causing 220-1 to go positive. This turns on data track \| solenoid amplifier (on the Perforator Driver Card; See Section 4.2.2) and punches track 1,

The Perforator Driver Card, 111831 contains the driver solenoid amplifiers, the Voltage Doubler circuit for the perforator stepper motor, andthe supply voltages for the tape supply and take-up motor. Refer to Figure 8-6 for the schematic for this card. As described in Section 4.2.1.1, during the SS7 (VD) one-shot time a 70V, 2 ms pulse is applied to the perforator step motor to increase the acceleration rate. The VD and VD\* signals are applied to the Perforator Driver card and cause Q5 to turn off and Qé fo turn on. This places C7 in series with the +35V supply and the step motor (VD OUT) for approximately 2 ms causing VD OUT to rise to 70V as shown on the waveform for TP2 in Figure 8-6.

Amplifiers Q8-Q25 are used to operate the nine punch solenoids. As described in Section 4.2.1.6, a +5V signal represents the active state for a punch solenoid. Illustra- tine track 1, a +5V applied to P4-H turns both Q18 and Q9 on which energizes punch solenoid \|.

Q4 is used only on the RAR and RAB systems and is turned on by a +28V signal from S5 when tape take-up is required (S5 deactuated.). The tape supply circuity is used only on the RAR and RAB systems and operated by switch \$6. When S6 is actuated (N.O. closed), it indicates tape is too tight (arm rotated too far clockwise) and requires that the supply reel be unwound. This transfers OV from S6-N.C. to S6-N.O. which turns on Q\] and supplies +12V through R3 to the Tape Supply Motor. Tape is unwound and the spring loaded arm follows the tape in a counter clockwise direction. When enough tape is supplied S6 deactuates and transfers OVto the N.C. contact. This triggers the Brake (BRK) single-shot SS9 which causes Z1-1 to goto OV. The 65 to 95 ms, OV signal is inverted by current amplifier Q26 which operates into level shifter Q7. The collector of Q7 switches to OV which turns on Q3. A-12Vis thereby supplied to the motor asa reverse voltage, causing the tape supply platter to decelerate.

[Figure, page 60]

Section 4.2.1.1). The 1Q\* output will follow the data input at 1D as long as DATST remains high (approximately 1.7 us). When DATST goes to OV, the information is retained at 1Q\* until DATST again goes high. Thus with +5V at 213-2, the output at Z13-1 will be OV and remain OV until DATST drops to OV and clocks in the new input data. DATST occurs simultaneously with CP at Z2-5. It is therefore important that the \| Data input be stable at the time DATST falls (approximately 1.5 usec after the leading edge of CP).

During the SS3 time period, the OV PCHCLK\* is generated (See Section 4.2.1.1) and applied to Z20~3 for track 1. If data track 1 is active, Z14-6 will be OV causing 220-1 to go positive. This turns on data track 1 solenoid amplifier (on the Perforator Driver Card; See Section 4.2.2) and punches track I.

## 4.2.2 PERFORATOR DRIVER CARD

The Perforator Driver Card, 111831 contains the driver solenoid amplifiers, the Voltage Doubler circuit for the perforator stepper motor, andthe supply voltages for the tape supply and take-up motor. Refer to Figure 8-6 for the schematic for this card. As described in Section 4.2.1.1, during the SS7 (VD) one-shot time a 70V, 2 ms pulse is applied to the perforator step motor to increase the acceleration rate. The VD and VD\* signals are applied to the Perforator Driver card and cause Q5 fo turn off and Qé to turn on. This places C7 in series with the +35V supply and the step motor (VD OUT) for approximately 2 ms causing VD OUT to rise to 70V as shown on the waveform for TP2 in Figure 8-6.

Amplifiers Q8-Q25 are used to operate the nine punch solenoids. As described in Section 4.2.1.6, a +5V signal represents the active state for a punch solenoid. Illustra tine track 1, a +5V applied to P4-H turns both QI8 and Q9 on which energizes punch solenoid 1.

Q4 is used only on the RAR and RAB systems and is turned on by a +28V signal from S5 when tape take-up is required (S5 deactuated ). The tape supply circuity is used only on the RAR and RAB systems and operated by switch S6. When S64 is actuated (N.O. closed), it indicates tape is too tight (arm rotated too far clockwise) and requires that the supply reel be unwound. This transfers OV from S6-N.C. to S6-N.O. which turns on QI\] and supplies +12V through R3 to the Tape Supply Motor. Tape is unwound and the spring loaded arm follows the tape in a counter clockwise direction. When enough tape is supplied S6 deactuates and transfers OVto the N.C. contact. This triggers the Brake (BRK) single-shot SS9 which causes Z1-1 to go to OV. The 65 to 95 ms, OV signal is inverted by current amplifier Q26 which operates into level shifter Q7. The collector of Q7 switches to OV which turns on Q3. A-12Vis thereby supplied to the motor as a reverse voltage, causing the tape supply platter to decelerate.

[Figure, page 62]

% THESE SIGNALS ARE GENERATED BY RCP.

MMC 380

Figure 4-4. Timing Diagram, Reader Card 110801.

[Figure, page 63]

## 4.2.3 READER CARD 110801

This card is used (1) to generate outputs to drive the four phases of the stepping motor in response to the drive inputs, (2) and to provide amplification and gating of the read head outputs. Refer to the Schematic Figure 8-7, sheets 1 and 2 during this discussion.

### 'es i Drive Circuits

Normal operations begin with the loading of the tape. Opening the Door Mechanism Assembly actuates S9. This applies OV to pin 10 of Z12 causing 212-8 (the Step Inhibit line, STPINH\*) to drop to its OV active state. See Figure 8-7, sheet 1. The STPINH\* line performs four functions: (1) it clears and inhibits single-shot SS1, thereby preventing any drive signal from being recognized, (2) it clears and inhibits flip-flop F2, thereby preventing any sprocket from being recognized, (3) it places the Data Ready (DATRDY) line at Z12-11 in the OV state and (4) it places the System Ready (SYSRDY\*) output at J2-14 in the +5V inactive state (not ready). Note also that a OV External Inhibit (EXTINH\*) signal applied to J2-15 will also generate these same four conditions.

After tape has been loaded, the Door Mechanism Assembly is closed and the inhibit effects of S? are removed allowing the drive signals to be applied. During the following description, refer to Figure 4-4 which shows the waveforms and timing diagrams for the drive and step operations. This figure is intended as a guide to show the sequence of events and which signals initiate other signals. It must be cautioned that due to the wide range of pulse widths, no attempt has been made to draw the time axis to scale. Refer also the the schematic, Figure 8-7, sheet \| during this description.

With the reader stopped on character, the sprocket signal (TP1) is +5V placing the FF2\* signal and, in tum, the Data Ready (DATRDY) signals at +5V. This indicates the reader is ready to accept the next command. Applying a OV Drive Left (DL\*) signal at JI, pin 17, sets the direction flip-flop composed of Z8, pins 8-13, which places the CCW line at +5V. The following sequence of events occurs: DCCW\* at Z8=3 drops to OV, DRV at Z10-6 rises to +5V DRVG\* at Z10-3 goes to OV and because pin. 2 of Z11 is tied to +5V. for the -1 and -3 assemblies, the RUN® signal at pin 3 of Z11 is OV. In addition, the Reader Ready Line (RRDY) at Z5-10 is +5V due to both SS3\* and FF2\* being at +5V. When Z11=3 drops to OV, single-shot SS1 is triggered producing the Reader Clock Pulse (RCP) and its inverted signal RCP\* (TP2) (approximately \| ys width). The RCP\* signal is used two places: (1) to trigger the two motor phase control flip-flops FF3 and FF4 and (2) to trigger the programmed voltage single-shot SS4. RCP is used to trigger the 1.5 ms single-shot SS2.

Single=shot output SS2 sets the FF2 flip-flop causing the Sprocket signal to be locked out for 1.5 ms. Since FF2\* is held at OV, any noise or start-up jitter from the sprocket signal is prevented from generating a true Data Ready signal. At the end of the 1.5 ms period, FF2 is released. By this time, the tape is up to speed and the only signal available to reset FF2 is the positive=-going sprocket signal.

Flip-flops FF3 and FF4 are gated with Z15 to energize the phase windings of the motors in the desired sequence. The order in which the windings are energized is determined by the direction line at Z9, pin 8 which places OV at pin 13 of Z15 for drive right or +5V for drive left. Outputs FF3, FF3\*, fF4 and FF4\* are connected through Z13 in such a manner that two phase (@)\* lines are true (OV) ata time. The sequencing order for drive left is. @1\* and D4\*, D4\* and D3\*, D3\* and D2\*, and then @2\* and D1\*. Drive right is the reverse order.

\$S4 is a retriggerable single-shot which is timed for 15 ms. The first CP signal to a trigger SS4 places \$S4 at +5V and, in tum, Z13-8 at OV. This has the effect of raising voltage VMOT from +10 Vde to +34 Vde. See Section 4.2.4. If SS4 is not retriggered within 15 ms, VMOT shuts down to reduce power when tape movement is not required. Output \$\$4\* is combined with FF2 to reproduce an end-of-tape sensor. After adrive command, if SS4 is not retriggered within 15 ms (\$S4\* will go high) and if no sprocket is sensed (FF2 remains high) then the EOT\* signal at Z4-6 drops to OV. The SYSRDY\* signal at Z4=3 then rises to the +5V inactive state, indicating that the system is not ready.

Then the tape comes back on character, the positive going sprocket signal resets FF2. The positive going output FF2\* is, in turn, used three places: (1) to trigger single-shot \$53, (2) to generate the positive going Data Ready (DATRDY) signal at pin 11 of Z\2, and (3) is gated at pin 1 of Z12 along with \$S3\* to hold the Reader Ready (RRDY) line in the +0V inactive state during the \$S3 time period. The function of S33 is to provide a 75 us time delay so that the extemal equipment can examine the data and make the go/no=go decision. If the decision to stop is made, the DL\* input line must be taken high within 50 ys (actually 75 us but conservatively specified at 50 us). Otherwise, when SS3 times out, the positive going \$S3\* will cause RRDY to go high, thereby generating the next CP and causing the tape to advance to the next character.

On units using the teletypesetter advanced feed hole tapes (110801-3 cards) SS5 is added. The jumper between terminals D and C is removed and jumpers between D and E and A and B are added. \$55 is a single-shot which provides a 150 us delay of the leading edge of the sprocket. This gives the electronic appearance of a non-advance sprocket which then resets FF2 in the manner previously described.

### 4,2. 392 Tape Reading Circuits

Nine photovoltaic cells in the read head assembly sense the perforations in the tape. An illumination system consisting of a lamp and fiber optics provides a continuous beam which covers the area of the photocells. The tape is driven over the top of the photocell block and when a hole in any track appears between the photocell and the light source, the light energizes the photocell.

Each cell output is applied to the amplifier-latch circuit QI1-Q8, Z20 and Z17. Track \| is used in the following discussion since it is typical of tracks 1-8 (the Sprocket signal is developed differently as described in a subsequent paragraph). When track 1 becomes energized, the negative going signal at the cathode of the photocell tums QI off. See Figure 8-7, sheet 2. QI is interconnected with pins 6 and 11 of Z20 in a manner which allows Q1 and the first stage of Z20 to function as a Schmitt trigger. The latching circuit follows all changes in the photocell until the Data Ready (DATRDY) signal is +5V (see ale 4.2.3.1). The +5V DATRDY signal is inverted at Z13-12 and locks up Z17 and

Track 1 output at Z20, pin 10 is +5V for a hole and is gated with the Mode Select signal at 221, pins 9 and 10. A OV input Mode Select input will provide mode 5 outputs at J2, pin 1, i.e., when Z21, pin 9 is OV for the no hole condition, J2-1 will be OV. When. Z21, pin 9 is +5V for the hole condition, J2=-1 will be +5V. Conversely, when the Mode Select signal is +5V (or open) and Z21, pin 9 is OV, J2=1 will be +5V. The Data Ready ra ers doesent OUT) is gated in the same manner as the track outputs at pins 12 and ° :

The sprocket track is somewhat different than the other eight tracks in that its Schmitt trigger uses an inverter Q9 (sheet 1) rather than a latch. It is used to start the DATRDY signal and is not gated with the Mode Select Signal.

## 4.2.4 POWER SUPPLY CARD 111841-1

Power Supply card 111841-1 supplies the various voltages used throughout the 6120 systems +35 VDC, +24 VDC, +5 VDC, +12 VDC, and VMOT. AC voltages are applied from the Secondary windings of transformer Tl to the Power Supply card. See Figure 8-8. The +35 VDC is rectified from the 37.5 VRMS winding by CR5 and CR6, clamped by the 36V Zener CRI, filtered by C103 and passed through QI01 (located on the chassis). CR3 and — CR4 generate the +24 VDC by rectifying the 20.4 VRMS output. It is then filtered by. CR102 which is located on the chassis and applied to JI09, pins 1-3. RI and CR2 provide a discharge path for C102 when the POWER switch S1 is turned off and R4 and CRI provide the discharge path for C103.

Diodes CR7 and CR8 rectify the 11 VRMS output which is filtered by R3 and C3 and applied to pin \| of the five volt regulators Z1. and Z2 (an LM309K). R7 and R5 are in the ground pathes of Z1 and Z2 and provide the adjustment for the +5V logic level output. Four diodes CR1I2-CRI5 form a full bridge rectifier for the 12 VRM windings to generate the unregulated +12V and -12V. 7

CRI and CRIO rectify the 75 VRMS from the transformer to produce approximately 52 VDC unregulated at the output of the filter network composed of C104 and R6. This voltage is \_ applied to the collectors of the series pass darlington transistor Q102 (located on the heat sink assembly 111838-2) and to a constant current source comprised of Q\] and its bias network (located on the Power Supply card). QI on the card supplies the base drive : (VMOT CONT) for Q102. Control of the pass transistor is achieved by shunting some of the current from Q1 through Q2 instead of allowing it to reach the base of the pass transistor, QIO\]. A resistive divider network composed of R14 = R16 applies a voltage proportional to VMOT to the base of Q2. Q2 compares this voltage to the 6.2 volts developed by Zener diode CR21 and shunts more or less of the pass transistor's base current as required to maintain VMOT constant.

When the step motor is stepping, the junction of R16 and R18 is held at ground potential by the VPRGM line and VMOT is set by R15 for approximately +34 VDC. During periods when the motor is stopped for longer than 15 ms, VPRGM appears as an open circuit and allows current ta flow through R18 to OV. This change in the divider network forces VMOT to regulate at approximately 1/3 of the running potential, thereby reducing motor dissipation during periods of inactivity.

### 4.3 RPM 612X PUNCH MECHANISM

The operation and maintenance of the RPM612X Punch Mechanism is described in a sepa rate manual. The RPM 612X consists of punch head, punch pin drive linkage, solenoids, stepper motor, tape guide and pathways. The three windings of the stepper motor control the movement of the tape and their energizing sequence determines the direction of move ment. See the description of the punch control logic as described in Section 4.2.1.1 for the Perforator Logic Card. The solenoids are operated from Q8-Q25 along with suppres- sion diods CR5 and CRI3 all of which are mounted on the Perforator Driver Card. Zener diode CR14 is used to speed the suppression process. Each solenoid is fused with a 2A, 250V fuse. These fuses are mounted on the Perforator Driver Card.

### 4.4 LIGHT SOURCE

A filament type lamp rated at 5.0 VDC is used as the light source. It is operated at approximately 15% below rated voltage to provide a long life expectancy. The lamp is mounted in a sleeve at the rear of the front panel. A lens contained in the lamp focuses the light to the fiber optics system which, in turn, conducts the light to the photocells.

[Figure, page 67]

## SECTION. V-

## MAINTENANCE

### 5.1 GENERAL

The REMEX tape perforator/reader systems are designed to keep maintenance asa simple and infrequent as possible. Table 5-1 lists the maintenance equipment required for the various procedures. To prolong the life of the equipment and minimize downtime, certain checks and preventive procedures are set up in Section 5.2 and5.3 and Table 5-2 with suggested schedules. Section 5.4 outlines possible malfunctions along with probable cause and remedies. The remaining sections describe the required adjustment procedures. Replacement procedures are given in Section 6.

### Table 5-1. Maintenance Equipment Required

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>REMEX Part Number 111041<br />
Extended Board,<br />
Extractor Tool ( for pin removal on Amp<br />
plastic<br />
connectors) Amp 45447-1,<br />
REMEX P/N 716056113</th>
<th>I<br />
]</th>
</tr>
&#10;<tr>
<td>* Flexible Feeler Gauge, 0.010 to 0.011 inch or<br />
three pieces of 3.7 mil mylar tape stapled together.<br />
Plastic shim stock is available from the Artus Corp.</td>
<td>]</td>
</tr>
<tr>
<td>N.J. 07631<br />
Englewood,<br />
10 Hz to 10 MHz, SV input<br />
* Frequency Counter,<br />
Miller-Stephenson MS~200 Magnetic Tape Head<br />
Cleaner (REMEX Part Number 716004-150)<br />
_</td>
<td>]<br />
T</td>
</tr>
<tr>
<td>10 Hz to }MHz, up to +5V amp-<br />
* Pulse Generator,<br />
| ps to 100 ms width<br />
litude,<br />
SAE-10<br />
* Oil, non-detergent,</td>
<td>I</td>
</tr>
<tr>
<td>DC to 10 MHz, single sweep<br />
* Oscilloscope,<br />
Spring Seale,<br />
| lb.</td>
<td></td>
</tr>
<tr>
<td>Digital, 0-0.1 ma, 0-100 m V de,<br />
* Voltmeter,<br />
0-100V de, I00K impedance or greater</td>
<td>td oes</td>
</tr>
</tbody>
</table>

<sup>\*</sup> Not available from REMEX

### AS ied BEd tan el E Tae a enna aN Jae PREVENTIVE MAINTENANCE, PERFORATOR SECTION

Preventive maintenance, which includes inspection, cleaning and lubrication, should be done as described in Sections 5.2.1 through 5.2.3 in order to maintain peak per formance. In addition, in order that the warranty remain in effect, the unit must be maintained in accordance with instructions outlined below (see Section 1.3 and page iii).

A preventive maintenance schedule and log are presented in Table 5-2 which indicates the item, frequency of action, and references the maintenance paragraph. For customer convenience the table is arranged so that a log can be kept of when each maintenance procedure was performed. Periodic service is determined by the number of rolls of tape punched (1000 ft. rolls). See Section 5.3 for preventive maintenance of the reader section.

The frequency of service as listed in Table 5-2 has been adopted for clean environmental conditions and usage. These intervals, however, may vary from one installation to another. The punching of oiled paper tapes may increase the frequency of service. See the note in Section 5.2.1.

Table 5-2 gives the Preventive Maintenance Schedule for only the tape supply and take-up portion of the perforator system. Preventive maintenance and adjustment rocedures for the RPM 6120 Punch are given in REMEX Technical ates for the RPM 6120 Punch and must also be followed.

### Ou 100 ROLL SERVICE

Preventive maintenance after every one hundred (100) rolls of tape consists of dust removal from the punch, a functional check and lubrication when used with certain types of tape. See the REMEX RPM 6120 Technical Manual for the details of the 100 roll service for the punch mechanism.

When punching oiled paper tapes, more frequent dust removal is necessary since the dust and oil mixture will tend to adhere to the punch parts and may affect regis~ tration.

### BMOn FunchienahChes

The following items should be checked for the proper operation after every 100 rolls. of tape:

- a\. Check each of the front panel control switches to see that they perform the functions outlined in Table 3-2.
- b\. Check each data line to verify that the appropriate track is punched when the data input line is in the true condition as described in Section 3.3.3.
- c\. Verify the proper operation of Asynchronous Reverse Operation as described in Section 3.3.4.
- d\. Verify the presence of the Punch Ready and (Punch Systems Ready)\* outputs at JI, pins 12 and 13, as described in Table 3-1.
- e\. Check for proper hole registration as shown in Figure 1-6.

### Ms 700 ROLL SERVICE

Preventive maintenance after every 700 rolls of tape consists of those items outlined in Section 5.2.1 and those items called out after 700 rolls in the REMEX Technical Manual for the RPM 6120 Punch Manual. In addition, a check of those items listed in Section 5.2.2.1 through 5.2.2.5 is required. =

### Ss 2e2al Bearing Checks (RAB, RAR Units Only)

The bearings in the following areas should be checked and replaced if required:

- a Supply Platter
- b\. Tape Low Sensor Arm
- c\. Tape Guide Rollers
- d Supply Tension Arm

### ep anf ays Control Logie

Check the adjustments on the control logic circuitry as described in Section 5.5.2. Line voltage should be set a nominal value for the voltage being used, not the + 10% tolerance levels.

### 5826265 Power Supply Voltages

Measure and record all voltages listed in Table 5-3 with a voltmeter. All test points are located on the Power Supply Card. A change in voltage may be indicative of.a gradual component failure. Before taking any measurements, allow a short period of time for warm up after turning on power. The +28V measurement should be made while. punching all holes. The section describing each voltage adjustment is listed in the Table. All voltages given are with AC at nominal value for the voltage being used; not the + 10% tolerance levels. 35107

[Figure, page 71]

Care should be taken not to short the probe to the chassis when measuring the test points on the power supply card.

Table 5-3. Power Supply Voltage Measurements on Power Supply Card

### oy ey ae) Supply Deck Checks (RAB and RAR Units Only)

Sections 5.2.2.4.1 through 5.2.2.4.4 describe the areas of the supply deck which should be checked after every 700 rolls of tape.

### Dates \| Tape Tension Arm

Measure the force on the supply take-up arm at the center of its travel area. The force on the arm should be between {1/2 and 2-1/2 ounces when measured at the tape roller. Measure the force required to lift the arm off the bumper nearest the front panel. This force at the tape roller should be between 0.75 and 1.25 ounces when the arm is 1/8" away from the bumper. If either force is not as described, replace the arm spring.

### 5.2.2.4.2 Tape Low Switch Actuation

Measure the distance from inside edge of the tape low sensing arm to the hub at the point when the PERF STATUS lamp lights (S8 actuated). This distance should be 5/16" +1/32". If this is not the case, perform Section 5.5.5.1.

### Lee) ae \| Supply Switch S6

Rotate the tape arm clockwise toward the rear bumper. S6 should deactuate when rear edge of the arm is 0.20" +0.02" from the rear bumper (tight tape position). If the switch does not operate as described, perform Section 5.5.5.2.

112670-0528B 5-5

### 5.2.2.4.4 Supply Error Switch, S7

Rotate the tape arm clockwise toward the rear bumper. \$7 should actuate when the arm is 0.40" +0.02" from the stop. If the switch does not operate asdescribed, perform Section as Jao: \<-

### 5.3 PREVENTIVE MAINTENANCE, READER SECTION

Preventive maintenance, which includes cleaning, should be checked periodically in order to maintain peak performance. In addition, in order that the warranty remain in effect, the unit must be maintained in accordance with the instructions outlined below (see Section 1.3 and page iii). A preventive maintenance schedule and log are pre sented in Table 5-4 which indicates the item, frequency of action and references the maintenance paragraph in this section. For customer convenience, the table is arranged so that a log can be kept of when each maintenance procedure was performed. Also refer to Section 3.6, Operational Maintenance.

The frequency of cleaning as listed in Table 5-4 has been adopted for clean environmental conditions and usage. These times, however, may vary greatly from one installation to another. For example, a reader used in a machine shop to program numerical controls may require maintenance procedures considerably more frequently.

### Dap: \| CLEANING

In all cleaning procedures, avoid using cleaning methods and materials other than those recommended in this manual. Certain cleaning compounds will damage parts of the reader, especially in the readout assembly area. REMEX primarily recommends the use of Miller-Stephenson MS-200 Magnetic Tape Head Cleaner (REMEX Part No. 716004-150) for most areas requiring cleaning. However, due to the degreasing nature of the cleaner, it should not be used in areas where the spray may come in contact with bearings or other oiled parts. This cleaner may be obtained from REMEX or directly from Miller-Stephenson Chemical Company at one of the following locations.

<sup>1001</sup> East First Street 1350 West Fullerton Avenue Los Angeles, California Chicago, Illinois 60614 <sup>90012</sup>

Route 7 Danbury, Connecticut 06810

To use the cleaner, hold the spray can 4 to 6 inches from the area to be cleaned and allow spray to flush the dirt off. If a heavy buildup is present, loosen with the spray mist and scrub with a cotton swab. A 6\<inch pin\<point, spray nozzle extension is available for hard-to-reach areas or for delicate applications. Avoid spraying on lubricated surfaces or parts.

If the Miller-Stephenson cleaner is not available, a small amount of isopropyl! alcohol applied to a clean, lint-free cloth or cotton swab may also be used. However, it should be used carefully and sparingly since damage to the photocell and the finish on the plastic covers may result. Use only clear, unadulterated isopropy! alcohol. Do not use ethyl alcohol or denatured alcohol as the denaturing agents vary and may damage reader.

## CAUTION

lt is important that, whether the MS-200 cleaner or the isopropy! alcohol is used, only the amount required to clean the surfaces be applied. Never saturate or drench the greas to be cleaned, Never apply these materials to. the lamp assembly.

### Sadr bel. Read head Assembly Cleaning

The top surface of the read head assembly should be cleaned every two weeks (for most installations having clean environments; dirtier environments which contain dust, oi! and sprays, such as machining areas, may require cleaning as much as every eight hours). Cleaning is extremely important because any dirt or foreign material in this area can create errors in readout. Use the bristle brush supplied or the cleaning materials and \| methods described in Section 5.3.1 and clean the surfaces of the read head assembly and the upper tape guide assembly. Care should be exercised so that no residue remains from the recommended cleaning materials when the cleaning operation is completed.

### 5.3.1.2 Sprocket Cleaning

The sprocket wheel should be checked for cleanliness every two weeks. Depending upon tape conditions, accumulations may build up on the sprocket and be transferred to the sprocket holes in the tape which may cause readout errors. Use the recommended cleaning materials described in the caution in Section 5.3.1. Care should be taken so that the alignment of the sprocket wheel is not disturbed. If the sprocket wheel requires adjustment, refer to Section 5.7.

### Sey Bal PRK Tape Inspection

Repeated handling and usage of the tape leads to a build up of grease, oil and dirt on the tape. When the build up becomes excessive, this material will become lodged in the tape transport areas and could cause tape reading errors. To prevent this, the tape should be thoroughly inspected every two weeks and repunched if required.

### Baila 4 General Cleaning

The entire reader should be cleaned every year. Use the following procedure:

Using the bristle supplied with the unit and/or low pressure compressed air, remove all dust and dirt, paying particular attention to all moving parts. Use the recommended materials described in the caution in Section 5.3.1 to remove any grease or other accumulations. When cleaning, use care not to damage components on the circuit board.

### aR 2 LUBRICATION

All points of rotation on the system have permanently lubricated bearings and should not require lubrication for the life of the part. The mechanism requires lubrication as described in the manual for that unit.

### 5.4 TROUBLE-SHOOTING

Trouble-shooting is presented in the form of a chart, Table 5-5, which should be consulted whenever the performance of the system is unsatisfactory. The chart is divided into three columns: Indication — the way in which the malfunction became evident, Probable Cause the possible reason or reasons for the malfunction, and Remedy — the manner in which the malfunction may be corrected.

When operating the unit either in the rack or on a test bench, make sure it is elevated sufficiently such that the intake air flow through the fan at the bottom of the unit is not restricted. Damage to the unit, especially the punch, will result if sufficient cooling by the fan 'is impeded. Note also that the fan is attached to the power supply assembly. Thus, when the power supply is removed the source of cooling for the punch mechanism is also removed. \|

### a2 ADJUSTMENTS, PERFORATOR SECTION

### acon GENERAL

Proper operation depends upon making and maintaining accurate adjustments. Although all adjustments are made at the factory, the following adjustments should be checked periodically (refer to Section 5.2 and Table 5-2) and should be performed when the perforator performance is unsatisfactory or when certain assemblies are replaced. Adjustments of the punch are covered in the REMEX Technical Manual for the RPM6120.:

5-8 , 112670-052A

—\_— ~—

\| '5-6. \*SeeNot page on

HYD Burjooys \*¢-G 9qQD)

€ (panusyuos) py Buyyooys eyqnosy = \*¢-G 9/9?)

112670=-052A 5-11

Ji0Yy7) Bui joous ajqnody = "C-¢ a1qb\]

(penusjuo\>) pDYy\> Buyyooys eyqno4y °G-G 8/90\]

jsDY\> Bulyooysayqnosy C-

### eos 2 PERFORATOR LOGIC TIMING ADJUSTMENTS

The following single-shot adjustments on the Perforator Logic card control the punching cycle and are required any time the Perforator Logic card or punch is replaced. This procedure is to be performed with a nominal line voltage of 115 VAC or that voltage on which the transformer is set to run; not the 10% high or low tolerance. See Figure 5-1 for location of potentiometers and test points. Figure 4-3 shows the timing relationship of these signals.

- a\. Install a roll of tape (RAR, RAB units) or a box of fan folded tape (RAF units) of the type to be used and thread it through the system. See Section 3.3.1.
- Perform Section 5.5.3. It is important that the +5V Power Supply: be adjusted before finishing this procedure.
- Place the FEED/DELETE switch in the DELETE position. The remaining steps are to be performed with a nominal line voltage of 115 VAC (or that voltage on which the transformer is set to run; not the 10% high or low tolerance). The remaining procedure is performed while punch ing a delete (all hole pattern).
- Observe the positive pulse at TP\] and adjust R18 for pulse width of 4.1\] +Q -0.1 msec. Ground can be picked up at J\], pins 18, 23 or 25.
- Place the scope probe at TP6 and adjust R21 for pulse width of 4.1 +0 -0.1 msec.
- Measure the solenoid de voltage from TP4 to TP1 on the Power Supply Card.
- Place the scope probe atTP2 on the Perforator Logic Card and adjust R17 for a positive pulse as given in Table 5-6 depending upon the solenoid de voltage measured in step f.
- Place the scope probe at TP4 and adjust R20 for a positive going pulse of 1.0 +0.2 ms.
- Place the scope probe at TP5 and adjust R19 for a positive going pulse otar-0: 20, 2ums.
- Continue punching approximately 50 feet with all holes after steps d through h have been performed. Check punching performance at line voltages of 105 VAC and 125 VAC. Be sure holes are cleanly punched without ragged edges or elongation and that complete penetration is occurring. Repeat for each data channel punching alone at 10 cps and 120 cps.

Table 5-6. Solenoid D.C. Voltage vs Single-Shot Pulse Width

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Voltage<br />
Solenoid</th>
<th>One Shot Time, ms<br />
+0.00<br />
- 0.05</th>
<th>Solenoid<br />
Voltage</th>
<th>+0.00<br />
One Shot Time, ms<br />
-<br />
.05</th>
</tr>
&#10;<tr>
<td>24<br />
:<br />
25<br />
26</td>
<td>2.00<br />
1.90<br />
1.80</td>
<td>a7<br />
28</td>
<td>lave<br />
1.67</td>
</tr>
</tbody>
</table>

3-16 112670-052D

[Figure, page 84]

Figure 5-1. Location of Circuit Card Potentiometers and Test Points ©

### 515.3) am \$5V"POWER SUPPLY

The following procedure describes the adjustment of the +5V power supply:

- a\. Place the POWER switch into the ON position.
- 'b. Place a digital voltmeter across TP6 and TP! on the Power Supply card.
- c\. Adjust R7 until the-meter reads +5.2 + 0.05 VDC. Note: Circuit cards have noise filters that result in +5.0 VDC in circuits.
- d\. Remove the meter leads.
- e\. If the Power Supply card is ever replaced, the logic +5V must be adjusted prior to installing the other cards.

### 5.5.4 SUPPLY DECK ADJUSTMENTS (RAR and RAB UNITS ONLY)

The following adjustments are required to insure proper mechanical operation of the supply deck.

### Onell Tape Low Switch Actuator (RAR and RAB Units Only)

The adjustment of the tape low switch S8 actuator is performed as follows: All items in parenthesis refer to the items in Figure 5-2.

- a\. Remove all power from the system by disconnecting P1, P2 and the power cord.
- Remove any tape from the deck assembly.
- Place an ohmmeter across the NO and C contacts of switch S8.
- Move the low tape arm in toward the hub and note the distance at which the switch actuates (meter read zero ohms). This distance should be 5/16" + 1/32" from the hub.
- If it is not, loosen nut (A) and rotate screw (B) until S8 actuates at the distance specified in step d.
- Remove the ohmmeter.

5.5.4.2 Supply Servo Switch S6 and Supply Error Switch S7 Adjustment (RAR and RAB Units Only)

The following procedure describes the adjustment of the servo supply switch, \$6, and the supply error switch \$7. \|

- a\. Remove all power and control signals from the system by disconnecting Pl, P2 and the power cord.
- Remove any tape from the deck assembly.
- Remove the set screw which holds the supply platter to the shaft. Remove the supply platter. Be careful not to lose the ball bearing in the shaft hole in the platter.
- Attach an ohmmeter across the NO and C contacts of \$6. The ohmmeter should read infinite ohms (switch deactuated) with the arm in its extreme counterclockwise position.
- Rotate the arm clockwise toward its extreme bumper stop. \$6 should actuate (ohmmeter reads zero ohms) when the édge of the arm nearest the bumper is between 1.62 and 1.00 inch from the bumper. Continue rotating the arm clockwise toward the extreme bumper. \$6 should de- actuate when the edge of the arm nearest the bumper is 0.30 +0.05 inch from the bumper. If either or both of these conditions do not exist, loosen the screws which hold \$6 and adjust \$6 until these conditions are present.
- Attach the ohmmeter across the C and NO contacts of S7. The ohmmeter should read infinite ohms (switch deactuated) with the arm in its extreme counterclockwise position.

[Figure, page 86]

Figure 5-2. Supply Deck Adjustments

- g\. Rotate the arm clockwise toward its extreme bumper stop. S7 should actuate (ohmmeter reads zero ohms) when the edge of the arm nearest the bumper is 0.40 +0.05 inch from the bumper. Rotate the arm coun terclockwise to its extreme bumper position. S7 should actuate when the edge of the arm nearest the bumper is 1/8 + 1/32 inch from the bumper. If either or both of these conditions do not exist, loosen the screws which hold S7 and adjust S7 until these conditions exist.
- h\. Replace the supply platter. It may be necessary to slightly push the drive roller away from the platter area to reinstall the platter.
- i\. Perform the reverse of step a.

### 5.6 READER LAMP VOLTAGE ADJUSTMENT

The voltage setting of the reader lamp is a function of the cell outputs and must be made as described in Section 5.7, steps w and x.

### Jas READER ALIGNMENT

Proper operation depends upon making and maintaining accurate adjustments. Although all adjustments are made at the factory, the following adjustments should be checked periodically (refer to Table 5-4) and should be performed only when the tape reader performance is unsatisfactory or when any of the following items is replaced: distributor, read head assembly, upper tape guide assembly, mechanism assembly, sprocket, step motor or gt card. Letter designations in parenthesis refer to items called out in Figure 7-1.

Improper adjustment of this procedure will result in one or both of the following problems: (1) Reading errors, especially in computer applications and (2) Restriction of the tape tolerances capable of being read, i.e., either long or short tolerance tapes, not the +0.025 inch in either direction as specified in Section 3.7.

This is a factory set adjustment and should not require readjustment unless one of the aforementioned components has been replaced or the reader performance is unsatisfactory.

- a\. Remove all power and control signals by disconnecting PI, P2 and the power cord plug.
- b\. Remove the Upper Cover Assembly (1) by loosening the two 6-32 binder head screws (A), flat and lock washers at the rear of the reader panel.

Remove the Reader Panel Assembly from the Front Panel Assembly:.. Leave the cables attached tothe unit. See Section 6.13. The Reader Panel Assembly should be moved out far enough to allow access the various items at the rear.

The procedure outlined in steps d through k should not be performed unless the read head assembly, mechanism assembly, sprocket or step motor has been replaced or the reader performance is unsatisfactory. Prior to adjustment, steps d, f, g and h should be checked and corrective steps e and/or i, j, k and \| performed only if necessary.

- Remove the Upper Tape Guide. Check the clearance between the read head housing tape riding surface and the sprocket perimeter high point by placing the end of a small steel rule on the surface and rock the sprocket in both directions. See Figures 5-3 and 5-4. Observe that the perimeter high point clears the steel rule by a few thousandths of an inch. The sprocket teeth must have maximum tape penetration with no interference when driving tape. If the sprocket is not positioned as described perform step e.
- If the conditions of step d do not exist, loosen two screws (D) which hold the motor\*heat sink to the panel. Adjust the height of the motor so that the conditions in step d exist. Tighten screws (D). On some units it may also be necessary to loosen the four 8-32 socket head screws (B) at the rear of the panel which hold the Mechanism Assembly to the Front Panel and move the Mechanism Assembly to achieve the required setting. 'This should only be attempted if the eaten cannot be made with the motor only. Tighten screws (B) if required. Check the conditions in step d again and perform step e as required.

If the motor has been running for a period of time, it or the heat sink may be too hot to touch comfortably. Allow sufficient time for the motor and heat sink to cool before any adjustment or use a cloth or pair of gloves.

[Figure, page 89]

MMC 353B

Figure 5-3. Sprocket Relation to the Tape Riding Surface.

[Figure, page 89]

Figure 5-4. Setting of the Sprocket in Relation to Tape Riding Surface.

Insert a loop of tape known to have been punched to within +0.0025 inch in a 5-inch span (0.05% error).

Since repeatability of the feed hole placement in either direction is essential, a tape whose accumulated error in a 5-inch span is consider ably better than +0.025 inches (as specified in Section 3.6) must be used in this procedure. Remex specifies a tape known to be punched to within 0.0025 inch in a 5-inch span (0.05% tolerance). Note that most Remex punches are specified at +0.025 and therefore these tapes should not be used for this adjustment unless the tape has been checked on a registration gauge and found to be within +0.0025 inch.

- Loosen nut (T) which holds the fiber optics light source to the reader panel and rotate the light source away from the light tunnels.
- With the rear edge of the tape parallel to the front panel, align the holes over the light columns in the readout assembly so that they are concentric. See Figure 5-5. The tape must remain parallel to the front panel so that no skew is present. With the tape in this position, the sprocket teeth should be centered in the sprocket holes in the tape. Skewing is indicated by tracks 1 and 8 not being concentric.
- If the conditions of step h do not exist, loosen the two set screws (J) which hold the sprocket to the motor shaft move the sprocket in or out on the shaft until the teeth are centered in the feed holes and the tape holes remain concentric with the light tunnels. Tighten screws (J). Recheck the adjustment and readjust as required.
- Connect the power plug and place the POWER switch into the ON position. The motor should be energized.
- Loosen the single screw (S) which holds the motor to the heat \_ sink (some earlier models may have two sets screws).
- Rotate the motor so that the holes in the tape are concentric with the light columns in the read head and the sprocket teeth are centered in the feed holes. Tighten the set screws. Recheck the adjustment and readjust as required.
- Remove the 0.05% tape.
- Place the POWER switch in the OFF position.
- Make sure jack screw (E) is not protruding below the surface of the Upper Tape Guide.
- Insert three layers of 0.0037 mylar tape (approximately 0.011 inch) stapled together at one end or a piece of 0.010 plastic shim stock (see Table 5-1) between the Upper Tape Guide and the Read head Assembly.

[Figure, page 91]

Figure 5-5. Alignment of the Sprocket with the Light Columns.

[Figure, page 91]

Figure 5-6. Adjustment of the Upper Tape Guide.

- q\. Referring to Figure 5-6 use screws (H) and (N) to adjust the Upper Tape Guide so that there is maximum contact, firm pressure on the 'tape, and parallelism from A to B. Use screw (H) for lateral movement and screw (N) for rotational movement. From points B to C, the Upper Tape Guide will not show this parallelism.
- r\. Remove the three layers of tape.
- s\. Insert two layers of tape between points A and B only or a strip of 0.0075 shim stock.
- t\. Screw down jack screw (E) which will raise the Upper Tape Guide slightly. Adjust screw (E) until there is free movement of two layers of tape or shim stock between points A and B. This should provide a gap of between 0.009 and 0.011 inch.
- u\. Remove the two layers of tape or shim stock.
- v\. Connect Pll coming from the Read head Assembly to a test circuit as shown in Figure 5-7. Connect a digital voltmeter in parallel with a IK resistor. Place the POWER switch in its ON position.
- w\. Place a digital voltmeter across TP7 and TP1 on the Power Supply card and adjust R5 until the meter reads +4.3 Vde. This is only a preliminary step. The final lamp voltage is set in step x.
- x\. The nut (T) holding the fiber optic light source to the front panel should already be loose (step g). Rotate the fiber optic light source until the current through the IK resistor is between 100 and 110 microamps for the sprocket cell. If the current is excessive reduce the lamp voltage. If the current is below the minimum requirements, loosen nut (U) which locks the lamp in the sleeve and screw the lamp in or out to obtain the required current. Tighten nut (U). If the current is still below the minimum requirement, increase the lamp voltage slightly to obtain the required current. Do not increase the lamp voltage above +4.7 Vdc. When the required current is obtained for the sprocket, the minimum current for each of the data cells should i 80 microamps. The maximum output from any data cell should be 160 microamps so that tapes with the highest permitted transmissivity can be.read without error.
- y\. Place the POWER switch in the OFF position and reconnect P11.
- z\. Place the POWER switch in the ON position and insert the 0.05% described in step f.
- aa. Drive tape in either direction using the direction switch or the external drive lines in continuous drive mode. Continuous drive is recommended rather than step mode operation since the tape speed must be above 60 cps.
- bb. Place a digital voltmeter across TP8 (VMOT) and TP! (OV) on the Power Supply Card and adjust R15 for +34 Vde at TP8. This is a preliminary step. The final voltage is set in step ff.

112670-052B 5=25

- Connect a pulse counter to TP2 (Data Ready) and TP4 (OV) on the Reader Card.
- dd. Measure the drive left speed using a DL\* signal tied to OV at J2=17. Repeat using a DR\* signal tied to OV at J2-16. If the lowest speed is more than 5% slower than the highest speed, loosen screw (S) which holds the motor to the heat sink. Rotate the motor slightly so that the difference in drive left and drive right speeds is less than 5%. Tighten screw (S). Repeat step dd as required. When rotating the motor, make sure it is kept tight to the panel so that the adjustment in step i not disturbed. If steps i and \| have been performed correctly only a slight adjustment of the motor should be necessary to obtain the 5% difference in speeds.

The importance of steps cc and dd is not a specific interest in matching speeds, but rather that balancing speeds insures proper placement of the feed hole (via the sprocket) in relation to its aperture in the read head. The 0.05% tape used virtually assures that there are no feed hole placement errors which are attributable to tape registration errors, but only to the position of the sprocket in relation to the feed hole aperture in the read head. Thus measuring and balancing the slew speed is only an accurate, electronic method of assuring that this relationship exists. When the speeds in the two directions are properly balanced, feed hole placement error will be minimal and independent of the direction of the tape, thereby increasing tape read ability to a maximum.

[Figure, page 93]

## MMC 354

Figure 5-7. Photocell Output Test Circuit.

- ee. Connect a pulse generator to the DR\* input, J2-16. Set 'the pulse generator for 300 pps.
- ff. Connect an oscilloscope to the sprocket cell output at TP3 on the Reader Card and observe the jitter at the -0.3 Vdc level (do not be concerned about the jitter at the +0.6 Vde level nor the time jitter in the leading or trailing edges of 'the waveform). Minimize the jitter by loosening the two set screws (R) which hold the collar to the motor shaft and move the collar in or out as required to obtain the least amount of jitter. See Figure 5-8. Cycle the reader between 20 and 330 characters/sec and adjust for minimum jitter. It "may also be necessary to reduce the VMOT voltage set in: step bb in addition to moving the collar. VMOT shou Id not, however, be adjusted lower than +30 Vde nor higher fhan +34 Vdc. Repeat steps ee and ff as required.
- gg: Repeat steps ee and ff for the DL\* input, J2-17.
- hh. Remove the tape loop, pulse generator, oscilloscope and counter and perform the reverse of steps b and then a.

[Figure, page 95]

Two Examples of Misadjustment

[Figure, page 95]

MMC 2044

Upper Tape Guide and VMOT Properly Adjusted

Figure 5-8. Sprocket Cell Output Adjustment for Minimum Jitter.

### oS TAPE SPLICING

If tape breakage occurs, this break may result in damage to one, two, or possibly three characters. When splicing tape for this reader, great care should be used to ensure that the proper sprocket hole spacing be preserved. A lap splice should not be used; use only a but type splice. To repair the tape without loss of characters, the process shown in Figure 5-9 is recommended and is accomplished as follows:

- a\. Bring the tape ends together as shown in Figure 5-9A.
- b\. Make a sketch of character(s) at the break (A-B-C) and five additional characters to the left (5-4-3-2-1) and five to the right (1-2-3-4-5) of the broken character(s) (A-B-C).
- c\. Place the left end of the broken tape over a section of blank tape containing only feed holes so that at least eight or ten feed holes in each tape are aligned with one another as shown in Figure 5-98. Cut the tapes at the third undamaged character to the left of damaged characters(A-B-C). Use care to insure that feed holes are aligned and make cut through the center of the holes in the third undamaged character. Characters 5,.4, and half of 3 should remain on the broken tape.
- d." Place the right end of the broken tape over the section of blank tape so that at least eight or ten feed holes are aligned with one another. Feed holes for one-half of 3, 2, and \| on the blank tape cut in step c should be visible to the left of the broken tape end as shown in Figure 5-9C. Cut the tapes at the third undamaged character to the right of the damaged character. Be sure that feed holes are aligned and make the cut through the center of the holes in the third undamaged character.

## NOTE

One half of character 3 and characters 4 and 5 should remain in the broken tape.

- e\. Place tape ends and new section on a flat surface with feed holes forward as shown in Figure Figure 5-9D (tape is bottom side up). Using Silver Scotch® tape, No. 852, splice the new section and the old tape ends as shown. That portion of tape that secures the old tape ends must cover the first two and a half characters (one-half of 3, 4, and 5) on the old tape ends. The edges of the tape should be between characters as shown. Use of 1/2 inch wide splicing tape is recommended. as shown in Figure 5-9D.
- f\. Repunch the characters recorded in step d.

Ea istered Trademark of 3M Company.

[Figure, page 97]

Figure 5-9. Tape Splicing Procedure

MMC 120A

## SECTION VI — PARTS REPLACEMENT

### 6.1 GENERAL

REMEX maintains service facilities at its manufacturing location and at service centers in \_ major population areas for repair or replacement of components for their products. It is re commended that one of these centers be contacted for assistance in case of equipment malfunction. For the locations of service facilities in any area, contact REMEX at the address or telephone listed on the title page of the manual. Please direct inquiries to the attention of the Service Department.

When any part of the system requires replacement or disassembly, the procedures outlined below should be followed aieelet The warnings and cautions are included to protect personnel and equipment. Notes are included to assist pérsons unfamiliar with the equip= ment. Before attempting any procedure, all instructions for that disassembly should be read and understood.

Quantities of replaceable items suggested as spares are listed in Section 7. All system components are identified in Section VII of this manual, along with illustrations showing part location. This information may be used to locate parts below unit level if replace ment is required. Always reference the complete model number and serial number when making inquiries.

[Figure, page 98]

Potentially dangerous line voltage is applied to components within this equipment. If adjustments must be performed with power applied, these points must be located and avoided. High voltage can be accidentally contacted at TBI and 182, at the OFF-ON switeh/wiring connections, and on the circuit cards (rear of the unit).

### 6.2 PUNCH REMOVAL

The following procedure should be used when removing the punch.

- a\. Remove all power and control signals from the unit by disconnecting PI/J1, P2/J2 (on RAB, RAR and RAF units only) and the power cord.
- b\. Disconnect P14/J14. Remove the chad box:
- ¢. Loosen the two screws (items A, Figure 7-8) which holds the punch to its support bracket.
- d\. Loosen and remove the two screws (items B, Figure 7-8) which hold the punch mounting bracket to the punch shock mounts.

<!-- -->

- The punch is now free and can be removed from the system.
- Replacement is the reverse of steps e, d, ¢, and then b.
- Perform Section 5.5.2.

### 6.3 FRONT PANEL-CHASSIS SEPARATION

The following procedure should be used when separating the front panel from the chassis.

- a\. Remove all power and control signals from the unit by disconnecting P1/J1, P2/J2 (RAR, RAB and RAF units only) and the power cord.
- b\. Remove the two screws which hold each handle to the chassis. Use care not to lose the attached spacers.
- From the rear of the front panel remove the four nuts which hold the front panel to the chassis.
- Carefully lower the front panel down and away from the chassis and allow room to perform step e.
- Disconnect P8/J8 (green). On RAR, RAB and RAF units, also disconnect P7/J7 (yellow), P10/J10 (orange) and P11/J11 (red).
- Slide the quick disconnect wires off 51 at terminals 2 (white wire), 3 (black) and 4 (red). Note terminals for proper replacement.
- The front panel is now free from the chassis.
- Reassembly is the reverse of steps g, f, e, d, ¢, b, and thena.

### 6.4 POWER SUPPLY ASSEMBLY REMOVAL

The following procedure should be used when separating the power supply assembly from the chassis.

- Remove all power and control signals from the unit by disconnecting PI/J1, P2/J2 and the power cord.
- Remove the four screws at the rear which hold the power supply to the chassis.
- Slide the power supply out sufficiently far to be able to disconnect P15/J15 (red, white and black wires coming from \$1).
- Disconnect P16/J16 (white) and P109/J109 (red) on the power supply card. .
- The chassis and power supply with the fan attached are now free.

Never operate the punch without the fan in place to provide airflow. Permanent damage to the punch could result.

f\. Replacement is the reverse of steps e, d, c, b and then a.

### 6.5 CARD REMOVAL

The following precautions should be used when replacing or removing the printed circuit cards.

- a\. Remove all power and control signals by disconnecting P1, P2 (on RAB, RAR and RAF units only), and the power cord.
- b\. Never force a card into its connector. The cards pull out and push in firmly, but excessive force should never be required.
- If the Perforator Logic Card is replaced, perform Section 5.5.2.
- d\. If the Power Supply card is replaced, perform Sections 5.5.3, 5.6, and steps t and u of.Section 5.7.
- e\. If the Reader card is replaced, perform Section 5.7.

### 6.6 READER UPPER COVER ASSEMBLY

The Upper Cover Assembly is held to the front panel by two 6-32 round head screws (Item A, Figure 7-1). It should be replaced as a complete assembly.

### = Pay READ HEAD MECHANISM DISASSEMBLY

This. procedure is required when replacing the Upper Tape Guide Assembly, the Read head Assembly (consisting of the Read head Housing, Photocell Assembly and Light Columns), or the Mechanism Assembly (consisting of the Door Mechanism Assembly, Tape Guide Cam, . Tape Guide Actuator, Slide and pring). For ease of assembly, it is recommended that the Read head Assembly (part number 113168=1) and Mechanism Assembly (part number 1131701) be replaced as a complete assembly. However, Figure 7-2 is provided for those desiring to order the subassemblies that comprise the Mechanism Assembly. Figure 7-1 should be folded out from Section 7 to follow during this procedure. The following procedure is recommended when replacing any of the above mentioned items:

- a\. Remove all power and control signals by disconnecting P1/J1, P2/J2, and the power cord.
- b\. Remove the Upper Cover Assembly by performing Section 6.6.
- Disconnect P10/J10 and PII/J11.
- d\. Loosen the four 8-32 socket head screws (Item B, Figure 7-1) which holds the Mechanism Assembly to the Front Panel at the rear of the front panel. The entire Read head Mechanism Assembly consisting of the Tape Guide Assembly, the Read head Assembly, and the Mechanism Assembly is now free to be removed from the panel.

<!-- -->

- e\. Remove the two 4-40 binder head screws (Item H, Figure 7-1) which hold the Tape Guide Assembly to the Mechanism Assembly. If no further disassembly is required, install the new Upper Tape Guide Assembly and perform the reverse of steps f through c. Perform Section 8.7
- f\. From the underside of the Mechanism Assembly remove the two 4-40 round head screws (Item \|, Figure 7-1) which hold the Read head Assembly to the Mechanism Assembly. The Read head Assembly and the Mechanism Assembly are now separated and can be replaced as individual assemblies. It is not recommended that Mechanism Assembly be disassembled beyond this level.
- g\. Reassembly is the reverse of steps f, e, d, and thenc.
- h\. Perform Section 5.7.

## S83 LAMP REPLACEMENT

The following procedure should be followed when replacing the Lamp:

- -a. Remove all power and control signals by disconnecting P1/J1, P2/J2, . and the power cord.
- Remove the two quick connect terminals at the rear of the lamp.
- Unserew the lamp from the sleeve.
- Replacement is the reverse of steps ¢, b and then a. wT oon Perform Section 5.7, steps v, w and x.
- 

### 6.9 MOTOR AND/OR SPROCKET REPLACEMENT

The following procedure should be followed when replacing the motor and/or sprocket:

- a\. Separate the Reader Pane! Assembly from the unit. See Section 6.13.
- b\. Remove the Read head Mechanism Assembly by performing Section 6.7, steps a through e.
- c\. loosen the two set screws (Item J, Figure 7-1) which hold the sprocket to the motor shaft. If only the sprocket needs replacing proceed to step g.
- d\. Loosen the two set screws (Item G, Figure 7-1) which hold the motor'to . the heat sink and back the motor out. On some models the two set screws have been replaced with single screw S.
- e\. Install the new motor by performing the reverse of step d. The motor 3 should be up flush against the panel. Tighten set screws G of screw S.
- f\. Install the sprocket wheel sc that: (1) the distance of the back side of the sprocket to the front panel is 0.862 + .003 inch (see Figure 7-1) and (2) the 1/8 inch long set screw tightens on the flat of the motor shaft. Tighten set screws J.

<!-- -->

- g\. Install the Mechanism Assembly by performing the reverse of step b.
- h\. Perform the reverse of step a.
- i\. Perform Section 5.7.

### 6.10 TRANSFORMER REPLACEMENT

The following procedure is recommended when replacing the transformer:

- a\. Remove the Power Supply from the chassis by performing Section 6.4.
- b\. Disconnect P103/J103 (black) connector.
- c\. Remove the six quick disconnect wires as follows: . white/green at TBI-8, white/yellow at TBl-7, white/orange at TB1-6, white/red at TBI-5, white brown at TB1~4, white at TB1-3.
- d\. "alll the four screws which hold the transformer to the power supply chassis.
- e\. Replacement is the reverse of steps d, c, b, and then a.

### 6.11 FRONT PANEL SWITCH REPLACEMENT

When replacing any switch located on the front panel, it is recommended that the following ~ procedure be used.

- a\. Remove all power and control signals by disconnecting P1/J1, P2/J2, and the power cord.
- b\. Remove the two screws which hold the switch plate cover to the front panel,
- c\. Slide off the terminals of the switch to be replaced. Note each wire for correct replacement.
- d\. Snap the switch out the front of the panel by pressing from the rear.
- Remove the switch. Lamps located inside certain switches are access~ ible after removing the rocker cap.
- f\. Install the new switch by performing the reverse of steps e, d, ¢ and b and then a.

## 6,12 SWITCHES S9 AND S10 REPLACEMENT

The following procedure is recommended when replacing either \$9 or \$10.

- a\. Remove all power and control signals by disconnecting P1/J1, P2/J2 and the power cord.
- b\. Remove the two 4-40 round head screws (Item L, Figure 7-1) which ' holds Lower Cover Frame to the Mounting Block Assembly and drop the Lower Cover Frame.

112670-052A 6=5

- c\. If the Slew Switch, S10, is to be replaced, unsolder the following wires: Orange at S\$10-1, Yellow at \$10-2 and Green at S10-3. If the LOAD switch, S9, is to be replaced proceed to step f.
- d\. Snap out the out switch S10. \|
- e\. Replacement is the reverse of steps d, ¢, b and then a.
- f\. If the LOAD switch, S9, is to be replaced, loosen the two 2-56 screws, (Item M, Figure 7-1) washers, and hex nuts which hold S9 to the Mounting Block Assembly.
- g\. Unsolder the following wires: Blue at S9-C, and Violet at S9-NC.
- h\. Replacement of S9 is the reverse of steps g, f, b, and thena.

### 6.13 READER PANEL ASSEMBLY REMOVAL

The following procedure is recommended when removing the Reader Pane! Assembly.

- a\. Remove all power and control signals by disconnecting PI/J1, P2/J2 and the power cord. ©
- b\. Remove the two 632 socket screws which hold the lower cover . frame to the panel assembly .: \| \|
- c\. The three 6-32 binder head screws should now be accessible which hold the reader panel assembly to the front panel. Remove these screws.
- d\. On the RAF 612X, the tape tray may have to be removed to allow the reader panel assembly to be separated from the unit.

## SECTION VII PARTS LIST

11-6660-263-34P for Repair Parts and Special Tools List use in the repair and replacement of parts. These illustra- (RPSTL). tions are also included in the RPSTL manuals.

### 7-1. General ; 7-2. Illustrations

Refer to TM 11-6660-263-20P and TM Parts location illustrations are included in this section for

[Figure, page 105]

[Figure, page 106]

[Figure, page 106]

NOTE: CIRCLED NUMBERS REFER TO ITEMS IN REFERENCE DESIGNATION COLUMN

IN TABLE 7-2 — (a) DELETED ON LATER MODEL WHICH USE SCREW (Ss)

der Panel Assembly 111980-1.

[Figure, page 107]

[Figure, page 108]

Figure 7-1. Reader Panel Assembly 111980-1.

[Figure, page 109]

[Figure, page 110]

MMC 357A

Figure 7-2. Mechanism Assembly 110740-1.

[Figure, page 111]

(\*). Asterisk ith an Identical RAR6120 'The is Panel RAB612X, View. Front Marked Deletion of Items th forExcept w

7-3. Figure

[Figure, page 112]

\*(.) 4Slde4s UD ULIM parxIDWZ sWa4\] JO UOIJa;aq aY4 JO} jdaoxJ JOO1USP\] SI OZTIPYVY S4YL "sway 'KZIFGVY \[eUOd \$4014 "p=Z ainBi4

[Figure, page 113]

Figure 7-5. Deck Assembly, Tape Supply 112274-1,

[Figure, page 114]

[Figure, page 115]

Figure 7-7. Power Supply, 111839-1.

[Figure, page 116]

Figure 7-8. Top View, RAB612X. The Top View of the RAR612X is Identical.

[Figure, page 117]

[Figure, page 118]

"MaIA OPISUL "\[-BESLLL AIqwessY SISS\>YD "\| \[-Z eunB4

[Figure, page 120]

[Figure, page 121]

## SECTION VIII — SCHEMATICS

### 8.1 GENERAL

Figures 8-1 through 8-10 contain the schematics of the RAX612X systems and their cards. All 1.C. Module outlines and truth tables are reproduced courtesy of Texas Instruments except for the 9602 which is reproduced courtesy of Fairchild Semiconductor.

[Figure, page 123]

[Figure, page 125]

[Figure, page 126]

[Figure, page 127]

[Figure, page 128]

[Figure, page 129]

[Figure, page 130]

[Figure, page 131]

[Figure, page 132]

[Figure, page 133]

[Figure, page 134]

[Figure, page 135]

[Figure, page 136]

[Figure, page 137]

[Figure, page 138]

[Figure, page 139]

[Figure, page 140]

[Figure, page 141]

[Figure, page 142]

[Figure, page 143]

[Figure, page 144]

[Figure, page 145]

[Figure, page 146]

[Figure, page 147]

[Figure, page 148]

[Figure, page 149]

[Figure, page 150]

[Figure, page 151]

[Figure, page 153]

[Figure, page 154]

[Figure, page 155]

[Figure, page 156]

[Figure, page 157]

[Figure, page 158]

[Figure, page 159]

[Figure, page 160]

[Figure, page 161]

[Figure, page 162]

[Figure, page 162]

[Figure, page 162]

together on one gete.

[Figure, page 163]

[Figure, page 164]

Figure 8-10. REMEX Standard Schematic Symbols, Sheet \| of <sup>2</sup>

Figure 8-10. REMEX Standard Schematic Symbols, Sheet 2 of 2

# APPENDIX A REFERENCES

- DA Pam 310-4 DA Pam 310-7 T™ 11-6660-263-10 Index of Technical Publications: Technical Manuals, Technical Bulletins, Supply Manuals (Types 7, 8, and 9), Supply Bulletins, and Lubrication Orders. US Army Index of Modification Work Orders.
- TM 11-6660-263-20P \_ Operator's Manual for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01-065-4467) and OL-192A/GMD-1 (NSN 6660-01 -065-4466).
  - Organizational Repair Parts and Special Tools List for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01-065-4467) and OL-192A/GMD-1 (NSN 6660-01-065-4466).

  <!-- -->

  - Organizational, Direct Support, and General Support Maintenance Manual for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01- 065-4467) and OL-192A/GMD-1 (NSN 6660-01-065-4466).

  <!-- -->

  - Organizational, Direct Support, and General Support Maintenance Manual for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01- 065-4467) and OL-192A/GMD-1 (NSN 6600-01-065-4466), Calculator, Programmable CP-1387/U (NSN 7420-01-026-2686) (HP 9825A Desktop Computer).

  <!-- -->

  - Organizational, Direct Support, and General Support Maintenance Manual for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01- 065-4467) and OL-192A/GMD-1 (NSN 6660-01-065-4466), Cable Assembly Special Purpose CX-13096/U.
    - Direct Support and General Support Repair Parts and Special Tools List for Meteorological Data Processing Groups OL-192/GMD-1 (NSN 6660-01- 065-4467) and OL-192A/GMD-1 (NSN 6660-01-065-4466).

    <!-- -->

    - The Army Maintenance Management System (T AMMS). Procedures for Destruction of Electronics Materiel to Prevent Enemy Use (Electronics Command).

T™ 11-6660-263-24-2

T™ 11-6660-263-24-4

TM 11-6660-263-34P

T 38-750 T 750-244-2

' \~~ ' P A ' "i = 'Yeque! enitettit TecindosE) alae iit papinentidy : ons bIG AO; i; ange fund Dae anita) Se lage. ae bre a iF "di w! z} wa nos we. Hevotek) bans Miele toi ho.084 ree a eet opp

[Figure, page 168]

### SOMETHING WRONG rm nus munca:

DOPE ABOUT IT ON THIS Stateside A Depot FORM, TEARIT OUT, FOLD\|\| Aprn: AMSTA-US \> 'IT AND DROP IT IN THE MAIL! Stateside, N.J. O7705

FROM: (YOUR UNIT'S COMPLETE ADDRESS) THEN. . .JOT DOWN THE Commander

OTE... 1.0 - FUL YAOTS

PUBLICATION NUMBER DATE TITLE

TM 11580 -340-12 \| 23 Jan 74 \|Radar get AN/gme-7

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
<th colspan="2"></th>
<th colspan="3">*<br />
BE EXACTPIN-POINT WHERE IT IS | IN THIS SPACE TELL WHAT IS WRONG</th>
</tr>
<tr>
<th></th>
<th>FIGURE}</th>
<th>TABLE</th>
<th>AND WHAT SHOULD BE DOME ABOUT IT:</th>
<th></th>
</tr>
&#10;<tr>
<td></td>
<td></td>
<td></td>
<td>Recommend that<br />
installation<br />
antenna<br />
alignment<br />
the<br />
tnroaaty<br />
procedure<br />
specify a 2° IFF<br />
changed<br />
be<br />
antenna<br />
lag rather<br />
than 1°.</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Experience<br />
REASON:<br />
with only a 1° lag,<br />
shown that<br />
has<br />
antenna<br />
sensitive<br />
servo<br />
to wind<br />
the<br />
is too<br />
sy,<br />
a tendency to<br />
gusting<br />
in excess<br />
knots,<br />
and has<br />
o<br />
rapidly accelerate<br />
causing<br />
decelerate<br />
it hunts,<br />
as<br />
Strain<br />
Hunting<br />
is minimized by<br />
drive<br />
train.<br />
to the<br />
adjusting the<br />
degradation of operatio<br />
lag to 2° without</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Change "2 db"to<br />
Item<br />
5, Func<br />
column.<br />
"3qp."</td>
<td></td>
</tr>
<tr>
<td>DOTTED LINE ALONG TEAR</td>
<td></td>
<td></td>
<td>procedure<br />
ustment<br />
for the TRANS<br />
POWER<br />
for a 3 db<br />
(500 watts)<br />
adjust<br />
calls<br />
to light the TRANS<br />
indicator.<br />
ment<br />
POWER<br />
FAULT</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>"Replace<br />
plate removed<br />
Ad<br />
step f.1 to read,<br />
cover<br />
a<br />
-1, above."<br />
:</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>REASON:<br />
To replace the<br />
cover<br />
plate.</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>change<br />
"+5 voc."<br />
Zone<br />
On J1-2,<br />
"+24 vpC to<br />
C 3.</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>REASON:<br />
output<br />
power<br />
This<br />
is the<br />
line<br />
of the<br />
5 VDC<br />
input voltage.<br />
supply.<br />
+ 24 VDC is the</td>
<td></td>
</tr>
</tbody>
</table>

TYPED NAME, GRADE OR TITLE, AND TELEPHONE NUMBER sag I. M. DeSpiritof 999-1776

"Sak.

[Figure, page 169]

[Figure, page 170]

## 7 SOMETHING WRONG WITH THIS MANUAL?

THEN. . .JOT DOWN THE DOPE ABOUT IT ON THIS FORM, TEAR IT OUT, FOLD IT AND DROP IT IN THE

FROM: (YOUR UNIT'S COMPLETE ADDRESS)

PUBLICATION NUMBER

MAIL! DATE DATE mTr\* OL-192/GMD-1, OL-192A/GMD-1, RP-263/GMD-1

TM 11-6660-263-24-3

BE EXACT. ..PIN=POINT WHERE IT IS PAGE PARA- \| FIGURE\] TABLE NO. GRAPH NO.

IN THIS SPACE TELL WHAT !S WRONG AND WHAT SHOULD BE DONE ABOUT IT:

YVAL © ONOTV GZ2LLOd ANIT eee

FILL IN YOUR UNIT'S ADDRESS — ee ee ee ee mmm me a i a ann = ss

~%

FOLD BACK

DEPARTMENT OF THE ARMY

OFFICIAL BUSINESS DOD-—314

PENALTY FOR PRIVATE USE, \$300

POSTAGE AND FEES PAID DEPARTMENT OF THE ARMY

[Figure, page 171]

US Army Communications and Electronics Materiel Readiness Command ATTN: DRSEL-ME-MQ Fort Monmouth, New Jersey 07703

FOLD BACK

Commander

## RECOMMENDED CHANGES TO EQUIPMENT TECHNICAL MANUALS

[Figure, page 172]

### SOMETHING WRONG wr ms wanuac:

THEN. . .JOT DOWN THE DOPE ABOUT IT ON THIS FORM, TEAR IT OUT, FOLD IT AND DROP IT IN THE MAIL!

FROM: (YOUR UNIT'S COMPLETE ADDRESS)

PUBLICATION NUMBER DATE : PEE - eS \| \| OL-192/GMD-1, OL-192A/GMD-1,

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>TM 11-6660-263-24-3</th>
<th>RP-263/GMD-1</th>
</tr>
<tr>
<th></th>
<th>BE EXACTPIN-POINT WHERE IT IS | IN THIS SPACE TELL WHAT IS WRONG</th>
</tr>
<tr>
<th>| FIGURE]<br />
PAGE<br />
TABLE<br />
PARA-<br />
GRAPH<br />
NO.<br />
NO.<br />
NO.</th>
<th>AND WHAT SHOULD BE DOME ABOUT IT:</th>
</tr>
&#10;</tbody>
</table>

[Figure, page 173]

FOLD BACK

DEPARTMENT OF THE ARMY

PENALTY FOR PRIVATE USE, \$300

POSTAGE AND FEES PAID DEPARTMENT OF THE ARMY OFFICIAL BUSINESS DOD—314

[Figure, page 173]

Commander US Army Communications and Electronics Materiel Readiness Command ATTN: DRSEL-ME-MQ Fort Monmouth, New Jersey 07703

FOLD BACK ; \|

[Figure, page 174]

### SOMETHING WRONG wr rts wanvat:

THEN. . .JOT DOWN THE DOPE ABOUT IT ON THIS FORM, TEAR IT OUT, FOLD IT AND DROP IT IN THE MAIL! DATE

FROM: (YOUR UNIT'S COMPLETE ADDRESS)

PUBLICATION NUMBER DATE Ste

OL-192/GMD-1, OL-192A/GMD-1,

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>TM 11-6660-263-24-3</th>
<th></th>
<th></th>
<th>RP-263/GMD-1</th>
</tr>
<tr>
<th></th>
<th></th>
<th>BE EXACTPIN-POINT WHERE IT IS | IN THIS SPACE TELL WHAT IS WRONG<br />
AND WHAT SHOULD BE DOWE ABOUT IT:</th>
<th></th>
</tr>
<tr>
<th>PAGE<br />
PARA-<br />
GRAPH<br />
NO.</th>
<th>| FIGURE|<br />
TABLE<br />
NO.<br />
NO.</th>
<th></th>
<th></th>
</tr>
&#10;</tbody>
</table>

[Figure, page 175]

FOLD BACK

DEPARTMENT OF THE ARMY

PENALTY FOR PRIVATE USE, \$300

POSTAGE AND FEES PAID DEPARTMENT OF THE ARMY OFFICIAL BUSINESS DOD-314

[Figure, page 175]

AVAL ONOTV GALLON ANIT

Commander US Army Communications and Electronics Materiel Readiness Command ATTN: DRSEL-ME-MQ Fort Monmouth, New Jersey 07703

FOLD BACK

[Figure, page 176]

By Order of the Secretaries of the Army, and the Air Force:

EDWARD C. MEYER : General, United States Army

Official: Chief of Staff J.C. PENNINGTON Major General, United States Army The Adjutant General

LEW ALLEN, JR. General USAF Offi Chief of Staff cial: '

BRYCE POE II, General, USAF Commander, Air Force Logistics Command

DISTRIBUTION:

To be distributed in accordance with DA Form 12-25C Organizational maintenance requirements for Meteorology.

DEPARTMENT OF THE ARMY US ARMY AG PUBLICATIONS CENTER 1655 WOODSON ROAD POSTAGE AND FEES PAID ST.LOUIS, MISSOURI 63114 DEPARTMENT OF THE ARMY

DOD 314 OFFICIAL BUSINESS PENALTY FOR PRIVATE USE. \$300 \| FOURTH CLASS

~&

[Figure, page 179]

# About this edition

TM 11-6660 — TM 11-6660 — Organizational, DS, and GS Maintenance Manual: Meteorological Data Processing Groups OL-192/GMD-1 and OL-192A/GMD-1

Public domain (U.S. Government work)

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/tm11666026324300unse
