---
id: "tm_11-2526_1944-01"
designation: "TM 11-2526"
title: "Oscilloscope BC-1060-A"
edition_date: "1944-11-01"
status: "superseded"
branch: "army"
pub_type: "TM"
collection: "historic"
family: "Technical & Equipment Manuals"
group: "Comms & Signal"
category: "comms-signal"
distribution_statement: "Public domain (U.S. Government work)"
source_url: "https://archive.org/details/tm112526oscillos00unse"
pdf: "https://files.trex-arms.com/pdf/army/legacy/tm/tm_11-2526_1944-01.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=tm_11-2526_1944-01"
---

> Text-only Markdown of *TM 11-2526 Oscilloscope BC-1060-A*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=tm_11-2526_1944-01

# TM 11-2526 — Oscilloscope BC-1060-A

## TM W- 2520

WAR D EPARTMENT \| TECHNICAL : MANUAL a ENTO LIBRARY ee WAR DEPARTD ie <sup>\|</sup>

So ae aa \|! NOVEMBER <sup>1944</sup>

[Figure, page 1]

WAR nee i eT a EG HONE Cate MAIN UA RIBS SY las Ga Garand Waa €2

[Figure, page 2]

REALRICTED. DISSEMINATION OP\*RESTRIGTED MATTER.. The information" 'contained in restricted detfiments and the essential characteristics of restricted materiel may belpisettt to, any person known to be in the service of the United States andes 40°" persons of 'unddubted,, loyalty and discretion who are cooperating in. G&ernment work, but will not be "cohitrunicated to the public or to, the: Press ss except by authorized military public relations agen¢! sinSee . -also pat "8, AR 380-5, 15 Mar 1944.)

T 11-2526, Oscilloscope BC-1060-A, is published for the information and guidance of all concerned. \[A. G. 300.7 (6 May 44).\]

BY ORDER OF THE SECRETARY OF WAR:

G. C. MARSHALL, Chief of Staff.

J. A. ULIO, Major General, The Adjutant General.

Armies (5); Corps (5); Svc Comds (5); Def Comds (2); Depts (5); Arm and Sve Bds (2); Theaters and Defense Comds (5); P of E (5); IBn 11 (2); IC 4 (10); IU 4 (3); IC 11, 44 (4).

IBn 11: T/O-E 11-400, Sig AW Orgn (A) Bn Hq

IC 4: T/O-E 4-260-1, Hq and Hq Btry (HD)

IU 4: T/O-E 4-232, CA Sector Cmds 4-240, CA Sub-sector Comds

IC 11: T/O-E 11-107, Sig Dep Co

11-237, Sig Co SV GP

11-592, Hq & Hq Co Sig Base Dep

11-587, Sig Base Maint Co

11-597, Sig Base Dep Co

11-617, Sig Radar Maint All Units

11-400, Sig AW Orgn (B) Co Hg Team

11-400, Sig AW Orgn (C) Radar Rep Plat

11-237, Sig Co Dep Avn

11-500, Sig Svc Orgn (EC) Radar Maint Team

IC 44: T/O-E 44-16, Hq and Hq Btry AAA Gun Bn (Mob)

44-17, AAA Btry Mob

44-116, Hq and Hq Btry AAA Gun Bn (Sem Mom)

44-117, AAA Btry (Sem Mob)

44-138, AAA SL Btry (For explanation of symbols see FM 21-6.)

### 23. POWER SUPPLY (fig. 22).

The power supply may be divided into two divisions, the positive supply and the negative supply.

- a\. The positive supply consists cf a conventional full-wave rectifier (V10) connected to the 400-volt terminals of T1. The output of the rectifier is then filtered by C40, C41, C42, and L6. This filtered voltage is used to supply power to the amplifiers. For the more critical circuits, voltage is obtained from the regulated portion of the supply.
- b\. The regulator is of the degenerative type which makes use of a high-vacuum tube (V12) connected between the power supply and load, and is operated as a variable resistance. Increase of the output voltage (+190) decreases the value of the negative grid voltage of V13 and thus increases the voltage across R67. The resulting increase of voltage across R67 makes the grid more negative, thus reducing the plate current of Vi2 and hence tending to reduce the output voltage. R69 and R70 serve as a voltage divider, and the output voltage may be varied by means of R70. Capacitor C44 increases the fraction of the voltage change impressed upon the grid (V13) when the change occurs rapidly. The current through the regulator tube V14 is limited by R68. The regulator tube serves as a source of constant reference voltage, since the voltage across the glow tube is unvarying.
- c\. The negative high-voltage supply is obtained by an extension of the 400-volt winding to 875 volts. This voltage is then rectified by a half-wave rectifier V11 and filtered by a resistance-capacitance filter consisting of R65, R66, and C43. This voltage, which is in the order of 1,100 volts, is then applied to a voltage divider previously described in the description of the cathode-ray tube circuits.

The time-base generator or sweep circuit used in the BC-1060-A is used to generate a linear sweep. This unit generates a voltage which is sawtooth in form.

- a\. A gas discharge triode (V7) is uscd as a sawtooth oscillator to generate the linear time-basc signal. The operation of the circuit is as follows: A capacitor (C28 through C33, depending upon the position of the frequency range switch) is allowed to charge from the 400-volt source through resistors. R35 and R36. Only a relatively small portion of the charging curve of the R-C network is uscd. With the capacitor connected from plate to cathode of the gas triode V7, the capacitor is allowed to charge only to a relatively low potential determined by the: breakdown potential of the gas triode discharge tube. The discharge tube could be a gas diode, but the advantages of the three-element tube lie in the ease with which it may be synchronized to a signal applied to the grid.
- b\. Figure 12 gives a picture of the oscillation and the action of a synchronizing voltage applied to the grid. If no synchronizing voltage is applied, the discharge tube will start to conduct when its plate voltage falls to the extinction potential E,,, conduction 'stops, and the cycle starts again. The rapidity with which the plate voltage will rise is dependent on the charging constants R and C, and the supply voltage. If a synchronizing voltage is applied to the grid, the firing potential will vary in accordance with it, in the manner shown in figure 12. When the firing potential is reduced by the synchronizing signal, the tube will conduct before it ordinarily would under no signal conditions. Thus, if the "free running" or unsynchronized period of the oscillator is slightly greater than the period of the synchronized signal, the discharge through the tube will occur sooner when the synchronizing voltage is applied than under the "free running" conditions. Thus the oscillator will be synchronized to the grid signal.
- c\. The synchronizing signal may be selected by means of §3. This signal is then fed to the sync phase inverter tube V6, triode No. 1. R29 is the plate load resistor, R27 and R28 are the cathode resistors, R26 is'the grid resistor. C18 is the input coupling capacitor. The synchronizing signal is applied to the grid of the phase inverter tube. The signal appearing on the plate is of the opposite phase,

whereas the signal appearing on the cathode is of the same phase. By use of R31, which is a center tapped potentiometer, it is possible to select either phase of the synchronizing' signal so that the sweep circuit may be promptly synchronized. The synchronizing signal is coupled to the sweep tube by means of C22 and C23 (fig. 22).

## 25. Y-AXIS AMPLIFIER.

- a\. The Y-axis amplifier includes a three step attenuator which is coupled to the input terminal through C2 (fig. 22). The attenuator which is designated as the Y-attenuator on the schematic of the circuit is coupled to the grid of a cathode follower V1 through the grid suppressor resistor R6. The output of the cathode follower is taken off R8, the cathode load resistor, and coupled to the Y GAIN control (R9) through C8. The variable arm of the potentiometer determines the voltage applied to the grid of the first video amplifier V2.
- b\. The first video amplifier consists of a single 6AC7 pentode. The video amplifier is identical to an ordinary. resistance-capacitance amplifier with the exception of the plate load circuit. At the higher frequencies the presence of stray circuit capacity, such as capacity from the wiring to ground, and interelectrode capacity of the vacuum tube, are important factors to be considered. These stray capacitances have the effect of decreasing the plate load impedance as the signal frequency is increased. High frequencies are therefore attenuated and will not appear in the output. By the insertion of a series inductance L1 in the plate circuit of the amplifier, a reactance increasing with frequency is added to the vacuum tube plate load to increase its impedance at high frequencies and, consequently, to maintain the amplifier gain at these frequencies. This inductance is variable and must be set at such a value that the gain of the amplifier is constant over the frequency range of the Y-axis amplifier.
- c\. The output of the first video amplifier is coupled to the grid of a balanced deflection amplifier, consisting of V3 and V4, through a coupling capacitor C13 (fig. 22). Balanced deflection is provided by this amplifier by means of a cathodecoupled phase-inverter circuit. The signal impressed on the grid of V3 causes variations in the plate current of that tube resulting in a varying voltage across \| the cathode resistor R20. The cathode of V3 is connected to the cathode of V4 and the grid of V4 is in effect connected to the grounded end of the cathode

[Figure, page 30]

Action of a synchronizing voltage applied to grid of gas triode. Figure 12.

resistor, thus obtaining a signal voltage which is 180° out of phase with the voltage applied at V3. The signal output voltages of V1 and V2 are 180° out of phase, and this output of equal positive and negative voltages is applied to the deflection plates through coupling capacitors C16 and C17.

d\. The proper bias on V3 and V4 is set by means of R19, which acts as a voltage divider in conjunction with R16. Spurious oscillations are suppressed by means of R18 and R21. The proper voltage is applied to the screen grids of the tubes through a voltage-dropping resistor R22. C15 is the screen bypass capacitor. The amplifier is peaked in the same manner as described for the first video amplifier by means of the peaking coils L2 and L3. These coils are of fixed inductance and therefore do not need any adjustment. R23 and R24 serve as the load

¢

## 26. X-AXIS AMPLIFIER.

The X-axis amplifier operation is fundamentally the same as the Y-axis amplifier with the exception that only one stage of amplification is used. This stage, consisting of V8 and V9, functions in the same manner as previously described for the balanced amplifier for the Y-axis. This stage is fed from a cathode-loaded stage V6, triode No. 2.

## SECTION IV MAINTENANCE

NOTE: Failure or unsatisfactory performance of equipment used by Army Ground Forces and Army Ser vice Forces will be reported on W.D., A.G.O. Form No. 468 (Unsatisfactory Equipment Report). If Form 468 is not available, see TM 38-250. Failure or unsatisfactory performance of equipment used by Army — Air Forces will be reported on Army Air Forces Form No. 54 (unsatisfactory report).

## 27. VACUUM TUBE REPLACEMENT.

NOTE: The pilot light (V15) and fuse (Fl) may be replaced from the front panel.

- a\. To remove the unit from its cabinet, the seven roundhead screws on the front panel, the two binderhead screws on the bottom-rear, and the two on the lower back of the cabinet must be removed. The chassis may then be slid forward out of the cabinet.
- b\. To replace vacuum tubes, it is necessary first to unlock or unscrew the clamping ring or bracket which holds each tube in place. The cathode-ray tube is held in place by a clamp near its base, and this must be loosened before the cathode-ray tube is removed by sliding it forward out of the front panel.

NOTE: It should be borne in mind that, while optimum performance of this instrument requires components with. values in close agreement with the schematic, satisfactory performance may often be had by emergency repairs with available components. A list of vacuum tubes used in this instrument is given below. In most cases when a substitution is, made, the instrument will no longer meet all performance specifications, but will still have some utility.

TABLE \| EMERGENCY: TUBE REPLACEMENT DATA 'Tube Emergency replacement type

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>V1<br />
- 6SJ7</th>
<th>6AB7, 6AC7, 6SG7, 6SH7</th>
</tr>
&#10;<tr>
<td>-6AC7<br />
V2</td>
<td>6AB7, 6SJ7, 6SG7, 6SH7</td>
</tr>
<tr>
<td>-6AG7<br />
V3</td>
<td>No suitable substitute for this type.</td>
</tr>
<tr>
<td>-6AG7<br />
V4</td>
<td>No suitable substitute for this type.</td>
</tr>
<tr>
<td>V5<br />
-3GP1</td>
<td>1806/3EP1</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Tube</th>
<th>Emergency replacement type</th>
</tr>
&#10;<tr>
<td>-6SN7 .<br />
V6</td>
<td>6SE7<br />
~°</td>
</tr>
<tr>
<td>V7<br />
- 884</td>
<td>6Q5G</td>
</tr>
<tr>
<td>V8<br />
- 6SJ7</td>
<td>6AB7, 6AC7, 6SG7, 6SH7</td>
</tr>
<tr>
<td>V9<br />
- 6SJ7</td>
<td>6AB7, 6AC7, 6SG7, 6SH7</td>
</tr>
<tr>
<td>V10- 5U4G</td>
<td>514</td>
</tr>
<tr>
<td>V11-2X2</td>
<td>879</td>
</tr>
<tr>
<td>V12-6V6GT</td>
<td>6L6, 6Y6, 6F6</td>
</tr>
<tr>
<td>V13 - 6SJ7</td>
<td>6AB7, 6AC7, 6SG7, 6SH7</td>
</tr>
<tr>
<td>V14-991</td>
<td>Y4 watt bayonet base neon bulb</td>
</tr>
<tr>
<td>V15-Mazda</td>
<td>Mazda +44</td>
</tr>
<tr>
<td>#47</td>
<td></td>
</tr>
</tbody>
</table>

## 28. VOLTAGE MEASUREMENTS.

a\. To measure the voltages in this instrument, it is necessary to remove the cabinet (sec. IV, par. 27) and short out the safety switch which normally connects the power when the cabinet is removed.

WARNING: Voltage measurements should be made only by personne! familiar with Oscilloscope circuits and high voltages. Severe injury or death can result from shock by the voltages used in this instrument.

- b\. The high-voltage section of the power supply delivers approximately 1,100 volts negative with respect to ground. The low-voltage supply delivers approximately 400 volts positive with respect to ground for the amplifiers and the sweep oscillators.
- c\. In addition, an electronic voltage regulator delivers 190 volts positive for the operation of all low-level stages. Its output voltage is determined by a factory adjustment. The voltages indicated on the schematic diagram are nominal, and in most cases 10 percent variations from the value given will be acceptable.

[Figure, page 33]

Figure 13. Oscilloscope BC-1060-A, right side.

[Figure, page 34]

Figure 14. Oscilloscope BC-1060-A, left side.

[Figure, page 35]

Figure 15. Oscilloscope BC-1060-A, rear view.

[Figure, page 36]

Figure 16. Oscilloscope BC-1060-A, bottom view.

## 29. ADJUSTMENTS.

Should any component be replaced, the adjustment of the four factory-set controls must be checked. The controls may be turned with a screwdriver, and their location is shown in figures 13 and 14.

- a\. Voltage Regulator Adjustment. The adjusting potentiometer (R70) is located near the right front of the horizontal chassis. Any circuit wired with red-black color code is at the regulated voltage, and a good voltmeter should measure 190 volts between such a point and the chassis. When any vacuum tubes are replaced, this voltage should be checked and reset if necessary.
- b\. Amplifier Bias Adjustments. amplifiers require a positive bias of 25 volts for proper operation. The controls which adjust these voltages (R19, R47) are located near the top of the vertical chassis. In each case the end of the control not grounded should be at 25 volts. These adjustments should not be made until the regulated supply has been set (par. a above). Both deflection
- c\. Sweep Frequency Adjustment. This adjustment (R40) is located near the type 884 gas triode on the front vertical chassis. It controls the range of linear sweep frequencies produced by the sweep oscillator. When both FREQUENCY RANGE and FREQUENCY VERNIER controls are set fer minimum frequency, it should be adjusted so that the sweep frequency is 10 cps. This frequency may be determined by applying a signal of known frequency to the Y-axis and obtaining a Lissajous figure of known configuration which will indicate the frequency ratio between the vertical and horizontal signals. In figure 5A is shown a 10-cps sweep on the horizontal places with a 60-cycle sinewave applied to the vertical deflecting plates. If the frequency of the power line is known, the test signal may be used as the calibrating signal.

## 30. SERVICE AND PRECAUTIONS.

Trouble may be located by voltage checks as indicated on the schematic. If this fails, signal-tracing methods as used in radio receiver service work may be used. It is best for this purpose to start at the signal grid of the deflection amplifier and work back toward the amplifier input.

a\. Magnetic and Electric Fields. (1) Magnetic shielding and electrostatic shielding have been pro vided for in the design of this instrument. However, its use in strong fields such as are found near transmitters, transformers, etc., may introduce spurious deflection.

- \(2\) Electrostatic pick-up by the wide range amplifiers may be minimized by the use of shielded input cables and connections with a good electrical ground. Magnetic deflection may be eliminated by removing the instrument from the immediate vicinity of the source of the magnetic field, or by orienting the instrument in the field so that the deflection is at a minimum.
- b\. Power Line Regulation. (1) Variations of +10 percent from the nominal value of 115 volts should cause little change in the operating character istics of the instrument. Greater changes than the above may cause the regulated power supply to cease regulating and operation of the instrument to become erratic.
- \(2\) If a primary voltage regulator is used, the precautions of section IV, paragraph 28 should be observed.
- c\. Screen Burning. A fine trace or spot of high intensity should not be allowed to remain stationary on the screen for long periods. Burning or discoloration of the screen may result from concentrating the entire energy of the beam to a small area.

## 31. MOISTUREPROOFING AND FUNGIPROOF.

- a\. General. The operation of Signal Corps equipment requires special attention in tropical areas where temperature and relative humidity are extremely high. The following items represent problems which may be encountered in operation:
- \(1\) Resistors and capacitors fail.
- \(2\) Electrolytic action takes place in coils, chokes, transformer windings, etc., causing eventual breakdown.
- \(3\) Hook-up wire and cable insulation break down. Fungus growth accelerates deterioration.
- \(4\) Moisture forms electrical paths on terminal boards and insulating strips causing flash-over.
- b\. Treatment. A moistureproofing and fungiproofing treatment has been devised which, if properly applied, provides a reasonable degree of protection against fungus growth, insects, corrosion,

salt spray, and moisture. The treatment involves the use of a moisture- and fungi-resistant lacquer applied with a spray gun or brush. Refer to TB Sig 13, Moistureproofing and Fungiproofing Signal Corps Equipment, for a detailed description of the varnish-spray-method of moistureproofing and fungiproofing and the supplies and equipment required in this treatment.

CAUTION: Varnish spray may have toxic effects if inhaled. To avoid inhaling spray, use respirator if available; otherwise, fasten cheesecloth or other cloth material over nose and mouth.

### c. Step-by-Step Instructions for Treating Oscilloscope BC-1060-A. i

\(1\) PREPARATION. Make all repairs and ad- \| justments necessary for the proper operation of the equipment.

## (2) DISASSEMBLY.

\(a\) Remove the seven screws from around the edges of the fron¢ panel.

- \(b\) Remove the two screws from the rear of the case.
- \(c\) Remove the two screws from the bottom of the case.
  - \(d\) Remove the chassis from the case.
- \(e\) Loosen the clamps on tubes V6, V7, Vi0, V12, and V13 and remove the tubes from the chassis.
- (f{) Remove the eight screws from the two phenolic terminal boards mounted on the top and left side of the chassis. Pull both terminal boards gently away from the panel.
- \(g\) Remove the eight screws from the two phenolic terminal boards mounted on the right side of the chassis. Pull the two terminal boards gently side of the chassis. Pull both terminal boards gently away from the panel.
- \(h\) Remove the clamps from capacitors C40 and C41 on the right side of the chassis.
- \(i\) Remove the clamp of V14 from its mounting on the right side of the chassis.

[Figure, page 38]

Figure 17. Oscilloscope BC-1060-A, left side of chassis with masking.

[Figure, page 39]

Figure 18. Oscilloscope BC-1060-A, right side of chassis with masking.

- \(j\) Remove the four screws from the phenolic terminal board mounted on the under side of the chassis and pull it gently forward.
- \(k\) Clean all dirt, dust, rust, fungus, oil, grease, etc., from the equipment to be processed.

## (3) MASKING.

- \(a\) Mask the clamps of tubes V6, V10, V12, and V13 on the left side of the chassis (fig. 17).
- \(b\) Mask the tube socket clamps and shield of tube V7 on the left side of the chassis (fig. 17).
- \(c\) Mask switches \$1, 53, and \$4 mounted on the rear of the front panel (figs. 17 and 18).
- \(d\) Mask switches \$2 and \$5 mounted on the rear panel (fig. 19).
- \(e\) Mask potentiometers R44, R58, and R59 mounted on the rear of the front panel (figs. 17 and 18).
- \(f\) Mask the shafts and moving parts of potentiometers R76 (INTENSITY control) and R74 (FOCUS control) mounted on the rear of the front panel (figs. 17 and 18).
- \(g\) Mask the slotted control shaft of potentiometers R19, R40, and R47 mounted on the center

panel of the chassis (figs. 17 and 18).

- \(h\) Mask potentiometer R47 on the right side of the chassis (fig. 18).
- \(i\) Mask potentiometers R19 and R40 mounted on the left side of the chassis (fig. 17).
- \(j\) Mask both sides of the octal tube sockets from which tubes have been removed.
- \(k\) Mask the bottoms of all octal tube sockets from which tubes have not been removed.
- \(1\) Mask potentiometer R70 mounted on the under side of the chassis (fig. 20).
- \(m\) Mask the \*tube connector cap of tube V11 mounted on the right and top side of the chassis (fig. 18).
- \(n\) Mask the pilot light socket assembly of tube V15 mounted on the right side of the lower chassis (fig 18).
- \(o\) Mask the beidi stud of coil L1 mounted on the rear panel (fig. 19).
- \(p\) Mask potentiometer R31 mounted cn the rear of the front panel (fig. 17).
- \(4\) DRYING. Place equipment in oven or aie heat lamps and dry for 6 hours at 140°.

[Figure, page 40]

Figure 19. Oscilloscope BC-1060-A, rear of chassis -with masking.

[Figure, page 41]

Figure 20. Oscilloscope BC-1060-A, bottom of chassis with masking.

## (5) VARNISHING.

- \(a\) Apply three coats of Lacquer, Fungus-resistant, Spec No. 71-2202 (Stock No. 6G1005.3) or equal.
  - \(b\) Spray the rear of the front panel.
- \(c\) Spray all unmasked surfaces mounted on the left and top side of the chassis.
- \(d\) Spray all unmasked surfaces mounted on the right and top side of the chassis.
- \(e\) Spray both sides of the phenolic terminal board mounted on the rear panel.
- (f{) Spray all unmasked surfaces on the under side of the chassis.

CAUTION: Do not ain aeaiti to contact the control shafts mounted on the front panel.

\(g\) Remove the masking tape and brush-coat the wire leads and phenolic materials of all switches and potentiometers.

CAUTION: Do not allow Varnish to contact the moving parts of the switches and potentiometers.

## (6) REASSEMBLY. -

- \(a\) Clean all contacts with varnish remover, and burnish the contacts.
- \(b\) Reassemble the unit and test its operation. (7) MARKING. Mark the equipment with '""MFP" and the date of treatment. Example: MFP —8 June 1944.

## SECTION V SUPPLEMENTARY DATA

## 32. COMPONENT COLOR CODING.

Figure 21 below indicates the proper method of determining the correct values of resistors and capacitors when marked with the RMA (Radio Manufacturers Association) color code.

[Figure, page 42]

Figure 21. Resistor and capacitor color code.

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
<th></th>
<th></th>
<th></th>
<th>Quan</th>
<th></th>
<th>'<br />
Orgn_ stock</th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th>Signal Corps<br />
stock No.</th>
<th>Name of part and description</th>
<th>per<br />
wnt</th>
<th>Ist<br />
ech |</th>
<th>2d<br />
* ech</th>
<th>3d<br />
ech</th>
<th>h<br />
4t<br />
ech</th>
</tr>
&#10;<tr>
<td></td>
<td>3Z6747-17</td>
<td>470,000 ohm +10%; lw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6802-</td>
<td>2 meg +56; low.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6802-</td>
<td>2 meg +5%; law.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6620-5</td>
<td>RESISTOR:<br />
20,000 ohm +59%; dow.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6724-2</td>
<td>RESISTOR:<br />
240,000 ohm ==5%; law.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6004A7-11</td>
<td>47 ohm 10%; Jo w.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z6802-10</td>
<td>2 meg +5%; low.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3Z4567</td>
<td>RESISTOR:<br />
1,000 ohm +1096; Jaw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>2Z7268.63</td>
<td>POTENTIOMETER:<br />
1,000 ohm; 14 w;<br />
shaft; linear taper; 320° maximum<br />
34" 73<br />
Sl<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R10</td>
<td>3RC20BE111J</td>
<td>RESISTOR:<br />
110 ohm +596; low.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Rll</td>
<td>3RC20BE106K</td>
<td>10 meg 10%; tow.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R12</td>
<td>3Z6700-54</td>
<td>100,000 ohm +10%;14 w.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R13</td>
<td>3Z6682-7</td>
<td>82,000 ohm +10%; lw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R14</td>
<td>3ZK6240-13</td>
<td>2,400 ohm +5%; lw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R15</td>
<td>3Z6610-18</td>
<td>RESISTOR:<br />
10,000 ohm; 2 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R16</td>
<td>3Z6700-66</td>
<td>100,000 ohm +10%;1 w.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R17</td>
<td>3Z6682-4</td>
<td>82,000 ohm +10%; Yaw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R18</td>
<td>3Z6004A7-11</td>
<td>47 ohm +10%; aw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R19</td>
<td>2ZK7276.26</td>
<td>POTENTIOMETER: 25,000. ohm; 14 w;<br />
1~" slotted shaft; linear taper; 320°<br />
maximum rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R20</td>
<td>3Z6050-149</td>
<td>RESISTOR: wire-wound;<br />
500 ohm; 5 w;<br />
noninductive.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R21</td>
<td>3Z6004A7-11</td>
<td>RESISTOR: 47 ohm +10%; 44 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R22</td>
<td>3Z6615-91</td>
<td>RESISTOR: wire-wound;<br />
15,000 ohm;<br />
10 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R23</td>
<td>3Z6350-40</td>
<td>RESISTOR: wire-wound; 3,500 ohm; 5 w;<br />
noninductive.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R24</td>
<td>3Z6350-40</td>
<td>RESISTOR: wire-wound; 3,500 ohm; 5 w;<br />
noninductive.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R25</td>
<td>3ZK6633-20</td>
<td>RESISTOR: 33,000 ohm +10%; sw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R26</td>
<td>3Z6801A5-6</td>
<td>1.5 meg +10%; bw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R27</td>
<td>3RC20BE152K</td>
<td>1,500 ohm +10%; ow.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R28</td>
<td>3Z6582-2</td>
<td>8,200 ohm +10%; Ww.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R29</td>
<td>3Z.6610-59</td>
<td>10,000 ohm +10%; Iw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R30</td>
<td>3Z6610-59</td>
<td>RESISTOR:<br />
10,000 ohm +10%%; lw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R31</td>
<td>2Z7271.20</td>
<td>POTENTIOMETER: 200,000 ohm; %w;<br />
center-tapped; 3g" shaft; linear taper;<br />
320° maximum rotation,</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R32</td>
<td>3Z6802-10</td>
<td>RESISTOR: 2 meg +5%; law.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R33</td>
<td>3Z6724-2</td>
<td>240,000 ohm +5%; Ww.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R34</td>
<td>3ZK6610-87</td>
<td>10,000 ohm +10%; hw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>* Stock available.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

<sup>\*</sup> Stock available.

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
<th>Ref</th>
<th>Signal Corps</th>
<th></th>
<th>Quan</th>
<th></th>
<th>Orgn_ stock</th>
<th></th>
<th></th>
<th>Depot</th>
</tr>
<tr>
<th>symbol</th>
<th>stock No.</th>
<th>Name of part and description.</th>
<th>per<br />
writ</th>
<th>Ist<br />
ech</th>
<th>2d<br />
ech</th>
<th>3d<br />
ech</th>
<th>4th<br />
ech</th>
<th>stock</th>
</tr>
&#10;<tr>
<td>R35</td>
<td>2Z7274-46</td>
<td>POTENTIOMETER: 4 meg; 14 w; 36"<br />
shaft; linear taper; 320° maximum<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>%</td>
</tr>
<tr>
<td>R36</td>
<td>3Z6747-17 —</td>
<td>470,000 ohm +10%; Iw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R37</td>
<td>3Z6682-5</td>
<td>RESISTOR:<br />
82,000 ohm; 2 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R38</td>
<td>3Z4567</td>
<td>1,000 ohm +10%; li w.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R39</td>
<td>3Z6220-3</td>
<td>2,200 ohm +10%; ow.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R40</td>
<td>2Z7268.64</td>
<td>POTENTIOMETER: 1,000 ohm; % w; 1%"<br />
slotted shaft; linear taper; 320° maxi<br />
mum rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R41</td>
<td>3Z6803A3-6</td>
<td>RESISTOR: 3.3 meg +10%; bw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R42</td>
<td>3Z6802-10</td>
<td>RESISTOR: 2 meg +5%; 'w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R43</td>
<td>3Z6610-59</td>
<td>10,000 ohm +10%; iw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R44</td>
<td>2Z7269.34</td>
<td>POTENTIOMETER: 10,000 ohm; 14 w;<br />
34" shaft; linear taper; 320° maximum<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R45</td>
<td>3Z6700-66</td>
<td>100,000 ohm +10%; 1 w.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R46</td>
<td>3Z6004A7-11</td>
<td>RESISTOR: 47 ohm +10%; law.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R47</td>
<td>2ZK7276.26</td>
<td>POTENTIOMETER: 25,000 ohm; %w;<br />
1" slotted shaft; linear taper; 320°<br />
maximum rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R48</td>
<td>3Z6180-10</td>
<td>RESISTOR: 1,800 ohm +10%;<br />
Lw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R49</td>
<td>"3ZK6802A2-15</td>
<td>RESISTOR: 2.2 meg +5%; Yw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R50<br />
-</td>
<td>3Z6004A7-11</td>
<td>RESISTOR: 47 ohm +10%; Kw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R51</td>
<td>3Z6683</td>
<td>RESISTOR: 82,000 ohm; 2 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R52</td>
<td>3Z6640-6</td>
<td>RESISTOR:<br />
wire-wound; 40,000 ohm; 5w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>+</td>
</tr>
<tr>
<td>R53</td>
<td>3Z6640-6</td>
<td>RESISTOR:<br />
wire-wound; 40,000 ohm; 5 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R54</td>
<td>3Z6622-10</td>
<td>RESISTOR: 22,000 ohm +10%; ow.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R55</td>
<td>3Z6622-10</td>
<td>RESISTOR: 22,000 ohm +10%; bw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R56</td>
<td>3Z6804A7-1</td>
<td>RESISTOR: 4.7 meg +10%; ew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>'R57</td>
<td>3Z6804A7-1</td>
<td>RESISTOR: 4.7 meg 10%; Kw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R58</td>
<td>2Z7284-49</td>
<td>POTENTIOMETER: 4 meg; dual; 15.w;<br />
3" shaft; linear taper; 320° maximum<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R59</td>
<td>2Z7284-49</td>
<td>POTENTIOMETER: 4 meg; dual; %4w;<br />
3" shaft; linear taper; 320° maximum<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R60</td>
<td>3Z6804A7-1</td>
<td>RESISTOR: 4.7 meg +10%; Yow.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R61</td>
<td>3Z6804A7-1</td>
<td>RESISTOR: 4.7 meg +10%; bw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R62</td>
<td>3Z6700-66</td>
<td>RESISTOR: 100,000 ohm ++10%; 1 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R63</td>
<td>3Z6700-66</td>
<td>RESISTOR: 100,000 ohm -£10%; 1w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>+</td>
</tr>
<tr>
<td>R64</td>
<td>3Z6747-17</td>
<td>RESISTOR: 470,000 ohm -+10%; 1 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R65</td>
<td>3Z6610-59</td>
<td>RESISTOR: 10,000 chm +10%; 1 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R66</td>
<td>3Z.6700-66</td>
<td>RESISTOR: 100,000 ohm +10%; Lw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td></td>
<td></td>
<td>RESISTOR: 470,000 ohm -+10%; 1 w.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
</tbody>
</table>

<sup>\*</sup> Stock available.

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
<th>eat</th>
<th>vdeo es</th>
<th></th>
<th></th>
<th>Orgn stoc</th>
<th></th>
<th></th>
<th>as</th>
</tr>
<tr>
<th></th>
<th></th>
<th>Name of part and description</th>
<th>"per</th>
<th></th>
<th>a</th>
<th>fast</th>
<th></th>
</tr>
&#10;<tr>
<td>R68</td>
<td>3Z6700-66</td>
<td>100,000 ohm +10%; lw<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>R69</td>
<td>| 3Z6747-17</td>
<td>RESISTOR: 470,000 ohm +10%; Iw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>+</td>
</tr>
<tr>
<td>R70</td>
<td>| 2Z7273-42</td>
<td>POTENTIOMETER: 500,000 ohm: 4 w;<br />
\" slotted shaft; linear taper; 320°<br />
maximum rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R71</td>
<td>3Z6722-15</td>
<td>RESISTOR: 220,000 ohm +10%; Iw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R72.</td>
<td>| 3Z6747-17</td>
<td>RESISTOR: 470,000 ohm +10%; I w.</td>
<td></td>
<td>;</td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R73</td>
<td>3Z6722-15</td>
<td>RESISTOR: 220,000 ohm +10%;</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R74</td>
<td>2Z7272-14</td>
<td>POTENTIOMETER: 500,000 ohm: "w;<br />
34" shaft; linear taper; 320° maximum<br />
rotation.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R75</td>
<td>3Z6718-7</td>
<td>180,000 ohm 10%; lw.<br />
RESISTOR:</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R76</td>
<td>| 2Z7271-94</td>
<td>POTENTIOMETER:<br />
100,000 ohm: 4 w;<br />
34" shaft; linear taper; 320° maximum<br />
dseisa</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>R77</td>
<td>| 3Z6768-11</td>
<td>RESISTOR: 680,000 ohm +5%; Yaw.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>x</td>
</tr>
<tr>
<td>R78</td>
<td>3Z6724-2</td>
<td>RESISTOR: 240,000 ohm +5%; Ww.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Cl</td>
<td>3DA50-121</td>
<td>CAPACITOR: paper; 0.05 mf +20%<br />
—10%; 1,600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C2</td>
<td>3DA250-69.1</td>
<td>CAPACITOR: paper; 0.25 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C3</td>
<td>3DK9012V-2</td>
<td>TRIMMER: ceramic; 3-12 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>-*</td>
</tr>
<tr>
<td>C4</td>
<td>3DK9012V-2</td>
<td>TRIMMER: ceramic; 3-12 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C5</td>
<td>3K301021A</td>
<td>CAPACITOR: mica; 0.001 mf +20%;<br />
500 vdew; ASA type CM30A102M.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C6</td>
<td>3D9070-2.1</td>
<td>CAPACITOR: mica; 70 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C7</td>
<td>3DA250-69.7</td>
<td>CAPACITOR: paper; 0.25 mf +20%<br />
—10%; 400 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>%</td>
</tr>
<tr>
<td>C8</td>
<td>3DB100-18</td>
<td>CAPACITOR: electrolytic; 100 mf; 50<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C9</td>
<td>3DA100-26</td>
<td>CAPACITOR: paper; 0.1 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C10</td>
<td>| 3DA500-97.21</td>
<td>| CAPACITOR: paper; 0.5 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>x</td>
</tr>
<tr>
<td>C11</td>
<td>3DA500-97.21</td>
<td>| CAPACITOR: paper; 0.5 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C12</td>
<td>=| 3DKB4-70</td>
<td>CAPACITOR: paper; 4mf +10%;<br />
600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C13</td>
<td>3DA500-255<br />
| 3DB25-32</td>
<td>CAPACITOR: paper; 0.5 mf +20%;<br />
200 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C14</td>
<td></td>
<td>CAPACITOR: electrolytic; 25 mf; 50 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C15</td>
<td>3DA500-97.21<br />
| 3DA100-26</td>
<td>| CAPACITOR: paper; 0.5 mf; 600 vdew.<br />
CAPACITOR: paper; 0.l mf +20%</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C16</td>
<td></td>
<td>—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C17</td>
<td>| 3DA100-26</td>
<td>LLL<br />
CAPACITOR: paper; 0.1 mf +20%<br />
—10%. 600 vdew.</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C18</td>
<td>3DA50-44.8</td>
<td>CAPACITOR: paper; 0.05 mf +20%<br />
—10%; 400 vdew.</td>
<td></td>
<td></td>
<td></td>
<td>Cs</td>
<td>*</td>
</tr>
<tr>
<td>C19</td>
<td>3DA250-69.1</td>
<td>CAPACITOR: paper; 0.25 mf; 400 vdew.<br />
LLL<br />
LLL LLL LLL</td>
<td>LLL</td>
<td>LT CL</td>
<td></td>
<td></td>
<td>4</td>
</tr>
</tbody>
</table>

<sup>\*</sup> Stock available.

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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Quan |Orgn stock</th>
<th></th>
</tr>
<tr>
<th>Ref<br />
symbol</th>
<th>Signal Corps<br />
stock No.</th>
<th>avira<br />
Name of part and description</th>
<th>per<br />
unit</th>
<th>Ist<br />
ech</th>
<th>2d<br />
ech</th>
</tr>
&#10;<tr>
<td></td>
<td>3DA250-69.1</td>
<td>CAPACITOR: paper; 0.25 mf; 400 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA500-97.21</td>
<td>CAPACITOR: paper; 0.5 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA100-26</td>
<td>CAPACITOR: paper; 0.1 mf. +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA100-26</td>
<td>CAPACITOR: paper; 0.1 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DK9012V-2</td>
<td>TRIMMER: ceramic; 3-12 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3D9070-2.1.</td>
<td>CAPACITOR: mica; 70 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA250-69.1</td>
<td>CAPACITOR: paper; 0.25 mf +2096<br />
10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DK9012V-2</td>
<td>TRIMMER: ceramic; 3-12 mmf; 500 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3K201511</td>
<td>CAPACITOR: mica; 150 mmf +10%;<br />
500 vdew; ASA type CM20A151K.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3K2556111</td>
<td>CAPACITOR: mica;.600 mmf +-10%;<br />
500 vdew; ASA type CM25A561K.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DKA?.500-4.1</td>
<td>CAPACITOR; mica; 2,500 ming are WON<br />
te<br />
500 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA10-30.3</td>
<td>CAPACITOR: paper; 0.01 mf +10%;<br />
400 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA40-12.1</td>
<td>CAPACITOR: paper; 0.04 mf +10%;<br />
400 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>3DA150-11</td>
<td>CAPACITOR: paper; 0.15 mf 10%;<br />
400 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C34</td>
<td>| 3DB100-18</td>
<td>CAPACITOR: electrolytic;<br />
100 mf; 50<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C35</td>
<td>-3DB25-48</td>
<td>CAPACITOR: electrolytic; 25 mf; 50<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C36</td>
<td>3DA500-255</td>
<td>CAPACITOR: paper; 0.5 mf; 200 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C37</td>
<td>3F3630-1060A<br />
/C3</td>
<td>CAPACITOR: paper; 0.5 mf; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C38</td>
<td>3DA100-26</td>
<td>CAPACITOR: paper; 0.1 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C39</td>
<td>3DA100-26</td>
<td>CAPACITOR: paper; 0.1 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C40</td>
<td>3DB4-70.1</td>
<td>CAPACITOR: paper; 4 mf +10%; 1,000<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C41</td>
<td>3DKB4-70</td>
<td>CAPACITOR: paper; 4mf +10%; 600<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C42</td>
<td>3DKB4-70</td>
<td>CAPACITOR: paper; 4mf +10%; 600<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C43</td>
<td></td>
<td>CAPACITOR: paper; 0.5 mf. +10%; 2,000<br />
vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C44</td>
<td>3DA500-97.21</td>
<td>CAPACITOR: paper; 0.5 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C45</td>
<td>3DA500-97.21</td>
<td>CAPACITOR: paper; 0.5 mf +20%<br />
—10%; 600 vdew.</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>C46</td>
<td>3DA500-86</td>
<td>CAPACITOR: paper; 0.5 mf +10%;<br />
2,000 vdew.<br />
-</td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

<sup>\*</sup> Stock available.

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
<th>Ref</th>
<th>Signal Corps</th>
<th></th>
<th>Orgn stock</th>
<th></th>
</tr>
<tr>
<th></th>
<th>stock No.</th>
<th>Name of part and description</th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>C47</td>
<td>3DA500-97.21</td>
<td>| CAPACITOR: paper; 0.5 mf +209<br />
—10%; 600 vdew.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C48</td>
<td>3DA50-44.8</td>
<td>CAPACITOR: paper; 0.05 mf +20%<br />
—10%; 400 vdew.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>C49</td>
<td>3D9030V-6</td>
<td>TRIMMER: ceramic; 4-30 mmf; 500 vdew.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Vi</td>
<td>2J6SJ7</td>
<td>TUBE, electron: type 6SJ7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V2</td>
<td>2J6AC7</td>
<td>TUBE, electron: type 6AC7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V3</td>
<td>2J6AG7</td>
<td>TUBE, electron: type 6AG7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V4</td>
<td>2J6AG7</td>
<td>TUBE, electron: type 6AG7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>VS.</td>
<td>2J3GP1</td>
<td>TUBE, electron: cathode-ray; type 3GP1.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V6</td>
<td>2J6SN7GT</td>
<td>TUBE, electron: type 6SN7GT.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V7</td>
<td>21884</td>
<td>TUBE, electron: thyratron; type 884</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V8</td>
<td>2J6SJ7</td>
<td>TUBE, electron: type 6SJ7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>v9</td>
<td>2J6SJ7</td>
<td>TUBE, electron: type 6SJ7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V10</td>
<td>2J5U4G</td>
<td>TUBE, electron: type 5U4G.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Vil</td>
<td>2J2X2</td>
<td>TUBE, electron: type 2X2.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td></td>
<td>V12 =| 2J6V6GT</td>
<td>TUBE, electron: type 6V6GT.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V13</td>
<td>2J6SJ7</td>
<td>TUBE, electron: type 6SJ7.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Vi14</td>
<td>2C4348H/R5</td>
<td>LAMP, glow: neon; 44 .w; double contact<br />
bayonet base; type 991.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>V15</td>
<td>2Z5952</td>
<td>LAMP, incandescent: pilot; 6.3 v; 0.15 amp;<br />
bayonet base; brown bead.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>L1<br />
L2</td>
<td>/G3</td>
<td>3F3630-1060A | COIL: peaking; 70-250 uh, to be varnish<br />
impregnated per spec CESL-44.</td>
<td></td>
<td>x</td>
</tr>
<tr>
<td>L3</td>
<td>3F3630-1060<br />
/Cl</td>
<td>COIL: peaking; 170 uh; 6 ohm; to be<br />
varnish impregnated per spec CESL-44.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>L4<br />
L5</td>
<td>|<br />
3F3630-1060A | COIL:<br />
/C2</td>
<td>peaking; 8.5 uh; 50 ohm; to be<br />
varnish impregnated per spec CESL-44.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>L6</td>
<td>3C317-39</td>
<td>CHOKE: filter; 19 h at 150 ma; 400 ohm.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Tl</td>
<td>2Z9613.276</td>
<td>TRANSFORMER,<br />
power.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>Fl</td>
<td>3Z1950</td>
<td>FUSE: 3 amp; 250 v.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>$1</td>
<td>3Z9826-34.1</td>
<td>SWITCH, rotary: DP3T; Y-attenuation.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>ae</td>
<td>3Z9826-34.2</td>
<td>SWITCH, rotary: DPDT; deflecting plate.</td>
<td></td>
<td>+</td>
</tr>
<tr>
<td>$3</td>
<td>3Z9825-62.33</td>
<td>SWITCH, rotary: SP3T; sync selector.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>S4</td>
<td>3Z9826-34</td>
<td>SWITCH, rotary: DP7T; frequency range.</td>
<td></td>
<td>+</td>
</tr>
<tr>
<td>S6</td>
<td>3ZK9846.4</td>
<td>SWITCH, toggle: SPDT; X-attenuation.</td>
<td></td>
<td>°</td>
</tr>
<tr>
<td>$7</td>
<td>|<br />
3Z9857.50</td>
<td>SWITCH, toggle: SPST; power.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td>$8</td>
<td>3Z9559</td>
<td>oh ele safety; normally open; 3 amp;<br />
v.</td>
<td></td>
<td>bs</td>
</tr>
<tr>
<td></td>
<td>3Z3285-2</td>
<td>HOLDER, fuse: finger operated.</td>
<td></td>
<td>"</td>
</tr>
<tr>
<td></td>
<td>3Z737-13</td>
<td>POST, binding: plain, with 142" base.</td>
<td></td>
<td>«</td>
</tr>
<tr>
<td></td>
<td>2Z7590-15</td>
<td>KNOB, bar: black; 1144" long, with brass<br />
insert.</td>
<td></td>
<td>*</td>
</tr>
<tr>
<td></td>
<td>2Z8659-6</td>
<td>SOCKET: octal; black or natural bakelite.</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

<sup>\*</sup> Stock available.

<sup>\*</sup> Stock available.

[Figure, page 49]

[Figure, page 50]

gure 22. Oscilloscope BC-1060-A, schematic diagram.

[Figure, page 51]

[Figure, page 52]

47 aS +e j i v Ne 2S a2 ' Ney. ifn Loa £ "eae qa

-% ~ a ' i! - a ?

Oscilloscope BC-1060-A, schematic diagram.

[Figure, page 53]

CHANGES No. 2

DEPARTMENT OF THE ARMY WasHINGTON 25, D. C., 26 October 1951

TM 11-2526, 11 November 1944, is changed as follows:

### 11.1 Differences in Models

(Added)

Oscilloscope BC-1060—A, bearing serial Nos. 1395 through 2186, is physically and electrically identical to all previous models of the equipment.

### 19. Calibrating the Instrument for Reading Voltages

- \* \* \* \* \* b. MnrHop oF CALIBRATION FOR SMALL A-C VOLTAGES.
  - \(1\) The method of calibration for small a-c voltages is essentially the same except that use is made of the internal amplifier. It is amportantu\\\_ \*°\>\* and gain controls.

\* \* \* +k \*

### 30.1. Visual Inspection

(Added)

After the unit has been disassembled, it is possible to inspect all of the parts and the wiring. Inspect the unit thoroughly for any abnormal conditions. If any are found, the cause of such conditions should be determined and the defects remedied before proceeding with t#ouble shooting.

- a\. Cassis. Examine the chassis for bent or broken plates, defective welds or rivets, dirt, corrosion, or other defects.
- b\. Wrrine. Examine for loose, defective, or broken wiring. Look for charring, loose connections, breaks in the insulation, or other evidence of damage.
- c\. Sockets. Inspect tube and electrolytic capacitor sockets for broken or excessively spread contacts. Examine the contacts for dirt, grease, or corrosion. Check socket mounting hardware to determine that the sockets are secured firmly to the chassis. Check the condition of all wiring to the sockets.

<!-- -->

- d\. Mounting Hardware. Examine all nuts, bolts, and other mounting hardware on the chassis to make sure that they are not loose.
- e\. Capacitors. Examine capacitors for signs of discoloration, leaks, bulges, dirt, loose mountings, or loose connections. Check for swelling or leaky electrolytic capacitors. Melted or oozing wax or other dielectric is a sign of damage to the part. Such capacitors should be removed for an electrical check and replaced with good ones if found to be faulty.
- jf. Ruststors. Examine resistors for blistering, discoloration, or other signs of overheating. Inspect leads and all other connections for corrosion, dirt, dust, looseness, or broken or trailing strands in the connecting wires. Discoloration of a resistor usually indicates that the component has been overheated or operated under overload conditions; this may indicate a defect in another component. Do not attempt to remove resistors that have pigtail connections. These connections may break at the point of entry into the body of the resistor and make the resistor useless.
- g\. TRANSFORMERS AND CuHoxss. Leakage of potting compound from chokes and transformers usually indicates a short-circuited or overloaded coil winding and possibly a defective resistor or capacitor.
- h\. Switches. Operate the switches on the front panel to each of their operating positions to determine that they work easily with no searching contacts. Examine switch contacts for evidence of corrosion, improper contact, or dirt.

### 30.2. Test Equipment Required for Trouble Shooting and Final Testing

(Added)

The following is a list of test equipment required for servicing Oscilloscope BC—1060-A:

Oscilloscope OS-8A/U, or equal.

[Figure, page 55]

Figure 11 (Added). Front panel, location of controls.

[Figure, page 56]

Figure 18 (Superseded). Right side of center panel, showing location of components.

Multimeter TS—352/U, or equal. Audio Oscillator TS-382/U, or equal. Square Wave Generator TS-583/U, or equal. Tube Tester TV—2/U, or equal.

### 30.3. Trouble-Shooting Procedures (Added)

Warning: When servicing Oscilloscope BC-— 1060—A, be extremely careful of the high voltages exposed. Disconnect the power source from the unit before making resistance measurements or before touching any parts with the fingers. Even with the power source disconnected, potentials as high as 600 volts still may be present across capacitors, particularly the electrolytic capacitors. Before touching any part of or making any repairs on the unit, short the part to ground. When making voltage measurements on exposed parts or terminals, use heavily insulated test probes. Keep one hand in pocket.

- a\. GENERAL. Before attempting to make any repairs or measurements, it is possible to save time and effort by observing the actions of the equipment. These visual indications will sectionalize the trouble so that the defective parts can be located quickly.
- b\. SxcrionaizAtion. The oscilloscope consists of a power supply section, a horizontal sweep section, and a vertical sweep section. The following

[Figure, page 57]

Figure 14 (Superseded). Left stde of center panel, showing location of components.

chart lists the visual indication and the probable location of the trouble.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Item</th>
<th>Indication</th>
<th>Probable location of trouble</th>
<th>locate the defective component.<br />
Before</th>
</tr>
&#10;<tr>
<td></td>
<td>1 | No spot on screen<br />
brightness turned up.</td>
<td>with | Power supply section or<br />
cathode ray tube.</td>
<td>attempting any measurements, check the<br />
tubes in that section for defects.<br />
(2) The following resistance readings are to</td>
</tr>
<tr>
<td></td>
<td>2 | No horizontal sweep with | Horizontal sweep ampli-<br />
internal or external syn-<br />
chronizing signal</td>
<td>fying section.<br />
;</td>
<td>be made with all front panel controls in<br />
:<br />
:<br />
ae<br />
a maximum<br />
and all<br />
:<br />
clockwise<br />
:<br />
position</td>
</tr>
<tr>
<td></td>
<td>3 | No horizontal sweep with | Horizontal oscillator sec-<br />
synchronizing<br />
internal<br />
signal.</td>
<td>tion.</td>
<td>and<br />
between<br />
tubes<br />
sockets<br />
their<br />
in<br />
indicated points and ground.</td>
</tr>
<tr>
<td></td>
<td>4 | No vertical sweep</td>
<td>Vertical amplifying sec-<br />
cin<br />
:</td>
<td>N<br />
In the table on page 6, the symbol C<br />
ote.<br />
indicates that a capacitor is in the circuit and<br />
varying measurements will result.<br />
The symbol</td>
</tr>
</tbody>
</table>

### c. LOCALIZATION.

- \(1\) After the trouble has been traced to a particular section, the next step is to attempting any measurements, check the
- 

cin indicates that a capacitor is in the circuit and : varying measurements will result. The symbol NC indicates no connection.

[Figure, page 58]

Figure 15 (Superseded). Rear view, showing location" of components.

[Figure, page 59]

Figure 16 (Superseded). Bottom view of chassis, showing location of components.

Pins—Resistance Tube 1 2 3 4 5 6 7 Vises eee 0 0 1,050 \| 2 meg 1, 050 30K 0 N 2s Foo 0 0 0 \| 10 meg 0 110K 0 Vosrrsee. ee 0 0 0 100K 500 C 0 Vari cere oe 0 0 0 15K 500 C 0 Mbwas 33-78 1.5 meg NC \| 5 meg 800K NC \| 5 meg 0 NOmcbe ne i eee 50K 9.5K \| 2 meg 380K 12K 0 Vise sae 470K 0 2, 400 0 10K NC 0 NG-2. ose eoe 0 0 1, 800 12K 1, 800 C 0 ge eS 0 0 1, 800 \| 2.2 meg 1, 800 C 0 Vidz 2230 NC C NC 105 NC 105 NC VIS Soe 800 NC NC SOOAIG eee ice eee ViI2s eee 0 \| Infinity C C 500K NC \| Infinity Vis Saereie 0 \| Infinity 120K 225K 120K 30K \| Infinity Vids 2 eens 0 tSO RK ee Pee eee eee ee eee 10 11 1.8 meg \| 1.5 meg

<sup>\*</sup> The reading on the cap of V11 is 1.6 meg.

[Figure, page 60]

Figure 16.1 (Added). Top view of chassis, showing location of components.

\(3\) Resistance measurements from indicated transformer terminal to ground are shown in the chart below:

\(4\) Set all controls to the positions indicated below. Make the voltage measurements indicated in the chart which follows:

Y DEFLECTION PLATE to AMPLIFIER X ATTENUATOR to 1:1

<sup>\*</sup> Plate cap connector is —1,100 and has no bearing on pin connections.

### scope BC-1060-A

The fact that \* \* \* authorized supply Introduction and Index. \* \* \*

33\. Identification Table of Parts for Oscillo- basis. The Department of the Army Supply Catalog applicable to the equipment covered in this manual is SIG 7&8 BC—1060. For an index

[Figure, page 63]

[Figure, page 64]

[Figure, page 65]

[Figure, page 66]

Figure 22 (Superseded). Oscilloscope BC-1060—A, schematic diagram. 970892 O - 51 (Face p. 10)

[Figure, page 67]

((AG 300.7 (24 Jul 51)\]

By ORDER OF THE SECRETARY OF THE ARMY:

Major General, USA The Adjutant General

OFFICIAL: J. LAWTON COLLINS WM. E. BERGIN Chief of Staff, United States Army

Tech Sve (1); Arm & Sve Bd (1); AFF Bd (ea Sve Test Sec) (1); AFF (5); AA Comd (2); OS Maj Comd (5); Base Comd (5); MDW (5); Log Comd (2); A (20); CHQ (2); FC (2); Sch (2) except 11 (25); Gen Dep (2); Dep'11 (20) except Sig Sec, Gen Dep (10); Tng Div (2); PE (10), OSD (2); Lab 11 (5); 4th & 5th Ech Maint Shops 11 (3); Two (2) copies to each of the following T/O & K's: 11-7N; 11-107; 11-127; 11-500 CA, CB, CC, CD, EC, EG, GA, IO; 11-537; 11-557; 32-500 HS, HW, HX; 11-587; 11-592; 11-597; SPECIAL DISTRIBUTION. For explanation of distribution formula, see SR 310-90-1.

[Figure, page 69]

## TECHNICAL MANUAL

TM 11-2526 C1

## OSCILLOSCOPE BC-—1060—A

CHANGES No. 1

DEPARTMENT OF THE ARMY Wasuineton 25, D. C., 21 November 1949

TM 11-2526, 11 November 1944, is changed as follows:

The classification RESTRICTED is removed from the manual.

### 1. Electrical Characteristics

### 2. Physical Characteristics

\* \* \* \* \* é. FINISH... - olive drab with black hardware or gray with black hardware

### 14. Y-Axis

Note. (Added.) On some Oscilloscopes BC-—1060-A, the DEFLECTION PLATE CONNECTIONS. switch referred to in this paragraph may be marked VERTICAL DEFLECTION PLATE CONNECTIONS or Y—DE-FLECTION PLATE CONNECTIONS. ;

\* \* \* \* \*

### 15. X-Axis

Note. (Added.) On some Oscilloscopes BC-—1060-A, the DEFLECTION PLATE CONNECTIONS switch referred to in this paragraph may be marked HORIZON-TAL DEFLECTION PLATE CONNECTIONS or X— DEFLECTION PLATE CONNECTIONS.

\* \* \* \* \*\*

16\. Sweep Generator

The sweep generator \* \* \* figures 5 and 6. a. SYNCHRONIZING. (Lom Holds these ee tee SYNC. INPUT terminal. (Some equipments have the EXTERNAL SYNC. INPUT input terminal marked EXTERNAL SYNC. SIGNAL.)

\* \* \* \* \*

\* \* \* d. EXTERNAL SYNC. SIGNAL INPUT. \* \* \* \* \*

Caution: Excessive synchronizing voltage \* \* \* and cause distortion. Three volts (peak to peak) should be the maximum external synchronizing signal ever used. The impedance of \* \* \* value given above. .

### 22. Cathode-Ray Tube Circuits (fig. 22)

a\. The cathode-ray tube \* \* \* intensity control (R76). These controls, along with R71, R72, R73, and R75, form a voltage divider and bleeder network across the negative high-voltage supply. The intensity control \* \* \* cathode-ray tube screen.

\* \* \* \* \*

### 24. Time-Base Generator

The time-base generator \* \* \* sawtooth in form. rapidity with \* \* \* the grid signal.

6\. Figure 12 gives \* \* \* to the grid. Tf no synchronizing voltage is applied, the discharge tube will start to conduct when its plate voltage rises to the firing potential. After firing, the plate voltage falls to the extinction potential E,;, conduction stops, and the cycle starts again. The \* \* + \* \# \* \* \* \* \*

<sup>E</sup> 4 Eb+ wi eS ee \> ag — = \_ a te \_ \<7 PG ae % af a Aor <sup>a</sup> Goer "\<i Ep vs Eg Ww Ja Sf i STATIC CONTROL 91H; i CHARACTERISTIC ge / Fa ia ei lan kee MMIC ae ete Ne de MA AEB rer as \| ¥ 7 FIRING POTENTIAL VARIES WHEN vs sf SYNCHRONIZING y / SIGNAL IS APPLIED 2 ae A <sup>\|</sup> ee \[\<2 \\ FIRING POTENTIAL : WITH D-C BIAS <sup>\|</sup> 1 Nee On ar E ex \| fas \| ans RUNNING Zee POTENTIAIG PERIOD te Bi ana TIME ——\> Esai <sup>é</sup> CAPACITOR \| 4p-c Grip VOLTAGE I BIAS CURVE \| SYNCHRONIZING SIGNAL APPLIED TO GRID TM 2526 C2-2

Figure 12. (Superseded.) Action of a synchronizing voltage applied to grid of gas triode.

### 96.1 (Added.) Transit Case

- a\. A transit case is furnished with some Oscillosecopes BC-1060—A as part of the equipment. This case provides a shock-absorbing, waterproof housing for the oscilloscope unit.
- b\. Physical characteristics of the transit case are as follows: Pigott i as Sen 17% in.

c\. Install the oscilloscope in the transit case with the rear (power cord and retainer bracket) toward the partition. It will not fit into the transit case in an incorrect position. Figure 12.1 shows the correct position.

Table I. Emergency tube replacement data.

\* \* \* \* \* Note. (Added.) The later procurements of Oscilloscope BC-1060-A contain tubes 6AG7Y, 2X2A, and 6V6GTY, instead of tubes 6AG7, 2X2, and 6V6GT, respectively, which are listed in the table above.

[Figure, page 72]

Figure 12.1 (Added.) Oscilloscope BC—-1060—A in the transit case.

### 33. (Superseded.) Identification Table of Parts for Oscilloscope BC-1060-A

The fact that a part is listed in this table is not sufficient basis for requisitioning the item. Requisitions must cite an authorized basis, such as T/O & E, T/A, T/BA, SIG 6, SIG 7 & 8, SIG 7-8-10, SIG 10, list of allowances of expendable material, or another authorized supply basis. available supply catalogs in the Signal portion of the Department of the Army Supply Catalog, see the latest issue of SIG 1, Introduction and Index. For an index of

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td></td>
<td>OSCILLOSCOPE<br />
BC—1060-A:<br />
BC-1060,<br />
3'' screen; 15%4'' hx 10%'' wd x 17"' over<br />
all; w/sweep<br />
ckt;<br />
deflection<br />
sensitivity<br />
w/amplifier 0.1 RMS v per inch Y-axis<br />
RMS<br />
X-axis<br />
term;<br />
per<br />
inch<br />
0.9<br />
v<br />
term; sweep generator range 15 to 30,000<br />
eye; input impedance Y-axis term 2 meg<br />
30 mmf, probe 1 meg 20 mmf, direct 9.4<br />
20 mmf; input impedance<br />
meg<br />
X-axis<br />
term 2 meg 45 mmf, direct 9.4 meg 20<br />
mmf; oper from 105-125 v, 50-60 cye.<br />
TECHNICAL MANUAL: TM 11-2526</td>
<td>Used<br />
in general<br />
for testing<br />
repair work.</td>
<td>3F 3630-1060<br />
through<br />
(Order</td>
</tr>
<tr>
<td></td>
<td>CABLE, power: Underwriters type SJ; two<br />
No. 18 AWG cond ea comprising 42 No.<br />
34 AWG strands; RC; color coded black<br />
and white.</td>
<td>Main primary power cord</td>
<td>AGO channels.)<br />
1B818.14</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR, fixed: paper; 4mf+20%—<br />
10%; 600 vdew; HS metal<br />
case; body<br />
dimen 3%' lg x 2%' wd x 1%6'' thk;<br />
JAN type CP70B1EP405V.</td>
<td>C12: Peaking circuit capacitor<br />
for linearity in V38-V4 am<br />
plifier input.<br />
B supply<br />
Low-voltage<br />
C41:<br />
filter.<br />
B supply<br />
Low-voltage<br />
C42:<br />
filter.</td>
<td>3DB4—-258</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR, fixed: paper; 4 mf+20%—<br />
10%; 1000 vdew; HS metal can; body<br />
dimen 3%'' h x 3%'' wd x 1%'' thk;2<br />
lug term<br />
solder<br />
1%''<br />
h, on<br />
pillar ins;<br />
JAN type CP70E1EG405V.</td>
<td>Low-voltage<br />
B supply<br />
filter<br />
imput capacitor.</td>
<td>3DB4-283</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR, fixed: mica; 68 mmf + 10%;<br />
500 vdew; max body dimen<br />
°4%4'' lg x<br />
1545/7 wd x %%o'' thk; bakelite case; JAN<br />
type CM20B680K.</td>
<td>C6: Y attenuator linearity<br />
©25: X attenuator linearity.</td>
<td>31K2068021</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR, fixed: mica; 150 mmf +10%;<br />
500 vdew; max body dimen<br />
°%4"' lg x<br />
wd x %e'' thk; molded<br />
bakelite<br />
1546'<br />
case; JAN type CM20B151K.</td>
<td>Sweep frequency range deter<br />
mining.</td>
<td>3K2015121</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR, fixed: mica; 620 mmf +5%;<br />
500 vdew; max body dimen<br />
5%64'' le x<br />
wd x %o'' thk; molded<br />
5364'<br />
bakelite<br />
case; JAN type CM30B621J.</td>
<td>Sweep frequency range deter<br />
mining.</td>
<td>31K3062 122</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR,<br />
mmf<br />
mica;<br />
1000<br />
fixed:<br />
+10%;<br />
vdew;<br />
max<br />
body<br />
dimen<br />
500<br />
5364' lo x 5344' wd x %o'' thk; bakelite<br />
case; JAN type CM30B102K.</td>
<td>Y attenuator linearity</td>
<td>313010221</td>
</tr>
<tr>
<td></td>
<td>CAPACITOR,<br />
mmf<br />
mica;<br />
2400<br />
fixed:<br />
+5%; 500 vdew; max body dimen 5364''<br />
lg x 5364' wd x %2'' thk; molded bakelite<br />
body; JAN type CM30B242J.</td>
<td>Sweep frequency range deter<br />
mining.</td>
<td>31K3024222</td>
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
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td>C8, C34</td>
<td>CAPACITOR, fixed: electrolytic;<br />
100 mf;<br />
50 vdew; body dimen 1!%6/' lg x !%6''<br />
diam; HS metal can; Solar No. M—50100.</td>
<td>C8: Cathode coupling<br />
V6<br />
cathode<br />
(pin<br />
6)<br />
C34:.<br />
coupling.</td>
<td>3DB100-18</td>
</tr>
<tr>
<td>C27 - |<br />
C3, C4, C24,<br />
pee</td>
<td>CAPACITOR,<br />
ceramic;<br />
rotary<br />
variable:<br />
type, single sect; 3 to 138 mmf; 500 vdew;<br />
2740!' Ig x 4%!' wd x<br />
1340'' thk; two<br />
diam mtg holes on 0.438''<br />
0.120''<br />
etr;<br />
type<br />
slot adj; JAN<br />
driver<br />
screw<br />
CV11B130.</td>
<td>C3: Y attenuator linearity<br />
C4: Y attenuator linearity.<br />
C24: X attenuator linearity.<br />
C27: V6 plate (pin 3) output<br />
linearity.</td>
<td>3D9013V—10</td>
</tr>
<tr>
<td>80<br />
era) |</td>
<td>CAPACITOR,<br />
ceramic;<br />
rotary<br />
variable:<br />
type, single sect; 7.5-—45 mmf; 500 vdew;<br />
body dimen 2%2'' lg x 4%4'' wd x 1%)!'<br />
adj; JAN type<br />
screw<br />
thk;<br />
driver slot<br />
CV11C450.</td>
<td>Probe voltage-divider capac- | 3D9045V—15<br />
itor.</td>
<td></td>
</tr>
<tr>
<td></td>
<td>| COIL,<br />
RF:<br />
wnd,<br />
wnd;<br />
universal<br />
single<br />
unshielded; 8.5 mh, 50 ohms DC resist<br />
1%' lg x %e'' OD x.<br />
25%.'' ID;<br />
ance;<br />
paper form, air core; mts vertically by<br />
single No. 6-382 stud; 2 solder lug term<br />
at top of coil form; DuMont No. 21-107,<br />
dwg DD-3819—-A-1,<br />
Teleradio Eng No.<br />
T6466A, Teleradio Eng No. CH-126-4.</td>
<td>V8 plate peaking<br />
L4:<br />
V9 plate peaking.<br />
L5:</td>
<td>3F3630—1060A/C2</td>
</tr>
<tr>
<td></td>
<td>COIL,<br />
RF: single<br />
wnd;<br />
wnd,<br />
bank<br />
un<br />
DC<br />
170 uh, 125 ma, 7 ohms<br />
shielded;<br />
resistance; 1%'' le x %6'' OD x %'' ID;<br />
varnish impr paper form, air core; 1 mtg<br />
stud No. 6-32 thd x %'' lg; ends of coil<br />
Eng No.<br />
extended<br />
for term;<br />
Teleradio<br />
CH-126-29<br />
alternate<br />
No.<br />
Tele<br />
14 or<br />
radio Eng No. CH-126-5 alternate No. |<br />
12 and No. T-6466C.</td>
<td>5A<br />
V3 plate peaking<br />
V4 plate peaking.<br />
tpe</td>
<td>3F3630-1060A/C1</td>
</tr>
<tr>
<td></td>
<td>COIL, RF: 4 pie wnd; unshielded; 11%42'' x<br />
%'' OD x %2'' ID; paper core; mts by<br />
stud No. 5-40 x %'' lg; steel bkt 1%6'' lg<br />
x 4/' wd x \%o"' thk supports term strip<br />
w/3 solder lugs mtd on side; Sickles FW<br />
part No. 18057 and DuMont part/dwg<br />
Eng<br />
21-105<br />
and<br />
No.<br />
Teleradio<br />
No.<br />
T-6466C,</td>
<td>V3 and V4 input linearity</td>
<td>CF3630—1060A/C3</td>
</tr>
<tr>
<td></td>
<td>CONNECTOR, plug: 2 flat parallel male<br />
blades cont; straight type; 1%.'' diam x<br />
114'' lg less cont; 15 amp 125 v, 10 amp<br />
steel body; Hubbell<br />
250 v; cylindrical<br />
No. 7057.</td>
<td>Primary power plug</td>
<td>6Z1727</td>
</tr>
<tr>
<td></td>
<td>CONNECTOR,<br />
round<br />
receptacle: single<br />
female<br />
locknut<br />
cont;<br />
straight,<br />
type;<br />
approx overall body dimen !%6'' lg x 34''<br />
diam; cylindrical, brass cad pl; Amphenol<br />
No. 80-C.</td>
<td>Probe receptacle</td>
<td>227235-1</td>
</tr>
<tr>
<td></td>
<td>COUPLING, flexible: ceramic base w/flex<br />
ible steel band; %%2'' thk base is 1'' sq,<br />
w/corners cut off; flexible 44'' band earry<br />
ing hub 4'' ID x %6'' OD x %o"' thk; 1''<br />
x 34'' thk; Millen No. 39002.</td>
<td></td>
<td>2Z1K3290-11</td>
</tr>
<tr>
<td>RE Sse</td>
<td>FUSE<br />
FU-50: cartridge;<br />
3 amp,<br />
250 v;<br />
glass body; ferrule term; 114'' lg x 14''<br />
diam overall.</td>
<td>Primary power fuse</td>
<td>3Z1950</td>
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
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td></td>
<td>HOLDER,<br />
fuse: extractor post type; for<br />
one No. 3AG cartridge fuse; molded black<br />
34'' diam x 234'' lg<br />
bakelite;<br />
straight;<br />
over-all; body threaded 14''—24 for panel<br />
mtg; 2 solder lug THEN Littelfuse<br />
No.</td>
<td>Primary power fuse holder</td>
<td>32Z3275-1</td>
</tr>
<tr>
<td></td>
<td>342001.<br />
KNOB, bar type: black bakelite; for 14''<br />
diam shaft; No. 8-32 set screw; Seed<br />
index line; white filled; 144'' lg x 34'' wd<br />
x %'' h over-all; Harry Davies Mold No.<br />
2300—A or No. 2300-R.</td>
<td>Panel controls knobst 22<br />
oo:</td>
<td>225838</td>
</tr>
<tr>
<td></td>
<td>UR Se Sie<br />
i<br />
bayonet<br />
double<br />
cont<br />
candelabra type; molded bakelite base;<br />
6-8 v 0.15 amp; 1%6'' h x 11%'' diam<br />
over-all; two mtg holes on opposite sides<br />
of base on 4'' rad; Morse FW type No.<br />
20.</td>
<td></td>
<td>4G5033.3/850</td>
</tr>
<tr>
<td></td>
<td>LAMP LM-52: incandescent; 6-8 v; 0.15<br />
amp; bulb T—3—% clear; 114' lg over-all;<br />
miniature bayonet base.</td>
<td>Power on-off indicator lamp</td>
<td>| 2Z5952</td>
</tr>
<tr>
<td></td>
<td>LEAD, test:<br />
Army-Navy<br />
RG—<br />
RF Cable<br />
59/U;<br />
approx<br />
lg excluding<br />
term;<br />
27''<br />
terminated w/Amphenol male plug No.<br />
80—M at one end, 2 alligator clips Mueller<br />
Elee type No. 600S at other end; one<br />
alligator clip attached to a lead approx<br />
4¥4'' le, other alligator clip attached to a<br />
4:1 attenuator in bakelite housing 3'' lg<br />
x %4'' diam; Sig C dwg No. SC—E-15099A,<br />
Joint Army-Navy spec JAN-—C-17-A.</td>
<td>Prope lead see see acs st ee</td>
<td>3E7259-1</td>
</tr>
<tr>
<td></td>
<td>LIGHT,<br />
diam<br />
with<br />
indicator:<br />
%''<br />
lens;<br />
green jewel; for miniature bayonet base<br />
type lamp; open frame; brass nickel pl;<br />
over-all dimen 1%'' lg x 14%4'' wd x 1%6''<br />
d; Dialeo No. 810BSG.</td>
<td>Power on-off indicator</td>
<td>| 225883</td>
</tr>
<tr>
<td></td>
<td>POST, binding: screw; no engraving; 7342''<br />
diam x 1'' lg extended; Eby No. 7644<br />
"Admiral" 8S.</td>
<td>Panel-mounted binding posts |</td>
<td>3Z737—-4.8</td>
</tr>
<tr>
<td></td>
<td>REACTOR: filter choke, 19 hy, 150° ma;<br />
HS metal<br />
vacuum<br />
varnish<br />
impr,<br />
case,<br />
5738 turns No. 31 wire; 34' lg x 3'' wd x<br />
3%'' h; four !%2'' mtg studs on 244'' x 234'<br />
mtg/c; 2 solder lug term on bottom<br />
of<br />
case; Industrial Transf part No. RC-S1.</td>
<td>Low-voltage B supply filter 3C575Z1-1</td>
<td></td>
</tr>
<tr>
<td>R6, R18, R21, R46, |<br />
R50.</td>
<td>RESISTOR, fixed: comp; 47 ohms +10%;<br />
% w; max body dimen 0.468'' lg x 0.249'<br />
diam; JAN type RC20BF470K.</td>
<td>R6: V1<br />
sup- |<br />
grid<br />
parasitic<br />
pressor.<br />
R18: V3 grid parasitic<br />
sup<br />
pressor.<br />
R21: V4 grid parasitic<br />
sup<br />
pressor.<br />
R46: V8 grid parasitic<br />
sup<br />
pressor.<br />
R50: V9 grid parasitic<br />
sup<br />
pressor.</td>
<td>3RC20BF470K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR, fixed: comp, 100 ohms +5%;<br />
% w; max body dimen 0.468'' lg x 0.249''<br />
diam; JAN type RC20BF111J.</td>
<td>R10: Minimum<br />
Y<br />
limiting<br />
gain in V2 input.</td>
<td>3RC2Z0BF111J</td>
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
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>| Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td></td>
<td>RESISTOR, fixed: WW; noninductive; 500<br />
ohms +10%; 5 w; 1%2'' lg x o'' diam;<br />
Sprague '"Koolohm"' #5NI.</td>
<td>V3 and V4 cathode bias</td>
<td>as<br />
32Z6050-149<br />
—*</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp;<br />
ohms<br />
1,000<br />
fixed:<br />
+10%; % w; max body dimen 0.468'<br />
lg, 0.249' diam; JAN type RC20BF102K.</td>
<td>R38: V7 cathode.</td>
<td>3RC20BF102K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
1,500<br />
fixed:<br />
+10%; % w; max body dimen 0.468"<br />
lg, 0.249'' diam; JAN type RC20BF152K.</td>
<td>V6 cathode<br />
(pin 3) bias di<br />
vider.</td>
<td>3RC20BF152K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
1,800<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750'' lg,<br />
0.280'' diam; JAN type RC30BF182K.</td>
<td>V8 and V9 cathode bias</td>
<td>3RC30BFI8S2K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp;<br />
ohms<br />
2,200<br />
fixed:<br />
+10%; % w; max body dimen 0.468" lg,<br />
0.249'' diam; JAN type RC20BF222K.</td>
<td>V7 cathode bias divider</td>
<td>3RC20BF222K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
2,400<br />
fixed:<br />
+5%; 1 w; max body dimen 0.750" Ig,<br />
0.280' diam; JAN type RC30BF242J.</td>
<td>V3 and V4 input peaking ~~</td>
<td>3RCZ0BF242J</td>
</tr>
<tr>
<td></td>
<td>WW; _ noninductive;<br />
RESISTOR,<br />
fixed:<br />
+10%; 5 w;.1%'' lg x %"'<br />
3,500 ohms<br />
diam; Sprague part #5NI glazed.</td>
<td>R23: V3 output linearity—<br />
R24: V4 output linearity.</td>
<td>3Z6350—40</td>
</tr>
<tr>
<td>Beane</td>
<td>RESISTOR, ~ fixed:<br />
8,200 . ohms<br />
comp;<br />
+10%; 44 w; max body dimen 0.468' lg,<br />
0.249"' diam; JAN type RC20BF822K.</td>
<td>V6 cathode (pin 3) bias~</td>
<td>3RC20BF822K</td>
</tr>
<tr>
<td>er<br />
(2 ae<br />
Aa</td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
10,000<br />
fixed:<br />
+10%; 2 w; max body dimen 1.787' lg,<br />
0.405'' diam; JAN type<br />
RC40BF 103K.</td>
<td>V3 and V4 input peaking—</td>
<td>3RC40BF103K</td>
</tr>
<tr>
<td>R29, R30, R43, R65</td>
<td>RESISTOR,<br />
10,000 ohms +<br />
comp;<br />
fixed:<br />
_|<br />
10%; 1 w; max body dimen 0.750' lg,<br />
0.280' diam; JAN type<br />
RC30BF 103K.</td>
<td>R29;<br />
V6<br />
plate<br />
(pin 2) de<br />
coupling.<br />
R30: V6 plate (pin 2) dropping<br />
and load.<br />
R43: V6 cathode (pin 6) bias.<br />
High-voltage B supply<br />
R65:<br />
filter.</td>
<td>3RC30BF103K</td>
</tr>
<tr>
<td></td>
<td>10,000 ohms +<br />
RESISTOR, fixed: comp;<br />
10%; % w; max body dimen 0.468' lg, |<br />
0.249'' diam; JAN type RC20BF1038K.</td>
<td>| V7 grid current limiting</td>
<td>3RC20BF103K</td>
</tr>
<tr>
<td></td>
<td>WW;<br />
RESISTOR,<br />
15,000 ohms +<br />
fixed:<br />
5%; 10 w; 12%2'' lg x 1%2"' diam; Sprague<br />
No. 10KT.</td>
<td>V3 and V4 screen grid drop<br />
ping.<br />
eee</td>
<td>3Z6615-12</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp; 20,000 ohms +<br />
fixed:<br />
5%; % w; max body dimen 0.468' lg,<br />
0.249' diam; JAN type RC20BF203J.</td>
<td>Yattenuaton<br />
os.</td>
<td>3RC20BF203I</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
22,000 ohms +<br />
comp;<br />
fixed:<br />
10%; % w; max body dimen 0.468'' lg,<br />
0.249' diam; JAN type RC20BF2z23K.</td>
<td>R54: V8 output peaking- —_ ~~~<br />
R55: V9 output peaking.</td>
<td>3RC20BF223K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp; 33,000 ohms +<br />
fixed:<br />
10%; % w; max body dimen 0.468' lg,<br />
0.249' diam; JAN type RC20BF33K.</td>
<td>Test signal voltage divider</td>
<td>3RC20BF33K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
WW; 40,000<br />
ohms +<br />
fixed:<br />
5%; 5 w; 1%' lg x %e'' diam; Sprague<br />
No. 5-K.</td>
<td>R52: V8 output peaking ~~<br />
R53: V9 output peaking.<br />
—</td>
<td>3Z6640-12</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp; 82,000 ohms +<br />
fixed:<br />
10%; 4% w; max body dimen 0.468'' lg,<br />
0.249'' diam; JAN type RC20BF823K.</td>
<td></td>
<td>3RC20BF823K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
82,000<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750'' lg,<br />
0.280'' diam; JAN type RC30BF823K.</td>
<td></td>
<td>3RC30BF823K</td>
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
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td>Hi<br />
ARIEUD) ees are</td>
<td>See 3 RESISTOR,<br />
ohms<br />
comp;<br />
82,000<br />
fixed:<br />
+10%; 2 w; max body dimen 1.78'' lg,<br />
0.405'' diam; JAN type RC40BF823K.</td>
<td>R37: V7<br />
cathode<br />
bias<br />
net<br />
work.<br />
R51: V8 and V9 screen grid<br />
dropping.</td>
<td>3RC40BF823K</td>
</tr>
<tr>
<td>Na<br />
| AsV,<br />
8 aga 3 a</td>
<td>RESISTOR,<br />
comp;<br />
100,000 ohms<br />
fixed:<br />
+10%; % w; max body dimen 0.468' lg,<br />
0.249"' diam; JAN type RC20BF104K.</td>
<td>V6 grid (pin 1) synchronizing<br />
voltage dropping.</td>
<td>3RC20BF104K</td>
</tr>
<tr>
<td>R16, R45, R62, R63,<br />
R66, R68.</td>
<td>RESISTOR,<br />
comp;<br />
ohms<br />
100,000<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750'' lg,<br />
0.280'' diam; JAN type RC30BF104K.</td>
<td>R16: V4 grid decoupling and<br />
bias dropping.<br />
R45: V8 grid bias dropping<br />
and decoupling.<br />
R62: Voltage<br />
dropping<br />
for<br />
positioning controls.<br />
R63: Positioning control bias<br />
bleeder.<br />
B power<br />
R66: High-voltage<br />
supply filter.<br />
R68: V14 series resistor.</td>
<td>3RC30BF104K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
comp;<br />
ohms<br />
180,000<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750'' lg,<br />
0.280'' diam; JAN type RC30BF184Kk.</td>
<td>High-voltage B supply bleeder<br />
network.</td>
<td>3RC30BF184K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
220,000<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750' lg,<br />
0.280' diam; JAN type RC30BF224K.</td>
<td>R71: High-voltage B supply<br />
bleeder network.<br />
R73: High-voltage<br />
B supply<br />
bleeder network.</td>
<td>3RC30BF224K</td>
</tr>
<tr>
<td>RoaRss: R78</td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
240,000<br />
fixed:<br />
+5%; % w; max body dimen 0.468" lg,<br />
0.249'' diam; JAN type RC20BF244J.</td>
<td>aoe<br />
Roe Yeattenua bone. =<br />
R33: X attenuator.<br />
R78: Probe voltage divider.</td>
<td>3RC20BF 2445</td>
</tr>
<tr>
<td>R1, R36, R64, R67,<br />
R69, R72.<br />
Nee</td>
<td>RESISTOR,<br />
ohms<br />
comp;<br />
470,000<br />
fixed:<br />
+10%; 1 w; max body dimen 0.750' lg,<br />
0.280' diam; JAN type RC380BF474K.</td>
<td>R1: Intensity modulation in<br />
put loading.<br />
R36: V7 minimum plate load.<br />
R64: V5 control grid decou<br />
pling.<br />
R67: V13 plate load.<br />
R69: V13 screen grid bleeder.<br />
R72: High-voltage B supply<br />
bleeder.</td>
<td>3RC30BF474K</td>
</tr>
<tr>
<td>a<br />
REY G02<br />
FS</td>
<td>RESISTOR,<br />
comp;<br />
ohms<br />
680,000<br />
fixed:<br />
+5%; % w; max body dimen 0.468' lg,<br />
0.249"' diam; JAN type RC20BF684J.</td>
<td>Probe voltage divider</td>
<td>3RC20BF684J</td>
</tr>
<tr>
<td>FEZ O Bes ee</td>
<td>RESISTOR, fixed: comp; 1.5 meg +10%;<br />
% w; max body dimen 0.468'' Ig, 0.249''.<br />
diam; JAN type RC20BF155K.</td>
<td>V6 grids (pins 1) return] 2222</td>
<td>3RC20BF 155K</td>
</tr>
<tr>
<td>R2,<br />
R38,<br />
R42.<br />
ne</td>
<td>R7, R32, | RESISTOR, fixed: comp; 2meg +5%; % w;<br />
max body dimen 0.468' lg, 0.249'' diam;<br />
JAN type RC20BF205J.</td>
<td>R2: Y attenuator "<br />
R3: Y attenuator.<br />
R7: V1 grid return.<br />
R32: X attenuator.<br />
R42: V6 grid (pin 4) return.</td>
<td>3RC20BF205J</td>
</tr>
<tr>
<td>RAO<br />
Sona ve</td>
<td>RESISTOR, fixed: comp; 2.2 meg +5%;<br />
¥y w; max body dimen 0.468' lg, 0.249'<br />
diam; JAN type RC20BF225J.</td>
<td>V9 grid (pin 4) return</td>
<td>3RC20BF225J</td>
</tr>
<tr>
<td>12h | Soe Sa eae eae</td>
<td>RESISTOR, fixed: comp; 3.8 meg +10%;<br />
% w; max body dimen 0.468' lg, 0.249/'<br />
diam; JAN type RC20BF335K.</td>
<td>V7 plate linearity and timing -</td>
<td>3RC20BF335K</td>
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
<th>Ref symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td>R56, R57, R60, R61_|</td>
<td>RESISTOR, fixed: comp; 4.7 meg +10%;<br />
¥% w; max body dimen 0.468' lg, 0.2497'<br />
diam; JAN type RC20BF475K.</td>
<td>X positioning<br />
R56:<br />
control<br />
isolating.<br />
Y positioning<br />
R57:<br />
control<br />
isolating.<br />
X positioning<br />
R60:<br />
control<br />
isolating.<br />
Y positioning<br />
R61:<br />
control<br />
isolating.</td>
<td>3RC20BF475K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
fixed: comp; 10 meg +10%;<br />
% w; max body dimen 0.468'' lg, 0.2497'<br />
diam; JAN type RC20BF106K.</td>
<td>V2 control grid return</td>
<td>3RC20BF 106K</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
(potentiomcter):<br />
variable<br />
1,000 ohms +10%;'2 w; 3 solder<br />
comp;<br />
lug term; enclosed metal case 1%.5'' diam<br />
x %6'' d; round metal shaft %'' diam x<br />
%'' le FMS; AB type JW.</td>
<td>Y GAIN control 22<br />
eee<br />
Ms</td>
<td>3Z7310-63</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
comp; 1,000 ohms +10%; 2 w; 3 solder<br />
lug term; enclosed metal case 1%.'' diam<br />
x %o6'' d; round metal shaft slotted 4''<br />
diam x %'' lg FMS; AB type JW.</td>
<td>Sweep frequency adjustment|</td>
<td>3Z7310-64</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
comp; 10,000 ohms +10%; 2 w; 3 solder<br />
lug term; enclosed metal case 14%.6'' diam<br />
x %»'' d; round metal shaft 4'' diam x<br />
%'' lg FMS; AB type JW.</td>
<td>Xi GALIN® controls. See</td>
<td>3Z7410-101</td>
</tr>
<tr>
<td>Pil tay oe se coke</td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
comp; 25,000 ohms +10%; 2 w; 8 solder<br />
lug term; enclosed metal case 14.4'' diam<br />
x %.'' d; round metal shaft slotted, 14''<br />
diam x 4'' lg FMS; AB type JW.</td>
<td>R19: V3 and V4 cathode bias<br />
adjustment.<br />
R47: V8 and V9 cathode bias<br />
adjustment.</td>
<td>377425-60</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
comp; 200,000 ohms + 10%; 2 w; 3 solder<br />
lug term; enclosed metal case, 14.6'' diam<br />
x %»'' d; round metal shaft %4/' diam x<br />
%'' lg FMS; AB type JW.</td>
<td>SYNC<br />
SIGNAL<br />
amplitude<br />
and polarity control.</td>
<td>3Z7498-20.18</td>
</tr>
<tr>
<td></td>
<td>(potentiometer) :<br />
RESISTOR,<br />
variable<br />
+10%; 2.w; 3 solder lug<br />
comp; 4 meg<br />
term; enclosed metal case, 1%6'' diam x<br />
%o6'' d; round metal shaft 4'' diam x %''<br />
lg FMS; AB type JW.</td>
<td>FREQUENCY<br />
VERNIER<br />
control.</td>
<td>3Z7499—4,2</td>
</tr>
<tr>
<td></td>
<td>RESISTOR, variable (dual potentiometer) :<br />
comp; 4 meg ea sect + 10%; 2 w; 3 solder<br />
lug term; enclosed metal case 14.6' diam<br />
x 11%6»'' d; round metal shaft 4'' diam x<br />
i" lg FMS; AB type JW.</td>
<td>R58: X—POSITION control.<br />
R59: Y—POSITION control.</td>
<td></td>
</tr>
<tr>
<td>|</td>
<td>(potentiometer) :<br />
RESISTOR,<br />
variable<br />
comp; 500,000 ohms +10%; 2 w; 3 solder<br />
lug term; enclosed metal case 14%.'' diam<br />
x %6'' d; round metal shaft 4/' x %'' lg<br />
FMS; AB type JW.</td>
<td>Voltage regulator adjustment<br />
in V13 control grid circuit.</td>
<td>3Z7498—50.87</td>
</tr>
<tr>
<td></td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
comp; 500,000 ohms + 10%; 2 w; 3 solder<br />
lug term; enclosed metal case 144.6'' diam<br />
x %6.6'' d; round metal shaft 4'' diam x<br />
%'' lg FMS; AB type JW.</td>
<td>FOCUS control for grid (pin 4)<br />
of V5.</td>
<td>3Z7498-50.88</td>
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
<th>Ret symbol</th>
<th>Name of part and description</th>
<th>Function of part</th>
<th>Signal Corps stock No.</th>
</tr>
&#10;<tr>
<td></td>
<td>RESISTOR,<br />
(potentiometer):<br />
variable<br />
100,000 ohms +10%; 2 w; 3 solder lug<br />
term; enclosed metal case 146'' diam x<br />
%6'' d; round metal shaft 4'' diam x %''<br />
lg FMS; AB type JW.</td>
<td>INTENSITY control for grid<br />
(pin 5) of V5.</td>
<td>3Z7480-103</td>
</tr>
<tr>
<td></td>
<td>SCALE: calibrated disk for CRT; 0.020'<br />
OD; black<br />
thk cellulose nitrate<br />
21%6''<br />
lines to form 1'' sq which are subdivided<br />
in 0.1''; White-head and Hoag No. 27-2.</td>
<td>For voltage comparison meas<br />
urements<br />
cathode-ray<br />
on<br />
tube face.</td>
<td>3F363-1060A/D1</td>
</tr>
<tr>
<td></td>
<td>SOCKET, tube: std 4 cont; cad pl steel<br />
ring; mtg plate has 2 slotted holes to fit<br />
1%'' to 1%'' mtg/c; round steatite body;<br />
Amphenol No. RSS4M.</td>
<td>lea sata<br />
'Hor ctuiberV</td>
<td>278674.144</td>
</tr>
<tr>
<td>X1 through X4, X6<br />
through X10, X12,<br />
X13.</td>
<td>SOCKET, tube: octal; 1 piece saddle mtg;<br />
two 5%' mtg holes, 114'. mtg/e; round<br />
mica filled bakelite body 1%4'' diam x 1'<br />
cont, cad pl; Am<br />
h; phosphor-bronze<br />
phenol No. MIP-8T.</td>
<td>For tubes VI through V4, V6<br />
through V10, V12, and V13.</td>
<td>2Z8678.74</td>
</tr>
<tr>
<td></td>
<td>SOCKET, tube: 11 prong; axial guide pin<br />
diam<br />
mts<br />
type;<br />
1%''<br />
chassis<br />
hole<br />
in<br />
body<br />
secured<br />
w/locking<br />
bakelite<br />
ring;<br />
12340' diam x 11%4,4'' d over-all; phosphor<br />
bronze cont; Cinch part/dwg No. 9452.</td>
<td>For cathode-ray tube V5</td>
<td>2Z8681.11</td>
</tr>
<tr>
<td></td>
<td>SWITCH, push: DPST; single sect; molded<br />
black bakelite body; 1%4'' lg x 1%6'', wd<br />
x 1%'' h; AH&amp;H No. 81084.</td>
<td>sates oes<br />
Satenv interlocks</td>
<td>3Z9824-31.35</td>
</tr>
<tr>
<td></td>
<td>SWITCH, rotary: 1 pole, 3 position; bake<br />
lite body; over-all body dimen 2'' lg x<br />
1%4'' wd x 14'' d; mtg bushing %''—32<br />
thd x %'' lg, steel shaft %4'' diam x %4'' lg;<br />
Oak 18597—H-1.</td>
<td>SYNC SELECTORS 202.2</td>
<td>3Z9825-62.33</td>
</tr>
<tr>
<td></td>
<td>SWITCH, rotary: 2 pole, 2 position; 2 sect;<br />
bakelite body; over-all body dimen oval<br />
1%'' x 13%,4'' OD; Oak type No. H per<br />
DuMont No. DD—942—A-2.</td>
<td>Y—DEFLECTION<br />
S2:<br />
PLATE CONNECTIONS.<br />
X—DEFLECTION<br />
85:<br />
PLATE CONNECTIONS.</td>
<td>3Z9826—34.2</td>
</tr>
<tr>
<td></td>
<td>SWITCH, rotary: 2 pole, 3 position; 2 sect;<br />
bakelite body; over-all body dimen 1%''<br />
diam x 2%.'' lg; mtg by bushing %'' lg<br />
x %''-32 thd; Modern Electronics<br />
No.<br />
203.</td>
<td>Y—ATTENUATOR<br />
control_</td>
<td>3Z9825—106.2</td>
</tr>
<tr>
<td></td>
<td>SWITCH, rotary: 2 pole, 7 position; 2 sect;<br />
bakelite body; over-all body dimen oval<br />
OD; Oak type<br />
1%' x<br />
13%,'<br />
H,<br />
No.<br />
DuMont dwg No. DD944—A-1.</td>
<td>FREQUENCY<br />
RANGE<br />
selector.</td>
<td>| 3Z9826-34</td>
</tr>
<tr>
<td></td>
<td>SWITCH,<br />
SPST; 500 v RMS,<br />
6<br />
toggle:<br />
amp; plastic body; 1%2'' lg x ?%2'' wd x<br />
2340'' d over-all; 2 solder lug term; single<br />
hole mtg; JAN type ST-16A.</td>
<td>POWER-ON switches sso 2</td>
<td>3Z9863-16A</td>
</tr>
<tr>
<td></td>
<td>SWITCH, toggle: SPDT; 500 v RMS, 6<br />
amp, phenolic; !%2'' Ig x ?342'' wd x 7342'"<br />
d over-all; 3 solder lug term; single hole<br />
mtg; JAN type ST-16D.</td>
<td>X—ATTENUATOR control</td>
<td>3Z9863-16D</td>
</tr>
</tbody>
</table>

Note. Serial numbers 458 through 1207 on Order No. 1701-Phila-49-2 of Oscilloscope BC-1060-A are changed as follows: The value of C49 (lower left handportion of diagram) is 7.5-45 mmf 500V and tubes 6AG7, 6V6GT, and 2X2, are 6AG7Y, 6V6GTY, and 2X2A, respectively.

\[AG 300.7 (13 Oct 49)\]

By ORDER OF THE SECRETARY OF THE ARMY:

Major General The Adjutant General

EDWARD F. WITSELL Chief of Staff, United States Army

Tech Sv (2) except 11 (50); Arm & Sv Bd (1); AFF Bd (ea Sv Test Sec) (1); AFF (5); OS Maj Comd (5); Base Comd (3); MDW (5); A (5); CHQ (2); FC (2); Sch (2) except 11 (10); Gen Dep (2); Dep 11 (5); Tng Div (2); PE (10), OSD (2); Lab 11 (2); 4th & 5th Ech Maint Shops 11 (2); Two (2) copies to each of the following T/O & E's: 11-7; 11-47; 11-57; 11-107; 11-127; 11-357 (A, B, C, E); 11-587; 11-592; 11-597; 11-617 (A, B, C, D, E, F, G); SPECIAL DISTRIBUTION. For explanation of distribution formula, see SR 310-90-1.

Note. Serial numbers 458 through 1207 on Order No. 1701-Phila-49-2 of Oscilloscope BC-1060—-A are changed as follows: The value of C49 (lower left handportion of diagram) is 7.5-45 mmf 500V and tubes 6AG7, 6V6GT, and 2X2, are 6AG7Y, 6V6GTY, and 2X2A, respectively.

\[AG 300.7 (13 Oct 49)\]

By ORDER OF THE SECRETARY OF THE ARMY:

Major General The Adjutant General

## OFFICIAL: J. LAWTON COLLINS

EDWARD F. WITSELL Chief of Staff, United States Army

Tech Sv (2) except 11 (50); Arm & Sv Bd (1); AFF Bd (ea Sv Test Sec) (1); AFF (5); OS Maj Comd (5); Base Comd (3); MDW (5); A (5); CHQ (2); FC (2); Sch (2) except 11 (10); Gen Dep (2); Dep 11 (5); Tng Div (2); PE (10), OSD (2); Lab 11 (2); 4th & 5th Ech Maint Shops 11 (2); Two (2) copies to each of the following T/O & E's: 11-7; 11-47; 11-57; 11-107; 11-127; 11-357 (A, B, C, E); 11-587; 11-592; 11-597; 11-617 (A, B, C, D, E, F, G); SPECIAL DISTRIBUTION. For explanation of distribution formula, see SR 310—-90-1.

(vS AON 1) O€E

OWA

### Add the following note to figure 22:

Note. Serial numbers 458 through 1207 on Order No. 1701-Phila-49-2 of Oscilloscope BC-1060-A are changed as follows: The value of C49 (lower left handportion of diagram) is 7.5-45 mmf 500V and tubes 6AG7, 6V6GT, and 2X2, are 6AG7Y, 6V6GTY, and 2X2A, respectively.

\[AG 300.7 (13 Oct 49)\]

BY ORDER OF THE SECRETARY OF THE ARMY:

Major General The Adjutant General

OFFICIAL: J. LAWTON COLLINS EDWARD F. WITSELL Chief of Staff, United States Army

### DisTRIBUTION:

Tech Sv (2) except 11 (50); Arm & Sv Bd (1); AFF Bd (ea Sv Test Sec) (1); AFF (5); OS Maj Comd (5); Base Comd (3); MDW (5); A (5); CHQ (2); FC (2); Sch (2) except 11 (10); Gen Dep (2); Dep 11 (5); Tng Div (2); PE (10), OSD (2); Lab 11 (2); 4th & 5th Ech Maint Shops 11 (2); Two (2) copies to each of the following T/O & E's: 11-7; 11-47; 11-57; 11-107; 11-127; 11-357 (A, B, C, E) ; 11-587; 11-592; 11-597; 11-617 (A, B, C, D, E, F, G); SPECIAL DISTRIBUTION. For explanation of distribution formula, see SR 310—90-1. a

# About this edition

TM 11-2526 — TM 11-2526 — Oscilloscope BC-1060-A

Public domain (U.S. Government work)

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/tm112526oscillos00unse
