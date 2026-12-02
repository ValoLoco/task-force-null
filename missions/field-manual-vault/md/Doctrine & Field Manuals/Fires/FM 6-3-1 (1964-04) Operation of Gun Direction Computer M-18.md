---
id: "fm_6-3-1_1964-01"
designation: "FM 6-3-1"
title: "Operation of Gun Direction Computer M-18"
edition_date: "1964-04-01"
status: "superseded"
branch: "army"
pub_type: "FM"
collection: "historic"
family: "Doctrine & Field Manuals"
group: "Fires"
category: "fires"
distribution_statement: "Public domain (U.S. Government work)"
source_url: "https://archive.org/details/FM_6_3_1_O_G_D_C_M_18_1964"
pdf: "https://files.trex-arms.com/pdf/army/legacy/fm/fm_6-3-1_1964-01.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=fm_6-3-1_1964-01"
---

> Text-only Markdown of *FM 6-3-1 Operation of Gun Direction Computer M-18*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=fm_6-3-1_1964-01

# FM 6-3-1 — Operation of Gun Direction Computer M-18

MHI :5. tJV9 Opy t ' \J % Copy **3-**

**FM 6m3m1**

**DEPARTMENT OF THE ARMY FIELD MAN** U A **<sup>L</sup>**

## OPERATION OF GUN DIRECTION COMPUTER M18 CANNON APPLICATION

**HEADQUARTERS, DEPARTMENT OF THE ARMY APRIL 1964**

[Figure, page 1]

### OPERATION OF GUN DIRECTION COMPUTER M18 twit) CANNON APPLICATION

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th></th>
<th>Paragraph</th>
<th>Puae</th>
</tr>
&#10;<tr>
<td>CHAPTER</td>
<td>1. GENERAL</td>
<td>1,2</td>
<td>2</td>
</tr>
<tr>
<td>2.</td>
<td>EQUIPMENT</td>
<td>3-9</td>
<td>3</td>
</tr>
<tr>
<td>3.</td>
<td>OPERATOR PROCEDURES</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Section I.</td>
<td>General</td>
<td>10-15</td>
<td>9</td>
</tr>
<tr>
<td>II.</td>
<td>Operator instructions<br />
16-22</td>
<td></td>
<td>17</td>
</tr>
<tr>
<td>4.<br />
CHAPTER</td>
<td><br />
INPUT SELECTION MATRIX-</td>
<td>23,24</td>
<td>19</td>
</tr>
<tr>
<td>5.</td>
<td>SAMPLE PROBLEMS<br />
25-33</td>
<td></td>
<td>48</td>
</tr>
<tr>
<td>I.<br />
APPENDIX</td>
<td>REFERENCES</td>
<td></td>
<td>72</td>
</tr>
<tr>
<td>II.</td>
<td><br />
AMMUNITION REFERENCE DATA</td>
<td><br />
</td>
<td>73</td>
</tr>
</tbody>
</table>

# CHAPTER I — GENERAL

This manual provides the detailed instruc- and nonnuclear warfare. tions for personnel who are required to operate c. Users of this manual are encouraged to the gun direction computer M18 (FADAC) in submit recommended changes or comments to the cannon application. Operator instructions, gun direction computer M18 in the program as- AKPSIPL, U.S. Army Artillery and Missile sociated functions. School, Fort Sill, Okla.

- I. **Purpose** *b.* This manual is applicable to both nuclear
- which are not dependent on the cannon trajec- improve the manual. Comments should be tory program, are contained in FM 6-3 and TM keyed to the specific page, paragraph, and line 9-1220-221-10/1. of the text in which the change is recommended. **2. Scope** Reasons should be provided for each comment. a. This manual covers the operation of the Send comments to Commandant, ATTN:

# CHAPTER 2 — EQUIPMENT

- 
- tered, the revision number of the program, and repeated (7, fig. 1). the security classification.
- 

<!-- -->

- projectile in flight. From the battery position and target coordinates, the computer determines the range and azimuth to the target. The output is displayed by the computer. computer selects the proper propelling charge *d.* The computer solves the problem by using
- computer simulates the trajectory by integrat- Turning the computer off does not erase infor-

3\. General flight; with gravity, weather, and aerodynamic This chapter contains a description and com- drag acting on the projectile. The battery posi- putational sequence for the computer. tion, muzzle velocity and quadrant elevation are used as the initial conditions for the integra-4. Description of Tapes tion. The acceleration of the projectile is integrated to find its velocity. The velocity of the Each program tape for cannon application Each program p tatopen for cannon application projectile is further integrated to determine its contains computations for trajectory solution location. At each integration, factors pertain- location. At each integration, factors pertain- for two cannon calibers for predicted fire, reg- ing to the projectile and the weather are ap- istration corrections, polar and rectangular re- plied to determine a new location, acceleration, plot, and survey routine. Specific information and velocity for continuing the integration. (5 and velocity for continuing the integration. (5 and 6, fig. 1). At each integration the location a. The first caliber on the program tape is of the projectile is compared with the target associated with those batteries set up by de- altitude. When the computed altitude of the propressing the "1" button. The second caliber is jectile passes below the altitude of the target, associated with those batteries set up by de- the integration stops and a miss distance is pressing the "2" button. computed from the initial range. If the miss *b.* The program entered in the computer's distance is less than 10 meters, final corrections memory is determined during the test of the are applied as indicated in c below. If the miss .permanent portion of the computer's memory. distance is 10 meters or greater the trial quad-The computer displays proper entry of the pro- rant elevation is corrected in the appropriate gram in memory, the caliber combinations en- direction and the trajectory computations are

- c\. Final range corrections are applied to the c. The survey routine solves for traverse and quadrant elevation for the computed miss disintersection, and will give orienting data for the tance; then the lateral displacement of the pro-01-02 base. jectile is considered. Drift, rotation of the **5.** Computational Sequence earth, registration deflection correction and crosswind are applied to correct the initial guna. The computer solves the gunnery problem target azimuth and deflection relationship. Corby integrating the equations of motion for a rections are made to the time of flight (or fuze
- (the operator may enter a different charge) and the nonstandard conditions entered by the opa trial quadrant elevation (1-4, fig. 1). erator. Conditions entered into the computer *b.* Using the trial quadrant elevation, the remain there until changed by operator action. ing the equations of motion for a projectile in mation entered. If the operator fails to enter

## HOW FADAC COMPUTES

**GIVEN: COORDINATES OF BATTERY AND TARGET**

[Figure, page 4]

*Figure 1. Computational sequence.*

automatically solve the problem by using stand- light flickering. ard conditions for the effects which were not entered. **7. Functions of Panel Controls**

- tile for the mission, the computer uses shell that specifically apply to the cannon trajectory
- sion by using fuze quick unless the operator en- in chapter 3.
- 
- 

### 6. Testing Loops during the process.

periods when no computations are required. PROG TEST button initiates the program test.

non-standard conditions, the computer will Detected errors are displayed by the ERROR e. If the operator fails to designate a projec- The functions of the panel controls (fig. 2) high explosive (HE) for the mission. program, with exception of the matrix, are dis *f.* The computer automatically solves a mis- cussed below; The matrix is discussed in detail

- ters a different fuze type. *a. SET UP Button.* The SET UP button is g. The computer automatically solves a mis- used in conjunction with the SET UP position sion by using the optimum charge unless the (F-7) to associate a cannon caliber with the operator designates the charge to be used. selected battery button. All constants, which *h.* Table 1 contains a detailed description of pertain to a given caliber such as muzzle velocthe procedures for entering non-standard condi- ity, powder temperature, projectile weight, and tions for the various functions. ballistic coefficient factor, are set to standard
  - The program tests itself constantly during *b. PROG TEST Button.* Depressing the

[Figure, page 5]

*Figure* 1-Continued.

Paragraph 11 contains a detailed explanation SION instruction was used, depressing of the tests controlled by this button. the TRIG button automatically causes

- *c. RESET Button.* Depressing the RESET a ballistic solution. If the muzzle button cancels the input which caused the ER- velocity, powder temperature, projec-ROR light to flash and takes the computer out tile weight, or ballistic coefficient facof the input mode. tor used in the previous ballistic com-
- *d. COMPUTE Button.* Depressing the COM- putation are changed, a new ballistic PUTE button initiates the solution to the gun- solution will be performed. nery problem as described in paragraph 5. (2) If a powder charge, not used in the
- ton initiates computations to apply a trigonom- sing the TRIG button automatically etric shift to a previously computed trajectory causes a ballistic solution solution. A solution is provided without simu- (3) If a shift of greater than ± 400 lating the trajectory solution described in para- meters is made, depressing the TRIG graph 5 and provides a more rapid but less ac- button automatically causes a ballistic curate solution to the problem. The use of the solution. TRIG Button is limited as follows: *f. SEND and RECEIVE Buttons.* The
  - 

<!-- -->

- *e. TRIG Button.* Depressing the TRIG but- previous solution, is required, depres-
  - 

\(1\) If a ballistic trajectory solution has SEND and RECEIVE buttons are used only not been made since END OF MIS- when the computer system equipment such as

**NOW, WITH A NEW VELOCITY, AND NEW NEW ANGLE OF TRAVEL CONSIDER WEATHER AT THIS TIME AND CONTINUE COMPUTATION FOR ANOTHER TIME INTERVAL, AND**

[Figure, page 6]

Figure 1-Continued.

the gunnery officer's console is attached to the READY lights are not program associated and panel is located along the right side of the input (CLEAR MEMORY) describes corrective acselection matrix. The panel consists of buttons tion if PARITY light flickers. A, B, C, D, E which are used to select the bat- a. *ERROR Light.* The ERROR light is nortery for which data is to be entered or compu- mally on and flickers when there is an internal tations made, and buttons 1, 2 which are used overflow or an error verification. Flickering of to designate the cannon caliber during the set this light may be caused by the entry of a numup procedure. Only one lettered button can be ber too large for the computer. Flickering is depressed at a time. Failure to depress a bat- corrected by depressing the RESET button. tery button causes the NO SOLUTION light to flicker. The 1 button refers to the first caliber *b. NO SOLUTION Light.* The NO SOLUlisted on the program tape and the 2 button re- TION light is normally on and flickers when fers to the second caliber listed on the program problem cannot be solved or has been incorrect-

The function of lights on the operator's panel RECALL or SAMPLE MATRIX key. (fig. 2) that specifically apply to the cannon *c. COMPUTE Light.* The COMPUTE light trajectory program are described below. normally is off. When the light is on, the com-TEMP, TRANSIENT, PARITY, and POWER puter is in the compute mode.

computer. are described in detail in FM 6-3 and TM 9 *g. Input Selection Panel.* The input selection 1220-221-10/1. Table I, matrix location E-5

- 
- tape as explained in paragraph 4. ly entered in the computer. Paragraph 15 con- tains the specific errors that may be displayed. **8. Function of Panel Lights** Flickering may be corrected by depressing the
  - 

[Figure, page 7]

*Figure* 1-Continued.

- light is normally off. When the light is on, the external device. computer is demanding an entry through the 9 Keyboard
- used in conjunction with the SEND-RECEIVE 6-3 and TM 9-1220-221-10/1.

*d. KEYBOARD Light.* The KEYBOARD buttons when the computer is connected to an keyboard. The keyboard keys are nonprogram associ *e. IN OUT Light.* The IN OUT light are ated, and their functions are described in FM

AGO 8494A *7*

[Figure, page 8]

# CHAPTER 3 — OPERATOR PROCEDURES

## Section I. GENERAL

This chapter describes the use of the input maintenance should be scheduled imselection matrix and other operator procedures mediately. and computer displays associated with the can- *b.* The procedure to test working storage is non trajectory program. as follows:

Test of permanent and working storage (2) Depress the 2 key on the keyboard. If should be conducted by the operator after the the test is successful, the number 136 program is entered in memory, after turning will appear in the 3 digits to the right **the computer must be set in the** 12 **position by** TION (PARITY) light will flicker **maintenance personnel prior to operation of the** and a number 136 or less (less than **computer with any of the cannon programs.** 136) will be displayed in the QUAD-

- a\. The procedure to test permanent storage is RANT window.
  - 

  <!-- -->

  - The remaining numbers in the FUZE display is obtained.

  <!-- -->

  - \(3\) Repeat the test if the first attempt is lulls in firing and maintenance periods. unsuccessful. If it is successful on the second or third attempt, the op- 12. **Computer Inputs**

10\. **General** parts in the computer. Organizational

- 
- \(1\) Depress the PROG TEST button. The I11. **Program Tests** keyboard light will light.
- the computer on, and after a loss of power. in the QUADRANT window. If the *Caution:* **The channel select switch inside** test is not successful the NO SOLU-
- as follows: (3) If the test is unsuccessful, the com- (1) Depress the PROG TEST button. The puter will display the number of the keyboard light will light. line in the computer memory in which (2) Depress the 1 key on the keyboard. If the error occurred. The incorrect line the test is successful a series of zeroes must be cleared and the data reentered will be displayed in the DEFLEC- using normal entry procedures. To TION windows and the left 3 digits of clear a memory line use procedures the FUZE SETTING windows (fig. described in matrix position E-5 3). If unsuccessful the NO SOLU- (CLEAR MEMORY) (fig. 4). After TION light will flicker and a different the line is corrected, repeat the test series of numbers will be displayed. and corrective action until the proper
  - SETTING, QUADRANT, and c. A third test, which insures proper com-CHARGE windows indicate the pro- puter operation, is to cause the computer to gram which is entered in the corn- solve a sample problem for which the answer is puter. known. This test should be made only during

erator is reasonably certain the pro- The most accurate information is entered in gram is properly loaded. The cause of the computer for best results. If all the elethe condition above is due to aging ments for a predicted fire solution are not

[Figure, page 10]

- 0 For Official Use Only 105 How 05 105 Howitzer
- 
- 
- 
- 
- 

## NUMBERS

- 
- 
- 3 Secret 2 2nd Revision I MI0 (XMI03) 80 28O5m Gun
- 4 Top Secret 3- 9 3rd thru 9th Revision <sup>155</sup> How 75 175mm Gun

SECURITY CLASSIFICATION CODES PROGRAM REVISION SERIES WEAPONS CODES CALIBRE CODES

- 1 Unclassified 0 Originl Program 0 MIOIAI (M2A2), M101 (M2AI) 55 155mm Howitzer
  - 

  <!-- -->

  - 

  <!-- -->

  - 
- 5- 9 -To be announced as needed. 0- M114AI (Ml), M44A1 (M45)
  - 1 M109 (T255E2)

  <!-- -->

  - 8 Inch How

  <!-- -->

  - 0 **-Ml** 15 (M2), M55 (M47) M110 (M2A I)

  <!-- -->

  - 280 Gun

  <!-- -->

  - 0 M66 (T131)

<!-- -->

- 
- 
- 2 Confidential 1 Ist Revision M52 (M49) 08 -8 inch Howitzer
  - 

*Figure S. Program test I display.*

known, that information which is known should battery. Only one powder temperature per batbe entered and the remaining information tery may be entered at any given time. either left at standard or entered on an exper- *f. Projectile Weight.* Projectile Weight

- methods it is obtained for manual FDC pro- whose weight is measured in squares must be
  - 
- *H-4) and Battery Deflection (Matrix position* Shell WP, may be entered at any given time. *H-5).* These are the azimuth on which the bat-
- 
- ture (Matrix Position G-2) may be obtained *h. Meteorological Message.* The meteorologfrom the powder thermometer at the firing ical message (matrix position G-5) may be ob-

<!-- -->

- ience correction basis. Ballistic inputs, their (Matrix position G-3) may be read directly source and accuracy are noted as follows: from the projectile itself. Since the computer *a. Battery Eastings, Northing, Altitude.* This uses absolute value of the projectile weight for data is obtained for the computer with the same its computations, the weight of those projectiles cedures. converted to the absolute weight. Annex A out *b. Target Data.* Same comment *a* above. lines the method of converting the weight for various type projectiles. A projectile weight *c. Battery Azimuth Laid (Matrix position* for each different type shell, e.g., Shell HE,
- tery is laid and the deflection at which the aim- *g. Ballistic Coemaicient Factor (Matrix Posi* ing posts are placed and may be obtained from *tin G4).* This matrix position is provided theg potsery a aecpced ' bepobta d changes in the ballistic coefficient. The ballistic coefficient of a particular projectile is the meas *d. Battery Latitude.* Battery Latitude (Mat- ure of that projectile's ability to overcome air rix Position F-1) and Grid Declination Angle resistance. It is based on a particular lot of (Matrix Position F-2) may be obtained from projectiles and niay change with a change in the marginal information of the map of area in projectile lots. Normally this function remains which the unit is operating. This data applies at 0.00%/ but it can be changed by as much as to all batteries when entered. *±* 15.00%. However, it should not be changed *e. Powder Temperature.* Powder Tempera- unless directed to do so by proper authority.
  - 

tained from the met station in the normal man- target, modify the muzzle velocity ner. The computer uses a raw met message until the adjusted quadrant eleva- (normally referred to as a computer met mes- tion is displayed by the computer. sage) for its computations. The method of A bracketing procedure should be preparing this message is described in FM 6-15. used. The muzzle velocity for the This message may be entered manually or by registering piece to cause the comuse of the met tape. If it is entered by tape, puter to display the adjusted quadthe tape must be prepared correctly to include rant elevation may be considered as proper location of carriage returns and line the muzzle velocity for that piece. feeds. The computer will not accept the NATO By applying the difference in commet message. parative VE's, the muzzle velocities

- *i. Muzzle Velocity.* Muzzle velocity (matrix for the non-registering batteries position G-l) may be obtained in several ways. may then be determined. This
  - \(1\) The preferred method of determining method may be used only when the the muzzle velocity is by direct meas- muzzle velocity is the single un-
    - 

    <!-- -->

    - the sky screen chronograph. Read- accuracy of these inputs. ing obtained will be a muzzle veloc- *(b)* VE's computed by hand may be con-

  <!-- -->

  - sents a velocity error (VE) converted muzzle velocities. to muzzle velocity and has absorbed 13. **Five Digit Coordinates Requirement** errors at the time of firing such as best method of obtaining muzzle veloc- entered. To correct the error, the operatorficiently accurate for most firings. tinguish and the keyboard light will light. following methods: through the keyboard.
    - *(a)* The computer may be used to comter the conduct of a registration. **Message Tape**

urement using a chronograph. known factor and it is necessary (a) Using the chronograph M-36, the that an accurate projectile weight, muzzle velocity may be measured powder temperature, valid met mesduring any type fire mission. A sage, and good latitude and grid direct muzzle velocity reading is ob- declination data be entered into the tained. computer at the time of registration. (b) Muzzle velocity may also be ob- The accuracy of the muzzle velocity tamned by direct measurement using obtained is in direct ratio to the ity variation (MVV) which may be verted to a muzzle velocity by subsubtracted from the standard muz- tracting the VE from the standard zle velocity to obtain the piece muz- muzzle velocity. The preferable zle velocity for entry into the VE's to be used are those based on a computer. fall of shot calibration. Those VE's (2) The second method of obtaining muz- derived from a registration with zle velocity is from fall of shot calibra- concurrent met should be considered tions. This velocity actually repre- as the least preferable non-standard met, survey, etc., and any changes in Each coordinate must be entered to five digits the ballistic coefficient because of dif- (nearest meter), or the program will halt and ferent projectile lots and muzzle veloc- the NO SOLUTION light will flicker. The disity levels. Although this is not the play will retain the erroneous coordinate as

- ity inputs for the computer, it is suf- *a.* Depresses the SM key display will ex-
- These VE's may be computed by the b. Enters the correct coordinate to five digits

### pute the muzzle velocity directly af- 14. Entry Procedures for Meteorological

Record the adjusted quadrant ele- The meteorological message (met) tapes are vation but do not enter the registra- usually cut by a radio teletypewriter such as the tion corrections into the computer. AN/GRC-46. Running the length of the tape Using the registration point as a are small offcenter sprocket holes, which allow into the mechanical tape reader on the computer and for causing the computer to read the

- starting end of the tape may be determined by sprocket and that the tape is properly threaded starting end of the tape may be determined by between the read head and the sprocket (fig. 9). placing the tape in the tape reader with the wide side toward the computer and the printing *c. Causing the'Computer to Read the Tape.* on the upper side of the tape. If the tape does (1) Depress matrix buttons G-5 (MET not contain a printout, the front of the tape will INPUT lights). be pointing in the direction of tape flow through (2) Depress SM key (Keyboard light will the tape reader (fig. 6). light.)
- *b. Loading the Tape.* To place the tape on (3) Enter a nonzero digit through the the reader, open the clamp armature that keeps keyboard. (The reader will automatthe tape in place (fig. 7). Place the tape in the ically start reading the tape in a clocktrack with the wide side (three holes) toward wise direction.) Insure that the tape the computer and the narrow portion to the does not tangle while reading. (The outside. Insure that the entire message section mode will be terminated internally.)

one side of the tape to contain as many as two is to the left of the read head (the tape moves in punched holes and the other side as many as a clockwise direction). Place the tape under three. If the tape is cut by a radio teletype- the read head clamp, engage the tape sprocket writer, there will be a print out of the informa- holes with the reader sprockets, and shut the tion along the wide side of the tape (fig. 5). The armature clamp (fig. 8). Turn the sprocket procedure for entering the (met) message tape knob on the upper right side of the reader a few tape are outlined below. does not move freely, verify that the sprocket holes have made proper contact with the *a. Determining the Front of the Tape.* The holes have made **proper** contact with the

- - 

  <!-- -->

  - 

  <!-- -->

  - 

[Figure, page 13]

- 1\. SYMBOL FOR TAPE ADVANCE.
- 2\. SYMBOL FOR PRINT LETTERS INSTRUCTION.
- 3\. BREAK AFTER LOCATION ITEM IN IDENTIFICATION LINE.
- 4\. SYMBOL FOR LINE FEED INSTRUCTION.
- 5\. SYMBOL FOR CARRIAGE RETURN INSTRUCTION.
- 6\. SERIES OF SYMBOLS AND DIGIT WHICH INDICATE THE END OF THE METEOROLOGICAL MESSAGE.

*Figure 5. Meteorological message tape.*

[Figure, page 14]

*Figure 6. Determining the front, meteorological message tape.*

In addition to the nonprogram associated er- *e. .....* 4-Illegal auxiliary or white bag ror indications described in FM 6-3 and TM 9- charge. 1220-221-10/2 the following error indications flickers in addition to the displays described below: and slant distance entered in survey routine.

- 
- *b.* . . . . I-Battery Button changed dur-
- type error; illegal shell/fuze combination; no *i.* Gun orders displayed with NO SOLUTION HOB when required; projectile weight too light flashing-maximum on carriage elevation large. has been exceeded.

<!-- -->

- **. Error Indications** *d* . . . . -Observer corrections entered without an OT azimuth entry.
  - 
- are associated with the cannon trajectory pro- . . . .5-No observer azimuth, horizontal or slant distance, or vertical angle en
  - *a. x* . . . . 0-Out of range; x = charge. *g.* . . . . 6-No target entered before at-
- ing computation. *h.* x .... 8-Out of range, target at or be- . .type . . . 2-Fuze *an6. Determining while front, meteorological essage* trajectory. x = charge.
  - 

[Figure, page 15]

*Figure 7. Placed meteorological message tape.*

[Figure, page 16]

*Figure 8. Armature clamp closed on meteorological message tape.*

[Figure, page 17]

*Figure 9. Checking meteorological message tape threading.*

## Section II. OPERATOR INSTRUCTIONS

### 17. Sample Matrix and Recall Keys

The sample matrix (SM) key is used to pre- **18. Clear and Enter Keys** pare the computer for keyboard input. The The CLEAR key is used to erase the display RECALL key is used to recall from the memory without affecting the memory of the computer. of the computer the function selected on the When the CLEAR key is depressed, correct inmatrix. When the SM key is depressed, the formation can be entered without depressing KEYBOARD light will light. Do not change the SM key again. The ENTER key is used to

**16. General** the matrix position after the SM or RECALL The procedures necessary to prepare the com- key has been depressed and before the numerputer for operation are contained in FM 6-3. ical input has been entered. Changing the mat-The specific instructions and procedures re- rix position will cause the NO SOLUTION light quired to operate the computer in the cannon to flash and the data will not be accepted. If application are contained in this section and the the matrix position has been changed, the SM following chapters. or RECALL key is depressed again and the information is reentered.

**AGO 8494A** <sup>17</sup> puter. An entry error discovered after the ADJ (B-4), WHITE CHG 3, 4, 5 (B-8), key, and reentering the information. (H-6), and ZERO CORR (H-7).

### 19. Functions Demanding Signed Input 21. Function Reset to Minus Zero

or minus sign precede the numerical entry. The for that function for subsequent computa plus and minus keys on the keyboard are used tions. This function is a safety feature which and BCF (G-4). before it computes the mission.

a safeguard against operator error. In cases puter, the entries are displayed in the appropriwhere the enabling procedure is used, a key- ate display window. The types of displays that board entry of 0 tells the computer to accept may be expected are as follows: put and terminate the mode. The inputs that displayed during entry in the appropriately require an enabling procedure are HIGH labeled display window.

enter information in the memory of the com- ANGLE (B-2), AUX CHG (B-3), GT LN ENTER key has been depressed, is corrected TEMP MSN RECALL (D-6), TEMP MSN by reselecting the function, depressing the SM STORE (D-7), EOM (E-1), MET STD

If the computer resets a function to minus Several numerical inputs require that a plus If the computer resets a function to minus zero during computation, it will demand an enfor the input of these signs. These keys are will avoid errors made by the operator who foralso used for observer adjustment signs, i.e., For example, + (RIGHT ADD) UP d (LEFT DOWN gets to make a certain entry. For example, + (RIGHT, UP, ADD) and - (LEFT, DOWN, EOM resets the target data to minus zero. DROP). Inputs that require sign are Thus, if, on a new target, the operator enters a RIGHT/LEFT (A-6), UP/DOWN (A-7), R TADD/DROP (A-8), OBS VERT ANGLE new easting and altitude but forgets to enter (C-7), LAT (F-i), GRID DEC ANGLE the target northing, the computer does not use '(C-), LATCORR (F-1), GRIDMDE CO ANGLE an old target northing for the new target to (F-2), DF CORR (F-6), TIME CORR (F-7), compute the mission; instead, it requires that RANGE GORR (F-8), POWD TEMP (G-2), an entry for the new target northing be made

### 20. Enabling Procedure 22. Display of Coordinates

The enabling procedure is designed to act as When coordinates are entered in the com the routine for computation, and an entry of 9 When coordinates are entered in sequence tells the computer to disregard the proposed in- (easting, northing, altitude), the entries are

# CHAPTER 4 — INPUT SELECTION MATRIX

This chapter describes the use of each func-ation corrections. tion of the cannon program. Unless otherwise *b. Columns.* An explanation of the columns stated, the functions are applicable to all can- in table I follows:

The use of the input selection matrix (fig. (2) The matrix location column gives the 10) to cause the computer to solve a problem is location of each function by the row explained in detail in each matrix position in (A-H) and column (1-8) in which it

- a\. The input selection matrix has six sec- listed in table I in alphabetical and numerical order from A-i to H-8. tions. Each section is color coded for ease of identification and the operator may use any sec- (3) The battery column designates whethtion without regard to sequence. The six sec- er or not a function is battery associ-
  - 

  <!-- -->

  - 

  <!-- -->

  - Row C and part of row D, color coded pressed to start computations.

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - the matrix, rows F, G, and H, color sequence.

<!-- -->

- **23. General** coded green. Enter and compute reg-
  - 
- non calibers. (1) The input function column includes the name of each function as it ap- **24. Description of Matrix** pears on the input selection matrix.
- table I. is found. The input functions are
  - ated. If SPECIFIC appears in the column, the input must be associated (1) Target information-Row A, color with a particular battery. If ANY coded yellow. appears in this column, it does not (2) Overrides-Row B, color coded red. matter which button is depressed. The Enters fuze, projectile, and charge NO SOLUTION light flickers if a batoverrides. tery button is not depressed. In all (3) Observer information and survey- cases, a battery button must be de-

  <!-- -->

  - gray. (4) The entry procedure column gives the (4) Miscellaneous information-Row E detailed instructions for entering a particular function or causing the and sections of rows D and F. color particular function or causing the codes vary with the nature of the func- compute to solv the e problem pretion to contrast with adjacent sections. sented by that function. The term such functions as EOM, TAR- "Enters enter"means that after the operator GET DATA STORE, etcOM, TAR- types the information on the keyboard, and the information is displayed, the (5) Battery information-Upper left cor- ENTER key is depressed to allow the ner of the matrix, rows F, G, and H, information to be entered in the memcolor coded yellow. Enters battery ory of the computer. Some functions, parameters for predicted fire. The such as SURVEY, require the entry of computer uses standard values if no more than one function. Unless speentry is made. cifically noted, information may be en- (6) Registrations-Upper right corner of tered into the computer in any

[Figure, page 20]

*Figure 10. Cannon input selection matrix.*

- \(5\) The recall procedure column gives the been selected and these functions are detailed instructions for recalling in- also designated in the table. formation stored in the memory of the input functions show only if they have ing the use of a function.
  - 

  <!-- -->

  - computer computer for focertain certain matrix matrix locations. locations. ()6) The remarks column contains any re-All input functions that are not recall- marks pertaining specifically to the able are indicated in the table. Some function listed and cautions concern-

<!-- -->

- 
- 
- ~1:\~~ . 0' :~ \> cW::~ PP n *<sup>C</sup>* i~ '44A C,-29 i ' E ' m E W <sup>0</sup>
  - - 

  <!-- -->

  - 0 o 0 u', 0
    - 
- 
- *&5* 3 **t** 5 E- ¢ q = ~Cr, =

**av** C \|

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>a·-~~~~~~~~~~~~<br />
O~~~~~~~~~~~~~~~~~~~~~~~~~~~~~<br />
"a ¢=Z<br />
_a</th>
<th>3~ s v=<br />
o<br />
,,, 3<br />
ooJ<br />
0~4<br />
5<br />
ffi</th>
</tr>
<tr>
<th>~~~<br />
c~<br />
~,~~o</th>
<th>Gi<br />
c<br />
o<br />
x~~~~~~~~~~~·<br />
&gt;,~~~~~~~~~~~~~~~~~~~~~~<br />
&gt;<br />
X~~~~<br />
w<br />
Z_<br />
.s<br />
~</th>
<th>.3<br />
~" ~'<br />
~<br />
.,<br />
N</th>
</tr>
&#10;<tr>
<td>:~~~~~~~~</td>
<td>~~r.<br />
's~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~C<br />
,,<br />
c'"<br />
C~~~~~~s<br />
;~~E<br />
C, r<br />
ws~E&amp;9~,<br />
_<br />
g ~<br />
a{<br />
,O~<br />
~~M=Ei~~i~~F<br />
Hm =<br />
V<br />
~<br />
3~~<br />
,,<br />
p ~~~~~~~~~~~~~~~~er<br />
~<br />
~ ~<br />
~<br />
~<br />
~<br />
~<br />
~</td>
<td>egii~n) e6_<br />
3<br />
vs<br />
O<br />
m</td>
</tr>
<tr>
<td>AGO<br />
8494Amp~~~</td>
<td>~~~~~~~~~~"Sgb~~~~~~~~~~~~~~<br />
98 ,ah~~~~~~~~~~~~~~~~~~~~a~~~~~~~<br />
So~~~~~~~~~~~~~~~[.<br />
S<br />
Ea~~~<br />
ea<br />
e m; $$I!<br />
~ E~ii<br />
Q~M~ e<br />
sz<br />
·~~<br />
:s'be~~~~~~~b II<br />
-I<br />
P'~~~~~~~~~C<br />
E</td>
<td>ii"<br />
d~~~<br />
md</td>
</tr>
<tr>
<td></td>
<td>AGO]8494A'39</td>
<td>z</td>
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
<th>.e .<br />
·<br />
~<br />
.s.~.<br />
d<br />
=<br />
vc~~,~~~~~~~~~~~<br />
x,,<br />
x<br />
~"o·<br />
c<br />
:r &gt;<br />
~<br />
o1 o<br />
Ev<br />
~O<br />
<br />
:a<br />
~~~E<br />
.=~ ~<br />
0.<br />
Z'~~:<br />
-U~ ~~~~-<br />
~<br />
:e ·<br />
~<br />
S<br />
02<br />
·<br />
"~~~%B<br />
e:<br />
~'~=<br />
:8530~~~~~~~~~~~~~~o'.<br />
IY'~<br />
~<br />
~<br />
~<br />
~<br />
~<br />
~<br />
~<br />
~<br />
"0 ~ ~ ~ ~<br />
0<br />
0~~~<br />
5<br />
~<br />
D Oq ~~ rY<br />
c<br />
,~<br />
I'<br />
c<br />
0 W<br />
z<br />
8 g ~ q ~~~ ~5<br />
E<br />
gz~~~<br />
.~<br />
i<br />
E<br />
<br />
.o<br />
B~~~~~~~~~~~~~~~~~~~~~~<br />
ia~za,0<br />
f<br />
"<br />
~<br />
~<br />
,:,:rr'd"'na; El.<br />
B<br />
a<br />
$.~<br />
D ·<br />
06E<br />
~ '~ ~<br />
.~ .~<br />
~<br />
B<br />
o<br />
.~ .~<br />
oY o<br />
~<br />
o<br />
~<br />
e ~~~~o'<br />
a<br />
c~<br />
1<br />
:<br />
o- c<br />
8"<br />
oi&amp;~'6<br />
'<br />
r.~~<br />
e<br />
~Nq.2~<br />
o oo<br />
O. ~~o r~~~M~~~r<br />
S<br />
E<br />
i~~~~'-~&gt;<br />
a<br />
~·~~""~E<br />
8:c~o·~a<br />
~<br />
"~-·~<br />
OF4*;<br />
j~~""<br />
r)~""~E,<br />
844<br />
·~~~~~~~~~~~~~B~~~~~~~~~~~G</th>
<th>~~~~~~~~~~'<br />
AGO 849JA~~~~XEO</th>
<th></th>
</tr>
<tr>
<th></th>
<th></th>
<th>42</th>
</tr>
&#10;</tbody>
</table>

- 
- -- C . , *-N* '~'\~\~\~\~\~\~\~\~\~~W W\~\~\~\~\~\~\~\~\~~ **\>1 WWW:** Ea~1,~, d~
  - W\~\~\~\~\~\~\~\~\~\~\~\~\~~ W
- 
- 
- E t
- \~\~~Eoc\~\~\~\~\~\~\~\~~ **o** \~\~\~\~~W v -o0 W W o **<sup>~</sup>** .9\~\~\~\~~. **.** <sup>~</sup> '~'~ ~. ~.~ W-Cy- W x 0~ ~ i "\~\~\~\~\~\~\~~·" \~~ ~ **~. ~n .~ ~**
  - 
- 
- 
- o

<!-- -->

- ~,~ o~ ~" \$:o ~.o~' \~~ -
- ZO 0=E W
- E 89 e8 " \~~ '5 E \~~ ~ ~:! **.9**
  - " Z\~\~\~\~\~\~\~\~\~\~\~\~\~\~~, \~\~\~\~\~\~\~\~\~\~\~\~~mW r-\~\~\~\~\~\~\~\~\~\~\~\~\~\~~
- 
- 
- 
- 
- *.A*
- 
- v, V . 7 W WCI.. *O0~* <sup>M</sup> W . .
- 

o

9\. = .. a.,,o .~ **E\~~E** *g'* **0** <sup>S</sup> " -~ .~ ~ ~ ~ **-** .,, .' .,- -. **oo 0 \> - o 0** E 0\$\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~ \~~ iN E? .\~\~~ E **e .r!**

**w0** BP \$ n. .i ~ ~ ~ ~ ~ ~ ~ . <sup>0</sup> Z El

M0 **Z**

45~cy~EI i\~~

# CHAPTER 5 — SAMPLE PROBLEMS

This chapter contains a series of sample prob- *(d)* Type in 0 on keyboard. lems which may be used for operator training (4) EOM "A" Battery. and also to check out the operation of the corn- *(a)* Insure A battery is depressed. puter. The problems are continuous in nature, *(b)* Depress matrix buttons E-1 and should be accomplished through all situa- (EOM). tions for proper operator training. (¢) Depress SM key.

### 26. Computer Check Out (d) Type in 0 on keyboard.

- *a. Situation.* "A" Battery has occupied posi- 27. Entry of Battery Data tion and is ready to deliver fires on order from of the computer prior to computing data, the operator must run certain tests before process- (1) Coordinates: 43490 34370 ing any missions. (2) Altitude: 409 meters
- *b. Operator Actions.* The operator performs (3) Laid Azimuth: 60 mils the following test routine: (4) Referred deflection: 105 How - 2800
  - - panel of computer.) Gun -2200 mils.

    <!-- -->

    - *(b)* Depress "1" key to check perma- (5) Powder temperature: +270

    <!-- -->

    - \(c\) Depress PROG TEST button. (147.0 Ibs) ; 280 (600.0 Ibs).

    <!-- -->

    - *(d)* Depress "2" key to check working (7) Latitude: +340 storage. (Number 136 should ap- (8) Grid Declination Angle: +5 mils

  <!-- -->

  - caliber. battery "A" data:
    - *(a)* Depress matrix buttons F-5 (SET- (1) Depress "A" button.

    <!-- -->

    - priate button, 1 or 2, depending upon program. program. (3) Depress SM key.

    <!-- -->

    - 

  <!-- -->

  - \(3\) To zero corrections "A" battery. ENTER key.
    - 

    <!-- -->

    - \(b\) Depress matrix buttons H-7 NORTH). (ZERO CORR). (6) Depress SM key.

<!-- -->

- 25\. General (c) Depress SM key.
  - 

  <!-- -->

  - - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

<!-- -->

- battalion FDC. To insure the proper operation *a. ituation ontinued.* The following in-
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - \(1\) Run Bit-Sum Test. mils, 155 How -2400 mils, 8" How *(a)* Depress PROG TEST button. (Top -2600 mils, 175 Gun -2600 mils, 280
    - 

    <!-- -->

    - nent storage. (Proper display (6) Projectile weight: 105 (33.0 Ibs); should appear.) 155 (95.0 Ibs) ; 8" (200.0 ibs); 175
      - 

      <!-- -->

      - 

  <!-- -->

  - pear.) *b. Operator Actions Continued.* The operator (2) To set-up battery "A" as desired in the battalion FDC does the following to input
    - 

    <!-- -->

    - UP). ,, ,, (2) Depress matrix buttons H-1 (BTRY *(b)* Depress "A" button and the appro- EAST).'
      - 

    <!-- -->

    - \(c\) Depress SET UP button. (4) On keyboard type in 43490; depress

    <!-- -->

    - *(a)* Insure "A" button is depressed. (5) Depress matrix button H-2 (BTRY
      - 

<!-- -->

- \(7\) On keyboard type in 34370; depress (1) *To set met to standard*
- \(8\) Depress matrix buttons H-3 (BTRY STD). ALT). *(b)* Depress SM key.
- 
- \(10\) On keyboard type in 409 meters; de- TER key. press ENTER key. (2) *To recall metro input*
- \(11\) Depress matrix buttons H-4 (BTRY *(a)* Depress matrix buttons G-5 (MET AZ LAID). INPUT).
- 
- \(13\) On keyboard type in 60; depress EN- zeros plus the altitude of "A" Bat-
- 
- \(15\) Depress SM key. be notified.)
- \(16\) On keyboard type in deflection 2800, *e. Situation Continued.* A fire mission comes how, 280 gun, respectively.) *Fire io Fire order*
- \(17\) Depress matrix buttons G-2 (POWD Coord 44520 43310 Alpha, Fuze Time TEMP). Azimuth 6200 platoon of 2 volleys, Cone \#AB 101
- \(18\) Depress SM key. infantry, Will Adjust
- \(19\) On keyboard type +27; depress EN- Target Altitude, 435 meters TER key. *f. Operator Actions Continued.*
- \(20\) Depress matrix buttons G-3 (PROJ (1) Procedure steps to process initial fir-WT). ing data:
- \(21\) Depress RECALL key. *(a)* Depress "A" button.
- \(22\) On keyboard, type in 1; depress EN- *(b)* Depress matrix button A-2 (TGT TER key. (Since the projectile weight EAST). is standard, it is not necessary to enter it. This function is set to standard by should be recalled to insure correct- ENTER key.
- \(23\) Depress matrix buttons F-i (LAT). NORTH).
- \(24\) Depress SM key. *(f)* Depress SM key.
- \(25\) On keyboard type in +34; depress (g) On keyboard type in 43310; depress ENTER key. ENTER key.
- DECL). ALT).
- \(27\) Depress SM key. *(i)* Depress SM key.
- TER key. ENTER key.
- sage has been received, the S-3 orders the com- (FUZE TYPE). .puter operator to set the met to standard. (1) Depress SM key.
- *d. Operator Actions Continued.* The com- *(m)* On keyboard type in 2; depress ENputer sets the met to standard. TER key.

<!-- -->

- 
- ENTER key. (a) Depress matrix buttons H-6 (MET
  - 
- \(9\) Depress SM key. (c) On keyboard type in 0; depress EN-
  - - 
- \(12\) Depress SM key. *(b)* Depress RECALL key. (A line of TER key. tery must be displayed after this operation. If this is not displayed, (14) Depress matrix buttons H-5 (BTRY operation. If thi i not displayed, the computer is malfunctioning and unit maintenance personnel should
  - 2400, 2600, or 2200. (For 105, 155, 8" into the FDC and the S-3 issues his fire order.

<!-- -->

- - - 

    <!-- -->

    - 

    <!-- -->

    - 

- the SET UP procedure. However, it *(d)* On keyboard type in 44520; depress

- ness.) *(e)* Depress matrix button A-3 (TGT
  - 

  <!-- -->

  - 

- \(26\) Depress matrix buttons F-2 (GRID (h) Depress matrix buttons A-4 (TGT
  - 

- \(28\) On keyboard type in +5; depress EN- *(j)* On keyboard type in 435; depress

- *c. Situation Continued.* Since no met mes- *(k)* Depress matrix buttons B-6
  - 

  <!-- -->

  - 

*(n)* Depress COMPUTE button. The 6. On keyboard type in ADD 200; firing data is displayed. depress ENTER key.

105 how CHG 7 DF 2753 TI 33.9 QE 463 7. Depress TRIG button. 155 how CHG 7 DF 2350 TI 25.9 QE 282 *Note.* COMPUTE button may be used for 8" how CHG 6 DF 2552 TI 27.2 QE 328 more accurate solution. (d) Firing data. 280gun CHG 1 DF 2157 TI 28.5 QE 390 *(d)* Firing data.

- - 

<!-- -->

- 1\. Depress matrix buttons A-6 (e) Forward observer corrections. (RIGHT/LEFT). -100
- 
- *3.* On keyboard type in RIGHT 180; (ADD/DROP). depress ENTER key. *2.* Depress SM key.
- 4\. Depress matrix buttons A-7 *3.* On keyboard type in DROP 100; (UP/DOWN). depress ENTER key.
- 
- 6\. On keyboard type in UP 40; de- *Note.* COMPUTE button may be used for press ENTER key. more accurate solution.
- 7\. Depress TRIG button. *(f)* Firing data.

*Note.* The NO SOLUTION light will flash

- AZ).
- 
- *10.* On keyboard type in 6200; de- +
- *11.* Depress TRIG button.

*2.* Depress SM key. *Note.* COMPUTE button may be used for

4\. Depress matrix buttons **A-8** 105 how CHG 7 DF 2733 TI 34.1 QE 470 4. Depress matrix buttons A-8 (ADD/DROP). 155 how CHG 7 DF 2331 TI 26.1 QE 289 *5.* Depress SM key. 8" how CHG 6 DF 2533 TI 27.5 QE 336 6. On keyboard type in ADD 50; de-280 gun CHG 1 DF 2138 TI 28.8 QE 399 press ENTER key.

- \(c\) Forward observer corrections. 7. Depress TRIG button.

- - *1.* Depress matrix buttons A-7 more accurate solution. (UP/DOWN). *(h)* Firing data.

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

<!-- -->

- 
- 

-\_ -\_\_\_\_ \_ - ~ 105 how CHG7 DF2741 TI35.3 QE488 (2) Procedure for processing subsequent corrections. 155 how CHG 7 DF 2339 TI 26.9 QE 297 (a) Forward observer corrections. 8" how CHG 6 DF 2541 TI 28.2 QE 345 R 180 U40 RR 280 gun CHG 1 DF 2145 TI 29.6 QE 409

- *2.* Depress SM key. *1.* Depress matrix buttons A-8
  - 

  <!-- -->

  - 
- *5.* Depress SM key. 4. Depress TRIG button.

and .... 3 will be displayed. This indi- 105 how CHG 7 DF 2737 TI 34.7 QE 479 cates to the operator that no azimuth has 155 how CHG 7 DF 2335 TI 26.5 QE 293 been placed into computer. 8" how CHG 6 DF 2537 TI 27.8 QE 340 *8.* Depress matrix buttons A-5 (OT 280 gun CHG 1 DF 2141 TI 29.1 QE 403

*9.* Depress SM key. (g) Forward observer corrections.

- press ENTER key. *1.* Depress matrix buttons A-7
  - 
- more accurate solution. 3. On keyboard type in UP 10; de- (b) Firing data press ENTER key.
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

D 10 +200 *Note.* COMPUTE button may be used for

2\. Depress SM key. 105 how CHG 7 DF 2739 TI 35.0 QE 484 3. On keyboard type in DOWN 10; On depress ENTER key. DOWN 10;155 how CHG 7 DF 2337 TI 26.7 QE 296 depress ENTER key. 4. Depress matrix button A-8 8" how CHG 6 DF 2539 TI 28.0 QE 343 (ADD/DROP). 280 gun CHG 1 DF 2143 TI 29.4 QE 408

*5.* Depress SM key. (3) Store target as concentration \#1.

- 
- 
- *(c)* On keyboard type in 1; depress EN- steps and the solution of the survey: get coordinates 44667 43492, alti- SCP in computer.
- \(4\) End of mission. (OBS EAST).
  - *(a)* Depress matrix buttons E-1 *2.* Depress SM key. (EOM). *3.* On keyboard type in 44963.61; depress ENTER key. (b) Depress SM key. depress ENTER key. 4. Depress matrix button C-2 (OBS (c) On keyboard type in 0; depress EN- NORTH).

  <!-- -->

  - 

  <!-- -->

  - TElR key. 5. Depress SM key.

<!-- -->

- - pleted the field work for Battery "A" *8.* Depress SM key. position. The survey officer has 9. On keyboard type in 418.80; debrought the field notes into the fire di- press ENTER key. rection center to have the survey *10.* Depress matrix buttons D-3 checked on the computer. (OBS LOG STORE).

  <!-- -->

  - \(2\) The field work is tabulated as follows: *11.* Depress SM key.

Azimut SCP-TS 1 = 5598.1 mils ENTER key.

TS 1 = 918.06 meters vey.

TS 1-TS2 = -4.4 mils *5.* Depress SM key.

TS 3-BC = -2.5 mils *11.* Depress SM key.

*b. Operator Actions.* The operator is directed *12.* On keyboard type in -2.60; deby the S3 to compute the coordinates of the bat- press ENTER key.

\(a\) Depress matrix buttons E-4 (TGT tery center and to record the coordinates of the DATA STORE). various stations of the traverse survey.

- \(b\) Depress SM key. (1) Indicated below are the procedure
  - TER key. (Computer displays tar- *(a)* Place coordinates and altitude of

  <!-- -->

  - tude 475). *1.* Depress matrix buttons C-B
    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 
- 28\. **Solution of Traverse Survey** *6.* On keyboard type in 31694.50; dea. *Situation.* of Traverse Surveypress ENTER key.
  - 7\. Depress matrix buttons C-3 (1) The battalion survey party has corn- (OBS ALT).
    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - SCP 44963.61 *12.* On keyboard type in *1* (any num-31694.50 = Altitude 418.8 ber 1-9 could be used); depress

    <!-- -->

    - Distance SCP- (b) Computation of traverse type sur-

    <!-- -->

    - Vertical angle *1.* Depress matrix buttons D-4 SCP-TS 1 = -2.6 mils (OBS LOC RECALL).

    <!-- -->

    - Azimuth TS 1-- *2.* Depress SM key.

    <!-- -->

    - TS 2 = 692.5 mils *3.* On keyboard type in 1; depress Distance TS 1- ENTER key.

    <!-- -->

    - TS 2 = 1121.87 meters 4. Depress matrix buttons C-4 Vertical angle (OBS AZ).
      - 

    <!-- -->

    - Azimuth TS 2- *6.* On keyboard type in 5598.10; de-TS 3 = 5858.7 mils press ENTER key.

    <!-- -->

    - Distance TS 2- *7.* Depress matrix buttons C-5 TS 3 = 995.08 meters (OBS IORIZ DIST).

    <!-- -->

    - Vertical Angle *8.* Depress SM key.

    <!-- -->

    - TS 2-TS 3 = -3.3 mils 9. On keyboard type in 918.06-; de-Azimuth TS 3-BC = 5008.3 mils press ENTER key.

    <!-- -->

    - Distance TS 3--BC = 1120.62 meters *10.* Depress matrix buttons C-7 Vertical angle (OBS VERT ANGLE).
      - 

      <!-- -->

      - 

<!-- -->

- (SURVEY). (SURVEY).
- *14.* Depress SM key. *38.* Depress SM key.
- 32342, altitude 417.) tude 409).
- *16.* Depress matrix buttons C-4 *40.* Depress matrix buttons C-4 (OBS AZ). (OBS AZ).
- 
- *18.* On keyboard type in AZIMUTH *42.* On keyboard, type in AZIMUTH
- *19.* Depress matrix buttons C-5 *43.* Depress matrix buttons C-5 (OBS HORIZ DIST). (OBS HORIZ DIST).
- 
- 
- *22.* Depress matrix buttons C-7 *46.* Depress matrix buttons C-7 (OBS VERT ANGLE). (OBS VERT ANGLE).
- 
- Key. key.
- *25.* Depress matrix buttons D-5 *49.* Depress matrix buttons D-5 (SURVEY). (SURVEY).
- *26.* Depress SM key. *50.* Depress SM key.
- 412.) tude 406).
- 
- 
- 
- *31.* Depress matrix buttons C-5 TITUDE prior to terminating survey.
- 
- 
- (OBS VERT ANGLE). officer:
- 
- 

<!-- -->

- *13.* Depress matrix buttons D-5 *37.* Depress matrix buttons D-5
  - 
- *15.* On keyboard type in 1; depress *39.* On keyboard, type in 1; depress ENTER key. (Coordinates and ENTER key. Coordinates and altitude of traverse station 1 are altitude of TS 3 are displayed. displayed. Coordinates 44313 Coordinates 44514 34073, Alti-
  - 
- *17.* Depress SM key. *41.* Depress SM key.
  - 692.50; depress ENTER key. 5008.30; depress ENTER key.
    - 
- *20.* Depress SM key. *44.* Depress SM key.
- *21.* On keyboard type in DISTANCE *45.* On keyboard, type in DISTANCE 1121.87; depress ENTER key. 1120.62; depress ENTER key.
  - 
- *23.* Depress SM key. *47.* Depress SM key.
- *24.* On keyboard type in VERTICAL *48.* On keyboard, type in VERTICAL ANGLE -4.40; depress ENTER ANGLE -2.50; depress ENTER
  - 

  <!-- -->

  - 
- *27.* On keyboard, type in 1; depress *51.* On keyboard, type in 1; depress ENTER key. (Coordinates and ENTER key. (Coordinates and altitude of TS 2 are displayed. altitude of BC are displayed. Coordinates 45019 33215, altitude Coordinates 43417 34300 Alti-

*28.* Depress matrix buttons C-4 *Note.* The coordinates and altitude displayed during the process of computing the (OBS AZ). survey are rounded values and displayed *29.* Depress SM key. to the nearest meter. If, for some reason, the accuracy was desired to the hundredths *30.* On keyboard type in AZIMUTH of a meter they can be recalled from OB-5858.70; depress ENTER key. SERVER EASTING, NORTHING, and AL-

### (OBS HORIZ DIST). 29. Entry of Data for Battalion

*32.* Depress SM key.. *a. Situation Continued.* The remainder of *33.* On keyboard, type in DISTANCE the battalion has occupied positions. Battalion 995.08; depress ENTER key. survey has been completed and the following in- *34.* Depress matrix buttons C-7 formation has been received from the survey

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
<th>35.</th>
<th>Depress SM key.</th>
<th>Coordinates</th>
<th>43417<br />
4300</th>
<th>4</th>
<th>434</th>
</tr>
&#10;<tr>
<td></td>
<td></td>
<td>Coordinates</td>
<td>43417 34300</td>
<td>43906 34682</td>
<td>43462 34603</td>
</tr>
<tr>
<td>36.</td>
<td>On keyboard, type in VERTICAL</td>
<td>Altitude</td>
<td>406</td>
<td>395</td>
<td>398</td>
</tr>
<tr>
<td></td>
<td>ANGLE -3.30;<br />
depress ENTER</td>
<td>Az of Fire</td>
<td>60</td>
<td>60</td>
<td>60</td>
</tr>
<tr>
<td></td>
<td>key.</td>
<td>Latitude</td>
<td>34°N</td>
<td>34°N</td>
<td>34°N</td>
</tr>
</tbody>
</table>

Grid Declination +5 mils +5 mils +5 mils *(c)* EOM "B" Battery. Deflection: *1.* Depress "B" button.

|  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|
| 105 how | 2800 | 2800 | 2800 | 2\. | Depress | matrix | buttons | E-1 |
| 155 how | 2400 | 2400 | 2400 |  | (EOM). |  |  |  |
| 8" how | 2600 | 2600 | 2600 | 3\. | Depress SM key. |  |  |  |
| 280 gun | 2200 | 2200 | 2200 | 4\. |  |  | On keyboard, type in 0; depress |  |

- *b. Operator Actions.* The operator sets up ENTER key. the batteries for desired calibres and enters the (3) Enter "B" Battery data. survey information. (a) Depress matrix buttons H-1
  - \(1\) Correct "A" Battery's data. (BTRY EAST).
    - *(a)* Depress "A" battery button. *(b)* Depress SM key.

    <!-- -->

    - *(b)* Depress matrix buttons H-1 (c) On keyboard, type 43906; depress (BTRY EAST). ENTER key.

    <!-- -->

    - 

    <!-- -->

    - *(d)* On keyboard, type 43417; depress (BTRY NORTH). ENTER key. *(e)* Depress SM key.

    <!-- -->

    - *(e)* Depress matrix buttons H-2 *(f)* On keyboard, type 34682; depress (BTRY NORTH). ENTER key.

    <!-- -->

    - 

    <!-- -->

    - \(g\) On keyboard, type 34300; depress (BTRY ALT). ENTER key. *(h)* Depress SM key.

    <!-- -->

    - *(h)* Depress matrix buttons H-3 *(i)* On keyboard, type 395; depress EN- (BTRY ALT). TER key.

    <!-- -->

    - 

    <!-- -->

    - *(j)* On keyboard, type 406; depress EN- (BTRY AZ LAID). TER key. *(k)* Depress SM key.

    <!-- -->

    - *(k)* Since azimuth of fire, deflection, (I) On keyboard, type 60; depress ENlatitude, and grid declination angle TER key. have not changed no further entry (m) Depress matrix buttons H-5 need be made. However, they (BTRY DF). should be checked using the RE- *(n)* Depress SM key.

  <!-- -->

  - - *(a)* Set up *"B"* Battery for desired cal- key.
      - 

      <!-- -->

      - ate numbered button (1 or 2 de- been entered for "A" Battery. pending upon program). (4) Set up of "C" Battery. Repeat (2)

      <!-- -->

      - 

    <!-- -->

    - - 

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

<!-- -->

- - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

- - 

  <!-- -->

  - 

  <!-- -->

  - 

- *(c)* Depress SM key. *(d)* Depress matrix buttons H-2
  - 

  <!-- -->

  - 

- *(f)* Depress SM key. (g) Depress matrix buttons H-3
  - 

  <!-- -->

  - 

- *(i)* Depress SM key. *(j)* Depress matrix buttons H-4
  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - CALL procedures. (2) Up Set of "B" Battery. *(o)* On keyboard, type deflection for (2) "B" Set Battery. Up of calibre desired; depress ENTER

ibre. *Note.* Latitude and grid declination angle *1.* Depress matrix buttons F-5 need not be entered for battery. These are (SET UP). non-battery associated functions and the entry of this data for any battery suffices for *2.* Depress "B" button and appropri- all batteries. This information has already

- S. Depress SET UP button. above depressing the "C" Battery but *b)* Zero Corrections "B" Battery. ton instead of the "B" Battery button.
  - *1.* Depress "B" Button. (5) Entry of "C" data. Repeat (3) above *2.* Depress matrix buttons H-7 depressing the "C" Battery button and i(ZERO CORR). entering the data listed for "C" Bat-3. Depress SM key. tery in a above.

  <!-- -->

  - 4\. On keyboard, type in 0; depress *c. Situation Continued.* The following in-ENTER key. formation is reported by the batteries:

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
<th>Muzzle Velocity-Shell HE, Lot T(105), TZ(155,<br />
8, 280)</th>
<th>A</th>
<th>B</th>
<th></th>
<th>C</th>
<th>On keyboard, type in 33.6;<br />
de<br />
4.<br />
press ENTER key.<br />
press ENTER key.</th>
</tr>
&#10;<tr>
<td>105 how</td>
<td>Chg 6<br />
Chg 7</td>
<td>359.6<br />
457.8</td>
<td>357.4<br />
456.1</td>
<td>356.2<br />
454.9</td>
<td>On keyboard, type in 2; depress<br />
5.<br />
ENTER key.</td>
</tr>
<tr>
<td>155 how</td>
<td>Chg 5<br />
Chg 6<br />
Chg 7</td>
<td>370.0<br />
460.2<br />
562.0</td>
<td>368.2<br />
459.1<br />
560.4</td>
<td>367.1<br />
457.6<br />
559.1</td>
<td>On keyboard, type in 35.4; de<br />
6.<br />
press ENTER key.</td>
</tr>
<tr>
<td>8" how</td>
<td>Chg 5<br />
Chg 6</td>
<td>417.6<br />
495.0</td>
<td>414.6<br />
490.9</td>
<td>412.0<br />
488.0</td>
<td>Subparagraph<br />
6<br />
Note.<br />
3 through<br />
(c)<br />
above refers to the 105 howitzer.<br />
Type in</td>
</tr>
<tr>
<td>280 gun</td>
<td>Chg 1<br />
Chg 2</td>
<td>416.2<br />
538.1</td>
<td>417.3<br />
536.1</td>
<td>416.8<br />
537.1</td>
<td>appropriate quantities listed for other cali<br />
Subparagraph (c) 5 and 6 above are<br />
bres.<br />
omitted for 8" howitzer and 280 gun units.</td>
</tr>
<tr>
<td>Projectile Weight</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>105 how-Shell HE</td>
<td></td>
<td>33.6</td>
<td>33.6</td>
<td>34.2</td>
<td>Batteries-repeat<br />
"B" and "C"<br />
(2)<br />
(1)</td>
</tr>
<tr>
<td></td>
<td>Shell WP</td>
<td>35.4</td>
<td>35.4</td>
<td>35.4</td>
<td>above for "B"<br />
and "C" Batteries by</td>
</tr>
<tr>
<td>155 how-Shell HE</td>
<td></td>
<td>95.0</td>
<td>96.1</td>
<td>97.2</td>
<td>depressing<br />
the<br />
appropriate<br />
battery</td>
</tr>
<tr>
<td></td>
<td>Shell WP</td>
<td>98.3</td>
<td>98.3</td>
<td>98.3</td>
<td>button and entering information listed</td>
</tr>
<tr>
<td>8" how -Shell</td>
<td>HE</td>
<td>200.0</td>
<td>202.5</td>
<td>205.0</td>
<td>for that battery.</td>
</tr>
<tr>
<td>280 gun-Shell HE</td>
<td></td>
<td>600.0</td>
<td>603.5</td>
<td>603.6</td>
<td>e. Situation Continued.<br />
The following com</td>
</tr>
<tr>
<td>Powder Temperature</td>
<td></td>
<td>+280</td>
<td>+29'</td>
<td>+26'</td>
<td>at the<br />
puter met message has been received</td>
</tr>
</tbody>
</table>

- *d. Operator Actions Continued. The* operator battalion FDC. enters the battery information. Identi- Octant Country Service Location Date Time Station MDP
  - - - *1.* Depress matrix buttons G-1True **values**

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

<!-- -->

- - 

  <!-- -->

  - 

  <!-- -->

  - 

- - (PROJ WT). the met message.

  <!-- -->

  - 

  <!-- -->

  - 3\. On keyboard, type in 1; depress INPUT). ENTER key. (2) Depress SM key.

<!-- -->

- A *<sup>B</sup>* C 4. On keyboard, type in 33.6; de-
  - 

  <!-- -->

  - 

<!-- -->

- 105 how-Shell HE 33.6 33.6 34.2 (2) "B" and "C" Batteries-repeat (1) Shell WP 35.4 35.4 35.4 above for "B" and "C" Batteries by 155 how-Shell HE 95.0 96.1 97.2 depressing the appropriate battery Shell WP 98.3 98.3 98.3 button and entering information listed
- Powder Temperature +280 +29' +26' puter met message has been received at the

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
<th>Batterydepress<br />
Battery<br />
"A"<br />
"A"<br />
(1)<br />
button and enter.</th>
<th>fic.ti</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>)</th>
<th>height Pressure<br />
5STD</th>
</tr>
&#10;<tr>
<td>Muzzle Velocity.<br />
(a)</td>
<td>METCM 1</td>
<td>US</td>
<td>L</td>
<td>361 320</td>
<td>26</td>
<td>1620</td>
<td>036</td>
<td>974</td>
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
<th>~~~(MV).<br />
Line N.<br />
Wind<br />
Wind<br />
Depress SM key.<br />
2.<br />
zz<br />
T(11Cture<br />
direction<br />
petd<br />
(10's M)<br />
(TTT)<br />
(knots)<br />
AMS/A<br />
On keyboard, type in 16; depress<br />
3.<br />
FFF<br />
AM<br />
ddd<br />
~~~~ENTER key.<br />
~00<br />
010<br />
011<br />
2693<br />
01<br />
048<br />
019<br />
2679<br />
On keyboard, type in 359.6; de-<br />
4.<br />
02<br />
032<br />
014<br />
2673<br />
press ENTER key.<br />
056<br />
2617<br />
03<br />
037<br />
On keyboard, type in 17; depress<br />
5.<br />
014<br />
2672<br />
04<br />
015<br />
1093<br />
ENTER.key.05<br />
2718<br />
540<br />
014</th>
<th colspan="6">values</th>
</tr>
&#10;<tr>
<td></td>
<td>Density</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>1277</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>1266</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>1243</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>1195</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>1016</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>ENTER key.<br />
512<br />
022<br />
2707<br />
°06</td>
<td>0953</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>On keyboard, type in 457.8; de-<br />
6.<br />
07<br />
516<br />
033<br />
2672</td>
<td>0903</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>press ENTER key.<br />
08<br />
504<br />
060<br />
2672</td>
<td>0846</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Note.<br />
Subparagraph<br />
(a)<br />
through<br />
3<br />
09<br />
492<br />
070<br />
2657<br />
6</td>
<td>0802</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>above refers to the 105 howitzer.<br />
Type in<br />
065<br />
2616<br />
10<br />
491</td>
<td>0763</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>appropriate<br />
quantities<br />
listed<br />
for<br />
other<br />
490<br />
060<br />
2580<br />
11</td>
<td>0725</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>calibres.<br />
485<br />
050<br />
2542<br />
12</td>
<td>0665</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>13<br />
475<br />
055<br />
2483</td>
<td>0596</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Powder Temperature.<br />
(b)<br />
480<br />
2410<br />
052<br />
14</td>
<td>0533</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>matrix<br />
buttons<br />
Depress<br />
G-2<br />
1.<br />
15<br />
490<br />
055<br />
2327</td>
<td>0478</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>(POWD TEMP).<br />
060<br />
2248<br />
16<br />
500</td>
<td>0427</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>550<br />
058<br />
2192<br />
17</td>
<td>0375</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Depress SM key.<br />
2.<br />
18<br />
601<br />
036<br />
2141</td>
<td>0328</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>type in +28;<br />
On keyboard,<br />
de-<br />
3.<br />
035<br />
19<br />
614<br />
2106</td>
<td>0284</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>press ENTER key.<br />
20<br />
587<br />
032<br />
2119</td>
<td>0237</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

- \(c\) Projectile Weight. *f. Operator Actions.* Having been directed *1.* Depress matrix buttons G-3 to enter the met, the operator manually enters
  - *2.* Depress SM key. (1) Depress matrix buttons G-5 (MET
    - 

<!-- -->

- \(3\) On keyboard, type 0; depress ENTER *(e)* Depress matrix buttons A-3 key. (The numbers 88 will be dis- (TGT NORTH). played, indicating manual met input (f) Depress SM key.
- \(4\) On keyboard, type ID line: 261620 press ENTER key.
- \(5\) On keyboard, type 00 line: 00 010 011 (TGT ALT.) 2693 1277; depress ENTER key (af- *(i)* Depress SM key. ter entering line, *01* will be displayed *(j)* On keyboard, type in 418; depress to indicate the computer is ready for ENTER key.
- \(6\) On keyboard, type in 01 line: 01 048 (POWD TEMP). 019 2679 1266; depress ENTER key. (1) Depress SM key.
- \(7\) Continue this procedure for each line *(m)* On keyboard, type in +30, depress of the met. ENTER key.
- \(8\) Terminate the mode by depressing 9 *(n)* Depress COMPUTE button. on the keyboard; depress ENTER key. Initial Firing Data

<!-- -->

- entered.
- *(b)* The ability to place the fire of three 280 gun CHG 1 DF 2145 QE 337

### 30. Target of Opportunity Mission (a) Observer correction.

*a. Situation.* A fire mission is received from R 30 -200 the Air OP and the S-3 issues his fire order. *1.* Depress matrix buttons B-4

Coordinates 44350 4197 ALPHA, 2 volleys 2. Depress SM key.

Will Adjust CONC AB 102 TER key.

Powder temperature = +30' (RIGHT/LEFT).

Projectile weight = No change 5. Depress SM key.

*Note* 1. Since this is a target of opportunity, the depress ENTER key. S-3 decides to use an odd lot of ammunition. He de- buttons A-S cides to let the computer select the optimum charge ADD/DROP). for this mission. (ADD/DROP).

*Note* 2. Use Shell HE in fire for effect for 8" how- 8. Depress SM key. itzer and 280 gun. 9. On keyboard type in DROP 200;

- - - 

    <!-- -->

    - ~(a) button. Depress "A" ~more accurate solution.) (a) Depress "A" button. *(b) Subsequent firing data. (b)* Depress matrix buttons A-2 *(b) Subsequent firing data.*

    <!-- -->

    - 

    <!-- -->

    - 

<!-- -->

- 
- 
- mode.) *(g)* On keyboard, type in 41970; de-
- 036 974; depress ENTER key. *(h)* Depress matrix buttons A-4
  - 

  <!-- -->

  - 
- 01 line of met message. *(k)* Depress matrix buttons G-2
  - 

  <!-- -->

  - 

  <!-- -->

  - 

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
<td>Note. At this time the S-3 has:</td>
<td>105 how</td>
<td>CHG 7</td>
<td>DF 2739</td>
<td>QE 407</td>
</tr>
<tr>
<td>(a) Requirements for a predicted fire so-<br />
lution for shell HE in the charges for</td>
<td>155 how</td>
<td>6<br />
HG 6</td>
<td>DF 2341<br />
DF 2341</td>
<td>QE 349<br />
QE 349</td>
</tr>
<tr>
<td>has<br />
which<br />
a muzzle<br />
velocity<br />
been</td>
<td>how<br />
8"</td>
<td>CHG 5</td>
<td>DF 2543</td>
<td>QE 377</td>
</tr>
<tr>
<td>entered.</td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

- batteries on a target. (2) Procedure for processing subsequent correction.
  - 

<!-- -->

- *Fire mison Fire order* (GT LN ADJ).
  - 
- Platoon of infantry in SHELL WP in effect \~\~\~\~\~~foxholes S\~~3. Onkeyboard, type 0; depress EN-
  - *Other data 4.* Depress matrix buttons A-6
    - 

  <!-- -->

  - Altitude = 418 6. On keyboard type in RIGHT 30;
    - 

    <!-- -->

    - 

    <!-- -->

    - 

  <!-- -->

  - *b. Operator Actions.* depress ENTER key. *10.* Depress TRIG button. (COM- (1) Perform procedure steps for proces- *10.* Depress TRIG button. (COMsing the initial firing data. PUTE button may be used for
    - 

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
<th>(TO~T EAST).<br />
(TGT EAST).</th>
<th>105 how</th>
<th>CHG 7</th>
<th>DF 2735</th>
<th>QE 393</th>
</tr>
&#10;<tr>
<td>(c) Depress SM key.</td>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2337</td>
<td>QE 336</td>
</tr>
<tr>
<td>keyboard, type in 44350; de-<br />
(d) On</td>
<td>how<br />
8"</td>
<td>CHG 5</td>
<td>DF 2539</td>
<td>QE 363</td>
</tr>
<tr>
<td>press ENTER key.</td>
<td>280 gun</td>
<td>CHG 1</td>
<td>DF 2141</td>
<td>QE 324</td>
</tr>
</tbody>
</table>

**AGO 8494A 55** *(c) Observer correction.* 105 how

- *1.* Depress matrix buttons A-8 155 how
- *2.* Depress SM key. 8" how
- *3.* On keyboard, type in ADD 100; Coordinates 44362 41817 Altitude 418 depress ENTER key. 280 gun
- 4\. Depress TRIG button. (COM- Coordinates 44362 41817 Altitude 418
- 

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
<th>105 how</th>
<th>CHG 7</th>
<th>DF 2735</th>
<th>QE 401</th>
<th>the map does not agree within one</th>
</tr>
&#10;<tr>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2337</td>
<td>QE 342</td>
<td>meter of the altitude displayed, the</td>
</tr>
<tr>
<td>8"<br />
how</td>
<td><br />
CHG 5</td>
<td><br />
DF 2539</td>
<td><br />
QE 370</td>
<td>new altitude is placed in the corn<br />
puter to determine new coordinates.</td>
</tr>
<tr>
<td>280 gun</td>
<td>CHG 1</td>
<td>DF 2141</td>
<td>QE 331</td>
<td>This procedure continues until two</td>
</tr>
</tbody>
</table>

- *1.* Depress matrix buttons A-8 Altitude 430
- 
- *3.* On keyboard, type in DROP 50; *(f)* The new coordinates and altitude depress ENTER key. are displayed.
- 4\. Depress matrix buttons B-5 105 how
- 5\. Depress SM key. 155 how
- *6.* On keyboard, type in 2; depress Coordinates 44359 41793 -Altitude 430 ENTER key.
- 

*Note.* Do not use 4-7 above for 8" how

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
<th>105 how</th>
<th>CHG 7</th>
<th>DF 2734</th>
<th>QE 395</th>
<th>and determine a new altitude.</th>
</tr>
&#10;<tr>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2336</td>
<td>QE 340</td>
<td>Altitude 428</td>
</tr>
<tr>
<td>how<br />
8"</td>
<td>CHG 5</td>
<td>DF 2539</td>
<td>QE 367</td>
<td>(h) On keyboard, type in 428; depress</td>
</tr>
<tr>
<td>280 gun</td>
<td>CHG 1</td>
<td>DF 2141</td>
<td>QE 328</td>
<td>ENTER key.</td>
</tr>
</tbody>
</table>

- *c. Situation Continued.* The S-3 directs the *(i)* The new coordinates and altitude operator to perform data for replot on this tar- are displayed. get and store the target as concentration \#2. 105 how
- data for replot and records target as concentra- 155 how tion number 2. Coordinates 44359 41797 Altitude 428
  - \(1\) Procedure steps for data for replot. 8" how
    - PLOT RECT). 280 gun

    <!-- -->

    - 

    <!-- -->

    - altitude are displayed. termine a new altitude.

+100 Coordinates 44362 41817 Altitude 418

(ADD/DROP). Coordinates 44362 41817 Altitude 418

PUTE button may be used for *(d)* The coordinates are plotted on a more accurate solution.) map. The new altitude is deter- *(d) Subsequent firing data.* mined. If the altitude derived from 280 gun CHG 1 DF 2141 QE 331 This procedure continues until two *(e) Observer correction.* successive altitudes agree within -50 FFE one meter.

- (ADD/DROP). *(e)* On keyboard, type in 430; depress *2.* Depress SM key. ENTER key.
  - 

(PROJ TYPE). Coordinates 44359 41797 Altitude 430

7\. Depress COMPUTE button. 8" how Coordinates 44359 41792 Altitude 430

and 280 gun. 280 gun Coordinates 44359 41791 Altitude 430 (f) *Subsequent firing data. (g)* Plot the new coordinates on a map

- 
- 

*d. Operator Actions.* The operator performs Coordinates 44360 41800 Altitude 428

\(a\) Depress matrix buttons E-8 (RE- Coordinates 44359 41797 Altitude 428 *(b)* Depress SM key. Coordinates 44359 41796 Altitude 428 (c) The fire-for-effect coordinates and *(j)* Plot the new coordinates and de-

- *(k)* This altitude agrees within one (OT AZ). meter of the previous altitude dis- *(f)* Depress SM key. cedure is complete. TER key.

- \(1\) Terminate replot by typing in PE- (h) Depress matrix buttons A-6 RIOD on keyboard, and depress (RIGHT/LEFT). ENTER key. *(i)* Depress SM key.

- - *(a)* Depress matrix buttons E-4 press ENTER key.

  <!-- -->

  - 

  <!-- -->

  - *(c)* On keyboard type in 2; depress EN- (1) Depress SM key.

- - *(a)* Depress matrix buttons E-1 (2) Procedure for determining initial **fir-** (EOM). ing data.

  <!-- -->

  - 

  <!-- -->

  - \(c\) On keyboard type in 0; depress EN- (HI ANGLE). TER key. *(b)* Depress SM key.

### 31. High Angle and Battalion Mass Missions (c) On keyboard type 0; depress EN-

*a. Situation.* The following fire mission is TER key. received in the FDC. The S-3 gives the fire *(d)* Depress COMPUTE button. Initial order as shown. firing data is displayed.

From Cone \#1, Az 240 Bn, "A", FZ Q, 2 volleys 155 how CHG 5 DF 2349 QE 922 R150-400 Cone AB 103

*Note* 1. Since this is a high angle and will adjust mission, the S-3 decides to use an odd lot of ammuni- (3) Subsequent Observer Correction. tion. He decides to let the computer select the optimum +200 charge for this mission. (4) Procedure for determining subsequent

*Note* 2. In the event that "A" battery is a 280 gun Battery, disregard target location given above and use the following target location-Coordinates 51100 44380, *(a)* Depress matrix buttons A-8 Altitude 420. Answers given for mission in this case (ADD/DROP). are based on this target. In the event that "B" and "C" batteries are 280 gun batteries, answers are based on this target also. *(c)* On keyboard type ADD 200; de-

- *b. Operator Actions.* The operator enters press ENTER key. the target data and adjusts with Battery "A". *(d)* Depress TRIG button. (COM-
  - - 

    <!-- -->

    - *(b)* Depress matrix buttons A-1 105 how CHG 7 DF 2777 QE 1066 (TGT DATA RECALL). 155 how CHG 5 DF 2343 QE 844

    <!-- -->

    - 

    <!-- -->

    - 8" how CHG4 DF2539 QE 822 *(d)* On keyboard type 1; depress EN- " how CHG 4 DF 259 QE 822 TER key. (Computer displays 280 gun CHG 2 DF 1668 QE 1196 44667 43492, alt 475). & No solution

<!-- -->

- Altitude 428 *(e)* Depress matrix buttons A-5
  - 
- played, therefore the replot pro- *(g)* On keyboard type 240; depress EN-
  - 

  <!-- -->

  - 
- \(2\) Procedure for recording target. *(j)* On keyboard type RIGHT 150; de-
  - (TGT DATA STORE). *(k)* Depress matrix buttons A-8 *(b)* Depress SM key. (ADD/DROP).
    - 
- TER key. *(m)* On keyboard type DROP 400; de- (3) Cease fire end of mission. press ENTER key.
  - 

  <!-- -->

  - *(b)* Depress SM key. (a) Depress matrix buttons B-2
    - 

    <!-- -->

    - 

    <!-- -->

    - 

*Fire mission Firs order* 105 how CHG 7 DF 2781 QE 1084

Mortars Mortars behind hill, 8" how CHG 4 DF 2545 QE 910 behind hill,

High Angle 280 gun CHG 2 DF 1664 QE 1204 Fuze VT, Will Adjust & No solution

- 

- - 

  <!-- -->

  - 

  <!-- -->

  - 

- \(1\) Procedure for entering target loca- PUTE button may be used for more tion. accurate solution.) Subsequent fir- *(a)* Depress "A" Button. ing data is displayed.

*(c)* Depress SM key. \_\_ \_

*c. Situation Continued.* A more lucrative *(h)* Depress SM key. and urgent target is reported to the FDC. The *(i)* On keyboard, type 428; depress EN-S-3 decides to temporarily interrupt "A" bat- TER key. tery's mission to mass the battalion on this target. He plans to use the computer's predicted fire capability to place immediate fire for effect (a) Depress matrix buttons D-8 on the target. However, he desires to continue (MASS FIRES). "A" battery's mission after the completion of *(b)* Depress SM key. firing the mass mission. The data for the new *(c)* On keyboard, type 123; depress ENtarget is: TER key.

Coordinates 46038 42230 Bn, Lot TZ, CHG 7 compute. Altitude 428 meters 3 volleys (a) Depress matrix buttons B-I Two convoys at road inter- Cone AR 104 section, FFE. (CHG).

*Note* 1. Charge given in fire order is for 105 how- *(b)* Depress SM key. itzer. Use the following charges for other calibres: *(c)* On keyboard, type 7; depress EN-

280 gun Charge 1 for other calibres).

- *d. Operator Actions.* The operator tempo- *(d)* Depress COMPUTE button Firing rarily stores "A" battery's mission and clears data is displayed for "A" battery. overrides from computer. overrides computer. from 105 how CHG 7 DF 2543 QE 461
  - - 

    <!-- -->

    - 

    <!-- -->

    - \(c\) On keyboard, type 0; depress EN- *(e)* Depress "B" Battery button.

  <!-- -->

  - \(2\) Procedure to clear overrides. (CHG).
    - *(a)* Depress matrix buttons E-1 (g) Depress SM key.

    <!-- -->

    - 
- *e. Operator Actions.* The operator enters the for other calibres). new target, masses the battalion on it, and com- *(i)* Depress COMPUTE button. Firing
  - - 

    <!-- -->

    - 

    <!-- -->

    - \(c\) On keyboard, type 46038; depress 280 gun CHG 1 DF 1990 QE 346 ENTER key. *(j)* Depress "C" Battery Button.

    <!-- -->

    - (TGT NORTH). (CHG).

    <!-- -->

    - 

    <!-- -->

    - *(f)* On keyboard, type 42230; depress *(m)* On keyboard, type 7; depress EN-

    <!-- -->

    - (TGT ALT). for other calibre).

<!-- -->

- 

- 

- - 

  <!-- -->

  - 

  <!-- -->

  - 

- Fire request *Fire order* (3) Procedure to enter fire order data and
  - 

  <!-- -->

  - 

- 155 how Charge 6 TER key (for 105 howitzer unit; 8" how Charge S use charge listed in c above note 1,
  - 

- \(1\) Procedure to store mission. 15 how C DF 243 E *(a)* Depress matrix buttons D-7 6 DF 214 QE 92 (TEMP MSN STORE). 8" how CHG 5 DF 2345 QE 422 (b) Depress SM key. 280 gun CHG 1 DF 1946 QE 376
  - 

  <!-- -->

  - TER key. *(f)* Depress matrix buttons B-1
    - 

  <!-- -->

  - *(h)* On keyboard, type 7; depress EN- *(b)* On keyboard, type 0; depress EN- TER key (for 105 howitzer unit; TER key. use charge listed in c above, note 1,

- putes firing data. data is displayed for "B" Battery.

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
<td>Procedure to enter target.<br />
(1)</td>
<td>105 how</td>
<td>CHG 7</td>
<td>DF 2585</td>
<td>QE 424</td>
</tr>
<tr>
<td>(a) Depress<br />
matrix<br />
buttons<br />
A-2</td>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2186</td>
<td>QE 363</td>
</tr>
<tr>
<td>(TGT EAST).<br />
(b)<br />
Depress SM key.</td>
<td>how<br />
8"</td>
<td>CHG 5</td>
<td>-<br />
DF 2388</td>
<td>-<br />
QE 396</td>
</tr>
</tbody>
</table>

- 
- *(d)* Depress matrix buttons A-3 (k) Depress matrix buttons B-1
- *(e)* Depress SM key. (1) Depress SM key.
- ENTER key. TER key (for 105 howitzer unit; *(g)* Depress matrix buttons A-4 use charge listed in c above, note 1,

\(n\) Depress COMPUTE button. Firing *(b)* Depress SM key.

105 how CHG 7 DF 2536 QE 442 press ENTER key. 155 how CHG 6 DF 2136 QE 380 *(d)* Depress matrix buttons A-8 8" how CHG 5 DF 2338 QE 417 (ADD/DROP). 280 gun CHG 1 DF 1939 QE 360 *(e)* Depress SM key.

no further fire for effect. The S-3 decides to store the target as Conc \#7 and continue with *(g)* Depress TRIG button. (COMthe high angle mission interrupted by this PUTE button may be used for more

- \(1\) Procedure for storing target. ing data is displayed.
  - *(a)* Depress matrix buttons E-4 105 how CHG 7 DF 1776 QE 1075

  <!-- -->

  - 

  <!-- -->

  - *(c)* On keyboard, type 7; depress EN- 280 gun CHG 2 DF 1665 QE 1199 TER key. (Computer displays co- & No solution ordinates 46038 42230, altitude
- \(2\) Procedure for ending mission. +50 FFE
  - (EOM ) . for-effect data.

  <!-- -->

  - 

  <!-- -->

  - *(c)* On keyboard, type 0; depress EN- (ADD/DROP). TER key. *(b)* Depress SM key.

  <!-- -->

  - peat *(a)* through (c) above for "B" ENTER key.

  <!-- -->

  - 
- \(3\) Procedure for recalling high angle 105 how CHG 7 DF 2775 QE 1071
  - *(a)* Insure that "A" battery button is 8" how C 5 DF2574 QE 1127 8" how CHG 5 DF2574 QE 1127 depressed.

  <!-- -->

  - *(b)* Depress matrix button D-6 280 gun CHG 2 DF 1666 QE 1198 (TEMP MSN RECALL). & No solution

  <!-- -->

  - 

  <!-- -->

  - TER key. (Computer displays co- location above. ordinates 44766 43263, altitude 475 (1) Procedure for massing fires. in case of 105mm, 155mm, and 8- (1) Procedure for massing res howitzer, coordinates 51147, (a) Depress matrix buttons D-8 inch howitzer, coordinates 51147, (MASS FIRES). altitude 420 for 280mm gun).
- \(4\) Subsequent observer correction. *(b)* Depress SM key.
- \(5\) Procedure for determining subsequent TER key.
  - *(a)* Depress matrix buttons A-6 feet data for Battery "B". (RIGHT/LEFT). (a) Depress "B" button.

<!-- -->

- 
- data is displayed for "C" Battery. *(c)* On keyboard, type RIGHT 20; de-
  - 

  <!-- -->

  - 
- 28 gn D-- CG 199 .6 (f) On keyboard, type DROP 100; de- *f. Situation Continued.* The observer desires
- mission, accurate solution.) Subsequent fir-

(TGT DATA STORE). 155 how CHG 5 DF 2342 QE 893 (b) Depress SM key. 8" how CHG 5 DF 2574 QE 1130

- 428.) (6) Subsequent observer correction.
- \(a\) Depress matrix buttons E-1 (7) Procedure for determining the fire-
- \(b\) Depress SM key. *(a)* Depress matrix buttons A-8
  - 
- *(d)* Depress "B" battery button and re- (c) On keyboard, type ADD 50; depress
- battery. *(d)* Depress TRIG button. (COM- (e) Depress "A" battery button and re- PUTE button may be used for more peat (2) *(a)* through (c) for "A" accurate solution.) Fire-for-effect battery. data for Battery "A" is displayed.

mission. 155 how CHG 5 DF 2341 QE 873

- *(c)* Depress SM key. *g. Operator Actions.* The operator masses *(d)* On keyboard, type 0; depress EN- the fire of Batteries "B" and "C" on the target
  - - 

    <!-- -->

    - 

  <!-- -->

  - R 20, -100 (c) On keyboard,.type 123; depress EN-

  <!-- -->

  - firing data. (2) Procedure for computing fire for ef-
    - 

<!-- -->

- *(b)* Depress matrix buttons B-2 Altitude 486 (105, 155, 8") (HI ANGLE). Altitude 436 (280)
- 
- *(d)* On keyboard, type 0; depress EN- depress ENTER key.
- *(e)* Depress COMPUTE button. Corn- are displayed. puter displays fire-for-effect data *Coordinate Altitude*

105 how CHG 7. DF 2832 QE 1104 155 how 44773 43202 486 -\~~- - \~~8" how 44773 43202 486 155 how CHG 5 DF 2400 QE 969 280 gun 51151 44517 436 8" how CHG 4 DF 2597 QE 964 (g) Plot the new coordinates and de-280 gun CHG 2 DF 1683 QE 1218 termine a new altitude.

- - 

  <!-- -->

  - *(b)* Depress matrix buttons B-2 280 gun 51151 44517 437

  <!-- -->

  - 

  <!-- -->

  - *(d)* On keyboard, type 0; depress EN- played, therefore, the replot pro- TER key. cedure is complete.

  <!-- -->

  - puter displays fire-for-effect data key. for Battery "C". (2) Procedure for recording target.

155 how CHG 5 DF 2345 QE 930 (TGT DATA STORE}. 8" how CHG 4 DF 2543 QE 932 *(b)* Depress SM key.

- *h. Situation Continued.* The observer send (a) Depress matrix buttons E-1 back "End of Mission, many casualties, request replot". The S-3 decides to replot the target and record it as Cone \#3. *(b)* Depress SM key.
- *i. Operator Actions.* Operator performs data (c) On keyboard, type 0; depress ENfor replot and records the target as Cone \#3. ter key.
  - - 

    <!-- -->

    - 

    <!-- -->

    - \(c\) The fire-for-effect coordinates and

determine the new altitude. 43137 Altitude 457

- 
- \(c\) I)epress SM key. *(e)* On keyboard, type in 486; (436);
  - TER key. *(f)* The new coordinates and altitude

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<td>for Battery "B".</td>
<td>105 how</td>
<td>44773 43205</td>
<td>486</td>
</tr>
<tr>
<td>CHG 7. DF 2832 QE 1104<br />
105 how</td>
<td>155 how</td>
<td>44773 43202</td>
<td>486</td>
</tr>
<tr>
<td>-<br />
-~~-</td>
<td>~~8" how</td>
<td>44773 43202</td>
<td>486</td>
</tr>
<tr>
<td>155 how CHG 5 DF 2400 QE<br />
969</td>
<td>280 gun</td>
<td>51151 44517</td>
<td>436</td>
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
<th>&amp; No solution</th>
<th></th>
<th colspan="2">Mor</th>
<th></th>
</tr>
&#10;<tr>
<td>Procedure for computing fire-for-ef-<br />
(3)</td>
<td>105 how</td>
<td>Coordite.<br />
44773 43205</td>
<td>Attitude<br />
487</td>
<td></td>
</tr>
<tr>
<td>feet data for Battery "C".</td>
<td>155 how</td>
<td>44773 43202</td>
<td colspan="2">487</td>
</tr>
<tr>
<td>(a)<br />
I)epress "C" button.</td>
<td>8" how</td>
<td>44773 43201</td>
<td>487</td>
<td></td>
</tr>
</tbody>
</table>

- (HI ANGLE). (h) This new altitude agrees within 1 (c) Depress SM key. meter of the previous altitude dis-
- *(e)* Depress COMPUTE button. Com- *(i)* Type in PERIOD; depress ENTER
  - 
- 105 how CHG 7 DF 2779 QE 1093 (a) Depress matrix buttons E-4
  - 
- 2-8- 2 DF gun 158 CHG QE *1215(c)* On keyboard, type in 3; depress EN- 280 gun CHG 2 DF 1658 QE 1215 TER key.
  - & No solution (3) Procedures for ending mission.
    - 

    <!-- -->

    - 

    <!-- -->

    - 
- \(1\) Procedure for performing replot. *(d)* Depress "B" and "C" battery buttons and repeat *(a)-(c)* above for (a) Depress matrix buttons E-8 these batteries. (REPLOT RECT).

### (b) Depress SM key. 32. Precision Registration

*a. Situation.* . Weather conditions have changed considerably and the S-3 decides to *Coordinetes Altitude* fire a precision registration to improve the ac- 105 how 44774 43209 475 155 how 44774 43209 475 curacy of his fires. Because of the degree of 8" how 44774 43209 475 change in the met conditions, he decides to set 280 gun 51154 44521 420 met to standard prior to firing the registration.

*(d)* Plot the coordinates on a map and Registration Point 1 Coordinates 43196 teriel conditions are available to the S-3 at the enters the registration point, fire request, and

Muzzle Velocity No change from paragraph 29c registration. Powder Temperature +60' +62 ° +61 ° Projectile Weight No change from paragraph 29c (1) Procedure for computing initial firing Since the unit has remained in the same posi- data. tion, there is no change in surveyed data. *(a)* Depress "A" battery button.

*c. Operator Actions.* The operator corrects *(b)* Depress matrix buttons A-2 the battery data and sets the met to standard in (TGT EAST). preparation for the registration. (c) Depress SM key.

*Note.* Prior to computing a registration on the corn- *(d)* On keyboard, type in 43196; depress puter all known weather and materiel conditions should ENTER key. be entered into the computer. If a met message were

- \(1\) Correction of Powder Temperature. (TGT NORTHING).
  - *(a)* Depress "A" battery button. *(f)* Depress SM key.

  <!-- -->

  - (POWD TEMP). press ENTER key.

  <!-- -->

  - 

  <!-- -->

  - *(d)* On keyboard, type +60; depress (TGT ALT). ENTER key. *(i)* Depress SM key.

  <!-- -->

  - 

  <!-- -->

  - *(f)* Depress SM key. ENTER key.

  <!-- -->

  - *(g)* On keyboard, type +62; depress *(k)* Insure that projectile is type 1.

  <!-- -->

  - *(h)* Depress "C" battery button. (PROJ TYPE).

  <!-- -->

  - 

  <!-- -->

  - *(j)* On keyboard, type +61; depress *3.* Note display, should be 1. ENTER key.

- - \~\~~(MET STD). ~(FUZE TYPE). (MET STD).

  <!-- -->

  - 

  <!-- -->

  - \(c\) On keyboard, type 0; depress EN- *3.* Note display, should be 1.

- observer to request a precision on registration 5, 280-Chg 1). point 1. The observer sends the following re- *1.* Depress matrix buttons B-I quest which the S-3 decides to fire with "A" (CHG). Battery. *2.* Depress SM key.

*Fire request S-s order 3.* On keyboard, type in 7; depress RP1, Az 5600 A, Lot TZ, CHG 7 ENTER key. Registration, Will Adjust . RP 1

- *b. Situation Continued.* The following ma- *e. Operator Actions Continued.* The operator time of firing the registration: charge data and causes the computer to compute *A B* c firing data for the adjustment phase of the
  - - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 
- received, it should be enterd at this time. *(e)* Depress matrix buttons A-3
  - 

  <!-- -->

  - *(b)* Depress matrix buttons G-2 *(g)* On keyboard, type in 43137; de-

  <!-- -->

  - *(c)* Depress SM key. *(h)* Depress matrix buttons A-4
    - 

  <!-- -->

  - *(e)* Depress "B" battery button. *(j)* On keyboard, type in 457; depress
    - 

    <!-- -->

    - ENTER key. *1.* Depress matrix buttons B-5

  <!-- -->

  - *(i)* Depress SM key. *2.* Depress RECALL button.
    - 

    <!-- -->

    - ~(2) standard. Set met to (l) Insure that fuze is type 1.

  <!-- -->

  - 1\. Depress matrix buttons B-6 *(a)* Depress matrix buttons H-6 *1.* Depress matrix buttons B-

  <!-- -->

  - \(b\) Depress SM key. *2.* Depress RECALL button.
    - 

  <!-- -->

  - TER key. *(m)* Override for appropriate charge *d. Situation Continued.* The S-3 notifies the (105-Chg 7, 155-Chg 6, 8"-Chg
    - 

    <!-- -->

    - 

    <!-- -->

    - 

*Note.* Charge 7 is used for a 105 howitzer unit. Use *Note.* Type in 7 if "A" Battery is a the following charges for other calibres. 105 unit; if "A" Battery is another caliber, type in appropriate charge as 155 how CHG 6 shown above. 8" how CHG 5

280 gun CHG 1 *(n)* Depress COMPUTE button. The computer displays the following *(b)* Depress SM key.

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
<th>105 how</th>
<th>CHG 7</th>
<th>DF 2895</th>
<th>QE 453</th>
<th>press ENTER key.</th>
</tr>
&#10;<tr>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2496</td>
<td>QE 393</td>
<td>matrix<br />
buttons<br />
(d)<br />
Depress<br />
A-8</td>
</tr>
<tr>
<td>how<br />
8"</td>
<td>CHG 5</td>
<td>DF 2697</td>
<td>QE 424</td>
<td>(ADD/DROP).</td>
</tr>
<tr>
<td>280 gun</td>
<td>CHG 1</td>
<td>DF 2299</td>
<td>QE 382</td>
<td>Depress SM key.<br />
(e)</td>
</tr>
</tbody>
</table>

\~\~\~\~\~~tions: ~press ENTER key. tions:

- \(a\) Depress matrix buttons A-5 displays:
- 
- 
- *(d)* Depress matrix buttons A-6 -2 -
- 
- 
- 
- 
- 
- *(j)* Depress TRIG button. Computer responding to the adjusted elevation.

|         |       |         |        |              |
|---------|-------|---------|--------|--------------|
| 105 how | CHG 7 | DF 2909 | QE 467 | corrections. |

- method of using the computer to do this. (3) Observer corrections and operator ac-
  - 

  <!-- -->

  - 

  <!-- -->

  - mined. depress ENTER key.

  <!-- -->

  - 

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
<td>105 how</td>
<td>CHG 7</td>
<td>DF 2901</td>
<td>QE 461</td>
<td>8" how</td>
<td>5</td>
<td>2704</td>
<td>30.4</td>
<td>433</td>
</tr>
<tr>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2502</td>
<td>QE 399</td>
<td>280 gun</td>
<td>1</td>
<td>2308</td>
<td>27.9</td>
<td>386</td>
</tr>
<tr>
<td>8"<br />
how</td>
<td>CHG 5</td>
<td>DF 2703</td>
<td>QE 430</td>
<td></td>
<td></td>
<td></td>
<td>h. Operator Actions To Cause FADAC Comrn<br />
puter To Compute The Registration Correc</td>
<td></td>
</tr>
<tr>
<td>280 gun</td>
<td>28<br />
CHG 1</td>
<td>CHG<br />
how<br />
DF 2305</td>
<td>-3<br />
QE 388</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

- \(4\) Observer corrections and operator ac- (1) Enter surveyed coordinates and alti-
  - *(a)* Depress matrix buttons A-6 *Reitratio., pt. Coad Alt*

<!-- -->

- 
- data: (c) On keyboard, type in LEFT 10; de-
  - 

  <!-- -->

  - 
- *(f)* On keyboard, type in ADD 50; de- (2) Observer corrections and operator ac- *(f)* On keyboard, type in ADD 50; de-
  - R 20 +200 . (g) Depress TRIG button. Computer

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
<th>(OT AZ).</th>
<th>105 how</th>
<th>CHG 7</th>
<th>DF 2906</th>
<th>QE 463</th>
</tr>
&#10;<tr>
<td>Depress SM key.<br />
(b)</td>
<td>155 how</td>
<td>CHG 6</td>
<td>DF 2507</td>
<td>QE 401</td>
</tr>
<tr>
<td>On keyboard, type in 5600; depress<br />
(e)</td>
<td>8"<br />
how</td>
<td>CHG 5</td>
<td>DF 2708</td>
<td>QE 432</td>
</tr>
<tr>
<td>ENTER key.<br />
~ENTER key.</td>
<td>280 gun</td>
<td>CHG 1</td>
<td>DF 2310</td>
<td>QE 389</td>
</tr>
</tbody>
</table>

(RIGHT/LEFT). *f. Situation Continued.* The FDC manually *(e)* Depress SM key: computes the adjusted data based on the above fire-for-effect deflection and quadrant and on the subsequent observer sensings. This portion Depress ENTER key. A of the registration procedure is the same as that *(g)* Depress matrix buttons A- found in FM 6-40. It should be noted that line (ADD/DROP). shots in the adjustment phase may be used for *(h)* Depress SM key. the computation of adjusted deflections the *(i)* On keyboard, type in ADD 200; de- same as in the manual method. The time to press ENTER key. initiate the time registration is the time cor displays: *Note* 1. Initial Ti is modified by any known fuze

155 how CHG 6 DF 2510 QE 404 *Note* 2. The computer may be used to assist in the 8" how CHG 5 DF 2711 QE **435** determination of the Angle T, Factor S, Fork, and Site **-"-** ,521for use in the fire-for-effect phase of the registration. 280 gun CHG 1 DF 2313 QE 392 See Table I, COMP REG function, Remark 6 for tions: -100 *g. Situation Continued.* The fire-for-effect (a) Depress matrix buttons A-8 phase of the registration is completed manually (ADD/DROP). using DA Form 6-12 (Record of Precision *(b)* Depress SM key. Fire) and the procedures outlined in FM 6-40. (c) On keyboard, type in DROP 100; The following adjusted data has been deter-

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
<td></td>
<td>(d) Depress TRIG button.</td>
<td></td>
<td>Computer</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td>105 how</td>
<td>C1G<br />
7</td>
<td>ADJ D2FL<br />
2906</td>
<td>ADJ t.me<br />
33.4</td>
<td>ADJ Q<br />
460</td>
</tr>
<tr>
<td></td>
<td>displays:</td>
<td></td>
<td></td>
<td>155 how</td>
<td>6</td>
<td>2505</td>
<td>30.0</td>
<td>404</td>
</tr>
<tr>
<td>105 how</td>
<td>CHG 7</td>
<td>DF 2901</td>
<td>QE 461</td>
<td>8" how</td>
<td>5</td>
<td>2704</td>
<td>30.4</td>
<td>433</td>
</tr>
</tbody>
</table>

tions: L 10, +50 FFE tude of registration point again.

|               |     |             |     |
|---------------|-----|-------------|-----|
| (RIGHT/LEFT). | 1   | 43196 43137 | 457 |

- \(2\) Depress matrix buttons G-6 (DF IN- the data the computer would have computed

- 

- If 105 Btry 2906; depress ENTER key. If 155 Btry 2505; depress ENTER key. *i. Operator Actions To Cause Computer To*

- INPUT). nated.

- 

- \(7\) Enter on keyboard: *all* charges for "A" Battery, depress

- PUT). ter last battery to end mode.

- 

- \(10\) Enter on keyboard: registration corrections for other If 280 Btry 386; depress ENTER key. in the following manner:

- been changed.\~~been changed. ~(b) Depress SM key.
  - *(a)* Depress matrix buttons B-1 (c) On keyboard, type in CHG 7; de-

  <!-- -->

  - '(CR). press ENTER key. *(b)* Recall (Charge should be the same. *CHG* If not, reenter charge used for reg- 105 how 7 istration). 155 how 6

- - *(a)* Depress matrix buttons B-6 280 gun 1

  <!-- -->

  - \(b\) Depress SM key. press ENTER key.

  <!-- -->

  - \(c\) On keyboard, type 2; depress EN- 105 how L 11.5 TER key. 155 how L 9.4

- \(13\) Depress matrix buttons H-8 (COMP 280 gun L 9.4 REG) . *(e)* Depress matrix buttons F-7

- \(14\) Depress SM key. Computer displays (TIME CORR). the following registration corrections: *(f)* Depress SM key.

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
<th>105 how<br />
155 how</th>
<th>DEFL or.<br />
L 11.5<br />
L<br />
9.4</th>
<th>.orr<br />
Time<br />
+.4<br />
+.3</th>
<th>RG K<br />
+10<br />
+18</th>
<th>On keyboard, type in CHG 7; de<br />
(g)<br />
press ENTER key.</th>
<th></th>
</tr>
&#10;<tr>
<td>8" how</td>
<td>L<br />
7.0</td>
<td>+.2</td>
<td>+15</td>
<td></td>
<td>CHG</td>
</tr>
<tr>
<td>280 gun</td>
<td>L<br />
9.4</td>
<td>+.1</td>
<td>+ 8</td>
<td>105 how</td>
<td>7</td>
</tr>
</tbody>
</table>

*Note* 1. These corrections represent the 155 how 6 difference between the data required to hit *8"* how 5 the registration point (adjusted data) and 280 gun 1

PUT). to the registration point using the parameters input into its equations of motion solution.

\(3\) Depress SM key. *Note* 2. "A" Battery's base piece is over (4) Enter of keyboard: the battery center.

- . *Store And Apply Registration Corrections.* The If 8" Btry 2704; depress ENTER key. registration corrections may be stored for all charges for any of the batteries desired or they (5) Depress matrix buttons G-7 (TIME may be stored for the particular charges desig-
- \(6\) Depress SM key. (1) If it is desired to enter corrections for If 105 Btry 33.4; depress ENTER key. ENTER key. Depress "B" battery If 155 Btry 30.0; depress ENTER key. button and depress ENTER key to en-If 8" Btry 30.4; depress ENTER key. ter corrections for all charges for "B" If 280 Btry 27.9; depress ENTER key. battery if desired. Repeat for "C" (8) Depress matrix buttons G-8 (QE IN- battery if desired. Type PERIOD af-
- \(9\) Depress SM key. (2) If it is desired to enter different If 105 Btry 460; depress ENTER key. charges, do not depress ENTER key If 155 Btry 404; depress ENTER key. as outlined in (1) above. Note the If 8" Btry 433; depress ENTER key. corrections displayed and enter them
- \(a\) Depress matrix buttons F-6 (DF (11) Recall charge to insure that it has not CORR).
  - 

  <!-- -->

  - 

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<td>If not, reenter charge used for reg-</td>
<td>105 how</td>
<td>7</td>
</tr>
<tr>
<td>istration).</td>
<td>155 how</td>
<td>6</td>
</tr>
<tr>
<td>Enter fuze time.<br />
(12)</td>
<td>8" how</td>
<td>5</td>
</tr>
<tr>
<td>B-6<br />
(a) Depress<br />
matrix<br />
buttons</td>
<td>280 gun</td>
<td>1</td>
</tr>
</tbody>
</table>

(FUZE TYPE). *(d)* On keyboard, type in L 11.5; de-

|        |       |
|--------|-------|
| 8" how | L 7.0 |

- 
- 
- *DEFL or. Time .orr RG K (g)* On keyboard, type in CHG 7; de-

*(h)* On keyboard, type in +.4; depress *(b)* The adjusted data as determined by

105 how +.4 setting.

- (RANGE CORR). 2505.
- 
- *(k)* On keyboard, type in CHG 7; de- 8840, El 426, Ti 30.4, Adj DF 2704.

|     |
|-----|
| m\. |

8" how +15 quadrant elevation.

- \(m\) Enter registration corrections for *(b)* Depress matrix buttons A-2 (TGT other charges in the same manner. EAST).
- *j. Situation Continued.* The S-3 decides to (c) Depress SM key. store and apply the corrections for all charges *(d)* On keyboard, type 43196; depress for all batteries. ENTER key.
- *k. Operator Actions Continued.* The operator *(e)* Depress matrix buttons A-3 (TGT ·follows actions outlined in i(1) above for all NORTH). batteries. *(f)* Depress SM key.
- *1. Situation Continued.* The S-3 decides to *(g)* On keyboard, type 43137; depress construct GFT settings for use with a manual ENTER key. backup. He will cause the computer to compute adjusted data through the registration *(h)* Depress matrix buttons A-4 (TGT point for each battery to determine the adjust- ALT). ed deflection, time, and quadrant elevation. He *(i)* Depress SM key. will subtract the site (computed as outlined in *(j)* On keyboard, type 457; depress EN-Remark 6, COMP REG function, table I or on TER key. the Graphical Site Table) from the adjusted *(k)* Depress matrix buttons B-1 quadrant elevation to determine the adjusted (CHG). elevation. *(1)* Depress SM key. (1) Determination of "A" Battery GFT
  - - site is determined to be: conducted.)

155 how +7 mils (FUZE TYPE). 8" how +7 mils *(o)* Depress SM key.

- ENTER key. the registration is used for the GFT
- 155 how +.3 105 How: GFT A, Chg 7, Lot T, Rg 8" how 8840, El 453, Ti 33.4, Adj DF 2906. 280 gun 155 How: GFT A, Chg 6, Lot TZ, *(i)* Depress matrix buttons F-8 Rg 8840, El 397, Ti 30.0, Adj DF
- *(j)* Depress SM key. 8" How: GFT A, Chg 5, Lot TZ, Rg press ENTER key. 280 gun: No graphical equipment *CHG* exists. Adjusted DF 2308, Fuze 105 how 7 Corr +.1/1000 m, Rg K +8/1000
- 8" how 5 (2) Determination of "B" Battery GFT 280 gun 1 Setting. The operator causes the com- (1) On keyboard, type in +10; depress puter to compute firing data to the ENTER key. registration point using the registra-105 how +10 tion corrections. The data displayed 155 how +18 will be adjusted deflection, time, and
  - 280 gun + 8 (a) Depress "B" battery button.
    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 
- setting. *(m)* On keyboard, type in 7; depress *(a)* Plotting the registration point on ENTER key. For 105 Howitzer the firing chart, the chart range is unit; if other than 105 unit, type in the firing chart, the chart range is determined to be 8840 meters. The charge in which registration was
  - 105 how +7 mils (n) Depress matrix buttons B-6
    - 

<!-- -->

- \(p\) On keyboard, type in 2; depress firing chart as 8540 meters. The ENTER key. site is-
- \(q\) Depress matrix buttons A-7 105 How +9 mils (UP/DOWN). 155 How +8 mils
- 
- press ENTER key. is:

applies and allows computation of a 2912. zero height of burst. 155 How: GFT C, Chg 6, Lot TZ, Rg *(t)* Depress COMPUTE button. Com- 8540, El 381, Ti 28.8, Adj Df puter displays the following data: 2511.

105 how CHG 7 DF 2965 Ti 31.6 QE 434 8" How: GFT C, Chg 5, Lot TZ, Rg 8540, El 419, Ti 29.5, Adj Df 155 how CHG 6 DF 2565 Ti 28.4 QE 383 8540, El 419, Ti 29.5, Ad - - 2710. 8" how CHG 5 DF 2764 Ti29.0 QE 416 280 Gun: Adjusted DF 2314, Fuze 280 gun CHG 1I DF 2367 Ti 26.5 QE 366 Corr +.1/1000, Rg K +8/1000 (u) The chart range is measured on the m. firing chart as 8360 meters. The **33. High Burst Registration**

- - 

  <!-- -->

  - 155 How: GFT B, Chg 6, Lot TZ, Rg tion Angle. Deflection ----- No change 8480, El 375, Ti 28.4, Adj Df

  <!-- -->

  - 8480, El 407, Ti 29.0, Adj Df

  <!-- -->

  - *in.*

- settings : following actions:
  - following data: the program.

105 how CHG 7 DF 2912 Ti 31.9 QE 439 (a) Depress PROG TEST button. (Top **--** - - -panel of computer.) 155 155 how how CHG CHG6 6 DF DF2511 2511 Ti Ti-28.8 28.8 QE QE389 389 panel of computer.) *(b)* Depress "1" key to check perma-8" how CHG 5 DF 2710 Ti 29.5 QE 427 nent storage. (Proper display 280 gun CHG 1 DF 2314 Ti 26.7 QE 369 should appear.)

*(b)* The chart range is measured on the *(c)* Depress PROG TEST button.

*(r)* Depress SM key. *8"* How +8 mils

- *(s)* On keyboard, type in DOWN 20; de- *(c)* The GFT settings for "C" Battery
  - *Note.* This is to compensate for the 105 How: GFT C, Chg 7, Lot TZ, Rg 20/R which the computer automatically 8540, El 430, Ti 31.9, Adj Df
    - 

    <!-- -->

    - 

    <!-- -->

    - 

site is- 105site Howsa. is- *Situation.* The battalion has displaced in-105 How +9 mils to new firing positions. The following is the 155 How +8 mils surveyed data for the new positions: 8" How - 9 mils *A B* **<sup>C</sup>**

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
<td>The GFT setting for "B" Battery<br />
(v)</td>
<td>Coordinates 49912 35619</td>
<td></td>
<td>50155 35915</td>
<td>50560 35599</td>
</tr>
<tr>
<td>are:</td>
<td>Altitude</td>
<td>400</td>
<td>400</td>
<td>391</td>
</tr>
<tr>
<td>105 How: GFT B, Chg 7, Lot TZ, Rg</td>
<td>Azimuth of Fire</td>
<td>6400</td>
<td>6300</td>
<td>6300</td>
</tr>
<tr>
<td>8480, El 425, Ti 31.6, Adj Df</td>
<td>Latitude</td>
<td>34'N</td>
<td>34° N</td>
<td>34°N</td>
</tr>
<tr>
<td>2965.</td>
<td>Grid Declina-</td>
<td>+5</td>
<td>+5</td>
<td>+5</td>
</tr>
</tbody>
</table>

2565\. *01* of Coordinates ---- 50205.10 41850.02 48431.01 42621.03 8" How: GFT B, Chg 5, Lot TZ, Rg 483.1

- 2764\. b. *Situation Continued.* The S3 directs the 280 Gun: Adjusted Df 2367, Fuze computer operator to get his computer ready for operation and to enter the new surveyed Corr ±.1/1000, Rg K +8/1000 data.
- \(3\) Determination of "C" Battery GFT *c. Operator Actions.* The operator takes the
  - \(a\) The operator repeats the operations (1) Bit sum test. Since the computer has outlined in (2) (a) through (t) been turned off for the move to the above depressing the "C" battery new position, the operator runs the bit button. The computer displays the sum test to insure proper operation of
    - 

    <!-- -->

    - 

    <!-- -->

    - 

<!-- -->

- *(d)* Depress "2" key to check working *(b)* Battery "B" entry procedure. storage. (Number 136 should ap- *1.* Depress "B" battery button.

- - *(a)* Depress matrix buttons E-1 above using Battery "B" data.

  <!-- -->

  - \(b\) Depress "A" battery button. *I.* Depress "C" button.

  <!-- -->

  - 

  <!-- -->

  - *(d)* On keyboard, type in 0; depress Battery "A" above in *(a)2*

  <!-- -->

  - *(e)* Depress "B" battery button. "C" data.

  <!-- -->

  - 

  <!-- -->

  - *(g)* On keyboard, type in 0; depress survey data is-

  <!-- -->

  - *(h)* Depress "C" battery button. (OBSR EAST).

  <!-- -->

  - *(i)* Depress SM key. *2.* Depress SM key.

  <!-- -->

  - *(j)* On keyboard, type in 0; depress 3. On keyboard, type 50205.10; de-ENTER key. press ENTER key.

- - *(a)* Battery "A" entry procedure. (OBSR NORTH).
    - *1.* Depress "A" battery button. Depress SM key.

    <!-- -->

    - (BTRY EAST) . press ENTER key.

    <!-- -->

    - 

    <!-- -->

    - 4\. On keyboard, type 49912; depress (OBSR ALT). ENTER key. *8.* Depress SM key.

    <!-- -->

    - (BTRY NORTH). ENTER key.

    <!-- -->

    - 

    <!-- -->

    - 7\. On keyboard, type 35619; depress (OBS LOC STORE). ENTER key. *11.* Depress SM key.

    <!-- -->

    - (BTRY HT). ENTER key.

    <!-- -->

    - 

    <!-- -->

    - *10.* On keyboard, type 400; depress Location 1.

    <!-- -->

    - *11.* Depress matrix buttons HA4 (OBSR EAST). (BTRY AZ LAID). *14.* Depress SM key.

    <!-- -->

    - 

    <!-- -->

    - *13.* On keyboard, type 6400; depress press ENTER key.

*Note.* Since the battery deflection, (OBSR NORTH). latitude and grid declination angle did 7. Depress SM key. not change, it is not necessary to rebres did not change, it is not necessary press ENTER key. to SET UP again. The computer has *19.* Depress matrix buttons **C-3** a non-volatile memory so that information is not destroyed in the computer's (OBSR ALT). memory when the power is turned off. *20.* Depress SM key.

- - 
- pear.) *2.* Follow the procedures used for (2) EOM all batteries. Battery "A" in *(a)2* through *13*
  - (EOM). (c) Battery "C" entry procedure.
    - 

  <!-- -->

  - \(c\) Depress SM key. *2.* Follow the procedures used for ENTER key. through *13* above using Battery

  <!-- -->

  - *(f)* Depress SM key. *(d)* The procedure to enter 01 and 02
    - ENTER key. *1.* Depress matrix buttons C-1
      - 

      <!-- -->

      - 
- \(3\) Entry of surveyed data. 4. Depress matrix buttons C-2
  - 

  <!-- -->

  - *2.* Depress matrix buttons H.-.1 6. On keyboard, type 41850.02; de-

  <!-- -->

  - *3.* Depress SM key. 7. Depress matrix buttons C-3
    - 

  <!-- -->

  - 5\. Depress matrix buttons H-2 *9.* On keyboard, type 510; depress

  <!-- -->

  - *6.* Depress SM key. *10.* Depress matrix buttons D-3
    - 

  <!-- -->

  - *8.* Depress matrix buttons H-3 *12.* On keyboard, type in 1; depress

*9.* Depress SM key. *Note.* 01 is now stored in Observer

- ENTER key. *13.* Depress matrix buttons C-1
  - 
- *12.* Depress SM key. *15.* On keyboard, type 48431.01; de-
  - ENTER key. *16.* Depress matrix buttons C-2
    - 

  <!-- -->

  - enter this data. Since the battery **cali-** *18.* On keyboard, type 42621.03; de-
    - 

    <!-- -->

    - 

ENTER key. following actions:

*Note.* 02 is now stored in Observer (1) Set met to standard.

*d. Situation Continued.* The following ma- (MET STD). teriel conditions are reported by the batteries. *(b)* Depress SM key.

Powder Temperature +420 +43° +41° TER key.

Muzzle Velocity Shell HE, Lot TZ. There is *Note* 1. This sets met to standard with no change in muzzle velocities for the charges the altitude of the MDP set as that of previously reported. "A" battery.

Projectile Weight Shell HE and WP. No *Note* 2. The registration corrections from the precision registration from para- change from that **previously** reported. graph 32 remain in the computer so no

- *e. Operator Actions.* The S-3 directs the op- operator action is necessary in this case. erator to correct the powder temperatures to (2) Orient the 01-02 Base. that reported. The operator- *(a)* Procedure for entering high burst
  - \(1\) Depresses the "A" battery button. location.

  <!-- -->

  - \(2\) Depress matrix buttons G-2 (POWD *1.* Depress "B" battery button.

  <!-- -->

  - \(3\) Depress SM key. (TGT EAST).

  <!-- -->

  - \(4\) On keyboard, type +42; depress EN- *3.* Depress SM key.

  <!-- -->

  - \(5\) Depress the "B" battery button. ENTER key.

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - 

  <!-- -->

  - \(10\) On keyboard, type +41; depress EN- (TGT ALT). TER key. 9. Depress SM key.

tile weight did not change, there is no need ENTER key.

*f. Situation Continued.* The S-3 decides to 01 and 02. shoot a high burst registration to determine ac- *1.* Depress matrix buttons D-4 curate corrections. No met message is avail- (OBS LOC RECALL). able so he directs the operator to set the met to *2.* Depress SM key. standard. He further decides to use the corrections from the precision registration for the . On key computed data for the high burst registration. Examining a map, he decides to fire the high 4. Depress SM key. burst registration at coordinates 5044 and at an *5.* On keyboard, type 2; depress ENaltitude of 500 meters. He directs the operator TER key. to orient the observers and compute firing data 6. Depress matrix buttons D-5 for Battery "B". Using lot TZ and Charge 7 (SURVEY). (for 105 Howitzer; Use Charge 6 for 155 How- 7. Depress SM key. itzer, Charge 5 for 8" Howitzer, Charge 1 for 8. On keyboard, type 3; depress EN-280 gun). TER key. Type 3 indicates the

- *21.* On keyboard, type 483; depress *g. Operator Actions.* The operator takes the
  - 

  <!-- -->

  - Location 2. (a) Depress matrix buttons H-6
    - 

    <!-- -->

    - *A B C (C)* On keyboard, type 0; depress EN-

<!-- -->

- - - 
- TEMP). *2.* Depress matrix buttons A-2
  - 
- TER key. 4. On keyboard, type 50000; depress
- *5.* Depress matrix buttons A-3 (6) Depress SM key. (TGT NORTH). (7) On keyboard, type +43; depress EN- 6. Depress SM key.
  - 
- TER key. 7. On keyboard, type 44000; depress (8) Depress the "C" battery button. ENTER key.
- \(9\) Depress SM key. *8.* Depress matrix buttons A-4
  - 

  <!-- -->

  - *Note.* Since the muzzle velocity or projec- *10.* On keyboard, type 500; depress

  <!-- -->

  - to reenter these items. *(b)* Computation of orienting data for
    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

    <!-- -->

    - 

Azimuth 856 Distance 2089 registration.

The operator announces this data. LOC RECALL).

9\. Depress ENTER key on the key- (2) Depress SM key. board. The 01 orienting data is (3) On keyboard, type in 1; depress ENdisplayed. TER k

Azimuth 6303 Distance 2160

The operator announces this data.

*Note.* The computer automatically (5) Depress SM key. data. ENTER key.

- - \(a\) Insure that "B" button is depressed. VERT ANGLE).

  <!-- -->

  - \(b\) Depress matrix buttons B-1 (8) Depress SM key.

  <!-- -->

  - 

  <!-- -->

  - *(d)* On keyboard, type in 7; depress TER key. unit; type in charge specified in LOC RECALL). par. 33 f for other calibres.) (11) Depress SM key.

  <!-- -->

  - (FUZE TYPE). TER key.

  <!-- -->

  - 

  <!-- -->

  - \(g\) On keyboard, type FUZE TYPE 2; AZ). depress ENTER key.

  <!-- -->

  - *(h)* Depress matrix buttons A-6 (14) Depress SM key. (UP/DOWN). (15) On keyboard, type in 855; depress EN-

  <!-- -->

  - 

  <!-- -->

  - press ENTER key. VEY).

*Note.* This is necessary in order to (17) Depress SM key. compensate for the 20/R automatically ap-

105 how CHG 7 DF2739 TI29.7 QE410 the survey mode automatically **-~-** - - \_ COORDINATES 49972 44004 155 how CHG 6 DF 2338 TI 26.8 QE 367 ALTITUDE 521.) 8" how CHG 5 DF 2537 TI 27.3 QE 396 j. *Situation Continued.* Registration with

|            |     |                            |
|------------|-----|----------------------------|
| 02 Azimuth | 855 | 50175 35935, Altitude 404. |

- mode of operation for determin- *i. Operator Actions.* Using the average ing orienting data. The 02 ori- readings from 01 and 02, the operator computes enting data is displayed. the coordinates and altitude of the high burst
  - Vertical Angle +8 (1) Depress matrix buttons D-4 (OBS
    - 

    <!-- -->

    - 

  <!-- -->

  - Vertical AzimuVertical Angle Angle630e-5 2(4) Depress matrix buttons C-4 (OBS -- <sup>5</sup>
    - 
- terminates mode after display of 01 (6) On keyboard, type in 6290; depress
- \(3\) Computation of firing data. (7) Depress matrix buttons C-7 (OBS
  - 

  <!-- -->

  - (CHG). (CHG). )DepressSMkey(9) On keyboard, type in +5; depress EN- (c) Depress SM key.
    - ENTER key. (For 105 Howitzer (10) Depress matrix buttons D-4 (OBS
      - 

  <!-- -->

  - *(e)* Depress matrix buttons B-6 (12) On keyboard, type in 2; depress EN-

  <!-- -->

  - *(f)* Depress SM key. (13) Depress matrix buttons C-4 (OBS
    - 

  <!-- -->

  - *(i)* Depress SM key. TER key.

  <!-- -->

  - *(j)* On keyboard, type DOWN 20; de- (16) Depress matrix buttons D-5 (SUR-
    - 

  <!-- -->

  - plied by the computer when fuze time (18) On keyboard, type in 2; depress ENis selected. TER key. (The coordinates and alti- *(k)* Depress COMPUTE button. The tude of high burst location are disfollowing firing data is displayed. played. The computer will terminate

280 gun CHG 1 DF 2141 TI 25.6 QE 351 Battery "A" and Battery "C" is prohibited at *h. Situation Continued.* The firing of the this time so the S-3 decides to compute the high burst has been completed and the readings registration corrections for Battery "B" and from 01 and 02 have been averaged in the FDC apply these corrections to all batteries in the and are tabulated below- battalion. Based on the "B" Battery Executive 01 Azimuth 6290 Officer's Report, the coordinates and altitude of 01 Vertical Angle +5 the base piece are determined to be coordinates

- *k. Operator Actions.* The operator deter- *(v)* Depress matrix buttons B-1 mines the registration corrections for Battery (CHG). "B" and applies these corrections to all bat- **(w)** Depress RECALL key-insure that
  - \(1\) Enter the adjusted data (data fired), (x) Depress matrix buttons H-8 base piece coordinates, and compute (COMP REG).
    - \(a\) Depress matrix buttons G-6 (DF rection, time correction, and range

    <!-- -->

    - *(b)* Depress SM key. 105 how

    <!-- -->

    - ENTER key. (For 105 How, only; 155 how enter adjusted deflection shown on DF CORR L3.2 TI CORR +.3 RG K +21 other calibres.)

    <!-- -->

    - *(d)* Depress matrix buttons G-7 (TIME 8" how

    <!-- -->

    - *(e)* Depress SM key. 280 gun

    <!-- -->

    - *(f)* On keyboard, type 29.7; depress DFCORRL3.4 TI CORR +.1 RGK+5 enter adjusted time shown for other "B", and "C".

    <!-- -->

    - INPUT). "B" battery.)

    <!-- -->

    - 

    <!-- -->

    - ter adjusted quadrant elevation battery.) shown for other calibres.) *(d)* Depress "C" battery button.

    <!-- -->

    - 

    <!-- -->

    - *(k)* Depress SM key. battery.)

    <!-- -->

    - \(l\) On keyboard, type 50175; depress *(f)* Depress PERIOD key to each mode. ENTER key. *Note 1.* In the event manual GFT set-

    <!-- -->

    - *(m)* Depress matrix buttons H-2 tings are desired, the computations are

    <!-- -->

    - 

    <!-- -->

    - *(o)* On keyboard, type 35935; depress point to be entered.

    <!-- -->

    - 

    <!-- -->

    - \(q\) Depress SM key. for future firing.

    <!-- -->

    - *(r)* On keyboard, type 404; depress (3) Reentry of "B" battery center. ENTER key. (a) Depress "B" battery button.

    <!-- -->

    - (FUZE TYPE). (BTRY EAST).

    <!-- -->

    - *(t)* Depress SM key. (c) Depress SM key.

    <!-- -->

    - TER key. ENTER key.

<!-- -->

- 
- teries. charge has not been changed.
  - 

  <!-- -->

  - registration corrections. (y) Depress SM key. The deflection cor- INPUT). K are displayed as follows:

\(e\) On keyboard, type 2739; depress DF CORR L5.5 TI CORR +.4 RG K +8

\~~INPUT) ~DF CORR ~. L .9 TI CORR +.2 RG K +15 INPUT).

- ENTER key. (For 105 How, only; (2) Store corrections for Battery "A",
- calibres.) (a) Depress ENTER key. (Corrections *(g)* Depress matrix buttons G-8 (QE are recorded for all charges for
- *(h)* Depress SM key. *(b)* Depress "A" battery button.
- *(i)* On keyboard, type 410; depress EN- *(c)* Depress ENTER key. (Corrections TER key. (For 105 How, only; en- are recorded for all charges for "A"
  - 
- *(j)* Depress matrix buttons H-1 (e) Depress ENTER key. (Corrections (BTRY EAST). are recorded for all charges for "C"
  - 

(BTRY NORTH). done as outlined in paragraph 32. Use the computed coordinates and altitude of **(n)** Depress SM key. the high burst point as the registration

ENTER key. *Note* 2. The entry of the base piece coordinates was necessary to compensate for *(p)* Depress matrix buttons H-3 base piece displacement. The coordinates (BTRY ALT). of the battery center must be reentered

- - 
- \(s\) Depress matrix buttons B-6 (b) Depress matrix buttons H-1
  - 
- \(u\) On keyboard, type 2; depress EN- *(d)* On keyboard, type 50155; depress

<!-- -->

- *(e)* Depress matrix buttons H-2 *(in)* On keyboard, type in -20; depress (BTRY NORTH). ENTER key.
- 
- \(g\) On keyboard, type 35915; depress LAR PLOT MSN).
- 
- 
- *(j)* On keyboard, type 400; depress EN- A-3, A-4 respectively.)
- *1. Situation Continued.* 01 calls into FDC for "A" battery: with a target of opportunity. (a) Depress matrix buttons B-1

FIRE MISSION (CHG). Az 500, Vert Angle -20, Distance 2000, As- (b) Depress SM key. sembly Area, Fire for Effect. (c) On keyboard, type in 7; depress EN-

TZ, Charge 7. Fuze VT, 1 C Apart, Cone How, Chg 1 for 280 gun.)

*Note* 1. Use Charge 7 for 105 How only; use Chg 6 (FUZE TYPE). for 155 How, Chg 5 for 8" How. *(e)* Depress SM key.

*Note 2.* Based on his analysis of the target, the S-3 decides to fire with "A" battery firing at the target, (f) Onkey "B" battery firing 100 meters over the target, and TER key.

the mission as follows: data:

- - 

  <!-- -->

  - *(b)* Depress matrix buttons D-4 280 gun CHG 1 DF 2059 TI 25.0 QE 350 (OBS LOC RECALL). (3) Operator Actions for Mass Fire.

  <!-- -->

  - 

  <!-- -->

  - *(d)* On keyboard, type in 1; depress EN- (MASS FIRES). TER key. (Coordinates and alti- (b) Depress SM key. tude are displayed.) (c) On keyboard, type in 123; depress

  <!-- -->

  - *(e)* Depress matrix buttons C-4 (OBS ENTER key. AZ). *(d)* Depress "B" battery button.

  <!-- -->

  - 

  <!-- -->

  - *(g)* On keyboard, type in 500; depress (CHG). ENTER key. *(f)* Depress SM key.

  <!-- -->

  - *(h)* Depress matrix buttons C-5 (OBS *(g)* On keyboard, type in 7; depress

  <!-- -->

  - 

  <!-- -->

  - \(j\) On keyboard, type in 2000, depress 8" How, or Chg 1 for 280mm gun.)

  <!-- -->

  - *(k)* Depress matrix buttons C-7 (OBS LN ADJ). VERT ANGLE). *(i)* Depress SM key.

  <!-- -->

  - 

<!-- -->

- 
- *(f)* Depress SM key. **(it)** Depress matrix buttons C-8 (PO-
- ENTER key. *(o)* Depress SM key. (Coordinates *(h)* Depress matrix buttons H-3 51148 43614 and Altitude 471 of tar- (BTRY ALT). get are displayed and associated *(i)* Depress SM key. with target input positions A-2,
  - TER key. (2) Operator Procedures to compute data
    - 

    <!-- -->

    - 
- FIRE ORDER TER key. (For 105 How; enter Battalion, Use High Burst Registration, Lot Chg 6 for 155 How, Chg 5 for 8"
- AB105. *(d)* Depress matrix buttons B-6
  - 

  <!-- -->

  - 
- "C" battery firing 100 meters short of the target. *(g)* Depress COMPUTE button. Com *m. Operator Actions.* The operator processes puter displays the following firing

\(1\) Operator Actions to Compute Polar 105 how CHG 7 DF 2657 TI 28.0 QE 406 Plot Mission. 155 how CHG 6 DF 2256 TI 15.0 QE 363 *(a)* Depress "A" battery button. 8" how CHG 5 DF 2455 TI 26.0 QE 387

- 
- \(c\) Depress SM key. (a) Depress matrix buttons D-8
  - 

  <!-- -->

  - 

  <!-- -->

  - 
- *(f)* Depress SM key. (e) Depress matrix buttons B-1
  - 
- HORIZ DIST). ENTER key. (For 105 How only; *(i)* Depress SM key. enter Chg 6 for 155 How, Chg 5 for
  - ENTER key. *(h)* Depress matrix buttons B-4 (GT
    - 
- *(l)* Depress SM key. *(j)* On keyboard, type 0.

<!-- -->

- \(k\) Depress matrix buttons B-6 *(ac)* Depress SM key.
- 
- 
- 
- 
- 
- 

155 how - mission.

CHG 5 DEFL 2380 TI 25.0 QE 371 batteries. 280 gun (1) Storage of Target.

CHG 1 DEFL 1984 TI 24.0 QE 336 *(a)* Depress "A" battery button.

- 
- \(s\) Depress matrix buttons B-1 (TGT DATA STORE). (CHG). (c) Depress SM key.
- 
- \(u\) On keyboard, type in 7; depress TER key. ENTER key. (For 105 How unit (2) End of Mission, all batteries. only; enter Chg 6 for 155 How unit, *(a)* Depress matrix buttons E-1 Chg 5 for 8" How unit, Chg 1 for (EOM)
- 280mm gun unit). ~280mm unit). gun *~(b)* Depress SM key. *(v)* Depress matrix buttons B-4 (GT LN ADJ). (c) On keyboard, type 0; depress EN-
- *(w)* Depress SM key. TER key.
- *(x)* On keyboard, type 0. *(d)* Depress "B" battery button.
- \(y\) Depress matrix buttons B-6 *(e)* Depress SM key.
- \(z\) Depress SM key. TER key.
- *(aa)* On keyboard, type in 3; depress *(g)* Depress "C" battery button. ENTER key. *(h)* Depress SM key.
- *(ab)* Depress matrix buttons A-8 *(i)* On keyboard, type 0; depress EN- (ADD/DROP). TER key.

<!-- -->

- 
- (FUZE TYPE). *(ad)* On keyboard, type DROP 100; de- (1) Depress SM key. press ENTER key.
- *(m)* On keyboard, type in 3; depress *(ae)* Depress COMPUTE button. Fire ENTER key. for effect data for "C" battery is:

*(n)* Depress matrix buttons A-8 105 how CHG 7 DF 2639 TI 27.0 QE 400 (ADD/DROP). (ADD/DROP)ess S key. 155 how CHG 6 DF 2238 TI 25.0 QE 360 (o) Depress SM key. (p) On keyboard, type ADD 100; de- 8" how CHG5 DF2437 TI26.0 QE391 press ENTER key. 280 gun CHG 1 DF 2040 TI 24.0 QE 343

- \(q\) Depress COMPUTE button. Fire *n. Situation Continued.* The observer sends for effect data for "B" battery is: the message, "End of Mission, Many Casual-105 how ties." The S-3 directs the computer operator CHG 7 DEFL 2582 TI 27.0 QE 391 to store the target as target 5 and end the
- CHG 6 DEFL 2182 TI 25.0 QE 350 *o. Operator Actions.* The operator stores the 8" how target as reported and ends the mission for all
  - - 

  <!-- -->

  - *(r)* Depress "C" battery button. *(b)* Depress matrix buttons E-4
    - 

  <!-- -->

  - *(t)* Depress SM key. *(d)* On keyboard, type 5; depress EN-
    - - 

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

      <!-- -->

      - 

    <!-- -->

    - (FUZE TYPE). (f) On keyboard, type 0; depress EN-
      - 

      <!-- -->

      - 

      <!-- -->

      - 

# APPENDIX I — REFERENCES

### I. Field Manuals

FM 6-3 Gun Direction Computer M18

FM 6-40 Field Artillery Cannon Gunnery.

FM 6-125 Qualification Tests for Specialists, Field Artillery.

### 2. Technical Manuals

TM 9-1220-221-10/1 Operators Manual: Gun Direction Computer M18

TM 9-1220-221-10/2 Operators Manual: Gun Direction Computer M18 (Cannon Artillery

Application)

TM 9-1220-221-20/1 Organizational Maintenance Manual; Computer, Gun Direction M18.

TM 3-220 Decontamination.

### 3. Miscellaneous

ATP 6-100 Army Training Programs for Field Artillery Unit.

Z\~\~\~\~\~\~\~\~~ V)

tiles is indicated by squares. Each square is 0.6 varies from standard is stamped on the projecpound. Standard weights, in squares, are- tile.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Shell HE, Ml, and shell gas, M60<br />
2</th>
<th>e. The weight of 155-mm howitzer projectiles</th>
</tr>
<tr>
<th>Shell WP, M60<br />
5<br />
5_<br />
</th>
<th>Each square is 1.1<br />
is indicated by squares.</th>
</tr>
&#10;</tbody>
</table>

b\. Shell smoke (HC, BE), M84, or M84B1 Shell HE, M107, M107B2 -\_---\_-\_--- - 4 has a standard weight as shown. This projec- Shell WP, M105, M110_I - \_\_ \_ 6 tile is unzoned for weight, however; because of Shell gas, M110\_\_ --- \_\_\_\_------\_\_\_ 4 the low density and variations of weight of the Sh M12 colored smoke filler, the accuracy of the projectiles may be improved by using weights for the *f.* Shell smoke, M116, is fired with a mean

|        |      |                 |
|--------|------|-----------------|
| Yellow | 30.3 | of 95.0 pounds. |

c\. Standard projectile weight for these must standard projectile weight. be entered manually. *h.* HES round for 8-inch howitzer.

- a\. The weight of 105-mm howitzer projec- *d.* The actual weight of this projectile if it
  - Shell WP, M60 \_\_- -- \_\_5\_ \_-...\_.\_\_\_.. 5 is indicated by squares. Each square is 1.1 Shell gas, M360 \_-----\_\_\_-\_------\_\_-\_6 pounds. Standard weights, in squares are-

<!-- -->

- colored fillers as shown below- weight of 86.4 pounds. This is equivalent to a *Filler Projectile weight* decrease of 8 squares below the standard weight
  - Red 30.7 g. The weight of 8-inch howitzer shell HE, Violet 30.5 M106, is designated by squares. Each is 2.5 Green 30.5 pounds. Four squares (200 pounds) is the
    - 

"A

### 3. Allowable Projectile-Fuze Combinations

a\. Projectile-fuze combinations, 105-mm howitzer.

|      |            |            |           |         |        |            |             |
|------|------------|------------|-----------|---------|--------|------------|-------------|
|      | Projectile |            | Fuze type | Quick   | Time   | VT         | Delay       |
| Flag | Type       | Model      | Flag      | 1       | 2      | 3          | 4           |
| 1    | HE         | M1         | M51A4,    | M51A5   | M520   | M513A1, B1 | M51A4, A5   |
| 2    | WP         | M60        | M51A4,    | M51A5   | M501'  |            | M51A4, A5   |
| 3    | SMK        | M84, M84B1 | M51A4,    | M51A5\* | M501A1 |            | M51A4, A5\* |
| 4    | ILLUM      | M314       |           |         | M501A1 |            |             |
| 9    | GAS        | M360       | M50808    |         |        |            |             |

<sup>\*</sup> Combat emergency **only.**

- **(1)** For shell gas, M60, use fuses as shown *(b)* Shell WP (M60).
- corrections necessary to compensate (c) Shell smoke (M84, M84B1). for the difference in fuze weight are Time M54 Deduct 0.7 lb Time M54 Deduct 0.7 lb as follows: *(d)* Shell illuminating (M314).
  - 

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
<td>F.re</td>
<td>odel</td>
<td>Corretion to Pojeetie weight</td>
<td>(3)</td>
<td>Fuze,<br />
concrete</td>
<td>piercing<br />
(M78,</td>
</tr>
<tr>
<td>Quick</td>
<td>M535</td>
<td>No correction</td>
<td></td>
<td></td>
<td>M78A1) is used for all calibers.<br />
Add</td>
</tr>
<tr>
<td>Time</td>
<td>M67</td>
<td>Add 0.1 lb</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Time<br />
Time</td>
<td>MA67<br />
M55A3</td>
<td>Add 0.1 lb<br />
Add 0.1 lb</td>
<td></td>
<td></td>
<td>0.7 lb to projectile weight and desig-</td>
</tr>
<tr>
<td>Time</td>
<td>M500A1</td>
<td>Add 0.5 lb</td>
<td></td>
<td></td>
<td>nate fuze type 1 (quick) to the com</td>
</tr>
<tr>
<td>VT</td>
<td>M513</td>
<td>Add 0.5 lb</td>
<td></td>
<td>puter.</td>
<td></td>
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
<th>for shell WP M60.</th>
<th>Quick</th>
<th>M508</th>
<th>No correction</th>
</tr>
&#10;<tr>
<td>Other<br />
authorized<br />
fuzes<br />
and<br />
weight<br />
(2)</td>
<td>Quick<br />
Quick</td>
<td>M535<br />
M57</td>
<td>No correction<br />
No correction</td>
</tr>
</tbody>
</table>

\(a\) Shell HE (M1). Time M54 Deduct 0.7 lb b. Projectile-fuze combinations, 155-mm howitzer.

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
<th>Projectile</th>
<th></th>
<th>Fuze type</th>
<th>Quick</th>
<th>Time</th>
<th>VT</th>
<th>Delay</th>
</tr>
<tr>
<th>Flag</th>
<th>Type</th>
<th>Model</th>
<th>Flag</th>
<th>1</th>
<th>2</th>
<th>3</th>
<th>4</th>
</tr>
&#10;<tr>
<td>I<br />
2<br />
3<br />
4<br />
9</td>
<td>HE<br />
WP<br />
SMK<br />
Illum<br />
Gas</td>
<td>M107, M107B2<br />
M105, Mlo0<br />
M116, M116B1<br />
Ml18</td>
<td>M51A4,<br />
M51A4,<br />
M51A4,</td>
<td>A5<br />
A5<br />
A5*</td>
<td>M520<br />
M501'<br />
M501A1<br />
M501A1</td>
<td>M514A1, B1</td>
<td>M51A4, A5<br />
M51A4, A5<br />
M51A4, A5*</td>
</tr>
</tbody>
</table>

**<sup>\*</sup>** Combat emergency **only.**

- \(1\) Other authorized fuzes and weight (c) Shell Smoke (M116, M116B1) corrections necessary to compensate same as paragraph 3a(2) (c). for the difference in fuze weight are
  - \(a\) Shell HE (M107, M107B2). Same as paragraph 3a(2) (d). as shown for 105 howitzer above projectile weight. graph (1) (b) above.

  <!-- -->

  - 

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<td>QUICK</td>
<td>M508</td>
<td>No correction necessary.</td>
<td></td>
</tr>
<tr>
<td>QUICK</td>
<td>M535</td>
<td>No correction necessary.</td>
<td>For shell illuminating, M85, see para<br />
(3)</td>
</tr>
<tr>
<td>QUICK</td>
<td>M57</td>
<td>No correction necessary.</td>
<td>graph (1)<br />
(d) above.</td>
</tr>
<tr>
<td>TIME</td>
<td>M67</td>
<td>No correction necessary.</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td>(Must be entered into com-<br />
puter<br />
and<br />
used<br />
as<br />
fuze</td>
<td>For<br />
shell<br />
MI10<br />
the fuses<br />
(4)<br />
gas,<br />
use</td>
</tr>
<tr>
<td></td>
<td></td>
<td>quick.)</td>
<td>shown for shell WP, M110 above.</td>
</tr>
</tbody>
</table>

- 
- are as follows: *(d)* Shell Illuminating (M118)--same
  - except: VT (M514)-add .5 lb. to (e) Shell Gas (M110)-sam e as para- **except: VT** (M514)-add .5 lb. to
- *(b)* Shell WP (M105, M110). (2) For fuse concrete piercing (M78, **Fure** *Model correction* M78A1)-see paragraph 3a(3).
  - 

  <!-- -->

  - (Must be entered into com- puter and used as fuze (4) For shell gas, MI10 use the fuses quick.) shown for shell WP, M110 above.

c\. Projectile-fuze combinations, 8-inch howitzer.

|      |            |       |           |       |      |            |           |           |
|------|------------|-------|-----------|-------|------|------------|-----------|-----------|
|      | Projectile |       | Fuze type | Quick | Time | VT         | Delay     | Spec (MT) |
| Flag | Type       | Model | Flag      | 1     | 2    | a          | 4         | 5         |
| 1    | HE         | M106  | M51A4,    | A5    | M520 | M514A1, B1 | M51A4, A5 |           |
| 4    | HES        | M424  |           |       |      |            |           | M543      |
| 5    | AE         | M422  |           |       |      |            |           | M542      |

- \(1\) Other authorized fuzes for shell HE for 155 howitzer, shell HE. fuze weight are the same as outlined howitzer above.
- - and the weight corrections necessary (2) Use of fuse concrete piercing (M78, to compensate for the difference in M78A1)-same as outlined for 105
- *d.* 280-mm gun projectile fuze combinations.

|     |            |      |           |       |      |        |       |           |
|-----|------------|------|-----------|-------|------|--------|-------|-----------|
|     | Projectile |      | Fuze type | Qulek | Time | VT     | Delay | Spec (MT) |
| Fai | Type       | Mod  | Flag      | I     | 2    |        |       |           |
| 1   | HE         | M124 |           | M535  | M520 | M514E2 | M535  |           |
| 5   | AE         | M366 |           |       |      |        |       | M522      |

\(1\) Use of other fuzes. Other fuzes au- (2) Use of fuze concrete piercing (M78, tions to compensate for their weight for 105 howitzer (par. 2d). difference from standard are as fol- :difference from standard are as fol e. Use of emergency fuzes. In the event

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Fues<br />
Time</th>
<th>Model<br />
M67</th>
<th>Corrctio<br />
Add 0.1 lb to projectile<br />
weight</th>
<th>are used, their weight should be compared with<br />
that programmed to determine any corrections</th>
</tr>
&#10;<tr>
<td>Time</td>
<td>M55A3</td>
<td>Add 0.1 lb to projectile<br />
weight</td>
<td>to projectile weight which may be necessary.</td>
</tr>
<tr>
<td>Time</td>
<td>M500A1</td>
<td>Add 0.1 lb to projectile<br />
weight</td>
<td></td>
</tr>
</tbody>
</table>

- thorized for shell HE and the correc- M78A1)-follow instructions outlined
- lows: emergency fuzes as shown in TM 9-1300-203 *Fues Model Corrctio* are used, their weight should be compared with Time M67 Add 0.1 lb to projectile that programmed to determine any corrections

EARLE G. WHEELER, *General, United States Army,* Official: *Chief of Staff.*

J. C. LAMBERT, *Major General, United States Army, The Adjutant General.*

### Distribution:

*Active Army:*

    DCSPER (2) Ft Lewis (2)
    ACSI (2) Ft Riley (2)
    DCSLOG (2) Ft Benning (2)
    DCSOPS (2) Ft Bragg (2)
    CORC (2) Br Svc Sch (2)
    CINFO (1) 6-156 (5)
    CRD (2) 6-157 (5)
    TIG (1) 6-166 (5)
    CNGB (1) 6-167 (5)
    USAARTYCDA (2) 6-168 (5)
    USCONARC (5) 6-216 (5)
    USACDC (2) 6-346 (5)
    ARADCOM (2) 6-347 (5)
    ARADCOM Rgn (1) 6-356 (5)
    LOGCOMD (1) 6-357 (5)
    Armies (5) 6-358 (5)
    Corps (3) 6-366 (5)
    Corps Arty (3) 6-367 (5)
    Div (2) 6-406 (5)

    COA (1) Units org under fol TOE:
    Div Arty (2) 6-416 (5)
    Bde (2) 6-426 (5)
    FA Gp (2) 6-456 (5)
    Ft Carson (2) 6-466 (5)
    Ft Devens (2) 6-536 (5)
    Ft Hood (2) 6-566 (5)

*NG:* State AG (3); Units-Same as Active Army except allowance is two copies to each unit. *USAR:* Units-same as Active Army except allowance is one copy to each unit. For explanation of abbreviations used, see AR 320-50.

AGO 8494A 79

# About this edition

FM 6-3-1 — FM 6-3-1 — Operation of Gun Direction Computer M-18

Public domain (U.S. Government work)

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/FM_6_3_1_O_G_D_C_M_18_1964
