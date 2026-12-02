---
id: "tp_8347_1997-04"
designation: "NAWCWPNS TP 8347"
title: "Electronic Warfare and Radar Systems Engineering Handbook"
edition_date: "1997-04-01"
status: "superseded"
branch: "navy"
pub_type: "TP"
proponent: "Naval Air Warfare Center Weapons Division, Point Mugu"
collection: "recent-archive"
family: "Standards, Tests & Policy"
group: "Other"
category: "comms-signal"
distribution_statement: "Approved for public release; distribution is unlimited."
source_url: "https://everyspec.com/USN/NAVY-General/NAWCWPNS_TP-8347_1997_47423/"
pdf: "https://files.trex-arms.com/pdf/navy/legacy/tp/tp_8347_1997-04.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=tp_8347_1997-04"
---

> Text-only Markdown of *NAWCWPNS TP 8347 Electronic Warfare and Radar Systems Engineering Handbook*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=tp_8347_1997-04

# NAWCWPNS TP 8347 — Electronic Warfare and Radar Systems Engineering Handbook

NAVAL AIR SYSTEMS COMMAND Avionics Department AIR-4.5 EW Class Desk

Washington, D.C. 20361

NAWCWPNS TP 8347 1 April 1997

NAVAL AIR WARFARE CENTER Weapons Division Avionics Department Electronic Warfare Division Point Mugu, CA 93042

### HANDBOOK ELECTRONIC WARFARE SYSTEMS AND RADAR

19970722 09

Approved for public release: distribution is unlimited.

Commander

### Naval Air Warfare Center Weapons Division Naval Air Systems Command

# FOREWORD

This handbook is designed to aid electronic warfare and radar systems engineers in making general estimations regarding capabilities of systems. This handbook has been reviewed and is supported by Colonel Noland Schmidt, PMA-272, Walter Crater, PMA-272D3A, and Larry Wilkerson, AIR-4.5.4, and is endorsed by U.S. Army Aviation Systems Command, St. Louis, MO.

Under authority of RAdm., U.S. Navy J.V. CHENEVEY Electronic Warfare Division A.C. KINGHORN, Head Approved by 1 April 1997

Director for Research and Engineering Released for publication by STERLING HAALAND

|                        |
|------------------------|
| \_                     |
| Ħ                      |
| 8                      |
| $\infty$               |
| \_                     |
| ≍                      |
| .≍                     |
| ≠                      |
| \- 27                  |
| ⋰                      |
| 西                     |
| =                      |
| 乙                     |
| $\overline{}$          |
| 7                      |
| \- 23                  |
| •=                     |
| 8                      |
| 굓                     |
| 2                      |
| ~                      |
| S                      |
| S                      |
| ~                      |
| ď                      |
| ≥                      |
| 5                      |
| $\mathbf{\mathcal{C}}$ |
| ≥                      |
| ⋖                      |
| ブ                     |
| \_                     |

|  |  |  |  |
|----|----|----|----|
| by Electronic Warfare Division |  | • | published as NAWCWPNS TS 92-78 (1st through 4th Edition) |
| Published by | : | First Printing | Previously published a |

The following table lists errors or clarifications for the EW and Radar Systems Engineering Handbook (TP 8347) dated 1 April 1997.

The recipients of "Rev 1" have the changes to pages 2-5.4 and all the pages in section 4-11 (which are superceded by further updates in Rev 2).

The recipients of "Rev 2" have changes to the following pages: 2-1.2, 2-1.4 thru 2-1.5, 2-1.11 thru 2-1.14, 2-6.2 thru 2-6.8, 3-1.1 thru 3-1.16, 3-2.8, 3-3.18, 4-3.5 thru 4-3.6, 4-3.12 thru 4-3.16, 4-4.3, 4-4.8 thru 4-4.14, 4-8.7, and 4-11.2 thru 4-11.8 (supercedes Rev 1).

The "Applies to" column indicates to which edition the change applies: Original, 1 (Rev 1) and 2 (Rev 2).

|  |  |  |  |  |
|----|----|----|----|----|
| Page | Applies to: | Change |  |  |
| 1-1.30 | O, 1, 2 | The "A" in TAMPS now means "Automated" instead of "Aircraft" |  |  |
| 2-5.4 | О | In the 5th paragraph regarding duty cycles, after "pulse" change 30 - 15 dB to read -30 to -15 dB after "pulse Doppler" change 13 - 3 dB to read -13 to 3 dB In the last line change PRFs as follows: after "Low " change 1-4 kHz to read 0.25-4 kHz after "high" change 100-300 kHz to read 50-300 kHz See the Duty Cycle section here if in doubt. |  |  |
| 2-6.5 | 0,1 | See the <u>Doppler</u> section for new additional information on closing velocity. |  |  |
| 2-10.2 | O, 1, 2 | Above paragraph 4 add "Pms is PRI in ms" |  |  |
| 3-1.3 | O, 1 | Figure 2 has been clarified by adding G = xx dB to the bottom of each box, and changing the gain in the 1.5 degree segment box from +42 to +43 dB. |  |  |
| 3-3.8 | O, 1, 2 | In the axial mode helix drawing, change spacing from pi/4 to read lambda/4 |  |  |
| 3-5.6 | O, 1, 2 | In the 6th paragraph (Point E) change the Figure 3 reference to Figure 4 |  |  |
| 4-2.8 | O, 1, 2 | In the second line of the third paragraph, change "antenna (worst case)" to read "antenna (typical)" |  |  |
| 4-3.12 | O, 1 | Equation \[11\] should be labeled \[12\] |  |  |
| 4-4.9 | O, 1 | on the third line change "(approximately 1 Hz)" to read "(approximately 100 Hz)" |  |  |
| 4-7.11 | O, 1, 2 | At the end of the first line change "monostatic" to read "bistatic" |  |  |
| 4-7.14 | O, 1, 2 | In the formula on the sixth line from the bottom change "+40 -9.54" to read "-40 -9.54" |  |  |

|  |  |  |  |  |
|----|----|----|----|----|
| 4-8.7 | O, 1, 2 | In figure 2 change "SIGNAL Pr or S = 40 dB/Decade" to read "20 dB/decade" |  |  |
| 4-9.5 | O, 1, 2 | In the center of figure 3 change " a 2 or Rx" to read " a 1 or Rx" |  |  |
| 4-9.7 | O, 1, 2 | In the center of figure 4 change " a 2 or Rx" to read " a 1 or Rx" |  |  |
| 4-11.2 | О | In Figure 2, the note at the bottom should read: $\lambda << \text{Range and } \lambda << \text{r}$ In the first line of the second paragraph change: "operating in the far fied region" to "operating at sufficiently high frequencies where" Add to the end of the second paragraph: "if calibrated, other sources (cylinder, flat plate, or corner reflector, etc.) could be used for comparitive measurements." |  |  |
| 4-11.4 | О | A revised Figure 4 more accurately depicts the relative magnuitde of RCS patterns, See Figure 4 of the RCS Section. |  |  |
| 4-11.5 & 6 | O | Figure 5 has been redrawn slightly to better match the drawing with the words on page 5 and at the top of page 6. See Figure 5 of the RCS Section. |  |  |
| 4-11.6 | О | The wording explaining the interpretation of Figure 6 was changed and moved to the top of page 4-11.8 (see new wording) |  |  |
| 4-11.7 | О | Two curves on Figure 6 are drawn on the wrong side of the straight Power (Jammer) line. They should be mirrored about the straight Jammer line as shown in Figure 6 of the RCS Section. |  |  |
| 4-11.8 | О | \(1\) A new first paragraph was added to the top of the page to correspond to the redrawn Figure 6. (2) The terms "far field region" and "optical region" were reversed in the original two paragraphs, making "optical region" the preferred nomenclature. |  |  |
| 5-2.1 | O, 1, 2 | In the ninth line from the bottom (which begins with "where:"), change "Signal to noise ratio" |  |  |
| 7-1.11 | O, 1, 2 | In the third line change "(1) is the same for all radiators." to read "(1) is the same for all radiators at that temperature." |  |  |
| 7-1.13 | O, 1, 2 | In the equation change "W cm -2" to read "Watts cm -2" so there is no confusion between this "W" and the "W" at the beginning of the equation. |  |  |
| 9-1.7 | O, 1, 2 | Note: "Multiplexor" is also spelled "Multiplexer" |  |  |

Return to: EW & Radar Handbook Home Page \| Table of Contents

### REPORT DOCUMENTATION PAGE

Dic reporting burden for this collection of information is estimated to average 1 hour per response, including the time for reviewing instructions, searching existing data sources, gathering and naintaining the data needed, and completing and reviewing the collection of information. Send comments regarding this burden estimate or any other aspect of this collection of information.

Form Approved OMB No. 0704-0188 including suggestions for reducing this burden, to Washington Headquarters Services, Directorate for Information Operations and Reports, 1215 Jefferson Davis Highway, Suite 1204, Arlington, VA 22202-4302, and to the Office of Management and Budget, Paperwork Reduction Project (0704-0188), Washington, DC 20503. 1. AGENCY USE ONLY (Leave blank) 2. REPORT DATE 3. REPORT TYPE AND DATES COVERED **April 1997** 4. TITLE AND SUBTITLE 5. FUNDING NUMBERS Electronic Warfare and Radar Systems Engineering Handbook 6. AUTHOR(S) Electronic Warfare Division 7. PERFORMING ORGANIZATION NAME(S) AND ADDRESS(ES) 8. PERFORMING ORGANIZATION REPORT NUMBER Naval Air Warfare Center Weapons Division **NAWCWPNS TP 8347** 521 9th Street Point Mugu, CA 93042-5001 9. SPONSORING/MONITORING AGENCY NAME(S) AND ADDRESS(ES) SPONSORING/MONITORING AGENCY REPORT NUMBER 11. SUPPLEMENTARY NOTES 12A. DISTRIBUTION/AVAILABILITY STATEMENT 12B. DISTRIBUTION CODE Approved for public release; distribution is unlimited. (Maximum 200 words) 13. ABSTRACT (U) This handbook is designed to aid electronic warfare and radar systems engineers in making general estimations regarding capabilities of systems. It is not intended as a detailed designer's guide, due to space limitations. Portions of the handbook and future changes will be posted on an internet link at: http://ewhdbks.mugu.navy.mil and will also be reachable via a link from: http://avionics.mugu.navy.mil 14. SUBJECT TERMS 15. NUMBER OF PAGES 606 16. PRICE CODE SECURITY CLASSIFICATION SECURITY CLASSIFICATION 19. SECURITY CLASSIFICATION 20. LIMITATION OF ABSTRACT OF REPORT OF THIS PAGE **OF ABSTRACT UNCLASSIFIED UNCLASSIFIED UNCLASSIFIED UNCLASSIFIED**

### INTRODUCTION / SIGNIFICANT CONTRIBUTORS

|                                               |        |
|-----------------------------------------------|--------|
| NAVAL AIR SYSTEMS COMMAND AVIONICS DEPARTMENT | ATR-45 |

Charles Johnson Larry Wilkerson

Other NAVAIR Contributors

Carol Gillispie arry Johnson

Harry Franz Ralph Gierut

> CDR Rowland Babcock, USN LCDR Scott Anderson, USN

Christopher Le Raymond Maul Michael Szwed Mary Cooper **Fom Pearson Burt Dennis** Walter Scott Ernest Suggs Joseph Carr

### NAVAL AIR WARFARE CENTER WEAPONS DIVISION

**ELECTRONIC WARFARE DIVISION AVIONICS DEPARTMENT**

Alfredo Fajardo Piotr Adamski Harry Banks

Dave Krawczyk

Vince Kinsch

Dr. Marv Ryken, Ph.D. Phelps TerHeun Jim Savarese Dave Melton

Other NAWCWPNS Contributors

Bill Wolny

Dr. Doug Sticht, Ph.D. Don Hilliard Jim Hobson John Hurley

Fred Davidson

Ken Canaga Jim Barnett

Noel Van Slyke

Larry Smith

Emery Kujiraoka Barry Jenkins Milt Olson

> Richard Harter **Bob Hennessy**

Carlos Garcia Don Dunham

Don Thompson

Dan Stowell

Ben Rasnick

Dr. Ken Seidman, Ph.D. Advent Systems

Hughes Aircraft Company

Stan Hall

Lockheed Sanders Bill Jeffrey

Dr. Lonnie Wilson, Ph.D.

Monterey Consulting Services Dr. Allen E. Fuhs, Ph.D.

Harold Koontz

Vern Larson Bob Nielson

Mark Prahl

Dr. David Thomas, Ph.D.

Al Whittlesey

Raytheon

Richard Heath

This handbook is designed to aid the EW and Radar systems engineers in making general estimations regarding capabilities of systems. It is not intended as a detailed designer's guide, due to space limitations. The date of this handbook is the 46th anniversary of the start of EW at Point Mugu. Portions of the handbook and future changes will be posted on an Internet link at: http://ewhdbks.mugu.navy.mil and will also be reachable via a link from:

http://avionics.mugu.navy.mil

Naval Air Warfare Center Weapons Division Please send any recommended changes to: Code 454000E - Attn: Harry Franz Point Mugu, CA, 93042 Telefax (805) 989-4830 Phone (805) 989-1980

:=

Area = 1/2 hc = 1/2 ab sin C

$b = \sqrt{e^2 + h^2}$

### MATHEMATICAL NOTATION

The radar and Electronic Warfare communities generally accept some commonly used notation for the various parameters used in radar and EW calculations. For instance, "P" is almost always power and "G" is almost always gain. Textbooks and reference handbooks will usually use this common notation in formulae and equations.

A significant exception is the use of "a" for space loss. Most textbooks don't develop the radar equation to its most usable form as does this reference handbook, therefore the concept of "a" just isn't covered.

Subscripts are a different matter. Subscripts are often whatever seems to make sense in the context of the particular formula or equation. For instance, power may be "P", "P", "P", or maybe "P1". In the following list, generally accepted notation is given in the left hand column with no subscripts. Subscripted notation in the indented columns is the notation used in this handbook and the notation often (but not always) used in the EW community.

$\alpha = \text{Space loss}$ $\alpha_1 = \text{One way space loss, transmitter to receiver}$

Two way space loss, transmitter to target (including radar cross section) and back to the receiver One way space loss, radar transmitter to target, bistatic

$\alpha_{1r}$ = One way space loss, target to radar receiver, bistatic

Other notation such as a,m may be used to clarify specific losses, in this case the space loss between a target and missile seeker, which could also be identified as \$\alpha\_{\rm 1r}\$ .

= Antenna aperture (capture area) A\<sub\>e\</sub\> = Effective antenna aperture

\\ = Angstrom

    Bandwidth (to 3dB points)
    3 dB IF bandwidth of the receiver (pre-detection)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Equivalent noise bandwidth, a.k.a. B
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Bandwidth of the jamming spectrum
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             3 dB bandwidth in MHz
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            B<sub>MHz</sub> = B<sub>N</sub> = 
                                    2

3 dB video bandwidth of the receiver (post-detection) (Subscript V stands for video) Bandwidth reduction factor (jamming spectrum wider than the receiver bandwidth) Beamwidth (to 3 dB points) II

Speed of Light Ħ

Footcandle (SI unit of illuminance) Frequency (radio frequency)

Transmitted frequency Received frequency Doppler frequency

Ö

Gain of the transmitter antenna

Gain of the receiver antenna

Gain of the transmitter/receiver antenna (monostatic radar) Gain of the jammer

Gain of the jammer antenna တံတံတ်

2-2.2

$G_{JT}$ = Gain of the jammer transmitter antenna $G_{JR}$ = Gain of the jammer receiver antenna $G_{JR}$ = Gain of reflected radar signal due to radar cross sect in = Gain of the jammer receiver antenna g = Gain of reflected radar signal due to radar cross section h = Height or Planks constant h\<sub\>radur\</sub\> = Height of radar h\<sub\>target\</sub\> = Height of target

J = Jamming signal (receiver input) J = Jamming signal (constant gain jammer) L = Jamming signal (constant power jamme

J\<sub\>2\</sub\> = Jamming signal (constant power jammer) /S = Jamming to signal ratio (receiver input)

\- - - - - - - - - - - - - - - - - - -

Proportionality constants, see pages 4-3.1, 4-4.1, 4-5.1, and 4-1.8 respectively. Boltzmann constant Ħ

= Lambda, Wavelength or Poisson factor

Loss (due to transmission lines or circuit elements) Receiver equivalent noise input (kT\<sub\>o\</sub\>B)

II

H

Z

NF = Noise figure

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
<th>Power Probability of detection Power Density Power of a jammer transmitter Probability of false alarm Power Received Power of a transmitter</th>
<th>Range (straight line distance) Bistatic radar transmitter to target range Bistatic radar target to receiver range Range of jammer to receiver (when separate from the target) Range in Nautical Miles</th>
<th>Sigma, Radar cross section (RCS) Signal (receiver input) Radar signal received by the jammer Minimum receiver sensitivity</th>
<th>time<br />
Integration time<br />
Pulse Rise Time<br />
Pulse Width</th>
<th>Velocity<br />
Radial velocity</th>
</tr>
&#10;<tr>
<td></td>
<td>$$ \begin{array}{ccc} R_1 &amp; = &amp; \\ R_2 &amp; = &amp; \\ R_{NM} &amp; = &amp; \\ \end{array} $$</td>
<td>|| || || ||</td>
<td>6 U H H</td>
<td>II II</td>
</tr>
<tr>
<td>~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~</td>
<td>ম<br />
মুমুমুমু</td>
<td>o<br />
S<br />
S <sup>min</sup></td>
<td><strong>،</strong> به <del>آن</del></td>
<td>&gt; &gt;</td>
</tr>
<tr>
<td></td>
<td></td>
<td>•-</td>
<td></td>
<td>•</td>
</tr>
</tbody>
</table>

### FREQUENCY SPECTRUM

Figure 1, which follows, depicts the electromagnetic radiation spectrum and some of the commonly used or known areas. Figure 2 depicts the more common uses of the microwave spectrum. Figure 3 shows areas of the spectrum which are frequently referred to by band designations rather than by frequency.

Section 7-1 provides an additional breakdown of the EO/IR spectrum.

To convert from frequency (f) to wavelength ( $\lambda$ ) and vice versa, recall that $f = c/\lambda$ , or $\lambda = c/f$ ; where c = speed of light.

$$ \lambda_{meter} = \frac{3x10^8}{f_{Hr}} = \frac{3x10^5}{f_{MHr}} = \frac{300}{f_{MHr}} = \frac{0.3}{f_{GHr}} $$ or $f_{Hr} = \frac{3x10^8}{\lambda_{meter}}$ $f_{HHr} = \frac{3x10^5}{\lambda_{meter}}$ $f_{MHr} = \frac{300}{\lambda_{meter}}$ $f_{GHr} = \frac{0.3}{\lambda_{meter}}$

Some quick rules of thumb follow:

Metric

For example: at 10 GHz, the wavelength = 30/10 = 3 cm

English:

Wavelength in $$ ft = 1 $$ / frequency in GHz  
For example: at 10 GHz, the wavelength = $1/10 = 0.1$ ft

[Figure, page 88]

[Figure, page 89]

[Figure, page 89]

[Figure, page 90]

Figure 3. Frequency Band Designations

2-3.4

### DECIBEL (dB)

The Decibel is a subunit of a larger unit called the bel. As originally used, the bel represented the power ratio of 10 to 1 between the strength or intensity i.e., power, of two sounds, and was named after Alexander Graham Bell. Thus a power ratio of 10.1 = 1 bel, 100.1 = 2 bels, and 1000.1 = 3 bels. It is readily seen that the concept of bels represents a logarithmic relationship since the logarithm of 100 to the base 10 is 2 (corresponding to 2 bels), the logarithm of 1000 to the base 10 is 3 (corresponding to 3 bels), etc. The exact relationship is given by the formula

$$ Bels = \log(P_2/P_1) $$

where P\<sub\>2\</sub\>/P\<sub\>1\</sub\> represents the power ratio.

10 decibels make one bel. A 10:1 power ratio, 1 bel, is 10 dB; a 100:1 ratio, 2 bels, is 20 dB. Thus the formula becomes Since the bel is a rather large unit, its use may prove inconvenient. Usually a smaller unit, the Decibel or dB, is used.

Decibels (dB) = $$ 10 \log(P_2/P_1) $$

The power ratio need not be greater than unity as shown in the previous examples. In equations \[1\] and \[2\], P\<sub\>1\</sub\> is usually the reference power. If P\<sub\>2\</sub\> is less than P\<sub\>1\</sub\>, the ratio is less then 1.0 and the resultant bels or decibels are negative. For example, if P\<sub\>2\</sub\> is one-tenth P\<sub\>1\</sub\>, we have bels = $$ \log(0.1/1) $$ = -1.0 bels  
dB = 10 $\log(0.1/1)$ = -10 dB.

and one watt in dBW is zero dBW or 30 dBm or 60 dBµW. For antenna gain, the reference is the linearly polarized isotropic It should be clearly understood that the term decibel does not in itself indicate power, but rather is a ratio or comparison between two power values. It is often desirable to express power levels in decibels by using a fixed power as a reference. The most common references in the world of electronics are the milliwatt (mW) and the watt. The \[2\] becomes 1.0 mW. Similarly, The abbreviation dBW indicates dB referenced to 1.0 watt, with P\<sub\>2\</sub\> being 1.0 watt, thus abbreviation dBm indicates dB referenced to 1.0 milliwatt. One milliwatt is then zero dBm. Thus P\<sub\>1\</sub\> in equations \[1\] or radiator, dBLI. Usually the 'L' and/or T' is understood and left out.

dBc is the power of one signal referenced to a carrier signal, i.e. if a second harmonic signal at 10 GHz is 3 dB lower than a fundamental signal at 5 GHz, then the signal at 10 GHz is -3 dBc.

### THE DECIBEL, ITS USE IN ELECTRONICS

The logarithmic characteristic of the dB makes it very convenient for expressing electrical power and power ratios. Consider an amplifier with an output of 100 watts when the input is 0.1 watts (100 milliwatts); it has an amplification factor

$$ P_2/P_1 = 100/0.1 = 1000 $$

gain of:

$$ 10 \log(P_2/P_1) = 10 \log(100/0.1) = 30 \text{ dB}. $$

(notice the 3 in 30 dB corresponds to the number of zeros in the power ratio)

The ability of an antenna to intercept or transmit a signal is expressed in dB referenced to an isotropic antenna rather than as a ratio. Instead of saying an antenna has an effective gain ratio of 7.5, it has a gain of 8.8 dB (10 log 7.5).

[Figure, page 92]

A ratio of less than 1.0 is a loss, a negative gain, or attenuation. For instance, if 10 watts of power is fed into a cable but only 8.5 watts are measured at the output, the signal has been decreased by a factor of

$$ 8.5/10 = .85 $$

ö

$$ 10 \log(.85) = -0.7 \text{ dB}. $$

This piece of cable at the frequency of the measurement has a gain of -0.7 dB. This is generally referred to as a loss or attenuation of 0.7 dB, where the terms "loss" and "attenuation" imply the negative sign. An attenuator which reduces its input power by factor of 0.001 has an attenuation of 30 dB. The utility of the dB is very evident when speaking of signal loss due to radiation through the atmosphere. It is much easier to work with a loss of 137 dB rather than the equivalent

Instead of multiplying gain or loss factors as ratios we can add them as positive or negative dB. Suppose we have a The signal loss through the atmosphere is 137 dB to a receive antenna with a 11 dB gain connected by a cable with 1.4 dB loss to a receiver. How much power is at the receiver? First, we must convert the 10 watts to milliwatts and then to dBm: microwave system with a 10 watt transmitter, and a cable with 0.7 dB loss connected to a 13 dB gain transmit antenna.

$$ 10 \text{ watts} = 10,000 \text{ milliwatts} $$

and

$$ 10 \log (10,000/1) = 40 \text{ dBm} $$

Then

$$ 40 \text{ dBm} \cdot 0.7 \text{ dB} + 13 \text{ dB} \cdot 137 \text{ dB} + 11 \text{ dB} \cdot 1.4 \text{ dB} = -75.1 \text{ dBm}. $$

-71.1 dBm may be converted back to milliwatts by solving the formula:

$$ mW = 10^{(dBm/10)} $$

$$ 10^{(-75.1/10)} = 0.00000003 \text{ mW} $$

giving:

Voltage and current ratios can also be expressed in terms of decibels, provided the resistance remains constant. First we substitute for P in terms of either voltage, V, or current, I. Since P=VI and V=IR we have:

Thus for a voltage ratio we have $$ dB = 10 \log[V_2^2/R)/(V_1^2/R)] = 10 \log(V_2^2/V_1^2) = 10 \log(V_2/V_1)^2 $$  
= $20 \log(V_2/V_1)$

Like power, voltage can be expressed relative to fixed units, so one volt is equal to 0 dBV or 120 dB $\mu$ V.

Similarly for current ratio $dB = 20 \log(I_2/I_1)$

Like power, amperage can be expressed relative to fixed units, so one amp is equal to 0 dBA or 120 dBµA.

Decibel Formulas (where Z is the general form of R, including inductance and capacitance) $dB = 10 \log \frac{P_2}{P_1} = 20 \log \frac{E_2}{E_1} = 20 \log \frac{I_2}{I_1}$ When impedances are equal:

When impedances are unequal: $$ dB = 10 \log \frac{P_2}{P_1} = 20 \log \frac{E_2 \sqrt{Z_1}}{E_1 \sqrt{Z_2}} = 20 \log \frac{I_2 \sqrt{Z_2}}{I_1 \sqrt{Z_1}} $$

### SOLUTIONS WITHOUT A CALCULATOR

Solution of radar and EW problems requires the determination of logarithms (base 10) to calculate some of the formulae. Common "four function" calculators don't usually have a log capability (or exponential or fourth root functions either). Without a scientific calculator (or math tables or a Log-Log slide rule) it is difficult to calculate any of the radar equations, simplified or "textbook". The following gives some tips to calculate a close approximation without a calculator.

### DECIBEL TABLE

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
<th>opposed opposed to the second opposed to the</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th>Power Ratio</th>
<th>Voltage or<br />
Current Ratio</th>
<th>DB</th>
<th>Power Ratio</th>
<th>Voltage or<br />
Current Ratio</th>
</tr>
&#10;<tr>
<td></td>
<td>1.00</td>
<td>1.00</td>
<td>10</td>
<td>10.0</td>
<td>3.16</td>
</tr>
<tr>
<td></td>
<td>1.12</td>
<td>1.06</td>
<td>15</td>
<td>31.6</td>
<td>5.62</td>
</tr>
<tr>
<td></td>
<td>1.26</td>
<td>1.12</td>
<td>82</td>
<td>100</td>
<td>10</td>
</tr>
<tr>
<td></td>
<td>1.41</td>
<td>1.19</td>
<td>25</td>
<td>316</td>
<td>17.78</td>
</tr>
<tr>
<td></td>
<td>1.58</td>
<td>1.26</td>
<td>30</td>
<td>1,000</td>
<td>31.6</td>
</tr>
<tr>
<td></td>
<td>2.00</td>
<td>1.41</td>
<td>94</td>
<td>10,000</td>
<td>100</td>
</tr>
<tr>
<td></td>
<td>2.51</td>
<td>1.58</td>
<td>20</td>
<td>105</td>
<td>316</td>
</tr>
<tr>
<td></td>
<td>3.16</td>
<td>1.78</td>
<td>99</td>
<td>10<sup>6</sup></td>
<td>1,000</td>
</tr>
<tr>
<td></td>
<td>3.98</td>
<td>2.00</td>
<td>02</td>
<td>10,</td>
<td>3,162</td>
</tr>
<tr>
<td></td>
<td>5.01</td>
<td>2.24</td>
<td>8</td>
<td>10<sup>8</sup></td>
<td>10,000</td>
</tr>
<tr>
<td></td>
<td>6.31</td>
<td>2.51</td>
<td>8</td>
<td>10°</td>
<td>31,620</td>
</tr>
<tr>
<td></td>
<td>7.94</td>
<td>2.82</td>
<td>100</td>
<td>10<sup>10</sup></td>
<td>10°</td>
</tr>
<tr>
<td>A</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

10,000

|                                      |                                 |
|--------------------------------------|---------------------------------|
|                                      | 10                              |
|                                      | 10                              |
| \- 401                               |                                 |
|                                      | 10                              |
|                                      | 10                              |
| 100000                               |                                 |
| 77.77                                | 10                              |
|                                      | 10                              |
|                                      | ю                               |
| 200 F                                | 10                              |
|                                      | r:                              |
|                                      | 1                               |
|                                      | 13                              |
| 0.000                                | ĸ                               |
|                                      | ŝ                               |
|                                      | 8                               |
| ×                                    |                                 |
| ĕ                                    |                                 |
| Ě                                    | 000000                          |
| Ē                                    | 0.000                           |
| m                                    | 0.0000000                       |
| Imbe                                 | 0.000                           |
| umbk                                 | 0.000                           |
| umbk                                 | Contract Contract               |
| numbe                                |                                 |
| numbe                                |                                 |
| numbe                                |                                 |
| numbe                                | A CONTRACTOR OF THE PARTY OF TH |
| 3 numbers which are a multiple of 10 |                                 |
| B numbe                              | A CONTRACTOR OF THE PARTY OF TH |
| B numbe                              |                                 |
| 1B numbe                             |                                 |
| dB numbe                             |                                 |
| dB numbe                             |                                 |
| dB numbe                             |                                 |
| r dB numbe                           |                                 |
| r dB numbe                           |                                 |
| or dB numbe                          |                                 |
| or dB numbe                          |                                 |
| or dB numbe                          |                                 |
| For dB numbe                         |                                 |
| For dB numbe                         |                                 |
| For dB numbe                         |                                 |
| For dB numbe                         |                                 |
| For dB numbe                         |                                 |
| For dB numbe                         |                                 |

If the power in question is not a multiple of ten, then values that are a multiple of 10 to the absolute magnitude of the power ratio is to place a number of zeros equal to that multiple value to the right of the An easy way to remember how to convert dB (for Power) i.e. 40 dB = 10,000:1

Minus dB moves the decimal point that many For voltage or current ratios, if the multiple of 10 is even, then divide the multiple by 2, and apply the above rules. i.e. 40 dB = 100 : 1 (for Voltage) i.e. -40 dB = 0.0001:1 (for Power) $40 \, \text{dB} = 0.01:1$ places to the left of 1.

some estimation is required. The following tabulation lists some approximations, some of which would be useful to memorize. 0.125 0.25 0.05 0.63 0.1 Power Bv: Multiply 1.58 1.26 DB RULES OF THUMB Current / Voltage By 0.316 0.35 0.22 Multiply if +dB 3.16 4.47 and 10 dB, the others can easily be obtained without a calculator by addition and subtraction of dB values and You can see that the list has a repeating pattern, so by remembering just three basic values such as one, three, multiplication of corresponding ratios.

A 7 dB increase in power (3+3+1) dB is an increase of $(2 \times 2 \times 1.26) = 5$ times whereas A 7 dB decrease in power (-3-3-1) dB is a decrease of $(0.5 \times 0.5 \times 0.8) = 0.2$ .

Example 2: Assume you know that the ratio for 10 dB is 10, and that the ratio for 20 dB is 100 (doubling the dB increases the power ratio by a factor of ten), and that we want to find some intermediate value.

[Figure, page 97]

We can get more intermediate dB values by adding or subtracting one to the above, for example, to find the ratio at 12 dB we can:

work up from the bottom; 12 = 1+11 so we have 1.26 (from table) x 12.5 = 15.75 alternately, working down the top 12 = 13-1 so we have $20 \times 0.8$ (from table) = 16

The resultant numbers are not an exact match (as they should be) because the numbers in the table are We can use the same practice to find any ratio at any other given value of dB (or the reverse). rounded off.

### db as absolute units

Power in absolute units can be expressed by using 1 Watt (or 1 milliwatt) as the reference power in the denominator of the equation for dB. We then call it dBW or dBm. We can then build a table such as the adjoining one.

From the above, any intermediate value can be found using the same dB rules and memorizing several dB values i.e. for determining the absolute power, given 48 dBm power output, we determine that 48 dBm = 50 dBm - 2 dB so we take the value at 50 dB which is 100W and divide by the value 1.58 (ratio of 2 dB) to get: 100 watts/1.58 = 63 W or 63,291 mW.

Because dBW is referenced to one watt, the Log of the power in watts times 10 is dBW. The Logarithm of 10 raised by any exponent is simply that exponent. That is: $Log(10)^4 = 4$ . Therefore, a power that can be expressed as any exponent of 10 can also be expressed in JBW or that way to remember this conversion is that dBW is the number of zeros in the power written in watts times 10. If the exponent times 10. For example, 100 kw can be written 100,000 watts or 105 watts. 100 kw is then +50 dBW. Another transmitter power in question is conveniently a multiple of ten (it often is) the conversion to dBW is easy and accurate. expressed as any exponent of 10 can also be expressed in dBW as that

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
<th><strong>S</strong></th>
<th>9</th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th></th>
<th>-78</th>
<th></th>
<th></th>
</tr>
<tr>
<th>de as absolute units</th>
<th>POWER</th>
<th>1 MW</th>
<th>1 kW</th>
<th>100 W</th>
<th>10 W</th>
<th>1 W (1000 mW)</th>
<th>100 mW</th>
<th>10 mW</th>
<th>2 mW</th>
<th>1.58 mW</th>
<th>1.26 mw</th>
<th>1 mW</th>
</tr>
&#10;<tr>
<th>dB AS</th>
<td>dBm</td>
<td>8</td>
<td>8</td>
<td>જ</td>
<td>4</td>
<td>8</td>
<td>8</td>
<td>10</td>
<td>ю</td>
<td>7</td>
<td>-</td>
<td>0</td>
</tr>
<tr>
<th></th>
<td><strong>dBuW</strong></td>
<td>120</td>
<td>8</td>
<td>8</td>
<td>20</td>
<td>8</td>
<td>S<br />
S</td>
<td>4</td>
<td>33</td>
<td>35</td>
<td>31</td>
<td>ଝ</td>
</tr>
</tbody>
</table>

### DUTY CYCLE

it relates to peak and average power in the determination of total energy output. This, in turn, ultimately effects the Duty cycle (or duty factor) is a measure of the fraction of the time a radar is transmitting. It is important because strength of the reflected signal as well as the required power supply capacity and cooling requirements of the transmitter.

RF. CW RF is uninterrupted RF such as from an oscillator. Amplitude modulated (AM), frequency modulated (FM), Although there are exceptions, most radio frequency (RF) measurements are either continuous wave (CW) or pulsed and phase modulated (PM) RF are considered CW since the RF is continuously present. The power may vary with time time interval, or period, (T). For clarity and ease of this discussion, it is assumed that all RF pulses in a pulse train have due to modulation, but RF is always present. Pulsed RF, on the other hand, is bursts (pulses) of RF with no RF present between bursts. The most general case of pulsed RF consists of pulses of a fixed pulse width (PW) which come at a fixed the same amplitude. Pulses at a fixed interval of time arrive at a rate or frequency referred to as the pulse repetition frequency (PRF) of so many pulse per second. Pulse repetition interval (PRI) and PRF are reciprocals of each other.

$$ PRF = 1/T = 1/PRI $$

Power measurements are classified as either peak pulse power, Pp, or average power, Pm. The actual power in pulsed an average value of the power. It is correct to use either value for reference so long as one or the other is consistently be understood. Figure 1 shows the comparison between P\<sub\>p\</sub\> and P\<sub\>w\</sub\>. The average value is defined as that level where the pulse area above the average is equal to area below average between pulses. If the pulses are evened off in such a way RF occurs during the pulses, but most power measurement methods measure the heating effects of the RF energy to obtain used. Frequently it is necessary to convert from P to P w, or vice versa; therefore the relationship between the two must as to fill in the area between pulses, the level obtained is the average value, as shown in figure 1 where the shaded area of the pulse is used to fill in the area between pulses. The area of the pulse is the pulse width multiplied by the peak pulse power. The average area is equal to the average value of power multiplied by the pulse period. Since the two values are

$$ P_{ave} x T = P_p x PW $$ \[2\]

or

$$ P_{ave}/P_p = PW/T $$

$$ P_{\text{ave}}/P_p = PW/T = PW \times PRF = PW/PRI = duty cycle $$

(note that the symbol $\tau$ represents pulse width (PW) in most reference books)

The ratio of the average power to the peak pulse power is the duty cycle and represents the percentage of time the power is present. In the case of a square wave the duty cycle is 0.5 (50%) since the pulses are present 1/2 the time, the definition of a square wave.

For figure 1, the pulse width is 1 unit of time and the period is 10 units. In this case the duty cycle is PW/T = 1/10

A more typical case would be a PRF of 1,000 and a pulse width of 1.0 microseconds. Using \[4\], the duty cycle is 0.000001 x 1,000 = 0.001. The RF power is present one-thousandth of the time and the average power is 0.001 times the peak power. Conversely, if the power were measured with a power meter which responds to average power, the peak power would be 1,000 time the average reading.

[Figure, page 101]

Figure 1. RF Pulse Train

Besides expressing duty cycle as a ratio as obtained in equation \[4\], it is commonly expressed as either a percentage or in decibels (dB). To express the duty cycle of equation \[4\] as a percentage, multiply the value obtained by 100 and add the percent symbol. Thus a duty cycle of 0.001 is also 0.1%.

The duty cycle can be expressed logarithmically (dB) so it can be added to or subtracted from power measured in dBm/dBW rather than converting to, and using absolute units.

Duty cycle (dB) = $$ 10 \log(\text{duty cycle ratio}) $$

For the example of the 0.001 duty cycle, this would be 10 log(0.001) = -30 dB. Thus the average power would be 30 dB less than the peak power. Conversely, the peak power is 30 dB higher than the average power.

iting in the PRF range of 10-500 2 -XX-1 OF 3C C 3 the the DDE For 1 kHz, typical

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>erating in the P</th>
<th>30 - 15 dB</th>
<th>13 - 3 dB</th>
<th>0 dB</th>
</tr>
&#10;<tr>
<td>rs op</td>
<td>H</td>
<td>H</td>
<td>II</td>
</tr>
<tr>
<td>thz and PD rada</td>
<td>0.00103</td>
<td>0.055</td>
<td>⊣</td>
</tr>
<tr>
<td>* OI -</td>
<td>11</td>
<td>11</td>
<td>II</td>
</tr>
<tr>
<td>KF range of 0.23</td>
<td>0.1 - 3%</td>
<td>5 - 50%</td>
<td>100%</td>
</tr>
<tr>
<td>n the Pl</td>
<td>}</td>
<td>ł</td>
<td>ł</td>
</tr>
<tr>
<td>r pulse radars operating in the PRF range of 0.25-10 kHz and PD radars operating in the Pl<br />
I duty cycles would be:</td>
<td>Pulse</td>
<td>Pulse Doppler</td>
<td>Continuous Wave</td>
</tr>
</tbody>
</table>

Bandwidths of typical signals are:

|             |                            |                |
|-------------|----------------------------|----------------|
| 1 to 10 MHz | 0.5 MHz                    | 50 Hz to 2 kHz |
| Pulse       | Chirp or Phase coded pulse | CW or PD       |

PRF is usually subdivided into the following categories: Low 1-4 kHz; Medium 8-40 kHz; High 100-300 kHz.

[Figure, page 102]

### DOPPLER SHIFT

Doppler is the apparent change in wavelength (or frequency) of an electromagnetic or acoustic wave when there is relative movement between the transmitter (or frequency source) and the receiver.

$f_{Rec} = f_{Xint} + f_D = f_{Xint} + \frac{2(V_{Xintr} + V_{Tgr}) f_{Xint}}{2}$

Summary RF Equation for the Two-Way (radar) case Summary RF Equation for the One-Way (ESM) case $f_{Rec} = f_{Xant} + f_D = f_{Xant} + \frac{V_{Xantr or Rec} f_{Xant}}{f_{Xant}}$

(divide in half for one-way ESM signal measurements) Rules of Thumb for two-way signal travel

19 Hz per km/Hr 67 Hz per m/sec 61 Hz per yd/sec At 10 GHz, $f_D \approx$ Knot 35 Hz per

To estimate f\<sub\>D\</sub\> at other frequencies, multiply these by: 20 Hz per ft/sec

The Doppler effect is shown in Figure 1. In everyday life this effect is commonly noticeable when a whistling train or police siren passes you.

[Figure, page 104]

Figure 1. Doppler Frequency Creation From Aircraft Engine Noise

2-6.2

[Figure, page 104]

Doppler frequency shift is directly proportional to velocity and a radar system can therefore be calibrated to measure velocity instead of (or along with) range. This is done by measuring the shift in frequency of a wave caused by an object in motion (Figure 2).

- \* Transmitter in motion \* Reflector in motion
  - \* Receiver in motion
- \* All three

For a closing relative velocity:

- \* Wave is compressed
- \* Frequency is increased

For an opening relative velocity: \* Wave is stretched

\* Frequency is decreased

To compute Doppler frequency we note that velocity is range rate; V = dr/dt

For the \<u\>reflector in motion case\</u\>, You can see the wave compression effect in Figure 3 when the transmitted wave peaks are one wavelength apart. When the first peak reaches the target,

[Figure, page 105]

Figure 2. Methods of Doppler Creation

IRANSMITTER &

REFLECTOR

TRANSMITTER & RECEIVER they are still one wavelength apart.

When the 2nd peak reaches the target, the target has advanced according to its velocity (vt), and the first reflected peak has traveled toward the radar by an amount that is less than the original wavelength by the same amount (vt).

As the 2nd peak is reflected, the wavelength of the reflected wave is 2(vt) less than the original wavelength.

The distance the wave travels is twice the target range. The reflected phase lags transmitted phase by 2x the round trip time.

[Figure, page 106]

Figure 3. Doppler Compression Equivalent to Variable Phase Shift

2-6.4

Speed of Light

For a fixed target the received phase will differ from the transmitted phase by a constant phase shift. For a moving target the received phase will differ by a changing phase shift.

For the closing target shown in Figure 3, the received phase is advancing with respect to the transmitted phase and appears as a higher frequency.

For the case of a moving reflector, doppler frequency is proportional to 2x the transmitted frequency:

Higher rf = higher doppler shift $$ f_D = (2 \text{ x V}_{Target})(f/c) $$

Likewise, it can be shown that for other cases, the following relationships hold:

For an airplane radar with an airplane target (The "all three moving" case) $f_D = 2(V_{Radar} + V_{Target})(f/c)$

For the case of a semi-active missile receiving signals $f_D = (V_{Radar} + 2V_{Target} + V_{Missile})(f/c)$

$f_D = 2(V_{Radar} \cos\theta \cos\phi)(f/c)$ , Where $\theta$ and $\phi$ are the radar scan azimuth and depression angles. For the airplane radar with a ground target (radar mapping)

For the ES/ESM/RWR case where only the target or receiver is moving (One-way doppler measurements)

$$ f_D = V_{Receiver or Target} (f/c) $$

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
<th>)/sec</th>
<th>M/hr</th>
<th>oes/</th>
</tr>
&#10;<tr>
<td>sions</td>
<td>c = 2.9979 x 10 <sup>8</sup> m/sec</td>
<td>c ≈ 5.8275 x 10 <sup>8</sup> NM/hr</td>
<td>c ≈ 9.8357 x 10 <sup>8</sup> ft/sec</td>
</tr>
<tr>
<td>Conversions</td>
<td>ξ.<br />
×</td>
<td>75 x</td>
<td>357 x</td>
</tr>
<tr>
<td>,Ŭ</td>
<td><strong>2</strong> 00</td>
<td>5.82</td>
<td>&amp;<br />
8.6<br />
8.6</td>
</tr>
<tr>
<td></td>
<td>Ü</td>
<td><strong>و</strong><br />
د</td>
<td>U</td>
</tr>
</tbody>
</table>

Figure 4 depicts the results of a plot of the above equation for a moving reflector such as might be measured with a ground radar station illuminating a moving aircraft.

It can be used for the aircraft-to-aircraft case, if the total net closing rate of the two aircraft is used for the speed entry in the figure.

It can also be used for the ES/ESM case (one-way doppler measurements) if the speed of the aircraft is used and the results are divided by two.

[Figure, page 108]

Figure 4. Two-Way Doppler Frequency Shift

2-6.6

### ELECTRONIC FORMULAS

Ohm's Law Formulas for D-C Circuits.

$$ E = IR = \frac{P}{I} = \sqrt{PR} $$

$$ P = I^2 R = EI = \frac{E^2}{R} $$

Ohm's Law Formulas for A-C Circuits and Power Factor.

$$ E = IZ = \frac{P}{I \cos\Theta} = \sqrt{\frac{P Z}{\cos\Theta}} $$

$$ P = I^2 Z \cos\Theta = IE \cos\Theta = \frac{E^2 \cos\Theta}{7} $$

In the above formulas $\Theta$ is the angle of lead or lag between current and voltage and $\cos \Theta = P/EI = power$ factor or pf. $pf = \frac{R}{Z}$ $pf = \frac{Active\ power\ (in\ watts)}{Apparent\ power\ (in\ volt-amps)} = \frac{P}{EI}$

$$ =\frac{P}{EI} $$

Voltage/Current Phase Rule of Thumb Remember "ELI the ICE man"

- Voltage (E) comes before (leads) current (I) in an inductor (L) Current (I) comes before (leads) Voltage (E) in a capacitor (C)
- ELI: ICE:

Resistors in Series

Resistors in Series $$ R_{total}=R_1+R_2=R_3+... $$  
Two Resistors in Parallel $R_t=\frac{R_1\,R_2}{R_1+R_2}$

Resistors in Parallel, General Formula $$ \frac{R_{total}}{R_1} = \frac{1}{\frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3} + \dots} $$

Resonant Frequency Formulas \*Where in the second formula f is in kHz and L and C are in microunits.

\$\$ f = \frac{1}{2\pi\sqrt{LC}} \\ , \\ \\ or \\ \\ f = \frac{159.2\*}{\sqrt{LC}} \\ \\ L = \frac{1}{4\pi^2 f^2 C} \\ , \\ \\ or \\ \\ L = \frac{25,330\*}{f^2 C} \\ , \\ \\ or \\ \\ C = \frac{25,330\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{25,330\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{25,330\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{25,330\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{159.2\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{159.2\*}{4\pi^2 f^2 L} \\ , \\ \\ or \\ \\ C = \frac{159.3\*}{4\pi^2 f^2 L} \\ , \\ or \\ \\ C = \frac{159.3\*}{4\pi^2 f^2 L} \\ , \\ or \\ C = \frac{159.3\*}{4\pi^2 \$\$

In the second form $$ L = \frac{1}{\sqrt{1 - L}} $$ , $C = \frac{1}{\sqrt{1 - L}}$

$$ G = \frac{R}{R^2 + X^2} \qquad \text{(for } A - C \text{ circuit)} $$

$$ X_L $$

Reactance Formulas $$ X_C = \frac{1}{2\pi fC} $$

Conductance $G = \frac{1}{R}$ (for D-C circuit)

$$ C = \frac{1}{2\pi f X_C} $$

$X_L = 2\pi f L$

$$ Z = \frac{RX}{\sqrt{R^2 + X^2}} $$

Q or Figure of Merit $$ Q = \frac{X_L}{R} $$ or $\frac{X_C}{R}$

Impedance Formulas

$$ Z = \sqrt{R^2 + (X_L - X_C)^2} $$ (for series circuit)

(for $$ R $$ and $X$ in parallel)

2-7.2

### Frequency Response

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
<th>ry aid</th>
<th>Blocked</th>
<th>Passes<br />
High Freq</th>
<th>Fasses<br />
High Fred</th>
<th>Blocked</th>
</tr>
<tr>
<th>"Cartoon" memory aid</th>
<th></th>
<th>0007</th>
<th></th>
<th></th>
</tr>
<tr>
<th>Resister</th>
<th>Attenuate</th>
<th>Attenuate</th>
<th>Attenuate</th>
<th>svice and the frequenc</th>
</tr>
<tr>
<th>Inductor * | Capacitor * | Resister</th>
<th>Block</th>
<th>Low Fred Attenuate * Attenuate * Attenuate</th>
<th>Pass</th>
<th>e of the each de</th>
</tr>
&#10;<tr>
<td>Inductor *</td>
<td>Pass</td>
<td>Aftenuate *</td>
<td>Block</td>
<td>ction of the valu</td>
</tr>
<tr>
<td></td>
<td></td>
<td>Low Freq</td>
<td>Wigh High</td>
<td>* Attenuation varies as a function of the value of the each device and the frequency</td>
</tr>
</tbody>
</table>

### Sinusoidal Voltages and Currents

Effective value = 0.707 x peak value \[Also known as Root-Mean Square (RMS) value\] Half Cycle Average value = 0.637 x peak value Peak value = 1.414 x effective value

AMPLITUDE TIME

= 1.11 x average value

: Effective value

No color Gold Silver

|     |          |
|-----|----------|
| •   | 100      |
| ı   |          |
| (   | <u>ت</u> |
|     | <u>۲</u> |
|     | hase     |
| ŧ   |          |

Electric power for ships commonly uses the delta configuration, while commercial electronic and aircraft applications commonly use the wye switching any two of the phases will put it back in the proper sequence. If the connection to a three phase AC configuration is miswired, (120° phase difference between each voltage)

[Figure, page 112]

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
<th></th>
<th></th>
<th></th>
<th>Fourth band</th>
<th><strong>Folerance</strong></th>
<th></th>
<th>Silver</th>
<th></th>
<th></th>
</tr>
<tr>
<th></th>
<th></th>
<th></th>
<th>Four</th>
<th>Tole</th>
<th>5%</th>
<th>10%</th>
<th>20%</th>
<th></th>
</tr>
&#10;<tr>
<td></td>
<td>Color Code for Chassis Wiring:<br />
Red</td>
<td>White<br />
Black</td>
<td>Third band</td>
<td>Multiplier</td>
<td>.1 Gold</td>
<td>.01 Silver</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>SSE:</td>
<td>NEUTRAL (Return)<br />
GROUND</td>
<td>i band:</td>
<td>if not gold/silver)</td>
<td>5 Green</td>
<td>6 Blue</td>
<td>7 Violet</td>
<td>8 Gray</td>
</tr>
<tr>
<td></td>
<td>PURPOSE:<br />
HOT</td>
<td>NEUTRAL<br />
GROUND</td>
<td>First and second band:</td>
<td>(and third band # of zeros if not gold/silver)</td>
<td>Black</td>
<td>Brown</td>
<td>Red</td>
<td>Orange</td>
</tr>
<tr>
<td>configuration.</td>
<td>Color Code for House Wiring:<br />
Black or red</td>
<td>White<br />
Green or bare</td>
<td>Color Code for Resistors:</td>
<td>(and third</td>
<td>0</td>
<td><strong>H</strong></td>
<td>2</td>
<td>က</td>
</tr>
</tbody>
</table>

The third color band indicates number of zeros to be added after figures given by first two color bands. But if third color band is gold, multiply by 0.1 and if silver multiply by 0.01. Do not confuse with fourth color-band that indicates tolerance. Thus, a resistor marked blue-red-gold-gold has a resistance of 6.2 ohms and a 5% tolerance.

White

Yellow

### MISSILE AND ELECTRONIC EQUIPMENT DESIGNATIONS

Missiles are designated with three letters from the columns below plus a number (i.e. AIM-7M) Suffixes (M in this case) indicate a modification.

|  |  |  |
|----|----|----|
| Visci I affor | 0 |  |
| Taunch Environment | Second Letter Mission Symbols | Third Letter Vehicle Type |
|  | D Decoy | M Guided Missile |
|  | E Special electronic | N Probe (non-orbital instruments) |
|  | G Surface attack | R Rocket (without installed or remote |
| Silo stored | I Intercept, aerial | control guidance) |
| hed | O Drone |  |
|  | T Training |  |
|  | U Underwater attack |  |
|  | W Weather |  |
| Underwater |  |  |

uniquely identify it. This system is commonly called the "AN" designation system, although its formal name is the Joint numbers provide added information about equipment. Suffixes (A, B, C, etc.) indicate a modification. The letter (V) U.S. military electronic equipment is assigned an identifying alphanumeric designation that is used to Electronics Type Designation System (JETDS). The letters AN preceding the equipment indicators formerly meant indicates that variable configurations are available. The letter (X) indicates a development status. A parenthesis ( respectively. The appropriate meaning is selected from the lists below. The letters following the AN designation "Army/Navy," but now are a letter set that can only be used to indicate formally designated DOD equipment. three letters following the "AN/" indicate Platform Installation, Equipment Type, and Equipment Function, without a number within it indicates a generic system that has not yet received a formal designation, e.g., AN/ALQ(). Quite often the () is pronounced "bow legs" since they look like the shape of cowboy legs.

|  |  |  |
|----|----|----|
| Hinst Latter | Canned Instead | The state of the s |
| Platform Installation | Equipment Type | Initivation of Purpose |
| A Piloted aircraft | A Invisible light, heat radiation | B Bombing |
| B Underwater mobile, submarine | C Carrier | C Communications |
| D Pilotless carrier | D Radiac | D Direction finder, reconnaissance and/or |
| F Fixed ground | F Photographic | surveillance |
| G General ground use | G Telegraph or teletype | E Ejection and/or release |
| K Amphibious | I Interphone and public address | G Fire control or searchlight directing |
| M Mobile (ground) | J Electromechanical or inertial wire covered | H Recording and/or reproducing |
| P Portable | K Telemetering | K Computing |
| S Water | L Countermeasures | M Maintenance and/or test assemblies |
| T Ground, transportable | M Meteorological | N Navigation aids |
| U General utility | N Sound in air | Q Special or combination of purposes |
| V Vehicular (ground) | P Radar | R Receiving, passive detecting |
| W Water surface and underwater | Q Sonar and underwater sound | S Detecting and/or range and bearing. |
| combination | R Radio | search |
| Z Piloted-pilotless airborne vehicle | S Special or combinations of types | T Transmitting |
| combination | T Telephone (wire) | W Automatic flight or remote control |
|  | V Visual and visible light | X Identification and recognition |
|  | W Armament | Y Surveillance and control |
|  | X Facsimile or television |  |
|  | Y Data Processing |  |

### RADAR HORIZON / LINE OF SIGHT

There are limits to the reach of radar signals. At the frequencies normally used for radar, radio waves usually travel in a straight line. The waves may be obstructed by weather or shadowing, and interference may come from other aircraft or from reflections from ground objects (Figure 1).

As also shown in Figure 1, an aircraft may not be detected because it is below the radar line which is tangent to the earths surface.

Some rules of thumb are: Range (to horizon):

$$ R_{NM} = 1.23 \sqrt{h_{radar}} $$ with h in ft

Range (beyond horizon / over earth curvature):

$$ R_{NH} = 1.23 \left( \sqrt{h_{rador}} + \sqrt{h_{targer}} \right) $$ with h in ft

[Figure, page 115]

### RADAR CLUTTER AND SHADOWING

[Figure, page 115]

Figure 1. Radar Horizon and Shadowing determining maximum target range is depicted in Figure 2. Although an aircraft is shown to the left, it could just as well be a ship, with radars on a mast of height "h". Any target of height (or altitude) "H" is depicted on the right side.

See also page 5-1.4 on ducting and refraction, which may increase range beyond these distances.

[Figure, page 116]

Figure 2. Earth Curvature Nomograph

2-9.2

This data was expanded in Figure 3 to consider the maximum range one aircraft can detect another aircraft using:

$$ R_{NM} = 1.23 \left( \sqrt{h_{nodor}} + \sqrt{h_{uager}} \right) $$ (with h in feet)

It can be used for surface targets if H\<sub\>target\</sub\> = 0. It should be noted that most aircraft radars are limited in power output, and would not detect small or surface objects at the listed ranges.

Other general rules of thumb for surface "targets/radars" are:

For Visual SAR:  
$$ R_{Visual}(NM) = 1.05 \sqrt{Acft \ Alt \ in \ ft} $$

$$ R_{ESM}(NM) = 1.5\sqrt{Acft\ Alt\ in\ ft} $$

For ESM:

[Figure, page 117]

Figure 3. Aircraft Radar vs Aircraft Target Maximum Range

Figure 4 depicts the maximum range that a ship height antenna can detect a zero height object (i.e. rowboat etc).

11 -

In this case "H" = 0, and the general equation becomes:

$$ R_{\text{max}} $$ (NM) = 1.23 $\sqrt{h_r}$

Where h, is the height of the radar in feet.

[Figure, page 118]

Figure 4. Ships Radar Horizon with Target on the Surface

2-9.4

### PROPAGATION TIME / RESOLUTION

with t = time to reach target $R = \frac{ct}{2}$ ROUND TRIP RANGE:

Rules of Thumb

The time it takes to travel to and from an object at a distance of: In one µsec round trip time, a wave travels to and from an object at a distance of:

\# 150 m

• 164 yd • 500 ft

~ 0.08 NM

• 0.15 km

1 m ≈ 0.0067 µsec

1 NM - 12.35 µsec 1 yd = 0.006 μsec 1 ft = 0.002 μsec l Km = 6.7 µsec

ONE WAY RANGE: R = ct with t = time to reach target ď

Distance Traveled Time

165 NM 1000 ft 1 ft

1 micro sec (μs)

1 nano sec (ns)

1 milli sec (ms)

Time it Takes 6.18 µsec 3.3 µsec Distance 1 NM 1 km 1 ft

2-10.1

### (DISTANCE BETWEEN PULSES): UNAMBIGUOUS RANGE

measuring time from the last transmitted pulse. If the inter-Normally a radar measures "distance" to the target by pulse period (T) is long enough that isn't a problem as shown in "A" to the right. When the period is shortened, the time to the last previous pulse is shorter than the actual time it took, $R = \frac{c \cdot PRI}{}$

giving a false (ambiguous) shorter range (figure "B"). Rules of Thumb R\<sub\>NM\</sub\> = 81P\<sub\>ms\</sub\> $R_{Km} = 150P_{ms}$

Paris is PRI in

Milliseconds

500 MHz IF bandwidth provides 1 ft of resolution. 500 ft per microsecond of pulse width

Rules of Thumb

RANGE RESOLUTION

BEST CASE PERFORMANCE:

S.

The natural limit for resolution is one RF cycle. The atmosphere limits the accuracy to 0.1 ft

2-10.2

[Figure, page 120]

[Figure, page 120]

### MODULATION

amplitude modulating, and to frequency modulate the Modulation is the process whereby some with some characteristic of another wave. The practice to amplitude modulate the transmitted RF carrier wave of tracking and guidance by using a pulsed wave for characteristic of one wave is varied in accordance including the special cases of phase and transmitted RF carrier wave of illuminator basic types of modulation are angular modulation modulation. In missile radars, it is common modulation) and transmitters by using a sine wave. transmitters Frequency in Figure 1, an unmodulated RF signal in the time domain has only a single spectral line at the carrier frequency (f\<sub\>c\</sub\>) in the frequency domain. If the signal is frequency modulated, as shown in Figure 2, the spectral line will correspondingly shift in the frequency domain.

[Figure, page 121]

Figure 1. Unmodulated RF Signal

[Figure, page 121]

Figure 2. RF Signal with Frequency Modulation the signal in Figure 1 is amplitude modulated by a sinewave as shown in Figure 3, sidebands are produced in the frequency domain at $F_c \pm F_{AM}$ . AM other than by a pure sine wave will cause additional sidebands normally at $F_c \pm nF_{AM}$ , where n equals 1, 2, 3, 4, etc.

Pulse modulation is a special case of LAM wherein the carrier frequency is gated at a pulsed rate. When the reciprocal of the duty cycle of the AM is a whole number, harmonics corresponding to multiples of that whole number will be missing, e.g. in a 33.33% duty cycle, AM wave will miss the 3rd, 6th, 9th, etc. harmonics, while a square wave or 50% duty cycle triangular wave will miss the 2nd, 4th, 6th, etc. harmonic, as shown in Figure 4. It has sidebands in the frequency domain at $F_c \pm nF_{AM}$ , where n = 1, 3, 5, etc. The amplitude of the power level Lollows a sine x / x type distribution.

[Figure, page 122]

Figure 3. Sinewave Modulated RF Signal

[Figure, page 122]

Figure 4. Square Wave Modulated RF Signal (50% Duty Cycle AM)

2-11.2

[Figure: Figure 5 has been redrawn slightly to better match the drawing with the 4-11.5 & 6 0 words on page 5 and at the top of page 6. See Figure 5 of the RCS]

The magnitude of each spectral component for a rectangular pulse can be determined from the following formula:

and A = Amplitude of rectangular pulse $\tau = pulse \ width \ (PW)$ $T = period \ (PRI)$ where: $n \pi \tau / T$ $a_n = 2A \frac{\tau}{T} \frac{\sin(n \pi \tau)}{n \pi^{-1}}$

[Figure, page 123]

Figure 5. Pulse Width and PRI/PRF Waveforms

[Figure, page 123]

Figure 6. Sidelobes Generated by Pulse Modulation (Absolute Value)

[Figure, page 124]

are twice as many sidebands or spectral lines as there are harmonics (one on the plus and one on the minus side of the carrier). Each sideband represents a sine wave at a frequency equal to the difference between the spectral line significant portion of the component modulation is contained in the first few harmonics which comprise the wave. There

Figure 9 shows that for square wave AM,

Figure 7 shows the spectral lines for a square wave (50% duty cycle), while Figure 8 shows the spectral lines for a 33.33% duty cycle rectangular wave signal

Figure 7. Spectral Lines for a Square Wave Modulated Signal

[Figure, page 124]

Figure 8. Spectral Lines for a 33.3% Duty Cycle

[Figure, page 124]

Figure 9. Square Wave Consisting of Sinewave Harmonics

2-11.4

A figure similar to Figure 9 can be created for any rectangular wave. The relative amplitude of the time domain sine wave components are computed using equation \[1\]. Each is constructed such that at the midpoint of the pulse the sine wave passes through a maximum (or minimum if the coefficient is negative) at the same time. It should be noted that the "first" harmonic created using this formula is NOT the carrier frequency, fc, of the modulated signal, but at Fc ± F\<sub\>AM\</sub\>.

While equation \[1\] is for rectangular waves only, similar equations can be constructed using Fourier coefficients for other waveforms, such as triangular, sawtooth, half sine, trapezoidal, and other repetitive geometric shapes.

PRI Effects - If the PW remains constant but PRI increases, the number of sidelobes remains the same, but the number of spectral lines gets denser (move closer together) and vice versa (compare Figure 7 and 8). The spacing between the spectral lines remains constant with constant PRI.

Pulse Width (PW) Effects - If the PRI remains constant, but the PW increases, then the lobe width decreases and vice versa. If the PW approaches PRI, the spectrum will approach "one lobe", i.e., a single spectral line. The spacing of the lobes remains constant with constant PW.

RF Measurements - If the receiver bandwidth is smaller than the PRF, the receiver will respond to one spectral line at a time. If the receiver bandwidth is wider than the PRF but narrower than the reciprocal of the PW, the receiver will respond to one spectral envelope at a time.

### Jet Engine Modulation (JEM)

Section 2-6 addresses the Doppler shift in a transmitted radar signal caused by a moving target. The amount of Doppler shift is a function of radar carrier frequency and the speed of the radar and target. Moving or rotating surfaces on the target will have the same Doppler shift as the target, but will also impose AM on the Doppler shifted return (see Figure 10). Reflections off rotating jet engine compressor blades, aircraft propellers, ram air turbine (RAT) propellers used to power aircraft pods, helicopter rotor blades, and protruding surfaces of automobile hubcaps will all provide a chopped reflection of the impinging signal. The reflections are characterized by both positive and negative Doppler sidebands corresponding to the blades moving toward and away from the radar respectively.

frequency, but the harmonics contained in the sidebands are a function of the PRF of the blade chopping action and its amplitude is target and jet engine cowling all effect lateral return from the side. If the aspect angle is too far from head-on or tail-on and the engine cowling provides shielding for the jet engine, there may not be any JEM to detect. On the other hand, JEM increases when you are orthogonal (at a right angle) to the axis of blade rotation. Consequently for a fully exposed blade as in a propeller driven aircraft or helicopter, JEM increases with angle off the boresight axis of the prop/rotor. aspect dependent, i.e. blade angle, intake/exhaust internal reflection,

[Figure, page 126]

Figure 10. Doppler Return and JEM

### TRANSFORMS / WAVELETS

### Transform Analysis

Signal processing using a transform analysis for calculations is a technique used to simplify or accelerate problem solution. For example, subtract them, then look-up the anti-log to obtain the result. While this may instead of dividing two large numbers, we might convert them to logarithms, seem a three-step process as opposed to a one-step division, consider that longhand division of a four digit number by a three digit number, carried out to four Computers process additions or subtractions much faster than multiplications places requires three divisions, 3-4 multiplication's, and three subtractions. or divisions, so transforms are sought which provide the desired signal processing using these steps.

### Fourier Transform

transform of a sequence of rectangular pulses is a series of sinusoids. The envelope of the amplitude of the coefficients of this series is a waveform with a Sin X/X shape. For the special case of a single pulse, the Fourier series has an infinite series of particular sine waves. The waveform must be continuous, periodic, and almost everywhere differentiable. The Fourier Other types of transforms include the Fourier transform, which is used to decompose or separate a waveform into a sum of sinusoids of different frequencies. It transforms our view of a signal from time based to frequency based. Figure 1 depicts how a square wave is formed by summing certain

[Figure, page 127]

Figure 1. Harmonics sinusoids that are present for the duration of the

### Digital Sampling of Waveforms

need to sample the signal frequently enough to create a complete "picture" of the signal. The In order to process a signal digitally, we this regard. Samples are taken at uniform time discrete Fourier transform (DFT) may be used in intervals as shown in Figure 2 and processed.

If the digital information is multiplied by components is zero, the filter has ignored (notched out) that frequency sample. If the sum is a relatively large number, the filter has passed the signal. With the single sinusoid shown, there should be only one resultant. (Note that being "zero" and relatively large may just mean below or the Fourier coefficients, a digital filter is created as shown Figure 3. If the sum of the resultant above the filter's cutoff threshold)

[Figure, page 128]

Figure 2 Waveform Sampling

[Figure, page 128]

Figure 3. Digital Filtering

2-12.2

[Figure, page 128]

[Figure, page 128]

Figure 4 depicts the process pictorially. The vectors in the figure just happen to be pointing in a cardinal direction because the strobe frequencies are all multiples of the vector (phasor) rotation rate, but that is not normally the case. Usually the vectors will point in a number of different directions, with a resultant in some direction other than straight up.

In addition, sampling normally has to taken at or above twice the rate of interest (also known as the Nyquist rate), otherwise ambiguous results may be obtained.

[Figure, page 129]

Figure 4. Phasor Representation

### Fast Fourier Transforms

One problem with this type of processing is the large number of additions, subtractions, and multiplications which coefficients are the same before performing multiplications, and separately summing those combinations of inputs and are required to reconstruct the output waveform. The Fast Fourier transform (FFT) was developed to reduce this problem. It recognizes that because the filter coefficients are sine and cosine waves, they are symmetrical about 90, 180, 270, and 360 degrees. They also have a number of coefficients equal either to one or zero, and duplicate coefficients from filter to filter in a multibank arrangement. By waiting for all of the inputs for the bank to be received, adding together those inputs for which products which are common to more than one filter, the required amount of computing may be cut drastically.

- The number of computations for a DFT is on the order of N squared.
- The number of computations for a FFT when N is a power of two is on the order of N log\<sub\>2\</sub\> N.

For example, in an eight filter bank, a DFT would require 512 computations, while an FFT would only require 56, significantly speeding up processing time.

### Windowed Fourier Transform

The Fourier transform is continuous, so a windowed Fourier transform (WFT) is used to analyze non-periodic signals section is analyzed for frequency content. If the signal has sharp transitions, the input data is windowed so that the sections as shown in Figure 5. With the WFT, the signal is divided into sections (one such section is shown in Figure 5) and each converge to zero at the endpoints. Because a single window is used for all frequencies in the WFT, the resolution of the analysis is the same (equally spaced) at all locations in the time-frequency domain.

### -12.4

but it has been found that other transforms work better with signals having The FFT works well for signals with smooth or uniform frequencies, pulse type characteristics, time-varying (non-stationary) frequencies, or odd

For example, if a signal has two frequencies (a high followed by a low or vice The FFT also does not distinguish sequence or timing information. versa), the Fourier transform only reveals the frequencies and relative amplitude, not the order in which they occurred. So Fourier analysis works well with stationary, continuous, periodic, differentiable signals, but other methods are needed to deal with non-periodic or non-stationary signals.

### Wavelet Transform

The Wavelet transform has been evolving for some time. Mathematicians theorized its use in the early 1900's. While the Fourier domain and frequency analysis, the wavelet transform deals with scale analysis, that is, by creating mathematical structures that provide varying time/frequency/amplitude slices for analysis. This transform is a portion (one transform deals with transforming the time domain components to frequency or a few cycles) of a complete waveform, hence the term wavelet.

The wavelet transform has the ability to identify frequency (or scale) components, simultaneously with their location(s) in time. Additionally,

[Figure, page 131]

Figure 5. Windowed Fourier Transform computations are directly proportional to the length of the input signal. They require only N multiplications (times a small constant) to convert the waveform. For the previous eight filter bank example, this would be about twenty calculations, vice 56 for the FFT.

In wavelet analysis, the scale that one uses in looking at data plays a special role. Wavelet algorithms process data at different scales or resolutions. If we look at a signal with a large "window," we would notice gross features. Similarly, if we look at a signal with a small "window," we would notice small discontinuities as shown in Figure 6. The result in wavelet analysis is to "see the forest and the trees." A way to achieve this is to have short high-frequency fine scale functions and long low-frequency ones. This approach is known as multi-resolution analysis.

For many decades, scientists have wanted more appropriate functions than the sines and cosines (base functions) which comprise Fourier analysis, to approximate choppy signals. (Although Walsh transforms work if the waveform is periodic and stationary). By their definition, sine and cosine functions are non-local (and stretch out to infinity), and therefore do a very

[Figure, page 132]

Figure 6 Wavelet Transform

Temporal analysis is performed with a contracted, high-frequency version of the prototype wavelet, while frequency analysis is performed with a dilated, low-frequency version of the prototype wavelet. Because the original signal or function can be represented in terms of a wavelet expansion (using coefficients in a linear combination of the wavelet functions), data operations can be performed using just the corresponding wavelet coefficients as shown in Figure 7. If one further chooses the best wavelets adapted to the data, or truncates the coefficients below some given threshold, the data is sparsely poor job in approximating sharp spikes. But with wavelet analysis, we can use approximating functions that are contained neatly in finite (time/frequency) domains. Wavelets are well-suited for approximating data with sharp discontinuities. The wavelet analysis procedure is to adopt a wavelet prototype function, called an "analyzing wavelet" or "mother wavelet." represented. This "sparse coding" makes wavelets an excellent tool in the field of data compression. For instance, the FBI uses wavelet coding to store fingerprints. Hence, the concept of wavelets is to look at a signal at various scales and analyze it with various resolutions.

### Analyzing Wavelet Functions

Fourier transforms deal with just two basis functions (sine and cosine), while there are an infinite number of wavelet basis functions. The freedom of the analyzing wavelet is a major difference between the two types of analyses and is important in determining the results of the analysis. The "wrong" wavelet may be no better (or even far worse than) than the Fourier analysis. A successful

[Figure, page 133]

Figure 7. Wavelet Filtering application presupposes some expertise on the part of the user. Some prior knowledge about the signal must generally be known in order to select the most suitable distribution and adapt the parameters to the signal. Some of the more common ones are shown in Figure 8. There are several wavelets in each family, and they may look different than those shown. Somewhat longer in duration than these functions, but significantly shorter than infinite sinusoids is the cosine packet shown in Figure 9.

Wavelet Comparison With Fourier Analysis

While a typical Fourier transform provides frequency content information for samples within a given time interval, a perfect wavelet transform records the start of one frequency (or event), then the start of a second event, with amplitude added to or subtracted from, the base event.

[Figure, page 134]

Figure 8. Sample Wavelet Functions

2-12.8

Wavelets are especially useful in analyzing transients or time-varying signals. The input signal shown in Figure 9 consists Wavelets provide an efficient means of analyzing the of a sinusoid whose frequency changes in stepped increments over time. The power of Classical Fourier analysis will resolve the frequencies but cannot provide any information about the input signal so that frequencies and the times Wavelets have finite duration and must also satisfy additional properties beyond those normally associated with standard windows used with Fourier analysis. The result after analysis correctly resolves each of the frequencies and the time when it occurs. A at which they occur can be resolved. the wavelet transform is applied is the plot shown in the lower right. The wavelet series of wavelets is used in example 2. the spectrum is also shown. times at which each occurs.

[Figure, page 135]

Figure 9. Sample Wavelet Analysis range.) In the filter cascade, the HPFs of a clean signal, and one with noise. It also shows the output of a number of The wavelet shape is related to the HPFs and LPFs. Different wavelets Example 2. Figure 10 shows the input "filters" with each signal. A 6 dB S/N improvement can be seen from the d4 output. (Recall from p 4-3.4 that 6 dB corresponds to doubling of detection and LPFs are the same at each level. HPF and LPF in that it is the "impulse response" of an infinite cascade of the have different HPFs and LPFs. As a result of decimating by 2, the number of output samples equals the number of input samples.

[Figure, page 136]

are making use of wavelets are: astronomy, acoustics, nuclear engineering, signal and image processing (including fingerprinting), neurophysiology, music, magnetic resonance imaging, speech discrimination, optics, fractals, turbulence, earthquake-prediction, radar, human vision, and pure mathematics applications. See October 1996 IEEE Spectrum article Figure 10. Example 2 Analysis Wavelet entitled "Wavelet Analysis", by Bruce, Donoho, and Gao. Wavelet Applications Some fields that

2-12.10

### ANTENA

|  |  |  |  |  |
|----|----|----|----|----|
| Antenna Introduction / Basics | Padiation Dattama | Frequency / Phase Effects of Automos | Antenna Near Etald | Radiation Hazards |
| Antenna Introduction / Basics | Podiation Dottoma | Frequency / Phase Effort of Automate | Antenna Near Field | Radiation Hazards |

. 3-1 . 3-2 . 3-3 . 3-4 . 3-5 . 3-6

### ANTENNAS

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| Antenna Introduction / Basics3-1 | Polarization | Radiation Patterns3-3 | Frequency / Phase Effects of Antennas 3-4 | Antenna Near Field3-5 | Radiation Hazards3-6 |
|  |  |  |  |  | • |
|  | • |  |  |  |  |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | : | : | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
|  | : | : | : | : | : |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | • | • | • |
| • | • | • | S | • | • |
| : | : | : | ä | : | : |
| : |  | · | 2 | : | : |
|  |  |  | ಕ |  |  |
| • |  |  | ם | • | • |
|  | • | • | ⋖ | • | • |
| ಚ | • | • | ij. | • | • |
| Š. | • | • | 0 | • | • |
| ĕ | : | : | S | : | : |
| Щ |  |  | ಕ |  |  |
| \\ |  |  | وق |  |  |
| \_ | • | • | Ξ. | • | • |
| გ | • | • | Щ | \_ | • |
| ·Ĕ | • | S | ð | 3 | 100 |
| ਹੁ | • | Ħ | Š | e, | Ö |
| 7 | : | 5 | ğ | щ | ᅜ |
| ŏ |  | ≘ | <u>a</u> | \- | Ŋ |
| Ħ |  | ্ল |  | ď | 2 |
| ם | 믓 | ы | \_ | 7 | щ |
| \_ | .∺ | ◻ | ि | ~ | ₫ |
| ત | ਙ | Ö | ă | æ | Ö |
| 9 | .0 | Έ. | 9 | 9 | Έ. |
| 13 | Ξ | 123 | 7 | 2 | 13 |
| 棄 | 뎔 | 껕 | 2 | Ħ | 펓 |
| ٦ | ွ | ౭ | Ę | 7 | $\mathbb{Z}$ |
| 4 | щ | 1 | 4 | 4 | щ |

[Figure, page 139]

### ANTENNA INTRODUCTION / BASICS

### Rules of Thumb:

The Gain of an antenna with losses is given by:

$$ G = \frac{4\pi\eta A}{\lambda^2} $$ Where $\eta = Efficiency$  
$A = Physical aperture area$  
$\lambda = wavelength$

Where BW\<sub\>0 and $\phi$ \</sub\> are the another is: $G = \frac{71000}{BW_{\phi} BW_{\theta}}$ elevation and degrees

W = width of aperture in cm

$\lambda = wavelength$ Gain of rectangular X-Band Aperture

Where: L = length of aperture in cm

G = 1.4 LW

તં

[Figure, page 139]

η = aperture efficiency Gain of Circular X-Band Aperture Where:

[Figure, page 139]

3 dB beamwidth is approximately equal to the angle from the peak of the power Antenna with a 20 degree beamwidth has a 20 dB gain.

છં to the first null (see figure at right). ۲.

Parabolic Antenna Beamwidth:

Where: BW = antenna beamwidth; $\lambda$ = wavelength; d = antenna diameter. $BW = \frac{70\lambda}{}$

The antenna equations which follow relate to Figure 1 as a typical antenna. In Figure 1, BW $_{\varphi}$ is the azimuth beamwidth and BW $_{\theta}$ is the elevation beamwidth. Beamwidth is normally measured at the half-power or -3 dB point unless otherwise specified. See Glossary, page 10-1.2. The gain or directivity of an antenna is the ratio of the radiation intensity in a given direction to the radiation intensity averaged over all directions.

Ouite often directivity and gain are used interchangeably. The difference is that directivity neglects antenna losses such as dielectric, resistance, polarization, and VSWR losses. Since these losses in most classes of antennas are usually quite small, the directivity and gain will be approximately equal (disregarding unwanted pattern characteristics).

[Figure, page 140]

Figure 1. Antenna Aperture

Normalizing a radiation pattern by the integrated total power yields the directivity of the antenna. This concept in shown in equation form by:

$$ D(\theta, \phi) = 10 \text{ Log} \left( \frac{4\pi P(\theta, \phi)}{\int \int P_{in}(\theta, \phi) \sin \theta \ d\theta \ d\phi} \right) $$

$0 < \phi \le 360^{\circ}$ $0 < \theta \le 180^{\circ}$

[Figure, page 140]

Where $D(\theta, \phi)$ is the directivity in dB, and the radiation pattern power in a goes up. For example, using an isotropic radiating source, the gain would be 0 dB by density (P\<sub\>d\</sub\>) at any given point would be the power in (Pin) divided by the surface area of the source. If the spacial angle was pencil beam. The gain is independent of normalized by the total integrated radiated power. Another important concept is that when the angle in which the radiation is the power radiated, Pin, would be the same but the area would be half as much, so the gain would double to 3 dB. Likewise if the angle is a quarter sphere, (Figure 2(c)), the gain would be 6 dB. Figure 2(d) shows a actual power output and radius (distance) at specific direction is $P_d(\theta, \phi)$ , which is constrained is reduced, the directive gain definition (Figure 2(a)) and the power the imaginary sphere at a distance R from decreased to one hemisphere (Figure 2(b)), which measurements are taken.

[Figure, page 141]

Figure 2. Antenna Gain radiation distribution. Energy varies with angular displacement and losses Real antennas are different, however, and do not have an ideal occur due to sidelobes. However, if we can measure the pattern, and determine the beamwidth as shown in Figure 3, it can be shown that:

$$ G = \frac{4\pi}{BW_{\phi az}} $$ where: $BW_{\phi az} = Azmib$ beamwidth in radians

\[2\]

Converting from radians to degrees, and converting to dB, the above equation reduces to (with $4\pi$ square radians \[steradians\] = $4\pi \times (57.3)^2 = 41253$

representing the equivalent number of "square degrees" in a sphere): $$ G_{\text{max}}(dB) = 10 \text{ Log} \left[ \frac{41253}{BW_{\phi} BW_{\theta}} \right] \text{ with } BW_{\phi} \text{ and } BW_{\theta} \text{ in degrees} $$ \[3\]

Beam area is also defined as: $$ \Omega_{A} = Bw_{\varphi(az)}BW_{\theta(el)} $$

All antennas, except wire antennas, have a physical aperture area. That area \<u\>S\</u\> can be normalized with an area $\lambda$ by $\lambda$ , such that $A = \lambda^2/\Omega_A$

Substituting equation \[4\] and \[5\] into equation \[2\] gives: $$ G = \frac{4\pi A}{\lambda^2} $$

[Figure, page 142]

Figure 3. Antenna Beamwidth

\<u\> \</u\>

Note: Equation is approximate since aperture efficiency isn't included as is done in equation \[7\].

The efficiency (discussed later) will reduce the gain by a factor of 30-50%.

Antenna size and beamwidth are also related by the beam factor defined by:

Beam Factor = $(D/\lambda)$ ·(Beamwidth) $\stackrel{\triangle}{=}_{40}$ where D = antenna dimension in $\stackrel{\square}{=}_{40}$ wavelengths.

The beam factor is approximately invariant with antenna size, but does vary with type of antenna aperture illumination or taper. The beam factor typically varies from 50-70°.

The upper plot of Figure 4 shows the values of gain for equation \[1\] for a square antenna aperture. The lower plot of Figure 4 shows a typical antenna with an efficiency of 70%.

[Figure, page 143]

Figure 4. Antenna Sector Size vs Gain\<sub\>Max\</sub\>

The previous discussion presumes we know the shape and magnitude of the antenna pattern. Frequently we do not know this, but have other information available to us.

The Gain of an antenna with losses is given by:

$$ G = \frac{4\pi\eta A}{\lambda^2} \quad \text{Where } \eta = \text{Aperture Efficiency} $$ $$ A = \text{Physical aperture area} $$ $$ \lambda^2 = \frac{4\pi\eta A}{\lambda^2} \quad \text{Where } \eta = \frac{1}{\lambda^2} $$

Note that the gain is proportional to the aperture area normalized by the square of the wavelength. For example, if the frequency is doubled, (half the wavelength), the aperture could be decreased four times to maintain the same gain.

### APERTURE EFFICIENC

The Antenna Efficiency, 11, is a factor which includes all reductions from the maximum gain. 11 can be expressed as a percentage, or in dB. Several types of "loss" must be accounted for in the efficiency, n:

- Illumination efficiency which is the ratio of the directivity of the antenna to the directivity of a uniformly illuminated antenna of the same aperture size,
- Phase error loss or loss due to the fact that the aperture is not a uniform phase surface, 3
- Spillover loss (Reflector Antennas) which reflects the energy spilling beyond the edge of the reflector into the back lobes of the antenna, \<u\>@\</u\>

<!-- -->

- Mismatch (VSWR) loss, derived from the reflection at the feed port due to impedance mismatch (especially important for low frequency antennas), and \<u\>\</u\>
- RF losses between the antenna and the antenna feed port or measurement point. 3

The aperture efficiency, n\<sub\>n\</sub\>, is also known as the illumination factor, and includes items (1) and (2) above; it does not result in any loss of power radiated but affects the gain and pattern. It is nominally 0.6-0.8 for a planer array and 0.13 to 0.8 with a nominal value of 0.5 for a parabolic antenna, however η can vary significantly. Other antennas include the spiral (.002-.5), the horn (.002-.8), the double ridge horn (.005-.93), and the conical log spiral (.0017-1.0).

Items (3), (4), and (5) above represent RF or power losses which can be measured. The efficiency varies and generally gets lower with wider bandwidths.

### EFFECTIVE CAPTURE AREA

Effective capture area (Ae) is the product of the physical aperture area (A) and the aperture efficiency (η) or

$$ A_e = \eta A = \frac{\lambda^2 G}{4\pi} $$

∞

\<u\>6\</u\>

### APERTURE ILLUMINATION (TAPER)

The aperture illumination or illumination taper is the variation in amplitude across the aperture. This variation can have several effects on the antenna performance:

- reduction in gain,
- reduced (lower) sidelobes in most cases, and
- increased antenna beamwidth and beam factor.

Tapered illumination occurs naturally in reflector antennas due to the feed radiation pattern and the variation in distance from the feed to different portions of the reflector. Phase can also vary across the aperture which also affects the gain, efficiency, and beamwidth.

### CIRCULAR ANTENNA GAIN

Solving equation \[6\] in dB, for a circular antenna with area $\pi D^2/4$ , we have:

$$ 10 \text{ Log G} = 20 \text{ Log } (D/\lambda) + 10 \text{ Log } (\eta) + 9.94 \text{ dB} $$ ; where D = diameter

This data is depicted in the nomograph of Figure 5. For example, a six foot diameter antenna operating at 9 GHz would have approximately 44.7 dB of gain as shown by the dashed line drawn on Figure 5. This gain is for an antenna 100% efficient, and would be 41.7 dB for a typical parabolic antenna (50% efficient). An example of a typical antenna showing the variation of gain with frequency is depicted in Figure 6, and with antenna diameter in Figure 7. The circle on the curves in Figure 6 and 7 correspond to the previous (Figure 5) example and yields 42 dB of gain for the 6 ft dish at 9 GHz.

[Figure, page 147]

3-1.9

[Figure, page 148]

Figure 6. Gain of a Typical 6 Foot Dish Antenna (With Losses)

[Figure, page 149]

Figure 7. Gain of a Typical Dish at 9 GHz (With Losses)

Example Problem: If the two antennas in the drawing are "welded" together, how much power will be measured at point A? (Line loss $L_1 = L_2 = 0.5$ , and $10\log L_1$ or $L_2 = 3 \text{ dB}$ )

Multiple choice:

b\. 28 dBm c. 4 dBm

d\. 10 dBm

[Figure, page 150]

Answer:

The antennas do not act as they normally would since the antennas are operating in the near field. They act as inefficient coupling devices resulting in some loss of signal. In addition, since there are no active components, you cannot end up with more power than you started with. The correct answer is "e. \< 4 dBm."

10 dBm - 3 dB - small loss - 3 dB = 4 dBm - small loss

If the antennas were separated by 5 ft and were in the far field, the antenna gain could be used with space loss formulas to calculate (at 5 Ghz): 10 dBm - 3 dB + 6 dB - 50 dB (space loss) + 6 dB -3 dB = -34 dBm (a much smaller signal).

### POLARIZATION

Table 1 shows the theoretical ratio of power transmitted between antennas of different polarization. These ratios are seldom fully achieved due to effects such as reflection, refraction, and other wave interactions, so some practical ratios are also included.

Table 1. Polarization Loss for Various Antenna Combinations

|  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|
| Transmit |  | Ratio | of Power | Ratio of Power Received to Maximum Power | d to Max | cimum P | ower |
| Antenna | Receive Antenna | Theor | Theoretical | Practical Horn | I Horn | Practical Spiral | \| Spiral |
| Polarization | Polarization | Ratio | 38 | Ratio | SE . | Ratio | as |
|  |  | ın dB | Katio | in dB | Katio | m dB | Katio |
| Vertical | Vertical | 0 dB | H | • | \* | N/A | N/A |
| Vertical | Slant (45° or 135°) | -3 dB | z | \* |  | N/A | N/A |
| Vertical | Horizontal | \- ~ dB | 0 | -20 dB | 1/100 | N/A | N/A |
| Vertical | Circular (right-hand or left-hand) | -3 dB | z | • | \* | \* | \* |
| Horizontal | Horizontal | 0 dB | \- |  | \* | N/A | N/A |
| Horizontal | Slant (45° or 135°) | -3 dB | z | \* | \* | N/A | N/A |
| Horizontal | Circular (right-hand or left-hand) | -3 dB | z |  | \* | \* | • |
| Circular (right-hand) | Circular (right-hand) | 0 dB | \- | • | \* | • | \* |
| Circular (right-hand) | Circular (left-hand) | \- ~ dB | 0 | -20 dB | 1/100 | -10 dB | 1/10 |
| Circular (right or left) \| Slant (45° or 135°) | Slant (45° or 135°) | -3 dB | z | • | • | \* | • |

\* Approximately the same as theoretical

Note: Switching transmit and receive antenna polarization will give the same results.

electromagnetic wave is defined as the perpendicular to both the direction of travel and the magnetic field vector. The perpendicular to the direction of hat plane. An electromagnetic wave is frequently composed of (or can be components as shown in Figure 1. This orientation of the electric field vector. Recall that the electric field vector is polarization is described by the geometric figure traced by the electric field vector upon a stationary plane propagation, as the wave travels through broken down into) two orthogonal υĘ polarization The

[Figure, page 152]

Figure 1. Polarization Coordinates may be due to the arrangement of power input leads to various points on a flat antenna, or due to an interaction of active elements in an array, or many other reasons. The geometric figure traced by the sum of the electric field vectors over time case the polarization is called linear. In the other extreme, when the two components are of equal magnitude and 90° out of phase, the ellipse will become circular as shown in Figure 3. Thus linear and circular polarization are the two special cases is, in general, an ellipse as shown in Figure 2. Under certain conditions the ellipse may collapse into a straight line, in which of elliptical polarization. Linear polarization may be further classified as being vertical, horizontal, or slant.

Figure 2 depicts plots of the E field vector while varying the relative amplitude and phase angle of its component parts.

[Figure, page 153]

Figure 2. Polarization as a Function of E\<sub\>v\</sub\>/E\<sub\>x\</sub\> and Phase angle

The polarization quality is expressed by the ratio of these two responses. The ratio between the responses must typically be For a linearly polarized antenna, the radiation pattern is taken both for a co-polarized and cross polarized response. great (30 dB or greater) for an application such as cross-polarized jamming. For general applications, the ratio indicates system power loss due to polarization mismatch. For circularly polarized antennas, radiation patterns are usually taken with a rotating linearly polarized reference antenna. The reference antenna rotates many times while taking measurements around the azimuth of the antenna that is being tested. The resulting antenna pattern is the linear polarized gain with a cyclic ripple. The peak-to-peak value is the axial ratio, and represents the polarization quality for a circular polarized antenna. The typical RWR antenna has a maximum 3 dB axial ratio within 45° of boresight.

For any antenna with an aperture area, as the aperture is rotated, the viewed dimension along the axis remains constant, while the other viewed dimension decreases to zero at 90° rotation. The axial ratio of an antenna will get worse as the antenna is rotated off boresight because the field contribution from the axial component will remain fairly constant and the other orthogonal component will decrease with rotation.

[Figure, page 154]

Figure 3. Circular Polarization - E Field

The sense of antenna polarization is defined from a viewer positioned behind an antenna looking in the direction of propagation. The polarization is specified as a transmitting, not receiving antenna regardless of intended use.

We frequently use "hand rules" to describe the sense of polarization. The sense is defined by which hand would be used in order to point that thumb in the direction of propagation and point the fingers of the same hand in the direction of rotation of the E field vector. For example, referring to Figure 4, if your thumb is pointed in the direction of propagation and the rotation is counterclockwise looking in the direction of travel, then you have left hand circular polarization.

Optics people view an aperture from the front and therefore use the opposite reference.

The polarization of a linearly polarized horn antenna can be directly determined by the orientation of the feed probe, which is in the direction of the E-field.

[Figure, page 155]

Figure 4. Left Hand Polarization

In general, a flat surface or sphere will reflect a linearly polarized wave with the same polarization as received. A horizontally polarized wave may get extended range because of water and land surface reflections, but signal cancellation will probably result in "holes" in coverage. Reflections will reverse the sense of circular polarization.

sense (specified if transmitting) is required for maximum signal reception in this situation. Buy two right-hand or two left-If the desired antenna is used for receiving a direct transmission as shown in Figure 5 below, the same polarization hand circularly polarized antennas for this case. When you procure antennas, remember that the polarization is specified as if transmitting, regardless of intended use.

Wave propagation between two identical antennas is analogous to being able to thread a nut from one bolt to an identical opposite facing bolt.

[Figure, page 156]

Figure 5. Same Circular Polarization

In either case, the antennas should be identical,

3-2.6 antennas would be used for maximum signal reception. In this case buy antennas of opposite polarization sense (one If the desired antenna is used for a receiving a wave with a single or odd number of reflections, such as a bistatic radar where separate antennas are used for transmit and receive as shown in Figure 6, then opposite circularly polarized left hand and one right hand).

[Figure, page 157]

NOTE: This figure depicts an example only, all polarizations can be reverse In either case, the antennas should have opposite polarization.

Figure 6. Opposite Circular Polarization they return with the same sense as they were transmitted. In this case (or any even number of reflections) buy antennas In a corner reflector, waves reflect twice before returning to the receiver as shown in Figure 7, consequently of the same polarization sense.

[Figure, page 158]

NOTE: This figure depicts an example only, all polarizations can be reversed. In either case, the antennas should be identical,

Figure 7. Same Circular Polarization With Corner Reflector

An aircraft acts as both a corner reflector and a "normal" reflector so the return has mixed polarization. Most airborne radars use the same antenna for transmitting and receiving in order to receive the corner reflections and help exclude receipt of reflections from rain (single polarization reversal), however in doing so there is about a 9 dB loss from the ideal receiver case. It should be noted that some return from rain may still appear on radars using a single antenna because of multiple reflections off other raindrops causing additional polarization reversals.

### RADIATION PATTERNS

antenna. Antenna radiation patterns are taken at one frequency, one polarization, and one plane cut. The patterns are The radiation pattern is a graphical depiction of the relative field strength transmitted from or received by the usually presented in polar or rectilinear form with a dB strength scale. Patterns are normalized to the maximum graph value, 0 dB, and a directivity is given for the antenna. This means that if the side lobe level from the radiation pattern were down -13 dB, and the directivity of the antenna was 4 dB, then the sidelobe gain would be -9 dB.

characteristic length ratio. See section 3-4. Antennas are designed for a particular frequency. Usually the characteristic Figures 1 to 14 on the pages following depict various antenna types and their associated characteristics. The patterns depicted are those which most closely match the purpose for which the given shape was intended. In other words, the radiation pattern can change dramatically depending upon frequency, and the wavelength to antenna length is a multiple of $\lambda/2$ minus 2-15% depending on specific antenna characteristics.

The gain is assumed to mean directional gain of the antenna compared to an isotropic radiator transmitting to or receiving from all directions.

The half-power (-3 dB) beamwidth is a measure of the directivity of the antenna.

Polarization, which is the direction of the electric (not magnetic) field of an antenna is another important antenna characteristic. This may be a consideration for optimizing reception or jamming.

obtaining an acceptable VSWR (2:1 or less) and minimizing losses in unwanted directions. See Glossary, Pg 10-1.6. A 2:1 VSWR corresponds to a 9.5dB (or 10%) return loss - see The bandwidth is a measure of how much the frequency can be varied while still Section 6-2.

Two methods for computing antenna bandwidth are used:

Narrowband by %, $$ B = \left(\frac{F_U - F_L}{F_C}\right) $$ (100), where $F_C =$ Center frequency

Broadband by ratio, $$ B = \frac{F_U}{F_L} $$

An antenna is considered broadband if $F_U/F_L > 2$ . The table at the right shows the equivalency of the two, however the shaded values are not normally used because of the aforementioned difference in broadband/narrowband.

|       |        |        |        |        |        |        |        |     |     |     |     |     |     |      |
|-------|--------|--------|--------|--------|--------|--------|--------|-----|-----|-----|-----|-----|-----|------|
| Ratio | 1.05:1 | 1.11:1 | 1.22:1 | 1.35:1 | 1.50:1 | 1.67:1 | 1.85:1 | 2:1 | 3:1 | 4:1 | 5:1 | 7:1 | 9:1 | 10.1 |
| %     | 5      | 10     | 8      | 30     | 8      | 50     | 99     | 19  | 180 | 120 | 133 | 251 | 160 | 621  |

The following lists antenna types by page number. The referenced page shows frequency limits, polarizations, etc.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
|  | 3-3.14 | 3-3.6 | 3-3.7 | 3-3.6 | 3-3.17 | 3-3.16 | 3-3.4 | 3-3.8 | 3-3.13 | 3-3.16 | 3-3.17 | 3-3.5 | 3-3.10 | 3-3.16 | 3-3.16 | 3-3.10 | 3-3.9 | 3-3.9 | 3-3.6 | 3-3.5 | 3-3.14 |
|  | log periodic | loop, circular | loop, alfred | loop, square | luneberg lens | microstrip patch | monopole | normal mode helix | parabolic | patch | reflector | rhombic | sinuous, dual polarized | slot, guide fed | slot, cavity backed | spiral, 4 arm conical | spiral, conical | spiral, cavity backed | square loop | vee | yagi |
| Fee of Fee manages | 3-3.10 | 3-3.7 | 3-3.15 | 3-3.15 | 3-3.8 | 3-3.11 |  |  |  |  |  |  | 3-3.15 | 3-3.4 | 3-3.7 | 3-3.10 | 3-3.16 | 3-3.8 | 3-3.8 | 3-3.12 | 3-3.15 |
| and to codic management of the order | 4 arm conical spiral | alford loop | aperture synthesis | array | axial mode helix | biconical w/polarizer | biconical | cavity backed circuit fed slot | cavity backed spiral | circular loop | conical spiral | corner reflector | dipole array, linear | dipole | discone | dual polarized sinuous | guide fed slot | helix, normal mode | helix, axial mode | horn | linear dipole array |

[Figure, page 162]

Figure 1 3-3.4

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
<th>Characteristics</th>
<th>Polarization: Linear<br />
Vertical as shown</th>
<th>Typical Half-Power Beamwidth<br />
60 deg x 60 deg</th>
<th>Typical Gain: 2 to 7 dB</th>
<th>Bandwidth: "Broadband"</th>
<th>Frequency Limit<br />
Lower: 3 MHz<br />
Upper: 500 MHz (practical limits)</th>
<th>Remarks: 24KHz versions are known to exist. Terminations may be used to reduce backlobes.</th>
<th>Polarization: Linear<br />
Vertical as shown</th>
<th>Typical Half-Power Beamwidth<br />
60 deg x 60 deg</th>
<th>Typical Gain: 3 dB</th>
<th>Bandwidth: "Broadband"</th>
<th>Frequency Limit<br />
Lower: 3 MHz<br />
Upper: 500 MHz</th>
<th>Remarks: Termination resistance used to reduce backlobes.</th>
<th></th>
</tr>
<tr>
<th>Radiation Pattern</th>
<th></th>
<th></th>
<th>Elevation &amp; Azimuth:</th>
<th>(</th>
<th></th>
<th></th>
<th colspan="7">Elevation &amp; Azimuth:</th>
</tr>
<tr>
<th>Antenna Type</th>
<th>VEE</th>
<th>Z</th>
<th>•</th>
<th>\</th>
<th>1</th>
<th>×</th>
<th>RHOMBIC</th>
<th>2</th>
<th></th>
<th><u></u></th>
<th></th>
<th>×</th>
<th></th>
</tr>
&#10;</tbody>
</table>

Figure 2

[Figure, page 164]

Figure 3 3-3.6

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Linear Vertical as shown Typical Half-Power Beamwidth: 20-80 deg x 380 deg Typical Gain: 0-4 dB Bandwidth: 100% or 3:1 Frequency Limit: Lower: 30 MHz Upper: 3 GHz | Polarization: Linear Horizontal as shown Typical Half-Power Beamwidth: 80 deg x 360 deg Typical Gain: -1 dB Bandwidth: 67% or 2:1 Frequency Limit: Lower: 100 MHz Upper: 12 GHz |
| Radiation Pattern | Elevation: Z Azimuth: | Elevation: 2 Azimuth: |
| Antenna Type | DISCONE | ALFORD LOOP |

Figure 4 3-3.7

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Circular Left hand as shown Typical Half-Power Beamwidth: 50 deg x 50 deg Typical Gain: 10 dB Bandwidth: 52% or 1.7:1 Frequency Linit Lower: 100 MHz Upper: 3 GHz Remarks: Number of loops \>3 | Polarization: Circular - with an ideal pitch to diameter ratio. Typical Half-Power Beamwidth: 60 deg x 380 deg Typical Gain: 0 dB Bandwidth: 5% or 1.05:1 Frequency Limit Lower: 100 MHz Upper: 3 GHz |
| Radiation Pattern | Elevation & Azimuth | Elevation: Azimuth: X |
| Antenna Type | AXIAL MODE HELIX dia≈ 3√m | NORMAL MODE HELIX Z A X X |

Figure 5

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Circular Left hand as shown Typical Half-Power Beamwidth: 60 deg x 90 deg Typical Gain: 2-4 dB Bandwidth: 160% or 9:1 Frequency Limit: Lower: 500 MHz Upper: 18 GHz | Polarization: Circular Left hand as shown Typical Half-Power Beamwidth: 60 deg x 60 deg Typical Gain: 5-8 dB Bandwidth: 120% or 4:1 Frequency Limit: Lower: 50 MHz Upper: 18 GHz |
| Radiation Pattern | Elevation & Azimuth | Elevation & Azimuth |
| Antenna Type | CAVITY BACKED SPIRAL (Flat Helix) Z A A A X X | CONICAL SPIRAL Z X X |

Figure 6

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Circular Left hand as shown Typical Half-Power Beamwidth: 50 deg x 360 deg Typical Gain: 0 dB Bandwidth: 120% or 4:1 Frequency Limit: Lower: 500 MHz Upper: 18 GHz | Polarization: Dual vertical or horizontal or dual Circular right hand or left hand with hybrid at left hand with hybrid Typical Half-Power Beamwidth: 75 deg x 75 deg Typical Calin: 2 dB Bandwidth: 163% or 10:1 Frequency Limit: Lower: 500 MHz Upper: 18 GHz |
| Radiation Pattern | Elevation: Z Azimuth: | Elevation & Azimuth |
| Antenna Type | 4 ARM CONICAL SPIRAL Z X | DUAL POLARIZED SINUOUS Z X |

Figure 7 3-3.10

[Figure, page 169]

Figure 8 3-3.11

[Figure, page 170]

Figure 9 3-3.12

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Takes polarization of feed Typical Half-Power Beamwidth: 1 to 10 deg Typical Gain: 20 to 30 dB Bandwidth: 33% or 1.4:1 limited mostly by feed Frequency Limit: Lower: 400 MHz Upper: 13+ GHz | Polarization: Takes polarization of feed Typical Half-Power Beamwidth: 1 to 10 deg Typical Gain: 20 to 30 dB Bandwidth: 33% or 1.4:1 Frequency Limit: Lower: 400 MHz Upper: 13+ GHz |
| Radiation Pattern | Elevation & Azimuth | Elevation & Azimuth Azimuth |
| Antenna Type | PARABOLIC (Prime) | PARABOLIC Z Gregorian A |

Figure 10 3-3.13

|  |  |  |
|----|----|----|
| Characteristics | Polarization: Linear Horizontal as shown Typical Half-Power Beamwidth 50 deg X 50 deg Typical Galn: 5 to 15 dB Bandwidth: 5% or 1.05:1 Frequency Limit: Lower: 50 MHz Upper: 2 GHz | Polarization: Linear Typical Half-Power Beamwidth: 60 deg x 80 deg Typical Gain: 6 to 8 dB Bandwidth: 163% or 10:1 Frequency Limit: Lower: 3 MHz Upper: 18 GHz Hemarke: This array may be formed with many shapes including dipoles or toothed arrays. |
| Radiation Pattern | Elevation: | Elevation: |
| Antenna Type | YAGI Z | LOG PERIODIC Z X X |

Figure 11 3-3.14

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| Characteristics | Polarization: Element dependent Vertical as shown Typical Half-Power Beamwidth: Related to gain Typical Gain: Dependent on number of elements Bandwidth: Narrow Frequency Limit: Lower: 10 GHz | All characteristics dependent on elements Remarke: Excellent side-looking, ground mapping where the aircraft is a moving linear element. |  |  |  |  |
| Radiation Pattern | Elevation: Azimuth: X | Elevation & Azimuth |  |  |  |  |
| Antenna Type | LINEAR DIPOLE ARRAY (Corporate Feed) Z X X | APERTURE SYNTHESIS Z X |  |  |  |  |

Figure 12 3-3.15

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| Characteristics | Polarization: Linear, vertical as shown Typical Half-Power Beamwidth: 80 deg x 80 deg Typical Gain: 6 dB Bandwidth: Narrow Frequency Limit: Lower: 50 MHz Upper: 18 GHz Remarks: The feed line is sometimes separated from the radiator by a dialettic & uses capacititive coupling. Large conformal phased arrays can be made this way. | Polarization: Linear, Typical Half-Power Beamwidth Elevation: 45-50° Azimuth: 80° Typical Gain: 0 dB Bandwidth: Narrow Frequency Limit: Lower: 2 GHz Upper: 40 GHz |  |  |  |  |
| Radiation Pattern | Elevation & Azimuth | Bevation: Azimuth: |  |  |  |  |
| Antenna Type | CAVITY BACKED CIRCUIT FED SLOT (and Microstrip Patch) Z X X | GUIDE FED SLOT |  |  |  |  |

Figure 13 3-3.16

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
<th>Characteristics</th>
<th>Polarization:<br />
Feed dependent</th>
<th>Typical Half-Power Beamwidth<br />
40 deg x variable</th>
<th>Typical Gain: 10 dB above feed</th>
<th>Bandwidth: Narrow</th>
<th>Frequency Limit<br />
Lower: 1 GHz<br />
Upper: 40 GHz</th>
<th>Remarks: Typically fed with a dipole or colinear array.</th>
<th>Polarization:<br />
Feed dependent</th>
<th>Typical Half-Power Beamwidth:<br />
System dependent</th>
<th>Typical Gain: System dependent</th>
<th>Bandwidth: Narrow</th>
<th>Frequency Limit<br />
Lower: 1 GHz<br />
Upper: 40 GHz</th>
<th>Remarks: Variable index dielectric sphere.</th>
</tr>
&#10;<tr>
<td>Radiation Pattern</td>
<td colspan="6">Elevation: (Z-Y)<br />
Azimuth: (X-Y)<br />
Dependent upon feed emitter</td>
<td colspan="5">Elevation &amp; Azimuth</td>
<td></td>
</tr>
<tr>
<td>Antenna Type</td>
<td colspan="6">CORNER REFLECTOR</td>
<td colspan="4">LUNEBURG LENS Z X X X</td>
<td>×</td>
<td></td>
</tr>
</tbody>
</table>

Figure 14 3-3.17

### FREQUENCY / PHASE EFFECTS OF ANTENNAS

used. The antenna should be viewed as a matching network that takes the power from a transmission line (50 ohm, for The radiation patterns of the antennas presented in the previous section are for antenna geometries most commonly example), and matches it to the free space "impedance" of 377 ohms. The most critical parameter is the change of VSWR with frequency. The pattern usually does not vary much from acceptable to the start of unacceptable VSWRs (\> 2:1). For a given physical antenna geometric size, the actual radiation pattern varies with frequency.

The antenna pattern depicted in Figure 1 is for the dipole pictured on page 3-3.4. The maximum gain is normalized to the outside of the polar plot and the major divisions correspond to 10 dB change. In this example, the dipole length (in wavelengths) is varied, but the same result can be obtained by changing frequency with a fixed dipole length. From the figure, it can be seen that side lobes start to form at 1.25\lambda and the side lobe actually has more gain than the main beam at 1.5\lambda. Since the radiation pattern changes with frequency, the gain also changes.

Figure 2 depicts phase/array effects, which are yet another method for obtaining varied radiation patterns. In the figure, parallel dipoles are viewed from the end. It can be seen that varying the phase of the two transmissions can cause the direction of the radiation pattern to change. This is the concept behind phased array antennas. Instead of having a system mechanically sweeping the direction of the antenna through space, the phase of radiating components is varied electronically, producing a moving pattern with no moving parts. It can also be seen that increasing the number of elements further increases the directivity of the array. In an array, the pattern does vary considerably with frequency due to element spacing (measured in wavelengths) and the frequency sensitivity of the phase shifting networks.

[Figure, page 178]

[Figure, page 179]

Figure 2. Phase / Array Effects

Two antennas that warrant special consideration are the phased array and the Rotman bootlace type lens. Both of these antennas find wide application in EW, RADAR, and Communications. The phased array will be described first.

### LINEAR PHASED ARRAY

The linear phased array with equal spaced elements is easiest to analyze and forms the basis for most array designs. Figure 3 schematically illustrates a corporate feed linear array with element spacing d. It is the simplest and is still widely used. By controlling the phase and amplitude of excitation to each element, as depicted, we can control the direction and shape of the beam radiated by the array. The produce a broadside beam, $\theta_0 = 0$ , re

[Figure, page 180]

Figure 3. Corporate Fed Phased Array of the beam radiated by the array. The phase excitation, φ(n), controls the beam pointing angle, θ\<sub\>o\</sub\>, in a phased array. To produce a broadside beam, $\theta_0 = 0$ , requires phase excitation, $\phi(n) = 0$ . Other scan angles require an excitation, $\phi(n) = nkd \sin(\theta_0)$ , for the nth element where k is the wave number $(2\pi/\lambda)$ . In this manner a linear phased array can radiate a beam in any scan direction, θ\<sub\>o\</sub\>, provided the element pattern has sufficient beamwidth. The amplitude excitation, A\<sub\>n\</sub\>, can be used to control beam shape and sidelobe levels. Often the amplitude excitation is tapered in a manner similar to that used bandwidth, since the phase shift usually is not obtained through the introduction of additional path length. However, it should be noted that at broadside the corporate feed does have equal path length and would have good bandwidth for this scan angle. for aperture antennas to reduce the sidelobe levels. One of the problems that can arise with a phased array is insufficient

The linear array described above would yield a narrow fan beam with the narrow beamwidth in the plane of the array. To obtain a pencil beam it would be necessary to array several of these line arrays. A problem associated with all electronic scanning is beam distortion with scan angle. Figure 4 illustrates this phenomenon. It results in spread of the beam shape and a consequent reduction in gain known as "scan loss". For an ideal array element, scan loss is equal to the aperture size reduction (projected) in the scan direction which varies as $\cos \theta$ .

When elements are spaced greater than $\lambda/2$ apart, grating lobes are is reached at which a second symmetrical main lobe is developed at the negative is immediately reduced by 3 dB due to the second lobe. Grating lobes are a significant problem in EW applications because the broad frequency bandwidth requirements mean that at the high end of the frequency band, the elements possible when scanning. As the beam is scanned further from broadside, a point scan angle from broadside. This condition is not wanted because antenna gain may be spaced greater than $\lambda/2$ .

[Figure, page 181]

Figure 4. Beam Distortion

There are many other factors to consider with a phased array such as coning, where the beam curves at large scan angles, and mutual coupling between elements that affect match and excitation. They will not be covered in detail here.

Of interest is the gain of the array which is given by:

Array Gain = $$ G_e(\theta) \cdot \sum_{n=1}^{N} A(n) e^{j\phi(n)} e^{jnkd\sin\theta} $$  
Where each element is as described on P 3-4.4.

$G_e(\theta)$ is the element gain which in this case has been taken the same for all elements. Note that if we set A(n) = 1, and $\varphi(n) = 0$ , then at broadside where $\sin(\theta) = 0$ , the gain would be (N $G_e$ ). This represents the maximum gain of the array, which typically will not exceed $n\pi$ , and is a familiar figure.

### ROTMAN BOOTLACE LENS

Another method of feeding an array of elements is to use a lens such as the Rotman (rhymes with rotten) Bootlace type shown in Figure 5. The lens consists of a parallel plate region (nowadays microstrip or stripline construction) and cables of specified length connecting the array of elements to

[Figure, page 182]

Figure 5. Rotman Bootlace Lens port on the right side to its associated wavefront on the left array port side, are equal. This tailoring of the design is the parallel plate region. The geometry of the lens and the cable lengths are designed so that all ray paths traced from a beam accomplished at three focus points (beam ports 1, 4, and 7 in Figure 5). Departure from perfect focus at intermediate beam ports is negligible in most designs.

The Rotman lens provides both true time delay phase shift and amplitude taper in one lens component. The true time delay is one of the distinct advantages of the lens over the phase shifted array since that makes it independent of frequency. To understand how the taper is obtained requires knowledge of the parallel plate region. For a stripline design the unit would consist of a large flat plate-like center conductor sandwiched between two ground planes, and having a shape much like that of the plan view outline shown in Figure 5 with individual tapered launchers (connectors) attached to each beam port and array port. If the antenna is in the receive mode, the energy intercepted on the array port side can be controlled by the angle subtended by the tapered sections of the connector (launcher) much like a larger antenna would intercept a larger portion of energy from free space.

Unlike the phased array with its fine beam steering, the Rotman lens provides only a distinct set of beams. Fine steering is obtained by combining beams either equally or unequally to form intermediate beams. As can be seen in Figure 6, this results in a broader beam with less gain but lower side lobes than the primary beams.

High transmit power can be obtained using a Rotman lens by placing a low power amplifier between each lens output port and its antenna. In this case a separate Rotman lens would have to be used for receiving.

[Figure, page 184]

Figure 6. Primary and Intermediate Beam Formation in Lens Arrays

### ANTENNA NEAR FIELD

As noted in the sections on RF propagation and the radar equation, electromagnetic radiation expands spherically (Figure 1) and the power density at a long range (R) from the transmitting antenna is:

$$ P_D = \frac{P_t G_t}{4\pi R^2} $$

Ξ

When the range is large, the spherical surface of uniform power density appears flat to a receiving antenna which is very small compared to the surface of the sphere. This is why the far field wave front is considered planar and the rays approximately parallel. Also, it is apparent that at some shorter range, the spherical surface no longer appears flat, even to a very small receiving antenna.

The distances where the planer, parallel ray approximation breaks down is known as the near field. The crossover distance between near and far fields (R\<sub\>ff\</sub\>) is taken to be where the phase error is 1/16 of a wavelength, or about 22.5°.

$$ R_{ff} = \frac{2D^2}{\lambda} $$ where $\lambda$ is the wavelength and D is the largest dimension of the transmit antenna.

If the same size antenna is used for multiple frequencies, Rff will increase with increasing frequency. However, if various size antennas are used for different frequencies and each antenna is designed with D as a function of $\lambda$ ( $\lambda/2$ to 100 $\lambda$ ), then R\<sub\>ff\</sub\> will vary from c/2f to 20000c/f. In this case R\<sub\>ff\</sub\> will decrease with increasing frequency. For example: a 10\lambda antenna at 3 GHZ has a D of 100 cm and corresponding R\<sub\>ff\</sub\> of 20 m, while a 10\<sup\>λ\</sup\> antenna at 30 GHz has a D of 10 cm and corresponding Rff of 2 m.

While the above analogy provides an image of the difference between the near and far fields, the relationship must be defined as a characteristic of the transmitting antenna.

distance D along the Z-axis and is boresighted along the Yaxis ( $\phi = 90$ ), then the geometry of point P on the sphere is transmitting antenna placed at the origin of Figure 1 occupies represented in two dimensions by Figure 2. For convenience, the antenna is represented by a series of point sources in an Actual antennas, of course, are not ideal point source radiators but have physical dimensions.

[Figure, page 186]

Figure 1 - Spherical Radiation to point "P" from an ideal point source.

When point P is close to the antenna, as in Figure 2, then the difference in distance of the two rays r and R taken respectively from the center of the antenna and the outer edge of the antenna varies as point P changes.

Derivation of equation \[2\] is given as follows: From Figure 2, the following applies:

$$ r^2 = z^2 + y^2 $$

$\overline{c}$ $\overline{d}$

$$ z = r \cos \theta $$

$$ y = r \sin \theta $$ and

$$ R = \sqrt{y^2 + (z - z')^2} = \sqrt{y^2 + z^2 - 2zz' + (z')^2} $$

$$ R = \sqrt{r^2 + [-2(r \cos \theta)z' + (z')^2]} $$

which puts point P into spherical coordinates.

Equation \[7\] can be expanded by the binomial theorem which for the first three terms, reduces to:

$\overline{\infty}$

$$ R = r - z' \cos \theta + \frac{(z')^2 \sin^2 \theta}{2r} + \dots $$

[Figure, page 187]

Figure 2 - Near Field Geometry of point "P" for a non-ideal radiator with dimension D.

\<u\>6\</u\>

In the parallel ray approximation for far field calculations (Figure 3) the third term of \[8\] is neglected.

The distance where the far field begins (Rff) (or where the near field ends) is the value of r when the error in R due to neglecting the third term of equation \[8\], equals 1/16 of a wavelength.

$R_{rf}$ is usually calculated on boresight, so $\theta = 90^{\circ}$ and the second term of equation \[8\] equals zero (Cos $90^{\circ} = 0$ ), therefore from Figure 3, where D is the antenna dimension, R\<sub\>ff\</sub\> is found by equating the third term of \[8\] to 1/16 wavelength.

$$ \frac{(z')^2 \sin^2 \theta}{2R_g} = \frac{\lambda}{16} $$

Sin $$ \theta = Sin \ 90 = 1 \ and \ z' = D/2 $$ so: $\left(\frac{D}{2}\right)^2$

$$ md \ z' = D/2 $$ so: $\frac{\left(\frac{D}{2}\right)^2}{2R_g} = \frac{1}{2}$

Equation \[9\] is the standard calculation of far field given in all references.

Besides \[9\] some general rules of thumb for far field conditions are: r\>\>D or r\>\>\alpha

If the sphere and point P are a very great distance from the antenna, then the rays are very nearly parallel and this difference is small as in Figure 3.

[Figure, page 189]

Figure 3 - Far Field Parallel Ray Approximation for Calculations.

The power density within the near field varies as a function of the type of aperture illumination and is less than would be calculated by equation \[1\]. Thus, in the antenna near field there is stored energy. (The complex radiation field equations have imaginary terms indicating reactive power.) Figure 4 shows normalized power density for three different illuminations.

Curve A is for reference only and shows how power density would vary if it were calculated using equation \[1\].

Curve B shows power density variations on axis for an antenna aperture with a cosine amplitude distribution. This is typical of a horn antenna in the H-plane.

Curve C shows power density variations on axis for a uniformly illuminated antenna aperture or for a line source. This is typical of a horn antenna in the E-plane.

Curve D shows power density variations on axis for an antenna aperture with a tapered illumination. Generally the edge illumination is approximately -10 dB from the center illumination and is typical of a parabolic dish antenna.

Point E - For radiation safety purposes, a general rule of thumb for tapered illumination is that the maximum safe level of $10 \,\mathrm{mW/cm^2}$ (~200 V/m) is reached in the near field if the level at $R_{ff}$ reaches 0.242 mW/cm\<sup\>2\</sup\> as can be verified by computing the power density at point E in Figure 3. (10 mW/cm\<sup\>2\</sup\> at point E extrapolates to 0.242 mW/cm\<sup\>2\</sup\> \[16 dB lower\] at R=R\<sub\>ff\</sub\>, or Y axis value =1). Figure 1 in Section 3-6 depicts more precise values for radiation hazard exposure.

given antenna is less than that predicted using Curve A. At farther distances, (far field) power densities from all types of Point F - Far Field Point. At distances closer to the source than this point (near field), the power density from any antennas are the same.

[Figure, page 191]

3-5.7

### FOR FAR FIELD MEASUREMENTS:

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>NO v</th>
<th>ONE WAY SIGNAL STRENGTH (S)</th>
<th>(S)</th>
</tr>
<tr>
<th>6 dB<br />
1/4 pwr)</th>
<th>S decreases by 6 dB when the distance doubles</th>
<th><strong>₩</strong> ₩</th>
</tr>
<tr>
<th>6 dB</th>
<th>S increases by 6 dB</th>
<th>| <sub>|</sub> | |</th>
</tr>
<tr>
<th>,</th>
<th>when the distance is half</th>
<th><strong>↓</strong><br />
0.5 R</th>
</tr>
&#10;</tbody>
</table>

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>(S)<br />
2R<br />
+</th>
<th>R<br />
4<br />
0.5 R</th>
</tr>
&#10;<tr>
<td>TWO WAY SIGNAL STRENGTH (S) S decreases by 12 dB when the distance doubles</td>
<td>S increases by 12 dB when the distance is half</td>
</tr>
<tr>
<td>TY S TY 12 dB (1/16 pwr)</td>
<td>12 dB<br />
(16x pwr)</td>
</tr>
</tbody>
</table>

the near field region, since at distances less than R\<sub\>ff\</sub\> the power density increases less than 6 dB when the range is halved. In When free space measurements are performed at a known distance from a source, it is often necessary to know if the measurements are being performed in the far field. As can be seen from Curve A on Figure 4, if the distance is halved (going from 1.0 to 0.5 on the Y axis), the power density will increase by 6 dB (going from 0 to 6 dB on the X axis). Each reduction in range by ½ results in further 6 dB increases. As previously mentioned, Curve A is drawn for reference only in the far field, all curves converge and Equation \[1\] applies.

the measurement at twice the distance. The power should decrease by exactly 6 dB. A common error is to use 3 dB (the half would look for a 6 dB increase, however the conclusion is not as sure, because the first measurement could have been made When a measurement is made in free space, a good check to ensure that is was performed in the far field is to repeat power point) for comparison. Conversely, the power measurement can be repeated at half the distance, in which case you in the far field, and the second could have been made in the near field.

### RADIATION HAZARDS

Radiation Hazard (RADHAZ) describes the hazards of electromagnetic radiation to fuels, electronic hardware, ordnance, and personnel. In the military these hazards are segregated as follows:

- 1\) Hazards of Electromagnetic Radiation to Personnel (HERP)
- 2\) Hazards of Electromagnetic Radiation to Ordnance (HERO)
- 3\) Hazards of Electromagnetic Radiation to Fuel (HERF)

average power density (mW/cm²) - note the overlapping frequencies. Since figure 1 depicts power density as the limits, work such as MIL-STD-461 use limits based on the electric (E) field strength in volts/meter. Remember that $P = E^2/R$ , in Amps/meter) = I/m where I = E/R. Don't forget that RMS = 0.707 Peak. With the units of $P_D$ in $mW/cm^2$ , E in V/m, and H in A/m, then $P_D$ ( $mW/cm^2$ ) = $E^2/3770 = 37.7$ H\<sup\>2\</sup\>. It should thus be noted that a 100 times increase in power The current industrial specifications for RADHAZ are contained in ANSI/IEEE C95.1-1992 which was used as a reference to create the combined Navy regulation NAVSEA OP3565 / NAVAIR 16-1-529. Volume I contains HERP although all values have been converted to average power density. OP 3565 specifies HERO RADHAZ levels at frequencies below 1 GHz in peak value of electric field strength (V/m), while levels above 200 MHz are specified in you must convert the average values to peak field strength for use at lower frequencies. Also many applications of EMC and from page 4-2.13, we note that R=377\Q for free space. It can also be shown that the magnetic field strength (H field and HERF limits - its current version is REV 5. Volume II (REV 6) covers HERO. These limits are shown in figure 1 (mW/cm\<sup\>2\</sup\>) is only a 10 times increase in V/m.

The potential dangers to ordnance and fuels are obvious because there could be an explosive "chain reaction" by exploding; consequently, these limits are generally lower than personnel limits. There are three HERO categories.

Other ordnance may be HERO unsafe along with specific frequency restrictions for each piece of ordnance. For example, all missiles of one variety are susceptible (HERO 1 limits), while until proven "safe" or "susceptible." The HERO limit 1 is for HERO susceptible HERO safe ordnance requires no RF radiation precautions. A list of which specific ordnance (by NALC) falls into each category can be found in OP 3565 another missile has both susceptible and This usually occurs during the also applies to new/untested ordnance ordnance fully assembled undergoing normal handling and loading operations. HERO limit 2 is for HERO "unsafe" or "unreliable" explosive devices with exposed wires arranged in optimum (most susceptible) receiving orientation. safe variants (with no RADHAZ limits) assembly/disassembly of ordnance, but (HERO 2 limits)

[Figure, page 194]

Figure 1. Radiation Hazards to Personnel and Ordnance

The danger of HERP occurs because the body absorbs radiation and significant internal heating may occur without the individuals knowledge because the body does not have internal sensation of heat, and tissue damage may occur before the excess heat can be dissipated. As shown in figure 1, the current "restricted" limit_is for individuals more than 55" tall because they have more body mass. In other words, all people may be exposed to the lower limit, but only persons taller than 55" may be exposed to the higher limit of 10 mW/cm\<sup\>2\</sup\>.

NAVSEA OP 3565 will be updated in the future to be compatible with DoD INST 6055.11 dated Feb 21, 1995 which supersedes it. The personnel radiation levels in figures 2 and 3 were taken from the new release of DoD INST 6055.11.

Unlike the existing "restricted limit" of NAVSEA OP 3565 discussed above, in the revised DoD instruction for personnel radiation hazards, a different approach to exposure was taken.

[Figure, page 195]

Figure 2. Lower Frequency HERP from DoD INST 6055.11

Two maximum hazard limits are defined;

1\) Controlled Environments the potential danger of RF exposure concurrently with exposure due to incidental transient passage where personnel are aware of which may occur through an area, and; employment, or

2\) Uncontrolled Environments where there is no expectation that higher levels should be encountered, such as living A lower maximum level quarters.

These Personnel Exposure Limits (PELs) are based on a safety factor of ten imes the Specific Absorption

WARKYGE LOWER DENSITY 1000 6 10 mW/cm\<sup\>2\</sup\> 100000 Derived from H-Field limits in figure 2, below 100 MHz 10000 0.2 mW/cm² 1000 mW/cm 8 FREQUENCY - MHz ----- Uncontrolled Environmet Controlled Environment 100 MITz are not technically correct NOTE: Power density values below in figure 2, below 100 MHz Derived from E-Field limits for use in near field conditions. Use B- or H-Field values instead \<u\>-\</u\> 0.0 0.001 10 100 6

Figure 3. Radiation Hazards to Personnel from DoD INST 6055.11

Rate (SAR) which might cause bodily harm. The term PEL is equivalent to the terms "Maximum Permissible Exposure (MPE)" and "Radio Frequency Protection Guides (RFPG)" in other publications.

3-6.4

There are several exceptions to the maximum limits in figures 2 and 3 (in some cases higher levels are permitted):

- High Power Microwave (HPM) system exposure in a controlled environment, which has a single pulse or multiple pulses lasting less than 10 seconds, has a higher peak E-Field limit of 200 kV/m.
- EMP Simulation Systems in a controlled environment for personnel who are exposed to broad-band (0.1 MHz to 300 GHz) RF are limited to a higher peak E-Field of 100 kV/m.
- The given limits are also increased for pulsed RF fields. In this case the peak power density per pulse for pulse durations \< 100 msec and no more than 5 pulses in the period is increased to: PEL\<sub\>Pulse\</sub\> = PEL x $T_{AVG}$ / 5 x Pulse Width, and the peak E-field is increased to 100 kV/m. If there are more than 5 pulses or they are greater then 100 msec, a time averaged P\<sub\>D\</sub\> should not exceed that shown in figure 3.
  - A rotating or scanning beam likewise reduces the hazard, so although an on-axis hazard might exist, there may be none with a moving beam. The power density may be approximated with:
    - PD\<sub\>scan\</sub\> = PD\<sub\>fixed\</sub\> (2 x Beam Width / scan angle)

• Many other special limitations also apply, such as higher limits for partial body exposure, so if in doubt, read the DoD Inst 6055.11 in detail. Field measurements may be measured in accordance with IEEE C95.3-1991.

The PELs listed in figures 2 and 3 were selected for an average RF exposure time at various frequencies. In a controlled environment, this averaging time was selected as 6 minutes for 0.003 to 15,000 MHz. If the exposure time is less than 6 minutes, then the level may be increased accordingly. Similar time weighted averages apply to uncontrolled environments, but it varies enough with frequency such that DoD INST 6055.11 should be consulted.

NAVSEA OP 3565 contains a list of Navy avionics which transmit RF as well as radars along with their respective hazard patterns. Special training is required for individuals who work in areas which emit RF levels which exceed the uncontrolled levels. Warning signs are also required in areas which exceed either the controlled or uncontrolled limits.

Although E-Field, H-Field, and power density can be mathematically converted in a far-field plane wave environment, the relations provided earlier do not apply in the near field, consequently the E- or H-field strength must be frequency HERO limits are listed as peak E-field values, whereas lower RF limits in DoD INST 6055.11 on HERP are in average (RMS) E-field values. Upper frequency restrictions are based on average (RMS) values of power density in measured independently below 100 MHz. It should be noted that the specifications in NAVSEA OP 3565 for lower both regulations except for certain circumstances.

HERF precautions are of more general concern to fuel truck operators. However, some general guidelines include:

- Do not energize a transmitter (radar/comm) on an aircraft or motor vehicle being fueled or on an adjacent aircraft or vehicle,
- Do not make or break any electrical, ground wire, or tie down connector while fueling.
- Radars capable of illuminating fueling areas with a peak power density of 5 W/cm² should be shut off.
- For shore stations, antennas radiating 250 watts or less should be installed at least 50 ft from fueling areas (at sea 500 watts is the relaxed requirement).
- For antennas which radiate more than 250 watts, the power density at 50 ft from the fueling operation should not be greater than the equivalent power density of a 250 watt transmitter located at 50 ft.

### RADAR EQUATIONS

<table style="width:100%;">
<colgroup>
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
<col style="width: 6%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>4 .</th>
<th>4</th>
<th>4</th>
<th>4</th>
<th>4</th>
<th>4</th>
<th></th>
<th>Constant Power [Saturated] Jamming</th>
<th>4.</th>
<th>4</th>
<th></th>
<th>Constant Gain [Linear] Jamming</th>
<th>4</th>
<th>4</th>
</tr>
<tr>
<th></th>
<th>•</th>
<th>•</th>
<th>•</th>
<th>•</th>
<th>•</th>
<th>•</th>
<th></th>
<th>•</th>
<th>•</th>
<th>:</th>
<th></th>
<th>`.</th>
<th>`.</th>
<th>`.</th>
</tr>
&#10;<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td></td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td></td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td></td>
<td>•</td>
<td></td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>٠</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>٠</td>
<td>٠</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>•</td>
<td>•</td>
<td></td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td></td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>·</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>٠</td>
<td>٠</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>•</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>-</td>
<td>•</td>
<td>•</td>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>п</td>
<td>•</td>
<td>•</td>
<td>•</td>
<td></td>
<td>굨</td>
<td>•</td>
<td>•</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>.2</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td></td>
<td>. <u>घ</u></td>
<td>:</td>
<td>:</td>
<td></td>
<td></td>
<td></td>
<td>•</td>
</tr>
<tr>
<td></td>
<td></td>
<td>•</td>
<td>a</td>
<td>_</td>
<td>•</td>
<td>•</td>
<td></td>
<td>표</td>
<td>•</td>
<td>•</td>
<td></td>
<td>엺</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>80</td>
<td>⊙</td>
<td>•</td>
<td>•</td>
<td></td>
<td>ਸ਼</td>
<td>:</td>
<td>:</td>
<td></td>
<td>-=</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>ĕ</td>
<td>Έ.</td>
<td></td>
<td>_</td>
<td></td>
<td>_</td>
<td>•</td>
<td>•</td>
<td></td>
<td>8</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>ĭ</td>
<td>St</td>
<td>5</td>
<td><u>ত</u></td>
<td></td>
<td>ਚੁ</td>
<td>•</td>
<td>•</td>
<td></td>
<td>멾</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>Ŋ</td>
<td>:</td>
<td>щ</td>
<td>õ</td>
<td>Ξ.</td>
<td>듏</td>
<td></td>
<td>ੜ</td>
<td>8</td>
<td>:</td>
<td></td>
<td>ij</td>
<td></td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>.E</td>
<td></td>
<td>Ι,</td>
<td>5</td>
<td>Ħ</td>
<td>St</td>
<td>÷</td>
<td>ra</td>
<td>g</td>
<td>•</td>
<td>ċ</td>
<td>Ŧ</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>5</td>
<td>•</td>
<td>24</td>
<td>Ĭ</td>
<td>2</td>
<td><u></u></td>
<td>Ĕ</td>
<td>Ξ</td>
<td>2</td>
<td>:</td>
<td>·Ĕ</td>
<td>8</td>
<td>•</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Ã</td>
<td>:</td>
<td>_</td>
<td>$\overline{}$</td>
<td>щ.</td>
<td>$\overline{}$</td>
<td>g</td>
<td>Š</td>
<td>T</td>
<td>•</td>
<td>ఇ</td>
<td>Ē.</td>
<td>3</td>
<td>Ζ</td>
</tr>
<tr>
<td></td>
<td></td>
<td>•</td>
<td>뎦</td>
<td>Ħ</td>
<td>ਙ</td>
<td>덛</td>
<td>124</td>
<td>ئٽ</td>
<td>હ</td>
<td>:</td>
<td>=</td>
<td>μ,</td>
<td>び</td>
<td>ℵ</td>
</tr>
<tr>
<td></td>
<td>ş</td>
<td>:</td>
<td>.8</td>
<td>.∺</td>
<td>껉</td>
<td>·Ħ</td>
<td>S</td>
<td>급</td>
<td>5</td>
<td></td>
<td>S</td>
<td>$\overline{}$</td>
<td>Ž</td>
<td><strong>a</strong></td>
</tr>
<tr>
<td></td>
<td>6</td>
<td>•</td>
<td>ਛ</td>
<td>ī</td>
<td>~~</td>
<td>12</td>
<td>≤</td>
<td>₹</td>
<td>SS</td>
<td>•</td>
<td>≽</td>
<td>٠Ħ</td>
<td>⊆</td>
<td>2</td>
</tr>
<tr>
<td></td>
<td>Ы</td>
<td>•</td>
<td>ਛ</td>
<td>ಕ</td>
<td></td>
<td>ੁਨ੍</td>
<td></td>
<td>ည</td>
<td>2</td>
<td>:</td>
<td>ب</td>
<td>Ö</td>
<td>8</td>
<td>ℍ</td>
</tr>
<tr>
<td>Ď</td>
<td>헐</td>
<td></td>
<td>闰</td>
<td>Щ</td>
<td>'a</td>
<td>Ш</td>
<td>ਫ਼</td>
<td>Ξ</td>
<td>∘</td>
<td>50</td>
<td>ਾਕੂ</td>
<td><u>_</u></td>
<td>Ξ</td>
<td>7</td>
</tr>
<tr>
<td>ζ.</td>
<td>펾</td>
<td></td>
<td>ㅂ</td>
<td>Ħ</td>
<td>1</td>
<td>Ħ</td>
<td>禺</td>
<td>9</td>
<td>\</td>
<td>Œ.</td>
<td>돲</td>
<td>됬</td>
<td>မ</td>
<td>H</td>
</tr>
<tr>
<td>)</td>
<td>&gt;</td>
<td>&gt;</td>
<td>-8</td>
<td>ਚੌ</td>
<td>ġ</td>
<td>ਚੁੱ</td>
<td>:3</td>
<td>3</td>
<td>न्</td>
<td>E</td>
<td>:5</td>
<td>St</td>
<td>S</td>
<td>ᆸ</td>
</tr>
<tr>
<td>9</td>
<td>ξ÷</td>
<td><u>S</u> :</td>
<td>్లా</td>
<td>౭</td>
<td>3</td>
<td>~</td>
<td>~</td>
<td>ğ</td>
<td>_≌</td>
<td>8</td>
<td>6</td>
<td>Ħ</td>
<td>SS</td>
<td>2</td>
</tr>
<tr>
<td>2</td>
<td>ğ</td>
<td>댔</td>
<td>124</td>
<td>H</td>
<td>_</td>
<td>_</td>
<td>₹</td>
<td>ಗ</td>
<td>ō</td>
<td><u>_</u></td>
<td>7</td>
<td>$\ddot{c}$</td>
<td>2</td>
<td>_</td>
</tr>
<tr>
<td>ς</td>
<td>뀰</td>
<td>ŏ</td>
<td>a<br />
S</td>
<td><strong>8</strong></td>
<td><strong>.</strong> 53</td>
<td>୍ଟ</td>
<td>_ <del>2</del> 6</td>
<td>_</td>
<td>禹</td>
<td>``</td>
<td><u></u></td>
<td></td>
<td>Ü</td>
<td>등</td>
</tr>
<tr>
<td>۲.</td>
<td>1</td>
<td>Ξ</td>
<td>⋛</td>
<td>⋧</td>
<td>8</td>
<td>⋧</td>
<td>٠Ħ</td>
<td></td>
<td>H</td>
<td>ö</td>
<td>- 🗏</td>
<td></td>
<td>=</td>
<td>·ള</td>
</tr>
<tr>
<td>Į</td>
<td>P</td>
<td>હ</td>
<td>7</td>
<td>7</td>
<td>듄</td>
<td>ď</td>
<td>Ħ</td>
<td></td>
<td>Ė</td>
<td>ĕ</td>
<td>- 8</td>
<td></td>
<td>무</td>
<td>.≌</td>
</tr>
<tr>
<td>4</td>
<td>Field Intensity and Power Density</td>
<td>Power Density 4</td>
<td>One-Way Radar Equation / RF Propagation</td>
<td>Two-Way Radar Equation (Monostatic)</td>
<td>Alternate Two-Way Radar Equation</td>
<td>Two-Way Radar Equation (Bistatic)</td>
<td>Jamming to Signal (J/S) Ratio -</td>
<td></td>
<td>Burn-Through / Crossover Range</td>
<td>Support Jamming</td>
<td>Jamming to Signal (J/S) Ratio -</td>
<td></td>
<td>Radar Cross Section (RCS)</td>
<td>Emission Control (EMCON)+</td>
</tr>
<tr>
<td>2</td>
<td>窋</td>
<td>Ā</td>
<td>0</td>
<td>H</td>
<td>⋖</td>
<td></td>
<td>ï</td>
<td></td>
<td>М</td>
<td>S</td>
<td>Ę,</td>
<td></td>
<td>×</td>
<td>щ</td>
</tr>
<tr>
<td>7</td>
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
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>3</td>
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
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>KADAR EQUALIONS</td>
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
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>2</td>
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
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>-</td>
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
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### RADAR EQUATIONS Field Intensity and Po-

### FIELD INTENSITY and POWER DENSITY

instead of the signal strength received by an antenna. Field intensity or power density calculations are necessary when estimating electromagnetic interference (EMI) effects, when determining potential radiation hazards (personnel safety), or Sometimes it is necessary to know the actual field intensity or power density at a given distance from a transmitter in determining or verifying specifications.

Field intensity (field strength) is a general term that usually means the magnitude of the electric field vector, commonly expressed in volts per meter. At frequencies above 100 MHZ, and particularly above one GHz, power density (P\<sub\>D\</sub\>) terminology is more often used than field strength.

reframmonogy is more often used than field intensity are related by equation \[1\]: $$ P_D = \frac{E^2}{Z_0} = \frac{E^2}{120\pi} = \frac{E^2}{377} $$

where P\<sub\>D\</sub\> is in W/m\<sup\>2\</sup\>, E is the RMS value of the field in volts/meter and 377 ohms is the characteristic impedance of free When the units of P\<sub\>D\</sub\> are in mW/cm\<sup\>2\</sup\>, then P\<sub\>D\</sub\> (mW/cm\<sup\>2\</sup\>) = E\<sup\>2\</sup\>/3770.

Table 1. It should be noted that to convert $dBm/m^2$ to $dB\mu V/m$ add 115.76 dB. Sample calculations for both field intensity and power density in the far field of a transmitting antenna are in Section 4-2 and on page 4-8.4. Refer to chapter 3 on Conversions between field strength and power density when the impedance is 377 ohms, can be obtained from antennas for the definitions of near field and far field.

Note that the "/" term before m, m\<sup\>2\</sup\>, and cm\<sup\>2\</sup\> in Table 1 mean "per", i.e. dBm per m\<sup\>2\</sup\>, not to be confused with the division sign which is valid for the Table 1 equation $P = E^2/Z_0$ . Remember that in order to obtain dBm from dBm/m\<sup\>2\</sup\> given a certain area, you must add the logarithm of the area, not multiply. The values in the table are rounded to the nearest dBW, dBm, etc. per $m^2$ so the results are less precise than a typical handheld calculator and may be up to % dB off.

Table 1. Conversion Table - Field Intensity and Power Density $P_D = E^2/Z_0$ (Related by free space impedance = 377 ohms)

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
<th>CVolts/m)</th>
<th>20 log 10 <sup>6</sup> (E)<br />
(dBuV/m)</th>
<th>P <sub>D</sub> (watts/m²)</th>
<th>10 Log P <sub>D</sub><br />
(dBVV/m²)</th>
<th>Watts/cm <sup>2</sup></th>
<th>dBW/cm²</th>
<th>mW/cm <sup>2</sup></th>
<th>dBm/cm²</th>
<th>dBm/m²</th>
</tr>
&#10;<tr>
<td>7.000</td>
<td>197</td>
<td>130,000</td>
<td>+51</td>
<td>13</td>
<td>+11</td>
<td>13,000</td>
<td>+41</td>
<td>+81</td>
</tr>
<tr>
<td>2,000</td>
<td><u>4</u></td>
<td>006,39</td>
<td>+48</td>
<td>9.9</td>
<td>စ္</td>
<td>6,630</td>
<td><del>4</del> 38</td>
<td>+78</td>
</tr>
<tr>
<td>3,000</td>
<td>95</td>
<td>23,900</td>
<td><del>1</del></td>
<td>2.4</td>
<td>‡</td>
<td>2,390</td>
<td>$</td>
<td>+7+</td>
</tr>
<tr>
<td>4,000</td>
<td>186</td>
<td>10,600</td>
<td>440</td>
<td>7-</td>
<td>0</td>
<td>090,1</td>
<td>œ+</td>
<td>+70</td>
</tr>
<tr>
<td>1,000</td>
<td>180</td>
<td>2,650</td>
<td>+34</td>
<td>.27</td>
<td>φ</td>
<td>265</td>
<td>+24</td>
<td><strong>+64</strong></td>
</tr>
<tr>
<td>200</td>
<td>177</td>
<td>1,300</td>
<td>+31</td>
<td>.13</td>
<td>φ</td>
<td>130</td>
<td>+21</td>
<td>+61</td>
</tr>
<tr>
<td>8</td>
<td>174</td>
<td>83</td>
<td>+28</td>
<td>986.</td>
<td>-12</td>
<td>8</td>
<td><del>1</del> 18</td>
<td>÷58</td>
</tr>
<tr>
<td>8</td>
<td>170</td>
<td>239</td>
<td>+24</td>
<td>.02</td>
<td>-16</td>
<td><strong>7</strong></td>
<td>+1+<br />
41</td>
<td>$</td>
</tr>
<tr>
<td>88</td>
<td>166</td>
<td>106</td>
<td>420</td>
<td><u>.</u></td>
<td>Ŗ</td>
<td>7</td>
<td>÷</td>
<td>φ<br />
•</td>
</tr>
<tr>
<td>5</td>
<td>160</td>
<td>27</td>
<td>+14</td>
<td>.0027</td>
<td>-26</td>
<td>2.7</td>
<td>+4</td>
<td><del>1</del></td>
</tr>
<tr>
<td>2</td>
<td>157</td>
<td>13</td>
<td>+11</td>
<td>1.3x10 <sup>-3</sup></td>
<td>-29</td>
<td>1.3</td>
<td>Ŧ</td>
<td>+41</td>
</tr>
<tr>
<td>ន</td>
<td><u>7</u></td>
<td>9.9</td>
<td>8+</td>
<td>6.6x10-4</td>
<td>32</td>
<td>88.</td>
<td>7</td>
<td><del>2</del> 98</td>
</tr>
<tr>
<td>ස</td>
<td>150</td>
<td>2.4</td>
<td>4</td>
<td>2.4x10 <sup>-4</sup></td>
<td>Ŗ</td>
<td><strong>7</strong></td>
<td>φ</td>
<td>$</td>
</tr>
<tr>
<td>ଷ</td>
<td>146</td>
<td>1:</td>
<td>우</td>
<td>1.1×10-4</td>
<td>8</td>
<td>Ξ.</td>
<td>9</td>
<td>ද</td>
</tr>
<tr>
<td>9</td>
<td>4</td>
<td>.27</td>
<td>မှ</td>
<td>2.7x10 <sup>-5</sup></td>
<td>-46</td>
<td>.027</td>
<td>-16</td>
<td>+24</td>
</tr>
<tr>
<td>7</td>
<td>137</td>
<td>13</td>
<td>o,</td>
<td>1.3x10 <sup>-5</sup></td>
<td>9</td>
<td>.013</td>
<td>-19</td>
<td>+21</td>
</tr>
<tr>
<td>· ഹ</td>
<td><u>$</u></td>
<td>990</td>
<td>-12</td>
<td>6.6x10 <sup>-6</sup></td>
<td>-25</td>
<td>66x10-4</td>
<td>ģ</td>
<td>+18</td>
</tr>
<tr>
<td>ო</td>
<td>130</td>
<td>.024</td>
<td>-16</td>
<td>2.4x10 <sup>-6</sup></td>
<td>Ŕ</td>
<td>24×10-4</td>
<td>8,</td>
<td><del>+</del> + 4 + 4 + 4 + 4 + 4 + 4 + 4 + 4 + 4 +</td>
</tr>
<tr>
<td>8</td>
<td>126</td>
<td>.9</td>
<td>Ŗ</td>
<td>1.1x10 <sup>-6</sup></td>
<td>&amp;</td>
<td>11×10-</td>
<td>ନ୍</td>
<td>19</td>
</tr>
<tr>
<td>_</td>
<td>120</td>
<td>.0027</td>
<td>-26</td>
<td>2.7x10 <sup>-7</sup></td>
<td>99-</td>
<td>2.7x10</td>
<td>96-</td>
<td>4</td>
</tr>
<tr>
<td>0.7</td>
<td>117</td>
<td>1.3x10 <sup>-3</sup></td>
<td>-29</td>
<td>1.3x10 <sup>-7</sup></td>
<td>æ</td>
<td>1.3x10-4</td>
<td>၉</td>
<td>Ŧ</td>
</tr>
<tr>
<td>0.5</td>
<td>114</td>
<td>6.6x10*</td>
<td>-32</td>
<td>6.6x10 <sup>-8</sup></td>
<td>-72</td>
<td>66x10-4</td>
<td>4</td>
<td>?</td>
</tr>
<tr>
<td>0.3</td>
<td>110</td>
<td>2.4x10 <sup>-4</sup></td>
<td>99</td>
<td>2.4x10 <sup>-8</sup></td>
<td>9/-</td>
<td>24x10-4</td>
<td>4</td>
<td>φ</td>
</tr>
<tr>
<td>0.2</td>
<td>106</td>
<td>1.1x10.4</td>
<td>4</td>
<td>1.1×10-8</td>
<td>8</td>
<td>11×10-4</td>
<td>ξĢ</td>
<td>9-</td>
</tr>
<tr>
<td>0.1</td>
<td>100</td>
<td>2.7x10 <sup>-5</sup></td>
<td>9</td>
<td>2.7x10-3</td>
<td>8</td>
<td>2.7x10°</td>
<td><u>ب</u></td>
<td>-19</td>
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
<th></th>
<th></th>
<th>1</th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td><strong>ទំ</strong> ឋង់ង់ង់</td>
<td>&amp; <del>4</del> &amp; &amp; &amp;</td>
<td>55<br />
252<br />
86<br />
70<br />
77</td>
<td>-79<br />
-82<br />
-86<br />
-90<br />
-96</td>
<td>86<br />
102<br />
110<br />
110<br />
110</td>
</tr>
<tr>
<td>$$$$$<br />
$4<br />
$4</td>
<td>-79<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84<br />
-84</td>
<td>-99<br />
-102<br />
-106<br />
-110</td>
<td>-119<br />
-122<br />
-130<br />
-136</td>
<td>-139<br />
-146<br />
-150<br />
-156</td>
</tr>
<tr>
<td>1.3x10 <sup>6</sup><br />
66x10 <sup>8</sup><br />
24x10 <sup>8</sup><br />
11x10 <sup>8</sup><br />
2.7x10 <sup>8</sup></td>
<td>1.3x10 <sup>-8</sup> 66x10 <sup>-10</sup> 24x10 <sup>-10</sup> 11x10 <sup>-10</sup></td>
<td>1.3x10 <sup>-10</sup> 66x10 <sup>-12</sup> 24x10 <sup>-12</sup> 11x10 <sup>-12</sup> 2.7x10 <sup>-12</sup></td>
<td>1.3x10 <sup>-12</sup><br />
66x10 <sup>-14</sup><br />
24x10 <sup>-14</sup><br />
11x10 <sup>-14</sup><br />
2.7x10 <sup>-14</sup></td>
<td>1.3x10 <sup>-14</sup> 66x10 <sup>-16</sup> 24x10 <sup>-16</sup> 11x10 <sup>-16</sup> 2.7x10 <sup>-16</sup></td>
</tr>
<tr>
<td>8 9 9 5<br />
96 -<br />
16 9 9 9 9 8</td>
<td>144<br />
144<br />
120<br />
120<br />
120</td>
<td>1.29<br />
1.32<br />
1.40<br />
1.46</td>
<td>-149<br />
-152<br />
-156<br />
-160</td>
<td>-169<br />
-172<br />
-176<br />
-180<br />
-186</td>
</tr>
<tr>
<td>1.3x10 <sup>-9</sup> 6.6x10 <sup>-10</sup> 2.4x10 <sup>-10</sup> 1.1x10 <sup>-10</sup> 2.7x10 <sup>-11</sup></td>
<td>1.3x10 <sup>-11</sup><br />
6.6x10 <sup>-12</sup><br />
2.4x10 <sup>-12</sup><br />
1.1x10 <sup>-12</sup><br />
2.7x10 <sup>-13</sup></td>
<td>1.3x10 <sup>-13</sup><br />
6.6x10 <sup>-14</sup><br />
2.4x10 <sup>-14</sup><br />
1.1x10 <sup>-14</sup><br />
2.7x10 <sup>-15</sup></td>
<td>1.3x10 <sup>-15</sup> 6.6x10 <sup>-16</sup> 2.4x10 <sup>-16</sup> 1.1x10 <sup>-16</sup> 2.7x10 <sup>-17</sup></td>
<td>1.3x10 <sup>-17</sup> 6.6x10 <sup>-18</sup> 2.4x10 <sup>-18</sup> 1.1x10 <sup>-18</sup> 2.7x10 <sup>-19</sup></td>
</tr>
<tr>
<td><strong>4</strong> 2488</td>
<td>-69<br />
-7-<br />
-76<br />
-80<br />
-86</td>
<td>-89<br />
-92<br />
-96<br />
-100<br />
-106</td>
<td>-109<br />
-112<br />
-116<br />
-120<br />
-126</td>
<td>-128<br />
-132<br />
-140<br />
-146</td>
</tr>
<tr>
<td>1.3x10 <sup>-5</sup><br />
6.6x10 <sup>-6</sup><br />
2.4x10 <sup>-6</sup><br />
1.1x10 <sup>-6</sup><br />
2.7x10 <sup>-7</sup></td>
<td>1.3x10 <sup>-7</sup><br />
6.6x10 <sup>-8</sup><br />
2.4x10 <sup>-8</sup><br />
1.1x10 <sup>-8</sup><br />
2.7x10 <sup>-9</sup></td>
<td>1.3x10 <sup>-9</sup> 6.6x10 <sup>-10</sup> 2.4x10 <sup>-10</sup> 1.1x10 <sup>-10</sup> 2.7x10 <sup>-11</sup></td>
<td>1.3x10 <sup>-11</sup><br />
6.6x10 <sup>-12</sup><br />
2.4x10 <sup>-12</sup><br />
1.1x10 <sup>-12</sup><br />
2.7x10 <sup>-13</sup></td>
<td>1.3x10 <sup>-13</sup><br />
6.6x10 <sup>-14</sup><br />
2.4x10 <sup>-14</sup><br />
1.1x10 <sup>-14</sup><br />
2.7x10 <sup>-15</sup></td>
</tr>
<tr>
<td>8888</td>
<td>7.4.7.88<br />
8.00<br />
8.00<br />
8.00<br />
8.00<br />
8.00<br />
8.00<br />
8.00</td>
<td>72,72,84,4</td>
<td>88884</td>
<td><strong>7</strong> 40°0</td>
</tr>
<tr>
<td>0x10 <sup>-3</sup><br />
0x10 <sup>-3</sup><br />
0x10 <sup>-3</sup><br />
0x10 <sup>-3</sup></td>
<td>X103<br />
X103<br />
X103<br />
X103</td>
<td>×104<br />
×104<br />
×104<br />
×104</td>
<td>x10-5<br />
x10-5<br />
x10-5<br />
x10-5</td>
<td>7x10-6<br />
5x10-6<br />
3x10-6<br />
2x10-6<br />
1x10-6</td>
</tr>
</tbody>
</table>

Table 1. (Continued) - Conversion Table - Field Intensity and Power Density

NOTE: Numbers in table rounded off

### VOLTAGE MEASUREMENTS

Coaxial cabling typically has input impedances of 50, 75, and 930, (±2) with 500 being the most common. Other types of cabling include the following: TV cable is 75Q (coaxial) or 300Q (twin-lead), audio public address (PA) is 600Q, audio speakers are 3.2(4), 8, or 160.

In the 50Ω case, power and voltage are related by:

$$ = \frac{E^2}{7} = \frac{E^2}{\epsilon_0} = 50I^2 $$ \[2\]

from Table 2. The $dB\mu A$ current values are given because frequently a current probe is used during laboratory tests to Conversions between measured power, voltage, and current where the typical impedance is 50 ohms can be obtained determine the powerline input current to the system.

### MATCHING CABLING IMPEDANCE

In performing measurements, we must take into account an impedance mismatch between measurement devices (typically 50 ohms) and free space (377 ohms).

### FIELD STRENGTH APPROACH

To account for the impedance difference, the antenna factor (AF) is defined as: AF = E/V, where E is field intensity which can be expressed in terms taking 377 ohms into account and V is measured voltage which can be expressed in terms taking 50 ohms into account. Details are provided on page 4-12.6.

### POWER DENSITY APPROACH

density P\<sub\>D\</sub\> with received power, P\<sub\>r\</sub\>, i.e. P\<sub\>r\</sub\> = P\<sub\>D\</sub\> A\<sub\>e\</sub\>. A\<sub\>e\</sub\> is a function of frequency and antenna gain and is related to AF as To account for the impedance difference, the antenna's effective capture area term, Ae relates free space power shown on page 4-12.6.

Section 4-2 provides sample calculations using power density and power terms from Table 1 and Table 2, whereas Section 4-12 uses these terms plus field intensity and voltage terms from Table 1 and Table 2. Refer the examples in Section 4-12 for usage of the conversions while converting free space values of power density to actual measurements with a spectrum analyzer attached by coaxial cable to a receiving antenna.

Table 2. Conversion Table - Volts to Watts and $dB\mu A$ ( $P_x = V_x^2/Z$ - Related by line impedance of 50 $\Omega$ )

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
| dBµA. | 142.9 | 140.0 | 135.5 | 132.0 | 126.0 | 122.9 | 120.0 | 115.5 | 112.0 | 106.0 | 102.9 | 100.0 | 92.6 | 92:0 | 96.0 | 82.9 | 80.0 | 75.6 | 72.0 | 0.99 | 62.9 | 60.0 | 55.6 | 52.0 | 46.0 |
| dBm | 6.69 | 67.0 | 62.5 | 29.0 | 53.0 | 49.9 | 47.0 | 42.5 | 39.0 | 33.0 | 29.9 | 27.0 | 225 | 19.0 | 13.0 | 6.6 | 7.0 | 5.6 | 0.5 | -7.0 | -10.1 | -13.0 | -17.7 | -21.0 | -27.0 |
| dBW | 39.9 | 37.0 | 32.5 | 28.0 | 23.0 | 19.9 | 17.0 | 12.5 | 9:0 | 3.0 | 0 | 3.0 | -7.4 | -11.0 | -17.0 | -20.1 | -330 | -27.4 | 31.0 | -37.0 | -40.1 | 43.0 | 47.4 | -51.0 | -57.0 |
| Watts | 0086 | 2000 | 1800 | 88 | 200 | 86 | ନ | 18 | ∞ : | 2 | 0.8 | 0.5 | 0.18 | 90:0 | 0.02 | 9.8 x 10 <sup>-3</sup> | 5.0 x 10 <sup>-3</sup> | 1.8 x 10 <sup>-3</sup> | 8.0 × 10-4 | 2.0 x 10 <sup>-4</sup> | 9.8 x 10 <sup>-5</sup> | 5.0 x 10 <sup>-5</sup> | 1.8 x 10 <sup>-5</sup> | 8.0 × 10 <sup>-6</sup> | 2.0 x 10 <sup>-6</sup> |
| VαBb | 176.0 | 173.9 | 169.5 | 166.0 | 160.0 | 156.9 | 154.0 | 149.5 | 146.0 | 140.0 | 136.9 | 134.0 | 129.5 | 126.0 | 120.0 | 116.9 | 114.0 | 109.5 | 106.0 | 100.0 | 6'96 | 94.0 | 89.5 | 86.0 | 80.0 |
| VBb | 26.0 | 53.9 | 49.5 | 46.0 | 40.0 | 36.9 | 34.0 | 29.5 | 26.0 | 20.0 | 16.9 | 14.0 | 9.2 | 0.9 | 0 | -3.1 | 9.0 | -10.5 | -14.0 | -20.0 | -23.1 | -26.0 | -30.5 | -34.0 | 40.0 |
| Volts | 700 | 200 | 8 | 8 | 100 | 02 | 22 | ଛ | 8 | 10 | 7 | က | ო | 7 | \- | 0.7 | 0.5 | 0.3 | 0.2 | 0.1 | 20' | 8 | **8** 9. | .02 | <u>δ</u> |

<table>
<colgroup>
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
<col style="width: 4%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>_</th>
<th>_</th>
<th>_</th>
<th>_</th>
<th></th>
<th></th>
<th>_</th>
<th></th>
<th></th>
<th>_</th>
<th>-</th>
<th>_</th>
<th>_</th>
<th></th>
<th></th>
<th>_</th>
<th></th>
<th></th>
<th>_</th>
<th>_</th>
<th></th>
<th>-</th>
<th>_</th>
<th>_</th>
</tr>
&#10;<tr>
<td>42.9</td>
<td>60.0</td>
<td>35.6</td>
<td>32.0</td>
<td>26.0</td>
<td>22.9</td>
<td>20.0</td>
<td>15.6</td>
<td>12.0</td>
<td>6.0</td>
<td>2.9</td>
<td>0</td>
<td>4.</td>
<td>9.0</td>
<td>-14.0</td>
<td>-17.1</td>
<td>-50.0</td>
<td>-24.4</td>
<td>-58.0</td>
<td>-34.0</td>
<td>-37.1</td>
<td>40.0</td>
<td>4.4</td>
<td><del>4</del> 8.0</td>
<td>-54.0</td>
</tr>
<tr>
<td>-30.1</td>
<td>-33.0</td>
<td>-37.4</td>
<td>400</td>
<td>47.0</td>
<td>-50.1</td>
<td>-53.0</td>
<td>-57.4</td>
<td>-61.0</td>
<td>-67.0</td>
<td>-70.1</td>
<td>-73.0</td>
<td>-77.4</td>
<td>-81.0</td>
<td>-87.0</td>
<td>-90.1</td>
<td>-93.0</td>
<td>-97.4</td>
<td>-101.0</td>
<td>-107.0</td>
<td>-110.1</td>
<td>-113.0</td>
<td>-117.4</td>
<td>-121.0</td>
<td>-127.0</td>
</tr>
<tr>
<td>-60.1</td>
<td>ල<br />
ව</td>
<td>-67.4</td>
<td>-71.0</td>
<td>-77.0</td>
<td>-80.1</td>
<td>83.0</td>
<td>-87.4</td>
<td>0.10</td>
<td>-97.0</td>
<td>-100.1</td>
<td>-103.0</td>
<td>-107.4</td>
<td>-111.0</td>
<td>-117.0</td>
<td>-120.1</td>
<td>-123.0</td>
<td>-127.4</td>
<td>-131.0</td>
<td>-137.0</td>
<td>-140.1</td>
<td>-143.0</td>
<td>-147.4</td>
<td>-151.0</td>
<td>-157.0</td>
</tr>
<tr>
<td>9.8 × 10 <sup>-7</sup></td>
<td>5.0 × 10 <sup>-</sup> /</td>
<td>1.8 x 10-7</td>
<td>8.0 × 10 <sup>8</sup></td>
<td>2.0 x 10 <sup>-8</sup></td>
<td>9.8 x 10 <sup>-9</sup></td>
<td>5.0 × 10 <sup>-9</sup></td>
<td>1.8 × 10 <sup>-9</sup></td>
<td>8.0 × 10 <sup>-10</sup></td>
<td>2.0 × 10<sup>−10</sup></td>
<td>9.8 x 10 <sup>-11</sup></td>
<td>5.0 × 10 <sup>-11</sup></td>
<td>1.8 × 10 <sup>-11</sup></td>
<td>8.0 × 10 <sup>-12</sup></td>
<td>2.0 x 10 <sup>-12</sup></td>
<td>9.8 x 10 <sup>-13</sup></td>
<td>5.0 x 10 <sup>-13</sup></td>
<td>1.8 x 10 <sup>-13</sup></td>
<td>8.0 × 10 <sup>-14</sup></td>
<td>2.0 x 10 <sup>-14</sup></td>
<td>9.8 x 10 <sup>-15</sup></td>
<td>5.0 x 10 <sup>-15</sup></td>
<td>1.8 x 10 <sup>-15</sup></td>
<td>8.0 × 10 <sup>-16</sup></td>
<td>2.0 x 10 <sup>-16</sup></td>
</tr>
<tr>
<td>76.9</td>
<td>74.0</td>
<td>69.5</td>
<td>0.99</td>
<td>60.0</td>
<td>56.9</td>
<td>5.0</td>
<td>49.5</td>
<td>46.0</td>
<td>40.0</td>
<td>36.9</td>
<td>34.0</td>
<td>29.5</td>
<td>26.0</td>
<td>20.0</td>
<td>16.9</td>
<td>14.0</td>
<td>9.5</td>
<td>0.9</td>
<td>0</td>
<td>-3.1</td>
<td>9.0</td>
<td>-10.5</td>
<td>-14.0</td>
<td>-20.0</td>
</tr>
<tr>
<td>43.1</td>
<td>46.0</td>
<td>-50.5</td>
<td>2,0</td>
<td>-60.0</td>
<td>-64.1</td>
<td>0.99</td>
<td>-70.5</td>
<td>-74.0</td>
<td>-80.0</td>
<td>-84.1</td>
<td>-86.0</td>
<td>-90.5</td>
<td>29,</td>
<td>-100.0</td>
<td>-104.1</td>
<td>-106.0</td>
<td>-110.5</td>
<td>-114.0</td>
<td>-120.0</td>
<td>-124.1</td>
<td>-126.0</td>
<td>-130.5</td>
<td>-134.0</td>
<td>-140.0</td>
</tr>
<tr>
<td>7 x 10 <sup>-3</sup></td>
<td>5×10 <sup>-3</sup></td>
<td>3×10 <sup>-3</sup></td>
<td>2×10 <sup>-3</sup></td>
<td>1 x 10 <sup>-3</sup></td>
<td>7×10 <sup>-4</sup></td>
<td>5×10 <sup>4</sup></td>
<td>3×104</td>
<td>2×10-4</td>
<td>1 x 10 <sup>-4</sup></td>
<td>7 x 10 <sup>-5</sup></td>
<td>5×10 <sup>-5</sup></td>
<td>3×10 <sup>-5</sup></td>
<td>2×10 <sup>-5</sup></td>
<td>1 x 10 <sup>-5</sup></td>
<td>7 x 10 <sup>-6</sup></td>
<td>5×10 <sup>-6</sup></td>
<td>3×10-6</td>
<td>2×10-6</td>
<td>1 x 10 <sup>-6</sup></td>
<td>7×10 <sup>-7</sup></td>
<td>5×10 <sup>-7</sup></td>
<td>3×10 <sup>-7</sup></td>
<td>2×10 <sup>-7</sup></td>
<td>1 × 10 <sup>-7</sup></td>
</tr>
</tbody>
</table>

Table 2. (Continued) Conversion Table - Volts to Watts and dB $\mu$ A for a 50 $\Omega$ Line Impedance

### Conversion Between Field Intensity (Table 1) and Power Received (Table 2).

field intensity (volts/meter or µv/meter) using equation \[3\]:

\[3\]

4 \[5\]

Power received (watts or milliwatts) can be expressed in terms of

Power received $(P_r) = \frac{E^2}{480\pi^2} \frac{c^2}{f^2} G$ $10 \log P_r = 20 \log E + 10 \log G - 20 \log f + 10 \log (c^2/480\pi^2)$ $10 \log P_r = 20 \log E_1 + 10 \log G - 20 \log f_1 + K_4$ or in log form:

Where \$K_4 = 10 \log \left\| \frac{c^2}{480\pi^2} \cdot \left\\ \begin{array}{c} conversions & (Watts to mW) \\ as required & (volts to \<math\>\mu\nu\$ )^2 (Hz to MHz or GHz)^2 \end{array} \right\\

Then

Values of K\<sub\>4\</sub\> (dB)

$P_D = E^2/120\pi$ Eq \[1\], pg 4-1.1 terms (v\<sup\>2\</sup\>/ $\Omega$ ) A\<sub\>e\</sub\> = $\lambda^2 G/4\pi$ Eq \[8\], pg 3-1.7 terms (m\<sup\>2\</sup\>) The derivation of equation \[3\] follows:

terms $(v^2/m^2\Omega)(m^2/\sec^2)(\sec^2)$ or $v^2/\Omega$ = watts $P_{r} = P_{D}A_{c}$ Eq \[2\], pg 4-3.3 terms (W/m\<sup\>2\</sup\>)(m\<sup\>2\</sup\>) ... $P_{r} = (E^{2}/120\pi)(\lambda^{2}G/4\pi)$ terms (v\<sup\>2\</sup\>/m\<sup\>2\</sup\>Ω)(m\<sup\>2\</sup\>) $\lambda = c/f$ pg 2-3.1 terms (m/sec)(sec) ... $P_{r} = (E^{2}/480\pi^{2})(c^{2}G/f^{2})$ which is equation \[3\]

|     |                      |             |          |             |          |
|-----|----------------------|-------------|----------|-------------|----------|
| \_  |                      |             |          |             |          |
|     | $f_1(\mathrm{GHz})$  | -47.2       | -167.2   | -17.2       | -137.7   |
|     | f <sub>1</sub> (MHz) | 12.8        | -107.2   | 42.8        | -77.2    |
|     | $f_1(\mathrm{Hz})$   | 132.8       | 12.8     | 162.8       | 42.8     |
|     | Eı                   | volts/meter | μν/meter | volts/meter | μν/meter |
|     | P,                   | Watts (dBW) |          | Wm          | (dBm)    |

### POWER DENSITY

For RF propagation between approximately 100 MHz and 10 GHz, radio waves travel very much as they do in free space and travel in a direct line of sight. There is a very slight difference in the dielectric constants of space and air. The dielectric constant of space is one. The dielectric constant of air at sea level is 1.000536. In all but the highest precision calculations, Radio Frequency (RF) propagation is defined as the travel of electromagnetic waves through or along a medium. the slight difference is neglected.

From chapter 3, Antennas, an isotropic radiator is a theoretical, lossless, omnidirectional (spherical) antenna. That is, it radiates uniformly in all directions. The power of a transmitter that is radiated from an isotropic antenna will have a uniform power density (power per unit area) in all directions. The power density at any distance from an isotropic antenna is simply the transmitter power divided by the surface area of a sphere (4nR²) at that distance. The surface area of the sphere increases by the square of the radius, therefore the power density, PD, (watts/square meter) decreases by the square of the

Power density from an isotropic antenna $$ = P_D = \frac{P_t}{4\pi R^2} $$ where:

where: $$ P_t = Transmitter $$ Power $R = RangeFromAntenna(i.e.radiusofsphere)$

\[I\]

Pt is either peak or average power depending on how PD is to be specified.

Radars use directional antennas to channel most of the radiated power in a particular direction. The Gain (G) of an antenna is the ratio of power radiated in the desired direction as compared to the power radiated from an isotropic antenna,

The power density at a distant point from a radar with an antenna gain of Gt is the power density from an isotropic antenna multiplied by the radar antenna gain.

$$ D = \frac{P_i G_i}{4\pi B^2} \tag{2} $$

P\<sub\>t\</sub\> is either peak or average power depending on how P\<sub\>D\</sub\> is to be specified.

Power density from radar,

$ERP = P_t G_t$ Another commonly used term is effective radiated power (ERP), and is defined as:

A receiving antenna captures a portion of this power determined by it's effective capture Area (Ae). The received power available at the antenna terminals is the power density times the effective capture area (A\<sub\>e\</sub\>) of the receiving antenna.

e.g. If the power density at a specified range is one microwatt per square meter and the antenna's effective capture area is one square meter then the power captured by the antenna is one microwatt.

For a given receiver antenna size the capture area is constant no matter how far it is from the transmitter, as illustrated in Figure 1. Also notice from Figure 1 that the received signal power decreases by 1/4 (6 dB) as the distance doubles. This is due to the R\<sup\>2\</sup\> term in the denominator of equation \[2\].

[Figure, page 210]

[Figure, page 211]

Sample Power Density Calculation - Far Field (Refer to Section 3-5 for the definition of near field and far field)

Calculate the power density at 100 feet for 100 watts transmitted through an antenna with a gain of 10.

$R = 100 \, ft$ This equation produces power density in watts per square range unit. Given: $P_t = 100$ watts $G_t = 10$ (dimensionless ratio)

Figure 1. Power Density vs. Range

$$ P_D = \frac{P_t G_t}{4\pi R^2} = \frac{(100 \text{ watts}) (10)}{4\pi (100 \text{ ft})^2} = 0.0080 \text{ watts/ft}^2 $$

For safety (radiation hazard) and EMI calculations, power density is usually expressed in milliwatts per square cm. That's nothing more than converting the power and range to the proper units.

100 watts = $$ 1 \times 10^2 $$ watts = $1 \times 10^5$ mW

$$ 100 \text{ feet} = 30.4785 \text{ meters} = 3047.85 \text{ cm}. $$

$$ P_D = \frac{P_t G_t}{4\pi R^2} = \frac{(10^5) \cdot (10)}{4\pi (3047.85cm)^2} = 0.0086 \ mW/cm^2 $$

However, antenna gain is almost always given in dB, not as a ratio. It's then often easier to express ERP in dBm.

$$ P_t (dBm) = 10 Log \left[ \frac{P_t \text{ watts}}{1 \text{ mW}} \right] = 10 Log \left[ \frac{100}{.001} \right] = 50 dBm $$ $$ G_t (dB) = 10 Log \left[ \frac{G_t}{1} \right] = 10 Log (10) = 10 dB $$

ERP (dBm) = $$ P_t $$ (dBm) + $G_t$ (dB) = 50 + 10 = 60 dBm

To reduce calculations, the graph in Figure 2 can be used. It gives ERP in dBm, range in feet and power density in mW/cm\<sup\>2\</sup\>. Follow the scale A line for an ERP of 60 dBm to the point where it intersects the 100 foot range scale. Read the power density directly from the A-scale x-axis as 0.0086 mW/cm\<sup\>2\</sup\> (confirming our earlier calculations).

[Figure, page 213]

Figure 2. Power Density vs Range and ERP

When antenna gain and power (or ERP) are given in dB and dBm, it's necessary to convert back to ratios in order to perform the calculation given in equation \[2\]. Use the same values as in example 1 except for antenna gain.

Suppose the antenna gain is given as 15 dB: $G_t$ (dB) = 10 Log ( $G_t$ )

Therefore: $$ G_t = \begin{bmatrix} G_t(dB) \\ 10 \end{bmatrix} = \begin{bmatrix} I_1 \\ I_0 \end{bmatrix} = 31.6228 $$

$$ P_D = \frac{P_t G_t}{4\pi R^2} = \frac{(10^5 \ mW) \ (31.6228)}{4\pi \ (3047.85)^2} = 0.0271 \ mW/cm^2 $$

Follow the 65 dBm (extrapolated) ERP line and verify this result on the A-scale X-axis.

[Figure, page 215]

Assume we are trying to determine if a jammer will damage the circuitry of a missile carried onboard an aircraft and we cannot perform an actual measurement. Refer to the diagram at the right.

Given the following:

Jammer power: 500 W ( $P_t = 500$ ) Jammer line loss and antenna gain: 3 dB ( $G_t = 2$ )

Missile antenna diameter: 10 in Missile antenna gain: Unknown Missile limiter protection (maximum antenna power input): 20 dBm (100mW) average and peak.

[Figure, page 215]

The power density at the missile antenna caused by the jammer is computed as follows:

$$ P_D = \frac{P_t G_t}{4\pi R^2} = \frac{500W(2)}{4\pi [(10f)(.3048m/f)]^2} = 8.56H $$

The maximum input power actually received by the missile is either:

\$\$ P\_{\rm r} = P\_{\rm D} A\_{\rm e} \$\$ (if cff \$\$ P\_{\rm r} = P\_{\rm D} G\_{\rm m} \lambda^2 / 4\pi \$\$ (if mi (if effective antenna area is known) or (if missile antenna gain is known)

To cover the case where the missile antenna gain is not known, first assume an aperture efficiency of 0.7 for the missile antenna (worst case). Then:

$$ P_r = P_D A \eta = 8.56 \text{ W/m}^2 (\pi) [(10/2 \text{ in})(.0254 \text{ m/in})]^2 (0.7) = 0.3 \text{ watts} $$

Depending upon missile antenna efficiency, we can see that the power received will be about 3 times the maximum allowable and that either better limiter circuitry may be required in the missile or a new location is needed for the missile or jammer. Of course if the antenna efficiency is 0.23 or less, then the power will not damage the missile's receiver.

If the missile gain were known to be 25 dB, then a more accurate calculation could be performed. Using the given gain of the missile (25 dB = numeric gain of 316), and assuming operation at 10 GHz ( $\lambda$ = .03m)

$$ P_r = P_D G_m \lambda^2 / 4\pi = 8.56 \text{ W/m}^2 (316)(.03)^2 / 4\pi = .19 \text{ watts} $$ (still double the allowable tolerance)

### ONE-WAY RADAR EQUATION / RF PROPAGATION

The one-way (transmitter to receiver) radar equation is derived in this section. This equation is most commonly used in RWR or ESM type of applications. The following is a summary of the important equations explored in this section:

### ONE-WAY RADAR EOUATION

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<th>G32<br />
4π</th>
</tr>
&#10;<tr>
<td>Equivalent Area, A.:</td>
</tr>
<tr>
<td>$$ G = \frac{4\pi A_{\bullet}}{\lambda^2}  or:  I $$</td>
</tr>
<tr>
<td>and Antenna Gain,</td>
</tr>
<tr>
<td>$$ (or S) = P_D A_e = \frac{P_I G_I A_e}{4\pi R^2} $$</td>
</tr>
<tr>
<td>Peak Power at Receiver Input, Pr</td>
</tr>
</tbody>
</table>

So the one-way radar equation is:

$$ S(orP_{\mu}) = \frac{P_{\mu}G_{\mu}G_{\mu}\lambda^{2}}{(4\pi R)^{2}} = P_{\mu}G_{\mu}G_{\mu}\left[\frac{c^{2}}{(4\pi fR)^{2}}\right]^{*} $$

(Note: $\lambda = \frac{c}{\zeta}$ )

\* keep $\lambda$, c, and R in the same units

$10\log P_r = 10\log P_t + 10\log G_t + 10\log G_r - 20\log fR + 20\log (c/4\pi)$ On reducing to log form this becomes:

$10\log P_r = 10\log P_t + 10\log G_t + 10\log G_r - \alpha_1$ (in dB) or in simplified terms:

and: $K_1 = 20\log [(4\pi/c)(Conversion factors if units if not in m/sec, m, and Hz)]$ Where: $\alpha_1 = \text{one-way free space loss} = 20\log (f_1 R) + K_1$ (in dB)

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain

Recall from Section 4.2 that the power density at a distant point from a radar with an antenna gain of $G_t$ is the power density from an isotropic antenna multiplied by the radar antenna gain.

Power density from radar, $$ P_D = \frac{P_t G_t}{4\pi R^2} $$ \[1\]

If you could cover the entire spherical segment with your receiving antenna you would theoretically capture all of the transmitted energy. You can't do this because no antenna is large enough. (A two degree segment would be about a mile and three-quarters across at fifty miles from the transmitter.)

A receiving antenna captures a portion of this power determined by it's effective capture Area (A\<sub\>c\</sub\>).

The received power available at the antenna terminals is the power density times the effective capture area (A\<sub\>c\</sub\>) of the receiving antenna.

Figure 1. Power Density vs. Range

For a given receiver antenna size the capture area is constant no matter how far it is from the transmitter, as illustrated in Figure 1. This concept is shown in the following equation:

[Figure, page 218]

4-3.2

Peak Power at Receiver input, $$ P_R $$ (or S) = $P_DA_e = \frac{P_IG_IA_e}{4\pi R^2}$ which is kn which is known as the one-way (beacon) equation\[2\]

In order to maximize energy transfer between an antenna and transmitter or receiver, the antenna size should correlate with frequency. For reasonable antenna efficiency, the size of an antenna will be greater than $\lambda/4$ . Control of beamwidth shape may become a problem when the size of the active element exceeds several wavelengths.

The relation between an antenna's effective capture area (A\<sub\>e\</sub\>) or effective aperture and it's Gain (G) is:

Antenna Gain, $$ G = \frac{4\pi A_e}{\lambda^2} $$

or: Equivalent Area, $$ A_e = \frac{G\lambda^2}{4\pi} $$

Since the effective aperture is in units of length squared, from equation \[3\], it is seen that gain is proportional to the effective aperture normalized by the wavelength. This physically means that to maintain the same gain when doubling the frequency, the area is reduced by 1/4. This concept is illustrated in Figure 2.

[Figure, page 219]

Figure 2. Capture Area vs Frequency

If equation \[4\] is substituted into equation \[2\], the following relationship results:

Peak Power at Receiver Input = $$ S $$ (or $P_R$ ) = $\frac{P_i G_i G_i \lambda^2}{(4\pi)^2 R^2} = \frac{P_i G_i G_i \lambda^2}{(4\pi)^2}$

This is the signal calculated one-way from a transmitter to a receiver. For instance, a radar application might be to determine the signal received by a RWR, ESM, or an ELINT receiver. It is a general purpose equation and could applied to almost any line-of-sight transmitter to receiver situation if the RF is higher than 100 MHZ.

The free space travel of radio waves can, of course, be blocked, reflected, or distorted by objects in their path such as buildings, flocks of birds, chaff, and the earth itself.

As illustrated in Figure 1, as the distance is doubled the received signal power decreases by 1/4 (6 dB). This is due to the R\<sup\>2\</sup\> term in equation \[5\].

K term in equation \[5\]. To illustrate this, blow up a round balloon and draw a square on the side of it. If you release air so that the diameter or radius is decreased by 1/2, the square shrinks to 1/4 the size. If you further blow up the balloon, so the diameter or radius is doubled, the square has quadrupled in area.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>~ .</th>
<th>I<br />
I ∠∠</th>
</tr>
<tr>
<th>(S)<br />
2R<br />
===================================</th>
<th>R → 0.5 R</th>
</tr>
<tr>
<th>ONE WAY SIGNAL STRENGTH (S) S decreases by 6 dB when the distance doubles</th>
<th>S increases by 6 dB when the distance is half</th>
</tr>
&#10;<tr>
<th>S<br />
6 dB<br />
(1/4 pm)</th>
<td>6 dB<br />
(4x pm)</td>
</tr>
</tbody>
</table>

4-3.4

One-way space loss $(\alpha_1)$ is illustrated as a physical concept and as an equivalent circuit in Figure 3. The one-way free space loss factor, (sometimes called the "path loss factor"), is given by the term $(\lambda/4\pi R)^2$ , and is the loss due to the spherical expansion of waves with increasing distance from the source (i.e. decrease in power density) and due to the loss from using a capture area that is a function of $\lambda$ , i.e. the higher the frequency (lower $\lambda$ ) the more the loss.

The received signal (S) at the antenna terminals (Figure 3) is:

$$ S(or\ P_R) = \frac{P_t G_t G_t \lambda^2}{(4\pi R)^2} = P_t G_t G_r \left[ \frac{\lambda^2}{(4\pi R)^2} \right] $$ \[6\]

The term in brackets is the one-way free space loss. The other terms are determined by the characteristics of the transmitter or receiver hardware. To convert this equation to dB form, it is rewritten as:

$$ 10\log(S \ orP_r) = 10\log(P_tG_tG_r) + 20\log\left[\frac{\lambda}{4\pi R}\right] $$

(keep $\lambda$ and R in same units)

[Figure, page 221]

[Figure, page 221]

Figure 3. Concept of One-Way Space Loss

\[11\]

\[10\]

Since $\lambda = c/f$ , equation \[7\] can be rewritten as:

10 Log (S or $$ P_r $$ ) = 10 Log( $P_tG_tG_r$ ) - $\alpha_1$

$\overline{\mathbf{x}}$

Where the one-way free space loss, $$ \alpha_1 $$ , is defined as: $\alpha_1 = 20 Log \left[ \frac{4\pi fR}{c} \right]$ \[9\]

The signal received equation in dB form is: 10log ( $$ P_r $$ or S) = 10log $P_t$ + 10log $G_t$ + 10log $G_r$ - $\alpha_1$

The one-way free space loss, $\alpha_1$ , can be given in terms of a variable and constant term as follows:

$$ \alpha_1 = 20 Log \left[ \frac{4\pi fR}{c} \right]^{\bullet} = 20 Log f_1 R + K_1 $$ (in dB) \* Keep R and c in the same units

The value of $f_1$ can be either in MHz or Ghz as shown with commonly used units of R in the adjoining table.

where $$ K_1 = 20 Log \left[ \frac{4\pi}{c} \cdot (Conversion units if not in m/sec, m, and Hz) \right] $$

calculations, always combine any transmission line loss with antenna gain. Note: To avoid having to include additional terms for these

|  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|
| (dB) | $f_1$ in GHz | $\underline{K}_1 =$ | 8.76 | 92.45 | 32.45 | 31.67 | 22.13 |
| Values of $\mathbf{K}_1$ | $f_1$ in MHz $f_1$ in | <u>K</u> 1 == | 37.8 | 32.45 | -27.55 | -28.33 | -37.87 |
|  |  | (units) | ΜZ | km | Ħ | λ | ff |

A value for the one-way free space loss $(\alpha_1)$ can be obtained from:

- \(a\) The One-way Free Space Loss graph (Figure 4). Added accuracy can be obtained using the Frequency Extrapolation graph (Figure 5)
- \(b\) The space loss nomograph (Figure 6 or 7)
- \(c\) The formula for $\alpha_1$ , equation \[11\].

### FOR EXAMPLE:

Find the value of the one-way free space loss, $\alpha_1$ , for an RF of 7.5 GHz at 100 NM.

- \(a\) From Figure 4, find 100 NM on the X-axis and estimate where 7.5 GHz is located between the 1 and 10 GHz lines (note dot). Read α\<sub\>1\</sub\> as 155 dB. An alternate way would be to read the α\<sub\>1\</sub\> at 1 GHz (138 dB) and add the frequency extrapolation value (17.5 dB for 7.5.1, dot on Figure 5) to obtain the same 155 dB value.
- \(b\) From the nomogram (Figure 6), the value of $\alpha_1$ can be read as 155 dB (Note the dashed line).
- \(c\) From the equation 11, the precise value of $\alpha_1$ is 155.3 dB.

Remember, $\alpha_1$ is a free space value. If there is atmospheric attenuation because of absorption of RF due to certain molecules in the atmosphere or weather conditions etc., the atmospheric attenuation is in addition to the space loss (refer to

[Figure, page 224]

Figure 4. One-Way Free Space Loss

[Figure, page 225]

Figure 5. Frequency Extrapolation

[Figure, page 226]

[Figure, page 227]

line to an antenna that has 45 dB gain. An aircraft that is flying 31 km from the radar has an aft EW antenna with -1 dB Example of One-Way Signal Strength: A 5 (or 7) GHz radar has a 70 dBm signal fed through a 5 dB loss transmission gain and a 5 dB line loss to the EW receiver (assume all antenna polarizations are the same). Note: The respective transmission line losses will be combined with antenna gains, i.e. -5 + 45 = 40 dB, -5 - 1 = -6 dB, -10 + 5 = -5 dB.

\(1\) What is the power level at the input of the EW receiver? Answer (1): P\<sub\>r\</sub\> at the input to the EW receiver = Space loss (from pages 4-3.6 through 9 or 4-3.10) @ 5 GHz = $20 \log f R + K_1 = 20 \log (5x31) + 92.44 = 136.25 dB$ . Therefore, $P_r = 70 + 40 - 136.25 - 6 = -32.25 \, dBm @ 5 \, GHz (P_r = -35.17 \, dBm @ 7 \, GHz \, since <math>\alpha_1 = 139.17 \, dB$ ) Transmitter power - xmt cable loss + xmt antenna gain - space loss + rcvr antenna gain - rcvr cable loss.

connected to an antenna with 5 dB gain, what is the power level from the jammer at the input to the receiver of the 5 (or 7) GHz radar? Answer (2): $P_r$ at the input to the radar receiver = Power at the input to the EW receiver + Jammer (2) If the received signal is fed to a jammer with a gain of 60 dB, feeding a 10 dB loss transmission line which is gain - jammer cable loss + jammer antenna gain - space loss + radar rcvr antenna gain - radar rcvr cable loss Therefore, P\<sub\>r\</sub\> = -32.25 + 60 - 5 - 136.25 + 40 = -73.5 dBm @ 5 GHz. (P\<sub\>r\</sub\> = -79.34 dBm @ 7 GHz since $\alpha_1 = 139.17$ dB and $P_1 = -35.17$ dBm). This problem continues on pages 4-4.9, 4-7.14, and 4-10.8.

### RWR/ESM RANGE EQUATION (One-Way)

The one-way radar (signal strength) equation \[5\] is rearranged to calculate the maximum range R\<sub\>max\</sub\> of RWR/ESM receivers. It occurs when the received radar signal just equals Smin as follows:

\$\$ R\_{\text{max}} \cong \begin{array}{\|c \$\$

\[11\]

The relationship of S\<sub\>min\</sub\> to the bandwidth (B) is described on page 5-2.6.

4-3.12

In this section the radar equation is derived from the one-way equation (transmitter to receiver) which is then extended to the two-way radar equation. The following is a summary of the important equations to be derived here:

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>TWO-WAY RADAR EQUATION (MONOSTATIC)</th>
<th>TION (MONOSTATIC)</th>
<th></th>
</tr>
&#10;<tr>
<td>Peak power at the radar receiver input is: $P_r = \frac{P_r G_r G_r \lambda^2 \sigma}{(4\pi)^3 R^4} = \frac{P_r G_r G_r}{(4\pi)^3 f^2 R^4}$</td>
<td>Note: <em>λ</em> = <em>c</em><em>f</em><em>f</em> and <em>σ</em> = <em>R</em><em>C</em><em>S</em> *keep <em>λ</em> or c, <em>σ</em> , and R in the same units</td>
<td>nd o = RCS<br />
R in the same units</td>
</tr>
<tr>
<td>On reducing the above equation to log form we have: 10log <em>P</em><sub><em>t</em></sub> = 10log <em>P</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>r</em></sub> + 10log <em>σ</em> − 20log <em>f</em> − 40log <em>R</em> − 30log 4<em>π</em> + 20log <em>c</em></td>
<td>40log R - 30log 4π + 20log c</td>
<td></td>
</tr>
<tr>
<td>or in simplified terms: 10log <em>P</em><sub><em>r</em></sub> = 10log <em>P</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>r</em></sub> + <em>G</em><sub><em>o</em></sub> − 2<em>α</em><sub>1</sub> (in dB)</td>
<td>log <em>G</em><sub><em>r</em></sub> + <em>G</em><sub><em>o</em></sub> − 2<em>α</em><sub>1</sub> (in dB)</td>
<td></td>
</tr>
<tr>
<td>Note: Losses due to antenna polarization and atmospheric absorption (Sections 3-2 and 5-1) are not included in these equations.</td>
<td>ections 3-2 and 5-1) are not included in the</td>
<td>se equations.</td>
</tr>
<tr>
<td>Target gain factor, <em>G</em><sub><em>g</em></sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub> (in dB)</td>
<td>One-way free space loss, <em>α</em><sub>1</sub> = 20log (<em>f</em><sub>1</sub><em>R</em>) + <em>K</em><sub>1</sub> (in dB)</td>
<td>(<em>f</em><sub>1</sub><em>R</em>) + <em>K</em><sub>1</sub> (in dB)</td>
</tr>
<tr>
<td><em>K</em><sub>2</sub> Values (dB) <em>R</em><em>C</em><em>S</em>(<em>σ</em>) <em>f</em><sub>1</sub> in MHz <em>f</em><sub>1</sub> in GHz (dB) <em>K</em><sub>2</sub> = <em>K</em><sub>2</sub> = <em>K</em><sub>2</sub> = <em>m</em><sup>2</sup> -38.54 21.46 ft <sup>2</sup> -48.86 11.14</td>
<td>K <sub>1</sub> Values Range f <sub>1</sub> in MHz (dB) (units) K <sub>1</sub> in MHz NM 37.8 Km 32.45 m -27.55 yd -28.33 ft -37.87</td>
<td><em>f</em><sub>1</sub> in GHz $$ g_{13} = \frac{g_{13}}{97.8} $$ 92.45 32.45 31.67 22.13</td>
</tr>
</tbody>
</table>

Figure 1 illustrates the physical concept and equivalent circuit for a target being illuminated by a monostatic radar (transmitter and receiver co-located). Note the similarity of Figure 1 to Figure 3 on page 4-3.5. Transmitted power, transmitting and receiving antenna gains, and the one-way free space loss are the same as those described in Section 4-3. The physical arrangement of the elements is different, of course, but otherwise the only difference is the addition of the equivalent gain of the target RCS factor.

[Figure, page 230]

Figure 1. The Two-Way Monostatic Radar Equation Visualized

From Section 4-3, One-Way Radar Equation / RF Propagation, the power in the receiver is:

Received Signal = $$ \frac{P_tG_tG_r\lambda^2}{(4\pi R)^2} $$

Ξ

From equation \[3\] in Section 4-3: Antenna Gain, $$ G = \frac{4\pi A_e}{\lambda^2} $$

the direction of the radar. The amount of power reflected toward the radar is determined by the Radar Cross Section (RCS) of the target. RCS is a characteristic of the target that represents its size as seen by the radar and has the dimensions of area (o) as shown in Section 4-11. RCS area is not the same as physical area. But, for a radar target, the Similar to a receiving antenna, a radar target also intercepts a portion of the power, but reflects (reradiates) it in power reflected in the radar's direction is equivalent to reradiation of the power captured by an antenna of area σ (the RCS). Therefore, the effective capture area $(A_{\star})$ of the receiving antenna is replaced by the RCS $(\sigma)$ .

$$ G_r = \frac{4\pi\sigma}{\lambda^2} $$ \[3\] so we now have: Received Signal = $\frac{P_1G_1\lambda^24\pi\sigma}{(4\pi R)^2\lambda^2}$

The equation for the power reflected in the radar's direction is the same as equation \[1\] except that P, G,, which was the original transmitted power, is replaced with the received signal power at the target, from equation \[4\]. This gives:

Received Signal back at = $$ \frac{P_i G_i \lambda^2 4\pi \sigma}{(4\pi R)^2 \lambda^2} \times \frac{G_r \lambda^2}{(4\pi R)^2} $$ \[5\]

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>* Note: <em>λ</em> = <em>c</em>/<em>f</em> and units.</th>
<th>S increases by 12 dB R when the distance is half 0.5 R</th>
<th>12 dB<br />
(16x pwr)</th>
</tr>
&#10;<tr>
<td>$$ P_r = \frac{P_r G_r G_r \lambda^2}{(4\pi)^3 P^4} $$</td>
<td>S decreases by 12 dB when the distance doubles</td>
<td>S<br />
12 dB<br />
(1/16 pwr)</td>
</tr>
<tr>
<td>If like terms are c results. The peak power a</td>
<td>TWO WAY SIGNAL STRENGTH (S)</td>
<td>E .</td>
</tr>
</tbody>
</table>

cancelled, the two-way radar equation at the radar receiver input is:

$$ P_{\mu} = \frac{P_{\mu}G_{\mu}G_{\mu}\lambda^{2}\sigma}{(4\pi)^{3}R^{4}} = P_{\mu}G_{\mu}G_{\mu} \left[\frac{\sigma c^{2}}{(4\pi)^{3}f^{2}R^{4}}\right]^{*} $$ \[6\]

CS. Keep $\lambda$ or c, $\sigma$ , and R in the same

On reducing equation \[6\] to log form we have:

10log $P_r = 10log P_t + 10log G_t + 10log G_r + 10log \sigma - 20log f - 40log R - 30log 4\pi + 20log c$

Target Gain Factor

If Equation \[5\] terms are rearranged instead of cancelled, a recognizable form results:

$$ S (or P_p) = (P_tG_tG_p) \cdot \left[\frac{\lambda^2}{(4\pi R)^2}\right] \cdot \left[\frac{4\pi\sigma}{\lambda^2}\right] \cdot \left[\frac{\lambda^2}{(4\pi R)^2}\right] $$

\<u\>®\</u\>

10log\[S (or P <sub>i</sub> )\] = 10logP <sub>i</sub> + 10logG <sub>i</sub> + 10logG <sub>r</sub> + 20log $$ \left[\frac{\lambda}{4\pi R}\right] $$ + 10log $\left[\frac{4\pi\sigma}{\lambda^2}\right]$ + 20log $\left[\frac{\lambda}{4\pi R}\right]$ \[9\]

[Figure, page 232]

The fourth and sixth terms can each be recognized as -\alpha, where \alpha is the one-way free space loss factor defined in Section 4.3. The fifth term containing RCS (a) is the only new factor, and it is the "Target Gain Factor".

In simplified terms the equation becomes:

10log $$ [S (or P_t)] = 10log P_t + 10log G_t + 10log G_t + G_g - 2\alpha_1 $$ (in dB)

\[10\]

Where $\alpha_1$ and $G_{\bullet}$ are as follows:

From Section 4-3, equation \[11\], the space loss in dB is given by:

$$ \alpha_1 = 20\log\left[\frac{4\pi fR}{c}\right]^* = 20\log f_1 R + K_1 $$ where $K_1 = 20\log\left[\frac{4\pi}{c}\cdot(Conversion\ units\ if\ not\ in\ m|sec,\ m,\ and\ Hz)\right]$ \[11\]

\* Keep c and R in the same units. The table of values for K\<sub\>1\</sub\> is again presented here for completeness. The constant, K\<sub\>1\</sub\>, in the table includes a range and frequency unit conversion factor.

While it's understood that RCS is the antenna aperture area equivalent to an isotropically radiated target return signal, the target gain factor represents a gain, as shown in the equivalent circuit of Figure 1. The Target Gain Factor expressed in dB is G\<sub\>o\</sub\> as shown in equation \[12\].

|  |  |  |  |
|----|----|----|----|
| One-way fre | One-way free space loss, $a_1 = 20\log(f_1R) + K_1$ (in dB) |  |  |
| K <sub>1</sub> Values | Range | $f_1$ in MHz | $f_1$ in GHz |
| (dB) | (nuits) | K <sub>1</sub> = | K <sub>1</sub> = |
|  | NZ. | 37.8 | 87.8 |
|  | Km | 32.45 | 92.45 |
|  | E | -27.55 | 32.45 |
|  | ጀ | -28.33 | 31.67 |
|  | æ | -37.87 | 22.13 |

\[14\]

$$ G_{\sigma} = 10\log\left[\frac{4\pi\sigma}{\lambda^2}\right] = 10\log\left[\frac{4\pi\sigma f^2}{c^2}\right] = 10\log\sigma + 20\log f_1 + K_2 $$ (in dB)  
where: $K_2 = 10\log\left[\frac{4\pi}{c^2},\left(\frac{Frequency\ and\ RCS}{c^{\alpha}},\frac{(Hz\ to\ MHz\ or\ GHz)^2}{(meters\ to\ feet)^2}\right]$

\[2\]

called by various names: "Gain of RCS", "Equivalent Gain of RCS", "Gain of Target Cross Section", and in dB form The "Target Gain Factor" (G,) is a composite of RCS, frequency, and dimension conversion factors and is

If frequency is given in MHz and RCS (σ) is in m², the formula for G₀ is:

$$ G_{\sigma} = 10\log \sigma + 20\log f + 10\log \left[4\pi \cdot \left(\frac{\sec}{3x10^6 m}\right)^2 \cdot m^2 \cdot \left(\frac{1x10^6}{\sec}\right)^2\right] $$ \[13\]

$G_g = 10\log \sigma + 20\log f - 38.54$ (in dB) \<u\>ö\</u\>:

For this example, the constant K\<sub\>2\</sub\> is -38.54 dB. This value of K\<sub\>2\</sub\> plus K\<sub\>2\</sub\> for other area units and frequency multiplier values are summarized in the adjoining table.

Target gain factor, $$ G_{\sigma} = 10\log \sigma + 20\log f_1 + K_2 $$ (in dB) $K_2$ Values (dB) RCS ( $\sigma$ ) $f_1$ in MHz $f_1$ in GHz (dB) $\frac{K_2}{m^2} = \frac{K_2}{-38.54} = \frac{K_2}{21.46}$ $f_1$ $f_2$ $f_3$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ $f_4$ \$f\_\$

[Figure, page 235]

\[15\] If the transmission loss in Figure 1 from P\<sub\>t\</sub\> to G\<sub\>t\</sub\> equals the loss from G\<sub\>r\</sub\> to P\<sub\>r\</sub\>, and G\<sub\>r\</sub\> = G\<sub\>t\</sub\>, then equation \[10\]

10log \[S or P <sub>t</sub> \] = 10log P <sub>t</sub> + 20log G <sub>tr</sub> - 2 $$ \alpha_1 $$ + G <sub>s</sub> (in dB)

The space loss factor (a\<sub\>1\</sub\>) and the target gain factor (G\<sub\>o\</sub\>) include all the necessary unit conversions so that they can be used directly with the most common units. Because the factors are given in dB form, they are more convenient to use and allow calculation without a calculator when the factors are read from a chart or nomograph.

Most radars are monostatic. That is, the radar transmitting and receiving antennas are literally the same antenna. There are some radars that are considered "monostatic" but have separate transmitting and receiving antennas that are colocated. In that case, equation \[10\] could require two different antenna gain factors as originally derived:

10log \[S or P <sub>t</sub> \] = 10log P <sub>t</sub> + 10log G <sub>t</sub> + 10log G <sub>r</sub> - $$ 2\alpha_1 $$ + G <sub>s</sub> (in dB)

\[16\]

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain.

### RADAR RANGE EQUATION (Two-Way Equation)

The Radar Equation is often called the "Radar Range Equation". The Radar Range Equation is simply the Radar Equation rewritten to solve for maximum Range. The maximum radar range (R\<sub\>max\</sub\>) is the distance beyond which the target can no longer be detected and correctly processed. It occurs when the received echo signal just equals S\<sub\>min\</sub\>.

The Radar Range Equation is then: $$ R_{\text{max}} \cong \left[ \frac{P_t G_t G_r \lambda^2 \sigma}{(4\pi)^3 S_{\text{min}}} \right]_4^{\frac{1}{4}} \text{ or } \left[ \frac{P_t G_t G_r c^2 \sigma}{(4\pi)^2 S_{\text{min}}} \right]_4^{\frac{1}{4}} \text{ or } \left[ \frac{P_t G_t A_s \sigma}{(4\pi)^2 S_{\text{min}}} \right]_4^{\frac{1}{4}} $$ \[17\]

\[18\] From Section 5-2, Receiver Sensitivity / Noise, $S_{min}$ is related to the noise factors by: $S_{min} = (S/N)_{min}(NF)kT_0B$

The Radar Range Equation for a tracking radar (target continuously in the antenna beam) becomes:

$$ R_{\text{max}} \triangleq \left[ \frac{P_t G_t G_t \lambda^2 \sigma}{(4\pi)^3 (S/N)_{\text{min}} (NF) k T_0 B} \right]_{\frac{1}{4}}^{\frac{1}{4}} $$ \[19\]

P\<sub\>i\</sub\> in equations \[17\] and \[19\] is the peak power of a CW or pulse signal. For pulse signals these equations assume the radar pulse is square. If not, there is less power since P, is actually the average power within the pulse width of the radar signal. Equations \[17\] and \[19\] relate the maximum detection range to S\<sub\>min\</sub\>, the minimum signal which can be detected and processed (the receiver sensitivity). The bandwidth (B) in equation \[19\] is directly related to S\<sub\>min\</sub\>. B is approximately equal to 1/PW. Thus a wider pulse width means a narrower receiver bandwidth which lowers Smin, assuming bandwidth (approximately 1 Hz). Therefore, receiver noise is very low and good sensitivity results (see page 5-2.7). If the radar pulse is narrow, the receiver filter bandwidth must be increased for a match (see page 5-2.8 through 5-2.10), i.e. a One cannot arbitrarily change the receiver bandwidth, since it has to match the transmitted signal. The "widest pulse width" occurs when the signal approaches a CW signal (see page 2-11.5). A CW signal requires a very narrow 1 µs pulse requires a bandwidth of approximately 1 MHz. This increases receiver noise and decreases sensitivity,

If the radar transmitter can increase its PRF (decreasing PRI) and its receiver performs integration over time, an increase in PRF can permit the receiver to "pull" coherent signals out of the noise thus reducing S/N\<sub\>min\</sub\> thereby increasing the detection range. Note that a PRF increase may limit the maximum range due to the creation of overlapping return echoes (see page 2-10.2).

sight/radar horizon (see Section 2-9) well before a typical target faded below S\<sub\>min\</sub\>. Range can also be reduced by losses There are also other factors that limit the maximum practical detection range. With a scanning radar, there is loss if the receiver integration time exceeds the radar's time on target. Many radars would be range limited by line-ofdue to antenna polarization and atmospheric absorption (see Sections 3-2 and 5-1).

### Two-Way Radar Equation (Example)

Assume that a 5 GHz radar has a 70 dBm (10 kilowatt) signal fed through a 5 dB loss transmission line to a transmit/receive antenna that has 45 dB gain. An aircraft that is flying 31 km from the radar has an RCS of 9 m2. What is the signal level at the input to the radar receiver? (There is an additional loss due to any antenna polarization mismatch but that loss will not be addressed in this problem). This problem continues on pages 4-3.12, 4-7.14, and 4-10.8.

Answer: $$ 10\log S = 10\log P_1 + 10\log G_1 + 10\log G_1 + G_0 - 2\alpha_1 $$ (in dB) $\alpha_1 = 20\log f R + K_1 = 20\log (5x31) + 92.44 = 136.25$ dB $G_0 = 10\log \sigma + 20\log f_1 + K_2 = 10\log 9 + 20\log 5 + 21.46 = 44.98$ dB (see Table 1)

$$ \sigma = 10\log \sigma + 20\log f_1 + K_2 = 10\log 9 + 2\log 5 + 21.46 = 44.98 \, dB \, (see Table 1) $$

(Note: The aircraft transmission line losses (-5 dB) will be combined with the antenna gain (45 dB) for both receive and transmit paths of the radar)

$$ 10\log S = 70 + 40 + 40 + 44.98 - 2(136.25) = -77.52 \text{ dBm } @ 5 \text{ GHz} $$

The answer changes to -80.44 dBm if the tracking radar operates at 7 GHz provided the antenna gains and the aircraft RCS are the same at both frequencies.

$$ \alpha_1 = 20\log{(7x31)} + 92.44 = 139.17 \,\mathrm{dB}, \quad G_a = 10\log{9} + 20\log{7} + 21.46 = 47.9 \,\mathrm{dB} $$ (see Table 1) 10log S = 70 + 40 + 40 + 47.9 - 2(139.17) = -80.44 dBm @ 7 GHz

Table 1. Values of the Target Gain Factor (G\<sub\>o\</sub\>) in dB for Various Values of Frequency and RCS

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
<th>% रू</th>
<th>45.36</th>
<th>44.98 45.44 55.44</th>
<th>41,46 51.46</th>
<th>9 10 100 1,000 10,000</th>
<th>RCS - Square meters</th>
</tr>
&#10;<tr>
<td>57.02</td>
<td>54.48 57.02</td>
<td>58.36 61.46</td>
<td>55.44<br />
58.36<br />
61.46</td>
<td>41.46<br />
55.44<br />
58.36<br />
61.46</td>
<td>100<br />
41.46<br />
55.44<br />
58.36<br />
61.46</td>
</tr>
<tr>
<td></td>
<td>48.46<br />
54.48</td>
<td></td>
<td>44.98</td>
<td></td>
<td></td>
</tr>
<tr>
<td>25.36<br />
28.46<br />
34.48</td>
<td></td>
<td></td>
<td>5 GHz</td>
<td>1 GHz<br />
5 GHz</td>
<td>Frequency (GHz) 1 GHz 5 GHz</td>
</tr>
</tbody>
</table>

Note: Shaded values were used in the examples.

### ALTERNATE TWO-WAY RADAR EQUATION

In this section the same radar equation factors are grouped differently to create different constants as is used by some

### TWO-WAY RADAR EQUATION (MONOSTATIC)

Peak power at the radar receiver input is: $P_r = \frac{P_r G_r G_r \lambda^2 \sigma}{(4\pi)^3 R^4} = \frac{P_r G_r G_r \sigma^2}{(4\pi)^3 f^2 R^4}$

(Note: $\lambda = \frac{c}{f}$ and $\sigma$ is RCS) \[1\]

\* Keep $\lambda$ or c, $\sigma$ , and R in the same units. On reducing the above equation to log form we have:

or: $10\log P_r = 10\log P_t + 10\log G_t + 10\log G_r \cdot \alpha_2$ (in dB)

Where: $\alpha_2 = 20\log f_1 R^2 - 10\log \sigma + K_3$ , and $K_3 = -10\log c^2/(4\pi)^3$

Note: Losses due to antenna polarization and atmospheric absorption (Sections 3-2 and 5-1) are not included in these equations.

K\<sub\>3\</sub\> Values:

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| (dB) | Range | $f_1$ in MHz | $f_1$ in GHz | $f_1$ in MHz | $f_1$ in GHz |
|  | Units | o in m <sup>2</sup> | o in m <sup>2</sup> | o in ft <sup>2</sup> | o in ft <sup>2</sup> |
|  | NA | 114.15 | 174.15 | 124.47 | 184.47 |
|  | km | 103.44 | 163.44 | 113.76 | 173.76 |
|  | 8 | -16.56 | 43.44 | 6.24 | 53.76 |
|  | ጀ | -18.1 | 41.9 | -7.78 | 52.22 |
|  | \# | -37.2 | 22.8 | -26.88 | 33.12 |

In the last section, we had the basic radar equation given as equation \[6\] and it is repeated as equation \[1\] in the table on the previous page.

like terms which was done to form equation \[6\] there. Rather, we regrouped the factors of equation \[5\]. This resulted In section 4-4, in order to maintain the concept and use of the one-way space loss coefficient, $\alpha_1$ , we didn't cancel in two minus $\alpha_1$ terms and we defined the remaining term as G\<sub\>o\</sub\>, which accounted for RCS (see equation \[8\] and \[9\]).

Some authors take a different approach, and instead develop an entirely new single factor $\alpha_2$ , which is used instead of the combination of $\alpha$ , and $G_{\alpha}$ .

If equation \[1\] is reduced to log form, (and noting that $$ f=c/\lambda $$ ) it becomes: 10log P <sub>r</sub> = 10log P <sub>t</sub> + 10log G <sub>t</sub> + 10log G <sub>r</sub> - 20log (fR <sup>2</sup> ) + 10log $\sigma$ + 10log ( $c^2/(4\pi)^3$ )

We now call the last three terms on the right minus $\alpha_2$ and use it as a single term instead of the two terms $\alpha_1$ and G,. The concept of dealing with one variable factor may be easier although we still need to know the range, frequency and radar cross section to evaluate α\<sub\>2\</sub\>. Additionally, we can no longer use a nomograph like we did in computing α\<sub\>1\</sub\> and visualize a two-way space loss consisting of two times the one-way space loss, since there are now three variables vice two.

Equation \[2\] reduces to: $$ 10\log P_r = 10\log P_t + 10\log G_t + 10\log G_r - \alpha_2 $$ (in dB) \[3\]  
Where $\alpha_2 = 20\log (f_1R^2) - 10\log \sigma + K_3$ and where $f_1$ is the MHz or GHz value of frequency and $$ K_3 = -10\log (c^2/(4\pi)^3) + 20\log (conversion for Hz to MHz or GHz) + 40\log (Range unit conversions if not in $$

meters) - 20log (RCS conversions for meters to feet)

The values of K\<sub\>3\</sub\> are given on the previous page.

Comparing equation \[3\] to equation \[10\] in Section 4-4, it can be seen that $\alpha_2 = 2\alpha_1 - G_o$ .

### TWO-WAY RADAR EQUATION (BISTATIC)

### TWO-WAY RADAR EOUATION (BISTATIC)

Peak power at the radar receiver input is: \$P_r = \frac{P_t G_t G_r \lambda^2 \sigma}{(4\pi)^3 R\_{IR}^2 R\_{IR}^2} = \frac{P_t G_t G}{(4\pi)^3 f^2 R\_{IR}^2 R\_{IR}^2} = \frac{\sigma c^2}{(4\pi)^3 f^2 R\_{IR}^2 R\_{IR}^2} \right\]^\*\$ \* keep $\lambda$ or c, $\sigma$ , and R in the same units

10 log $P_r = 10 \log P_t + 10 \log G_t + 10 \log G_r + 10 \log \sigma - 20 \log f + 20 \log c - 30 \log 4\pi - 20 \log R_{rx} - 20 \log R_{Rx}$ On reducing the above equation to log form we have:

or in simplified terms: 1010g P\<sub\>r\</sub\> = 1010g P\<sub\>t\</sub\> + 1010g G\<sub\>t\</sub\> + 1010g G\<sub\>r\</sub\> + G\<sub\>o\</sub\> - $\alpha_{Tx}$ - $\alpha_{Rx}$ (in dB)

Where $\alpha_{Tx}$ corresponds to transmitter to target loss and $\alpha_{Rx}$ corresponds to target to receiver loss. Note: Losses due to antenna polarization and atmospheric absorption (Sections 3-2 and 5-1) are not included in these equations.

|  |  |  |  |
|----|----|----|----|
| Target gain factor, $G_g = 10\log \sigma + 20\log f_1 + K_2$ (in dB) | One-way free spa | ce loss, and or Rx = | 20log (f 1R <sub>Tx or Rx</sub> ) + K <sub>1</sub> (in dB) |
| K. Values | K. Values | Range f. in | MH, f. in GH, |

$f_1$ in GHz $\underline{K}_2 = 21.46$ $f_1$ in MHz $\underline{K}_2 =$ -38.54 RCS ( $\sigma$ ) (units) m\<sup\>2\</sup\> fr\<sup\>2\</sup\>

Ka ZM A\<sub\>1\</sub\> values (dB)

92.45 32.45 31.67

-28.33

$\frac{K_1}{37.8}$ 32.45

### BISTATIC RADAR

There are also true bistatic radars - radars where the transmitter and receiver are in different locations as is depicted in Figure 1. The most commonly encountered bistatic radar application is the semi-active missile. The transmitter is located on, or near, the launch platform (surface or airborne), and the receiver is in the missile which is somewhere between the launch platform and the target.

The transmitting and receiving antennas are not the same and are not in the same location. Because the target-to-radar range is different from the target-to-missile range, the target-to-radar and target-to-missile space losses are different.

[Figure, page 242]

[Figure, page 242]

Figure 1. Bistatic Radar Visualized

4-6.2

The peak power at the radar receiver input is:

$$ P_r = \frac{P_r G_r \Lambda^2 \sigma}{(4\pi)^3 R_R^2 R_R^2} = P_r G_r G_r \left[ \frac{\sigma C^2}{(4\pi)^3 f^2 R_R^2 R_R^2} \right] \qquad (\text{Note: } \lambda = \frac{C}{f} \text{ and } \sigma = RCS) $$

Ξ

\* Keep $\lambda$ or c, $\sigma$ , and R in the same units.

On reducing the above equation to log form we have:

10log $$ P_r = 10\log P_t + 10\log G_t + 10\log G_r + 10\log \sigma - 20\log f + 20\log c - 30\log 4\pi - 20\log R_{Tx} - 20\log R_{Rx} $$ or in simplified terms:

$$ 10\log P_r = 10\log P_t + 10\log G_t + 10\log G_r + G_o \cdot \alpha_{Tx} \cdot \alpha_{Rx} \quad \text{(in dB)} $$ \[3\]

Where $$ \alpha_{1x} $$ corresponds to transmitter to target loss and $\alpha_{Rx}$ corresponds to target to receiver loss, or: $\alpha_{Tx} = 20\log(f_1T_{Tx}) + K_1$ (in dB) and $\alpha_{Rx} = 20\log(f_1T_{Rx}) + K_1$ (in dB)

with $K_1$ values provided on page 4-6.1 and with $f_1$ being the MHz or GHz value of frequency.

Therefore, the difference between monostatic and bistatic calculations is that two a's are calculated for two different ranges and different gains may be required for transmit and receive antennas.

To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain.

As shown in Figure 2, it should also be noted that the bistatic RCS received by the missile is not always the same as the monostatic RCS. In general, the target's RCS varies with angle. Therefore, the bistatic RCS and monostatic RCS will be equal for receive and transmit antennas at the same angle to the target (but only if all three are in a line, as RCS also varies with elevation angle).

[Figure, page 244]

Figure 2. Bistatic RCS Varies

### JAMMING TO SIGNAL (J/S) RATIO - CONSTANT POWER \[SATURATED\] JAMMING

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>JAMMING TO SIGNAL (J/S) RATIO (BISTATIC) <em>R</em><sub><em>T</em><em>x</em></sub> is the range from the radar transmitter to the target. See note (1).</th>
<th>One-way free space loss (dB) <em>α</em><sub>1<em>x</em></sub> or <em>α</em><sub>1<em>x</em></sub> = 20log (<em>f</em><sub>1</sub><em>R</em>) + <em>K</em><sub>1</sub></th>
<th>ee space log (<em>f</em><sub>1</sub>)</th>
<th>ss (dB)<br />
R) + K <sub>1</sub></th>
</tr>
&#10;<tr>
<td><em>J</em>/<em>S</em> = (<em>P</em><sub><em>j</em></sub><em>G</em><sub><em>j</em><em>a</em></sub>4<em>π</em><em>R</em><sub><em>r</em><em>x</em></sub><sup>2</sup>)/(<em>P</em><sub><em>t</em></sub><em>G</em><sub><em>t</em></sub><em>σ</em>) (ratio form) * or:</td>
<td><em>K</em><sub>1</sub> Values (dB): Range <em>f</em><sub>1</sub> in N</td>
<td>(db): <em>f</em><sub>1</sub> in MHz</td>
<td><em>f</em><sub>1</sub> in GHz</td>
</tr>
<tr>
<td>10log <em>J</em>/<em>S</em> = 10log <em>P</em><sub><em>j</em></sub> + 10log <em>G</em><sub><em>j</em><em>a</em></sub> − 10log <em>P</em><sub><em>t</em></sub> − 10log <em>G</em><sub><em>t</em></sub> − 10log <em>σ</em><sup>*</sup> + 10.99 dB + 20log <em>R</em><sub>1<em>x</em></sub><sup>*</sup></td>
<td>NM</td>
<td>$$ \frac{1}{NM} \frac{\Delta_1}{37.8} = \frac{\Delta_1}{97.8} $$ NM 37.8 97.8</td>
<td><u>№</u> 1 = 97.8</td>
</tr>
<tr>
<td>If simplified radar equations developed in previous sections are used: see note (2)</td>
<td>n k</td>
<td>32.45<br />
-27.55</td>
<td>92.45<br />
32.45</td>
</tr>
<tr>
<td>10log <em>J</em>/<em>S</em> = 10log <em>P</em><sub><em>j</em></sub> + 10log <em>G</em><sub><em>j</em><em>a</em></sub> − 10log <em>P</em><sub><em>t</em></sub> − 10log <em>G</em><sub><em>t</em></sub> − <em>G</em><sub><em>o</em></sub> + <em>α</em><sub><em>T</em><em>x</em></sub> (in dB)</td>
<td><strong>#</strong></td>
<td>-37.87</td>
<td>22.13</td>
</tr>
</tbody>
</table>

This section derives the J/S ratio from the one-way range equation for J and the two-way range equation for S, and deals exclusively with active (transmitting) ECM devices or systems. Furthermore, the only purpose of the ECM considered is to prevent, delay, or confuse the radar processing of target information.

any type of active ECM is commonly called "jamming", and the calculations of ECM signal in the radar compared to the target signal in the radar commonly refer to the "jamming-to-signal" ratio ("J-to-S" ratio). Therefore this section uses the By official definition, ECM can be either Jamming or Deception. This may be somewhat confusing because almost common jargon and the term "jammer" refers to any ECM transmitter, and the term "jamming" refers to any ECM transmission, whether Deception or Concealment.

uses ECM to swamp the radar receiver and hide the targets. Concealment (Jamming) usually uses some form of noise Jamming: "Official" jamming should more aptly be called Concealment or Masking. Essentially, Concealment as the transmitted ECM signal. In this section, Concealment will be called "noise" or "noise jamming".

Deception: Deception might be better called Forgery. Deception uses ECM to forge false target signals that the radar receiver accepts and processes as real targets.

"J" designates the ECM signal strength whether it originates from a noise jammer or from a deception ECM

Basically, there are two different methods of employing active ECM against hostile radars:

### Self Protection ECM Support ECM

For most practical purposes, Self Protection ECM is usually Deception and Support ECM is usually noise jamming. As the name implies, Self Protection ECM is ECM that is used to protect the platform that it is on. Self Protection ECM is often called "self screening jamming", and also "DECM", which is an acronym for either "Defensive ECM" or "Deception ECM". The top half of Figure 1 shows self screening jamming (DECM).

The bottom half of Figure 1 illustrates escort jamming which is a special case of support jamming. If the escort platform is sufficiently close to the target, the J-to-S calculations are the same as for DECM.

[Figure, page 247]

[Figure, page 247]

Figure 1. Self Protection and Escort Jamming

[Figure, page 248]

Support ECM is ECM radiated from one platform and is used to protect other platforms.

Figure 2 illustrates two cases of support jamming - stand-off jamming (SOJ) and stand-in jamming (SIJ).

For SOJ the support jamming platform is maintaining an orbit at a long range from the radar - usually beyond weapons range. For SII, a remotely piloted vehicle is orbiting very close to the victim radar. Obviously, the jamming power required for the SOJ to screen a target is much greater than the jamming power required for the SIJ to screen the same target.

Figure 2. Support Jamming

When factoring ECM into the radar equation, the quantities of greatest interest are "J-to-S" and Burn-Through Range.

"J-to-S" is the ratio of the signal strength of the ECM signal (J) to the signal strength of the target return signal (S). It is expressed as "J/S" and, in this section, is always in dB. J usually (but not always) must exceed S by some amount to be effective, therefore the desired result of a J/S calculation in dB is a positive number. Burn-through Range is the radar to target range where the target return signal can first be detected through the ECM and is usually slightly farther than crossover range where J=S. It is usually the range where the J/S just equals the minimum effective J/S (See Section 4-8).

function of "J-to-S". The magnitude of the "J-to-S" required for effectiveness is a function of the particular ECM technique and of the radar it is being used against. Different ECM techniques may very well require different "J-to-S" ratios against the same radar. When there is sufficient "J-to-S" for effectiveness, increasing it will rarely increase the effectiveness at a given range. Because modern radars can have sophisticated signal processing and/or ECCM capabilities, in certain radars too much "J-to-S" could cause the signal processor to ignore the jamming, or activate special anti-jamming modes. Increasing "J-to-S" (or the jammer power) does, however, allow the target aircraft to get much closer to the threat radar The significance of "J-to-S" is sometimes misunderstood. The effectiveness of ECM is not a direct mathematical before burn-through occurs, which essentially means more power is better if it can be controlled when desired.

IMPORTANT NOTE. If the signal S is CW or PD and the Jamming J is amplitude modulated, then the J used in the formula has to be reduced from the peak value (due to sin x/x frequency distribution). The amount of reduction is dependent upon how much of the bandwidth is covered by the jamming signal. To get an exact value, integrals would have to be taken over the bandwidth. As a rule of thumb however;

If the frequency of modulation is greater than the BW of the tracking radar reduce J/S by 20 Log(duty cycle), If the frequency of modulation is less than the BW of the tracking radar reduce 1/S by 10 Log(duty cycle).

For example; if your jamming signal is square wave chopped (50% duty cycle) at a 100 Hz rate while jamming a 1 kHz bandwidth receiver, then the J/S is reduced by 3 dB from the maximum. If the duty cycle was 33%, then the reduction would be 4.8 dB. If the 50% and 33% duty cycle jamming signals were chopped at a 10 kHz (vice the 100 Hz) rate, the rule of thumb for jamming seen by the receiver would be down 6 dB and 9.6 dB, respectively, from the maximum since the 10 kHz chopping rate is greater than the 1 kHz receiver BW.

### J/S for DECM vs. MONOSTATIC RADAR

Figure 3 is radar jamming visualized. The Physical concept of Figure 3 shows a monostatic radar that is the same as Figure 1, Section 4-4, and a jammer (transmitter) to radar (receiver) that is the same as Figure 3, Section 4-3. In other words, Figure 3 is simply the combination of the previous two visual concepts where there is only one receiver (the radar's).

[Figure, page 250]

Figure 3. Radar Jamming Visualized

The equivalent circuit shown in Figure 4 applies to jamming monostatic radars with either DECM or support ECM. For DECM (or escort) v.s. a monostatic radar, the jammer is on the target and the radar receive and transmit antennas are collocated so the three ranges and three space loss factors $(\alpha's)$ are the same.

[Figure, page 251]

Figure 4. Monostatic Radar ECM Equivalent Circuit

J-S Ratio (Monostatic) The ratio of the power received (Pr. or J) from the jamming signal transmitted from the target to the power received (P\<sub\>2\</sub\> or S) from the radar skin return from the target equals J/S.

From the one way range equation on page 4-3.1: $$ P_{rl} $$ or $J = \frac{P_f G_{\mu} G_r \lambda^2}{(4\pi R)^2}$ \[1\]

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain.

From the two way range equation on page 4.4.1: $$ P_{r2} $$ or $S = \frac{P_r G_r G_r \lambda^2 \sigma}{(4\pi)^3 R^4}$

\[2\]

$$ \frac{J}{S} = \frac{P_f G_{\mu} G_r \lambda^2 (4\pi)^3 R^4}{P_f G_r \lambda^2 \sigma (4\pi R)^2} = \frac{P_f G_{\mu} 4\pi R^2}{P_f G_r \sigma} \qquad (ratio form) $$ \[3\]

\* Keep R and \sigma in the same units.

S

On reducing the above equation to log form we have:

10log J/S = 10log $$ P_j $$ + 10log $G_{ja}$ - 10log $P_t$ - 10log $G_t$ - 10log $\sigma$ + 10log $4\pi$ + 20log $R$ \[4\]

\[5\]

10log J/S = 10log $$ P_j $$ + 10log $G_{ja}$ - 10log $P_i$ - 10log $G_i$ - 10log $\sigma$ + 10.99 dB + 20log R  
Note: Neither $f$ nor $\lambda$ terms are part of the final form of equation \[3\] and equation \[5\].

ö

7 7 0

∞

J/S Calculations (Monostatic) Using a One Way Free Space Loss - The simplified radar equations developed in previous sections can be used to express J/S.

From the one way range equation page 4-3.1:

10log ( $$ P_{r1} $$ or $J$ ) = 10log $P_j$ + 10log $G_{ja}$ + 10log $G_r$ - $\alpha_1$ (in dB) \[6\]

From the two way range equation on page 4.4.1:

10log ( $$ P_{t2} $$ or S) = 10log $P_t$ + 10log $G_t$ + 10log $G_t$ + G <sub>o</sub> - $2\alpha_1$ (in dB)

10log (J/S) = 10log $$ P_j $$ + 10log $G_{ja}$ - 10log $P_t$ - 10log $G_t$ - $G_\sigma$ + $\alpha_1$ (in dB)

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain. The $20\log f_1$ term in -G, cancels the $20\log f_1$ term in $\alpha_1$ .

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
<td>Target gain factor, <em>G</em><sub><em>σ</em></sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub> (in dB)</td>
<td>One-way fr</td>
<td>ee space loss,</td>
<td><em>α</em><sub>1</sub> = 20log <em>G</em></td>
<td>One-way free space loss, <em>α</em><sub>1</sub> = 20log (<em>f</em><sub>1</sub><em>R</em>) + <em>K</em><sub>1</sub> (in dB)</td>
</tr>
<tr>
<td><em>K</em><sub>2</sub> Values (dB) RCS ( <em>σ</em> ) <em>f</em><sub>1</sub> in MHz <em>f</em><sub>1</sub> in GHz (dB) $\frac{K_2}{m^2} = \frac{K_2}{38.54} = \frac{K_2}{21.46}$ ft <sup>2</sup> -48.86 11.14</td>
<td>K <sub>1</sub> Values<br />
(dB)</td>
<td>Range<br />
(units)<br />
NM<br />
km<br />
m</td>
<td>f <sub>1</sub> in MHz K <sub>1</sub> = 37.8 32.45 -27.55 -28.33</td>
<td><em>f</em><sub>1</sub> in GHz $$ \frac{K_1}{4} = \frac{1}{97.8} $$ 92.45 32.45 31.67</td>
</tr>
<tr>
<td></td>
<td></td>
<td>¥</td>
<td>-37.87</td>
<td>22.13</td>
</tr>
</tbody>
</table>

### J/S for DECM vs. BISTATIC RADAR

The semi-active missile illustrated in Figure 5 is the typical bistatic radar which would require the target to have self protection ECM to survive. In this case, the jammer is on the target and the target to missile receiver range is the same as the jammer to receiver range, but the radar to target range is different. Therefore, only two of the ranges and two of the $\alpha$ 's (Figure 6.) are the same.

In the following equations:

$_{\text{Ix}}$ = The one-way space loss from the radar transmitter to the target for range $R_{\text{Ix}}$

= The one-way space loss from the target to the missile receiver for range R\<sub\>Rx\</sub\> g R

[Figure, page 254]

Figure 5. Bistatic Radar common range cancels, so both J/S equations are left with an $R_{Tx}^2$ or 20 log $R_{Yx}$ term. Since in the monostatic case $R_{Tx} = R_{Rx}$ and $\alpha_{Tx} = \alpha_{Rx}$ , only R or $\alpha_1$ is used in the equations. Therefore, the bistatic J/S equations \[11\], \[13\], or \[14\] Like the monostatic radar, the bistatic jamming and reflected target signals travel the same path from the target and enter the receiver (missile in this case) via the same antenna. In both monostatic and bistatic J/S equations this will work for monostatic J/S calculations, but the opposite is only true if bistatic R\<sub\>tx\</sub\> and $\alpha_{tx}$ terms are used for R or $\alpha_1$ terms in monostatic equations \[3\], \[5\], and \[8\].

The equivalent circuit shown in Figure 6 applies to jamming bistatic radar. For DECM (or escort) vs. a monestatic radar, the jammer is on the target and the radar receive and transmit antennas are at separate locations so only two of the three ranges and two of the three space loss factors $(\alpha's)$ are the same.

[Figure, page 255]

Figure 6. Bistatic Radar ECM Equivalent Circuit

J-to-S Ratio (Bistatic) When the radar's transmit antenna is located remotely from the receiving antenna (Figure 6), the ratio of the power received (P1 or J) from the jamming signal transmitted from the target to the power received (P2 or S) from the radar skin return from the target equals J/S. For jammer effectiveness J normally has to be greater than S.

From the one way range equation on page 4-3.1: $$ P_{rl} $$ or $J = \frac{P_j G_{\mu} G_r \lambda^2}{(4\pi R_{\mu})^2}$ (R <sub>Jx</sub> = R <sub>Rx</sub> ) \[9\]

From the two way range equation on page 4.4.1: $$ P_{i,2} $$ or $S = \frac{P_i G_i G_i \lambda^2 \sigma}{(4\pi)^3 R_{i,x}^2 R_{i,x}^2}$ \[10\]

$$ \frac{J}{S} = \frac{P_{j}G_{\mu}G_{r}\lambda^{2}(4\pi)^{3}R_{rx}^{2}}{P_{i}G_{r}^{2}\lambda^{2}\sigma(4\pi R_{rx})^{2}} = \frac{P_{j}G_{\mu}^{2}4\pi R_{rx}^{2}}{P_{i}G_{i}\sigma} \qquad (ratio form) $$ \[11\]

S

\* Keep R and o in the same units.

On reducing the above equation to log form we have:

ö

$$ 10\log J/S = 10\log P_j + 10\log G_{ja} - 10\log P_t - 10\log G_t - 10\log \sigma + 10\log 4\pi + 20\log R_{tx} $$ \[12\]  
$$ 10\log J/S = 10\log P_j + 10\log G_{ja} - 10\log P_t - 10\log G_t - 10\log \sigma + 10.99 \, dB + 20\log R_{tx} $$ \[13\]

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain. Neither f nor A terms are part of the final form of equation \[11\] and equation \[13\].

1-7.12

Bistatic J/S Calculations (Bistatic) Using a One Way Free Space Loss - The simplified radar equations developed in previous sections can be used to express J/S.

From the one way range equation page 4-3.1:

10log $$ (P_{r1} \text{ or } J) = 10log P_j + 10log G_{ja} + 10log G_r - \alpha_{Rx} $$ (all factors dB)

\[14\]

From the two way range equation on page 4-4.1:

10log ( $$ P_{r2} $$ or $S$ ) = 10log $P_t$ + 10log $G_t$ + 10log $G_r$ + $G_o$ - $\alpha_{Tx}$ - $\alpha_{Rx}$ (all factors dB) \[15\]  
10log (J/S) = 10log $P_j$ + 10log $P_t$ - 10log $P_t$ - 10log $G_t$ - $G_o$ + $\alpha_{Tx}$ (all factors dB) \[16\]

Note: To avoid having to include additional terms for these calculations, always combine any transmission line loss with antenna gain. The $20\log f_1$ term in -G, cancels the $20\log f_1$ term in $\alpha_1$ .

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
<th>Target</th>
<th>gain factor,</th>
<th><em>G</em><sub><em>σ</em></sub> = 10log <em>σ</em></th>
<th>l'arget gain factor, <em>G</em><sub><em>σ</em></sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub> (in dB)</th>
<th>2 (in dB)</th>
<th>(Lap</th>
<th>One-w</th>
<th>One-way free space loss <em>α</em><sub><em>I</em><em>X</em> or <em>R</em><em>x</em></sub> = 20log <em>f</em><sub>1</sub><em>R</em><sub><em>I</em><em>X</em> or <em>R</em><em>x</em></sub> + <em>K</em><sub>1</sub> (in dB)</th>
<th>s<br />
K <sub>1</sub> (in dB)</th>
</tr>
<tr>
<th>K <sub>2</sub> Values<br />
(dB)</th>
<th>RCS (a) (units) m <sup>2</sup> fr <sup>2</sup></th>
<th><em>f</em><sub>1</sub> in MHz $$ \frac{K_2}{8.2} = -38.54 $$ −48.86</th>
<th><em>f</em><sub>1</sub> in GHz $$ \frac{K_2}{21.46} = 11.14 $$</th>
<th></th>
<th>K <sub>1</sub> Values<br />
(dB)</th>
<th>Range (units) NM km m yd</th>
<th><em>f</em><sub>1</sub> in MHz $$ \frac{K_1}{37.8} = 32.45 $$ -27.55 -28.33</th>
<th><em>f</em><sub>1</sub> in GHz $$ \frac{K_1}{Y_1} = 97.8 $$ 92.45 32.45 31.67 22.13</th>
</tr>
&#10;</tbody>
</table>

### Saturated J/S (Monostatic) Example (Constant Power Jamming)

45 dB gain. An aircraft is flying 31 km from the radar. The aft EW antenna has -1 dB gain and a 5 dB line loss to the Assume that a 5 GHz radar has a 70 dBm signal fed through a 5 dB loss transmission line to an antenna that has EW receiver (there is an additional loss due to any antenna polarization mismatch but that loss will not be addressed in The jammer feeds a 10 dB loss transmission line which is connected to an antenna with a 5 dB gain. If the RCS of the this problem). The aircraft has a jammer that provides 30 dBm saturated output if the received signal is above -35 dBm. aircraft is 9 m², what is the J/S level received by the tracking radar?

-32.3 dBm @ 5 GHz. Since the received signal is above -35 dBm, the jammer will operate in the saturated mode, and Answer: The received signal at the jammer is the same as the example on page 4-3.12, i.e. answer (1) = equation \[5\] can be used. (See page 4-10.8 for an example of a jammer operating in the linear region.)

$$ 10\log J/S = 10\log P_j + 10\log G_{ja} - 10\log P_t - 10\log G_t - 10\log \sigma + 10.99 dB + 20\log R $$

Note: the respective transmission line losses will be combined with antenna gains, i.e. -5 + 45 = 40 dB & -10 +5 = -5 dB.

$$ 10\log J/S = 30 - 5 - 70 \text{ Je} 40 - 9.54 + 10.99 + 89.8 = 6.25 \text{ dB } @ 5 \text{ GHz}^* $$

\* The answer is still 6.25 dB if the tracking radar operates at 7 GHz provided the antenna gains and the aircraft RCS are the same at both frequencies.

In this example, there is inadequate jamming power at each frequency if the J/S needs to be 10 dB or greater to be effective. One solution would be to replace the jammer with one that has a greater power output. If the antenna of the aircraft and the radar are not the proper polarization, additional power will also be required (see page 3-2.1).

[Figure, page 258]

### BURN-THROUGH / CROSSOVER RANGE

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>J/S CROSSOVER RANGE (MONOSTATIC) (J = S)</th>
<th>* Keep P <sub>t</sub> &amp; P <sub>j</sub> in same units</th>
</tr>
&#10;<tr>
<td><em>R</em><sub><em>J</em> − <em>S</em></sub> = [(<em>P</em><sub><em>t</em></sub><em>G</em><sub><em>t</em></sub><em>σ</em>)/(<em>P</em><sub><em>j</em></sub><em>G</em><sub><em>j</em><sub>0</sub></sub>4<em>π</em>)]<sup>1/2</sup> (Ratio)*</td>
<td>K. Values (dR):</td>
</tr>
<tr>
<td>or 20 log <em>R</em><sub><em>J</em> = <em>S</em></sub> = 10log <em>P</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>t</em></sub> + 10log <em>σ</em> − 10log <em>P</em><sub><em>j</em></sub> − 10log <em>G</em><sub><em>j</em><em>a</em></sub> − 10.99<em>d</em><em>B</em> *</td>
<td>Hz</td>
</tr>
<tr>
<td>If simplified radar equations already converted to dB are used: 20log <em>R</em><sub><em>J</em> = <em>S</em></sub> = 10log <em>P</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>t</em></sub> + <em>G</em><sub><em>o</em></sub> − 10log <em>P</em><sub><em>j</em></sub> − 10log <em>G</em><sub><em>j</em><em>a</em></sub> − <em>K</em><sub>1</sub> − 20log <em>f</em><sub>1</sub> (in dB)*</td>
<td>Lunits <strong>A</strong><sub>1</sub> = <strong>A</strong><sub>1</sub> = <strong>A</strong><sub>1</sub> = <strong>A</strong><sub>1</sub><br />
m -27.55 32.45<br />
ft -37.87 22.13</td>
</tr>
<tr>
<td>BURN-THROUGH RANGE (MONOSTATIC) The radar to target range where the target return signal (S) can first be detected through</td>
<td>Target gain factor (dB) <em>G</em><sub><em>σ</em></sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub></td>
</tr>
<tr>
<td><em>R</em><sub><em>B</em><em>T</em></sub> = [(<em>P</em><sub><em>t</em></sub><em>G</em><sub><em>t</em></sub><em>σ</em><em>J</em><sub><em>m</em><em>i</em><em>n</em><em>e</em><em>f</em><em>f</em></sub>)/(<em>P</em><sub><em>j</em></sub><em>G</em><sub><em>j</em><em>a</em></sub>4<em>π</em><em>S</em>)]<sup>1/2</sup> (Ratio)*</td>
<td>K <sub>2</sub> Values (dB):</td>
</tr>
<tr>
<td>or 20log <em>R</em><sub><em>B</em><em>T</em></sub> = 10log <em>P</em><sub><em>t</em></sub> + 10log <em>G</em><sub><em>t</em></sub> + 10log <em>σ</em> − 10log <em>P</em><sub><em>j</em></sub> − 10log <em>G</em><sub><em>j</em><em>s</em></sub> + 10log (<em>J</em><sub><em>m</em><em>i</em><em>n</em> <em>e</em><em>f</em><em>f</em></sub>/<em>S</em>) − 10.99 <em>d</em><em>B</em> *</td>
<td><em>K</em><em>C</em><em>S</em>(<em>σ</em>)<em>f</em><sub>1</sub> in MHz in GHz <em>u</em><em>n</em><em>i</em><em>t</em><em>s</em> <em>K</em><sub>2</sub> = <em>K</em><sub>2</sub>=</td>
</tr>
<tr>
<td>If simplified radar equations already converted to dB are used: 2010g R <sub>BT</sub> = 1010gP <sub>t</sub> + 1010gG <sub>t</sub> + G <sub>o</sub> - 1010gP <sub>j</sub> - 1010gG <sub>ja</sub> - K <sub>1</sub> + 1010g(J <sub>min eff</sub> /S) - 2010g f <sub>1</sub> (in dB)* <em>f</em><sub>1</sub> is MHz or GHz value of frequency</td>
<td>m <sup>2</sup> -38.54 21.46<br />
ft <sup>2</sup> -48.86 11.14</td>
</tr>
<tr>
<td>BURN-THROUGH RANGE (BISTATIC) R <sub>rx</sub> is the range from the radar transmitter to the target and is different from R <sub>Rx</sub> which is the range from the</td>
<td>the range from the</td>
</tr>
</tbody>
</table>

target to the receiver. Use Monostatic equations and substitute $R_{Tx}$ for R

### CROSSOVER RANGE and BURN-THROUGH RANGE

To present the values of J and S, (or J/S) over a minimum to maximum radar to target range of interest, equation \[1\], page 4-7.8 which has a slope of 20 log for J vs. range and equation \[2\], page 4-7.8, which has a slope of 40 log for S vs. range are plotted. When plotted on semi-log graph paper, J and S (or J/S) vs. range are straight lines as illustrated in Figure 1.

### Figure 1 is a sample graph it cannot be used for data.

The crossing of the J and S lines (known as crossover) gives the range where J = S (about 1.29 NM), and shows that shorter ranges will produce target signals greater than the jamming signal.

[Figure, page 260]

Figure 1. Sample J and S Graph

4-8.2 where J = S could be the burn-through range, but it usually isn't because normally J/S \> 0 dB to be effective due to the task of differentiating the signal from the jamming noise floor (see receiver sensitivity section). For this example, the J/S required for the ECM to be effective is given as 6 dB, as shown by the dotted line. This required J/S line crosses the The point where the radar power overcomes the jamming signal is known as burn-through. The crossover point jamming line at about 2.8 NM which, in this example, is the burn-through range.

In this particular example, we have: $$ P_t = 80 \text{ dBm} $$ $G_t = 42 \text{ dB}$ $P_j = 50 \text{ dBm}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6 \text{ dB}$ $G_{ja} = 6$

A radar can be designed with higher than necessary power for earlier burn-through on jamming targets. Naturally that would also have the added advantage of earlier detection of non-jamming targets as well.

calculations, always combine any transmission line loss with antenna gain. Note: To avoid having to include additional terms for the following

CROSSOVER AND BURN-THROUGH RANGE EQUATIONS (MONOSTATIC) - To calculate the crossover range or burn-through range the J/S equation must be solved for range. From equation \[3\], page 4.7.8:

ange the $$ J/S $$ equation must be solved for $$ \frac{J}{S} = \frac{P_J G_{\mu a} 4\pi R^2}{P_f G_f \sigma} $$ (ratio form)

Solving for R: $$ R = \sqrt{\frac{P_t G_t \sigma J}{P_f G_{\mu} 4\pi S}} $$ \[1\]

BURN-THROUGH RANGE (MONOSTATIC) - Burn-through Range (Monostatic) is the radar to target range where the target return signal (S) can first be detected through the ECM (J). It is usually the range when the J/S just equals the minimum effective J/S.

$$ R_{BT} = \sqrt{\frac{P_t G_t \sigma J_{\min} q_t}{P_f G_{ba} 4\pi S}} \qquad \text{(burn-through range)} $$

\[2\]

or in dB form, (using 10log $$ 4\pi = 10.99 $$ dB):  
$20\log R_{BT} = 10\log P_t + 10\log G_t + 10\log \sigma - 10\log P_j - 10\log G_{jn} + 10\log (J_{min} en/S) - 10.99$ dB \[3\]

line and the skin return signal's 40 dB/decade power line of Figure 1 occurs for the case where J = S in dB or J/S=1 in RANGE WHEN J/S CROSSOVER OCCURS (MONOSTATIC) - The crossover of the jammer's 20 dB/decade power ratio. Substituting into equation \[1\] yields:

$$ R_{J=S} = \sqrt{\frac{P_i G_i \sigma}{P_j G_{ja} 4\pi}} \qquad \text{(Crossov} $$

(Crossover range)

or in dB form:

20 $$ \log R_{J=S} = 10\log P_t + 10\log G_t + 10\log \sigma - 10\log P_j - 10\log G_{js} - 10.99 dB $$ \[5\]

Note: keep R and o in same units in all equations.

CROSSOVER AND BURN-THROUGH EQUATIONS (MONOSTATIC) USING $\alpha$ - ONE WAY FREE SPACE LOSS -The other crossover burn-through range formulas can be confusing because a frequency term is subtracted (equations \[6\], \[7\] and \[8\]), but both ranges are independent of frequency. This subtraction is necessary because when J/S is calculated directly as previously shown, $\lambda^2$ or $(c/f)^2$ terms canceled, whereas in the simplified radar equations, a frequency term is part of the G, term and has to be cancelled if one solves for R. From equation \[8\], page 4-7.9:

10log J/S = 10log $$ P_j $$ + 10log $G_{ja}$ - 10log $P_t$ - 10log $G_t$ - $G_o$ + $\alpha_1$ (factors in dB) or rearranging: $\alpha_1$ = 10log $P_t$ + 10log $G_t$ + $G_o$ - 10log $P_j$ - 10log $G_{ja}$ + 10log (J/S)

from page 4-4.1: $$ \alpha_1 = 20\log f_1 R_1 + K_1 $$

$$ 20\log R_1 = \alpha_1 - K_1 - 20\log f_1 $$

then substituting for $\alpha_1$ :

20log $$ R_1 = 10log P_t + 10log G_t + G_o - 10log P_j - 10log G_{ja} - K_1 + 10log (J/S) - 20log f_1 $$ (factors in dB)

EQUATION FOR BURN-THROUGH RANGE (MONOSTATIC) - Burn-through occurs at the range when the J/S just equals the minimum effective J/S. G, and K1 are as defined on page 4-8.1.

20log $$ R_{BT} = 10log P_t + 10log G_t + G_o - 10log P_j - 10log G_{ja} - K_1 + 10log (J_{min eff}/S) - 20log f_1 $$ (factors in dB)

EQUATION FOR THE RANGE WHEN J/S CROSSOVER OCCURS (MONOSTATIC) - The J/S crossover range occurs for the case where J = S, substituting into equation \[6\] yields:

2010g $$ R_{J-S} = 1010g P_t + 1010g G_t + G_o - 1010g P_j - 1010g G_{ja} - K_1 - 2010g f_1 $$

### BURN-THROUGH RANGE (BISTATIC)

Bistatic J/S crossover range is the radar-to-target range when the power received (S) from the radar skin return from the target equals the power received (J) from the jamming signal transmitted from the target. As shown in Figure 6, page 4-7.11, the receive antenna that is receiving the same level of J and S is remotely located from the radar's transmit antenna. Bistatic equations \[11\], \[13\], and \[14\] on page 4-7.12 & 13 show that J/S is only a function of radar to target range, therefore J/S is not a function of wherever the missile is in it's flight path provided the missile is in the antenna beam of the target's jammer. The missile is closing on the target at a very much higher rate than the target is closing on the radar, so the radar to target range will change less during the missile flight.

It should be noted that for a very long range air-to-air missile shot, the radar to target range could typically decrease to 35% of the initial firing range during the missile time-of-flight, i.e. A missile shot at a target 36 NM away, may be only 12 NM away from the firing aircraft at missile impact.

4-8.6

[Figure, page 264]

Figure 2 shows both the jamming radiated from the target and the power reflected from the target as a function of radar-to-target range. In this particular example, the RCS is assumed to be smaller, 15 m² vice 18m² in the monostatic case, since the missile will be approaching the target from a different angle. This will not, however, always be the case.

In this plot, the power reflected is:

$$ P_r = \frac{P_t G_t 4\pi \sigma}{(4\pi R)^2} $$

Substituting the values given previously in the example on page 4-8.2, we find that the crossover point is at 1.18 NM (due to the assumed reduction in RCS).

[Figure, page 265]

Figure 2. Bistatic Crossover and Burn-through

\<u\>\[0\</u\>1\]

### CROSSOVER AND BURN-THROUGH RANGE EQUATIONS (BISTATIC)

To calculate the radar transmitter-to-target range where J/S crossover or burn-through occurs, the J/S equation must be solved for range. From equation \[11\] on page 4-7.12:

$$ \frac{J}{S} = \frac{P_j G_{ja}^4 4\pi R_{Tx}^2}{P_j G_i \sigma} \qquad (ratio form) $$

Note: Bistatic equation \[10\] is identical to monostatic equation \[1\] except R\<sub\>1x\</sub\> must be substituted for R and a bistatic RCS (σ) will have to be used since RCS varies with aspect angle. The common explanations will not be repeated in this section.

$R_{R} = \sqrt{\frac{\dot{P_{j}}G_{ja}}{P_{j}G_{ja}}4\pi S}$

Solving for R\<sub\>rx\</sub\>:

BURN-THROUGH RANGE (BISTATIC) - Burn-through Range (Bistatic) occurs when J/S just equals the minimum effective J/S. From equation \[9\]:

$$ R_{1x(BT)} = \sqrt{\frac{P_{f}G_{f}\sigma J_{min} df}{P_{f}G_{jd}4\pi S}} \quad (ratio form) $$

or in dB form:

20log $$ R_{Tx(BT)} = 10log P_t + 10log G_t + 10log G_t + 10log P_j - 10log G_{ja} + 10log (J_{min ext}/S) - 10.99 dB $$ \[11\]

If using the simplified radar equations:

\[12\] $20\log R_{Tx(BT)} = 10\log P_t + 10\log G_t + G_o - 10\log P_j - 10\log G_{ja} - K_1 + 10\log (J_{min} et/S) - 20\log f_1$ (factors in dB) Where G, and K\<sub\>1\</sub\> are defined on page 4-8.1

\[15\]

RANGE WHEN J/S CROSSOVER OCCURS (BISTATIC) - The crossover occurs when J = S in dB or J/S = 1 in ratio.

$$ R_{pt(J-S)} = \sqrt{\frac{P_i G_i \sigma}{P_j G_{pd} 4\pi}} \quad (ratio) $$ \[13\]

or in log form:

2010g $$ R_{Ix(I=S)} = 1010g P_t + 1010g G_t + 1010g \sigma - 1010g P_j - 1010g G_{ja} - 10.99 dB $$

\[14\]

If simplified equations are used (with $G_o$ and $K_1$ as defined on page 4-8.1) we have: $20\log R_{1x(1-S)} = 10\log P_t + 10\log G_t + G_o - 10\log P_j - 10\log G_{j_0} - K_1 - 20\log f_1$ (facto

$$ 20\log R_{IX/I=S)} = 10\log P_t + 10\log G_t + G_o - 10\log P_i - 10\log G_{ia} - K_1 - 20\log f_1 $$ (factors in dB)

Note: keep R and o in same units in all equations.

### DETAILS OF SEMI-ACTIVE MISSILE J/S

Unless you are running a large scale computer simulation that includes maneuvering, antenna patterns, RCS, etc., you will seldom calculate the variation in J/S that occurs during a semi-active missile's flight. Missiles don't fly straight lines at constant velocity. Targets don't either - they maneuver. If the launch platform is an aircraft, it maneuvers too. A missile will accelerate to some maximum velocity above the velocity of the launch platform and then decelerate.

The calculation of the precise variation of J/S during a missile flight for it to be effective requires determination of all the appropriate velocity vectors and ranges at the time of launch, and the accelerations and changes in relative positions during the fly out. In other words, it's too much work for too little return. The following are simplified examples for four types of intercepts.

along the same straight line. The missile velocity is 800 knots In these examples, all velocities are constant, and are all greater than th

ΔJ/S (dB)

J/S (dB)

Intercept Type shown above are examples, not rules of thumb, every intercept will be different. 400 kts. The represents th very high spe opening at m For the maximu target remair

|  |  |  |  |
|----|----|----|----|
| of the launch platform velocity which is assumed to be missile launch occurs at 50 NM | At Launch: 29 | 29 | n/a |
| the AAM tail chase the range from the rador to the |  | At 2 sec. t | At 2 sec. to Intercept: |
| ins constant and so does the J/S. In these examples | AAM Head-on: | 23 | 9- |
| um variation from launch $J/S$ is $\pm$ 6 dB. That | SAM Incoming Target: | 25 | -4 |
| peed (AAM head on) and the radar to target range | AAM Tail Chase: | 56 | 0 |
| moderate speed (SAM outbound target). The values SAM Outbound Target: | SAM Outbound Target: | 35 | +6 |

could be plotted showing J and S vs. radar to target range, or J and S vs. missile to target range, or even J/S vs. time of flight. If the J/S at launch is just barely the minimum required for effectiveness, and increasing it is difficult, then a Even for the simplified linear examples shown, graphs of the J and S will be curves - not straight lines. Graphs detailed graph may be warranted, but in most cases this isn't necessary.

### SUPPORT JAMMING

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>MAIN LOBE JAMMING TO SIGNAL (J/S) RATIO (For SOJ/SIJ)</th>
<th>Target gain factor,</th>
</tr>
&#10;<tr>
<td><em>J</em>/<em>S</em> = (<em>P</em><sub><em>j</em></sub><em>G</em><sub><em>j</em><em>a</em></sub>4<em>π</em><em>R</em><sub><em>r</em><em>x</em></sub><sup>4</sup>)/(<em>P</em><sub><em>t</em></sub><em>G</em><sub><em>t</em></sub><em>σ</em>[<em>B</em><em>W</em><sub><em>J</em></sub>/<em>B</em><em>W</em><sub><em>R</em></sub>]<em>R</em><sub><em>l</em><em>x</em></sub><sup>2</sup>)(<em>r</em><em>a</em><em>t</em><em>i</em><em>o</em><em>f</em><em>o</em><em>r</em><em>m</em>)<sup>*</sup></td>
<td><em>G</em><sub>•</sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub> (m dB)<br />
<em>K</em><sub>2</sub> Values (dB):</td>
</tr>
<tr>
<td>$10\log J/S = 10\log P_j - 10\log[BW_J/BW_R] + 10\log G_{ja} - 10\log P_t - 10\log G_t - 10\log \sigma + 10.99 dB + \frac{1}{4}$<br />
40log <em>R</em><sub><em>T</em><em>x</em></sub> − 20log <em>R</em><sub><em>J</em><em>x</em></sub><sup>*</sup></td>
<td>RCS ( <em>σ</em> ) <em>f</em><sub>1</sub> in MHz <em>f</em><sub>1</sub> in GHz (units) <em>K</em><sub>2</sub> = <em>K</em><sub>2</sub>=</td>
</tr>
<tr>
<td>or if simplified radar equations are used:</td>
<td></td>
</tr>
<tr>
<td>(no m) in a point in good with the first of the good o</td>
<td></td>
</tr>
<tr>
<td>SIDE LOBE JAMMING TO SIGNAL (J/S) RATIO (For SOJ/SIJ)</td>
<td>One-way free space loss,</td>
</tr>
<tr>
<td><em>J</em>/<em>S</em> = (<em>P</em><sub><em>j</em></sub><em>G</em><sub><em>j</em><em>a</em></sub><em>G</em><sub><em>r</em>(<em>S</em><em>L</em>)</sub>4<em>π</em><em>R</em><sub><em>r</em><em>x</em></sub><sup>4</sup>)/(<em>P</em><sub><em>t</em></sub><em>G</em><sub><em>t</em></sub><em>G</em><sub><em>r</em>(<em>M</em><em>L</em>)</sub><em>σ</em>[<em>B</em><em>W</em><sub><em>J</em></sub>/<em>B</em><em>W</em><sub><em>R</em></sub>]<em>R</em><sub><em>j</em><em>x</em></sub><sup>2</sup>) (ratio form)*</td>
<td><em>K</em><sub>1</sub> Values (dB):</td>
</tr>
<tr>
<td>10log J/S = 10log P <sub>j</sub> - BF + 10log G <sub>jk</sub> + 10log G <sub>rSL</sub> - 10log P <sub>t</sub> - 10log G <sub>t</sub> - 10log G <sub>r(ML)</sub> + 10 + 10 + 10 + 10 + 10 + 10 + 10 + 1</td>
<td>Range <em>f</em><sub>1</sub> in MHz <em>f</em><sub>1</sub> in GHz (units) <em>K</em><sub>1</sub> = <em>K</em><sub>2</sub> = <em>K</em><sub>1</sub></td>
</tr>
<tr>
<td>TO 30 DE - TOUGG OF + WING KIX - ZUNG KIX</td>
<td>37.8</td>
</tr>
<tr>
<td>or if simplified radar equations are used (in dB)*: 10log <em>J</em>/<em>S</em> = 10log <em>G</em><sub><em>f</em></sub> − 10log <em>G</em><sub><em>f</em>, <em>M</em>, <em>J</em></sub> − <em>G</em><sub><em>o</em></sub> + 2<em>α</em><sub>1</sub></td>
<td>32.45</td>
</tr>
<tr>
<td>Ryr Range from the support jammer transmitter to the radar receiver</td>
<td>m -27.55 32.45<br />
vd -28.33 31.67</td>
</tr>
<tr>
<td>R <sub>Tx</sub> Range between the radar and the target BF 10 Log of the ratio of BW <sub>1</sub> of the noise jammer to BW <sub>R</sub> of the radar receiver</td>
<td></td>
</tr>
<tr>
<td>Gr(SL) Side lobe antenna gain</td>
<td></td>
</tr>
<tr>
<td>Gr/ML) Main lobe antenna gain</td>
<td>* Keep R and <em>σ</em> in same units</td>
</tr>
<tr>
<td><ul>
<li>a <sub>IX</sub> One way free space loss between SOJ transmitter and radar receiver</li>
<li>a <sub>1</sub> One way space loss between the radar and the target</li>
</ul></td>
<td></td>
</tr>
</tbody>
</table>

Figure 1. Radar Antenna Pattern

Support jamming adds a few geometric complexities. A SOJ platform usually uses high gain, directional antennas. Therefore, the jamming antenna must not only be pointed at the victim radar, but there must be alignment of radar, targets, and SOJ platform for the jamming to be effective. Two cases will be described, main lobe-jamming and side-lobe jamming.

Support jamming is usually applied against search and acquisition radars which continuously scan horizontally through a volume of space. The scan could cover a sector or a full 360°. The horizontal antenna pattern of the radar will exhibit a main lobe and side lobes as illustrated in Figure 1.

gain of the main lobe, so calculations of side lobe jamming must use the gain of the side lobe for the radar receive antenna gain, not the gain of the main lobe. Also, because many modern radars employ some form of side lobe blanking or side main lobe and side lobes as illustrated in Figure 1. The target is detected when the main lobe sweeps across it. For main For side lobe jamming, the SOJ platform may be aligned with one or more of the radar's side lobes when the main lobe sweeps the target. The gain of a radar's side lobes are many tens of dB less (usually more than 30 dB less) than the lobe jamming, the SOJ platform and the target(s) must be aligned with the radar's main lobe as it sweeps the target(s). lobe cancellation, some knowledge of the victim radar is required for the employment of side lobe jamming.

[Figure, page 270]

[Figure, page 271]

of frequencies into the receiver circuitry. DECM, by That is, they are filters that allow only a narrow range definition, creates forgeries of the real signal and, ideally, are as well matched to the radar receiver as the real signal. On the other hand, noise jamming probably will not match the radar receiver bandwidth characteristics. Noise jamming is either spot jamming or barrage jamming. As illustrated in Figure 2, spot jamming is simply narrowing the bandwidth of the noise jammer so that as much of the jammer power as possible is in the radar receiver bandwidth. Barrage jamming is using a wide noise bandwidth to cover several radars with one jammer or to compensate for any uncertainty in the radar frequency. In both cases some of the noise power is "wasted" because it is not in the radar receiver filter.

Figure 2. Noise Jamming

RADARS

In the past, noise jammers were often described as having so many "watts per MHz". This is transmitting a noise bandwidth of 200 MHz has 2.5 watts/MHz. Older noise jammers often had noise bandwidths that nothing more than the power of the noise jammer divided by the noise bandwidth. That is, a 500 watt noise jammer were difficult, or impossible, to adjust accurately. These noise jammers usually used manual tuning to set the center the noise bandwidth is selectable, so the noise bandwidth is more a matter of choice than it used to be, and it is possible frequency of the noise to the radar frequency. Modern noise jammers can set on the radar frequency quite accurately and that all of the noise is placed in the victim radar's receiver.

If, in the example above, the 500 watt noise jammer were used against a radar that had a 3 MHz receiver bandwidth, the noise jammer power applicable to that radar would be:

3 MHz x 2.5 watts/MHz = 7.5 watts $$ \rightarrow $$ 38.75 dBm

Ξ

The calculation must be done as shown in equation \[1\] - multiply the watts/MHz by the radar bandwidth first and then convert to dBm. You can't convert to dBm/MHz and then multiply. (See derivation of dB in Section 2-4)

An alternate method for dB calculations is to use the bandwidth reduction factor (BF). The BF is:

$$ BF_{dB} = 10 Log \left[ \frac{BW_J}{BW_R} \right] \tag{2} $$

where: BW, is the bandwidth of the noise jammer, and BW\<sub\>R\</sub\> is the bandwidth of the radar receiver.

then P\<sub\>1\</sub\> is simply 38.75 dBm. If equation \[2\] is used then the jamming equation is written using (P\<sub\>1\</sub\> - BF). All the following The power of the jammer in the jamming equation (P\<sub\>j\</sub\>) can be obtained by either method. If equation \[1\] is used discussion uses the second method. Which ever method is used, it is required that BW\<sub\>1\</sub\> \> BW\<sub\>R\</sub\>. If BW\<sub\>1\</sub\> \< BW\<sub\>R\</sub\>, then all the available power is in the radar receiver and equation \[1\] does not apply and the BF = 0.

calculations, always combine any transmission line loss with antenna gain. Note: To avoid having to include additional terms for the following

### MAIN LOBE STAND-OFF / STAND-IN JAMMING

RPV. Since the jammer is not on the target aircraft, only two of the three ranges and two of the three space loss factors (a's) are the same. Figure 3 differs from the J/S monostatic equivalent circuit shown in Figure 4 on page 4-7.7 in that the The equivalent circuit shown in Figure 3 applies to main lobe jamming by a stand-off support aircraft or a stand-in space loss from the jammer to the radar receiver is different.

[Figure, page 273]

Figure 3. Main Lobe Stand-Off / Stand-In ECM Equivalent Circuit

The equations are the same for both SOJ and SIJ. From the one way range equation on page 4-3.1, and with inclusion of BF losses:

$$ P_{r1} $$ or $J = \frac{P_{J}G_{\mu}G_{\nu}\lambda^{2} BW_{R}}{(4\pi R_{h})^{2} BW_{J}}$ \[3\]

From the two way range equation on page 4.4.1: $$ P_A $$ or $S = \frac{P_i G_i G_i \lambda^2 \sigma}{(4\pi)^3 R_{Ix}^4}$ \[4\]

so $$ \frac{J}{S} = \frac{P_j G_{\mu} G_r \lambda^2 (4\pi)^3 R_{tx}^4 B W_R}{P_i G_r \lambda^2 \sigma (4\pi R_{tx})^2 B W_J} = \frac{P_j G_{\mu} 4\pi R_{tx}^4 B W_R}{P_i G_i \sigma R_{tx}^2 B W_J} $$ (ratio form) \[5\]

Note: Keep R and $\sigma$ in the same units. Converting to dB and using 10 log $4\pi = 10.99$ dB:

$$ 10\log J/S = 10\log P_j - 10\log [BW_j/BW_R] + 10\log G_{ja} - 10\log P_t - 10\log G_t - 10\log \sigma + 10.99 dB + 40\log R_{Tx} - 20\log R_{jx} $$ \[6\]

If the simplified radar equation is used, the free space loss from the SOJ/SIJ to the radar receiver is $\alpha_{1,p}$ then equation \[7\] is the same as monostatic equation \[6\] on page 4-7.9 except $\alpha_{1x}$ replaces $\alpha$ , and the bandwidth reduction factor \[BF\] losses are included:

10log $$ J = 10log P_j - BF + 10log G_{ja} + 10log G_r - \alpha_{Jx} $$ (factors in dB) \[7\]

Since the free space loss from the radar to the target and return is the same both ways, $\alpha_{rx} = \alpha_{rx} = \alpha_1$ , equation \[8\] is the same as monostatic equation \[7\] on page 47.9.

10log S = 10log P <sub>t</sub> + 10log G <sub>t</sub> + 10log G <sub>r</sub> + G <sub>s</sub> - 2 $$ \alpha_1 $$ (factors in dB) \[8\]  
and 10log J/S = 10log P <sub>j</sub> - BF + 10log G <sub>js</sub> - $\alpha_{1s}$ - 10log G <sub>t</sub> - G <sub>s</sub> + 2 $\alpha_1$ (factors in dB) \[9\]

Notice that unlike equation \[8\] on page 4-7.9, there are two different a's in \[9\] because the signal paths are different.

### SIDE LOBE STAND-OFF / STAND-IN JAMMING

The equivalent circuit shown in Figure 4. It differs from Figure 3, (main lobe SOJ/SIJ) in that the radar receiver antenna gain is different for the radar signal return and the jamming.

[Figure, page 275]

Figure 4. Side Lobe Stand-Off / Stand-In ECM Equivalent Circuit is the one on either side of the main lobe, the second side lobe is the next one on either side of the first side lobe, and To calculate side lobe jamming, the gain of the radar antenna's side lobes must be known or estimated. The gain of each side lobe will be different than the gain of the other side lobes. If the antenna is symmetrical, the first side lobe so on. The side lobe gain is G\<sub\>Sta\</sub\>, where the 'n' subscript denotes side lobe number: 1, 2, ..., n.

The signal is the same as main lobe equations \[4\] and \[8\], except $G_r = G_{r(ML)}$

$$ P_{r2} $$ or $S = \frac{P_r G_r G_{rML} \lambda^2 \sigma}{(4\pi)^3 R_{Tx}^4}$ (ratio form)

If simplified radar equations are used: $\frac{73}{1000}$ S = 1000 P, + 1000 G, + 1000 G, ..., + G = 20.

10log S = 10log P <sub>t</sub> + 10log G <sub>t</sub> + 10log G <sub>r(ML)</sub> + G <sub>o</sub> - 2 $$ \alpha_1 $$ (factors in dB)

The jamming equation is the same as main lobe equations \[3\] and \[7\] except $G_r = G_{r(SL)}$ ; $J = P_f G_{rest} A^2 BW_R$ $(4\pi R_{J_x})^2 BW_J$

10log $$ J = 10log P_j - BF + 10log G_{ja} + 10log G_{r(SL)} - \alpha_{Jx} $$ (factors in dB) \[12\]

so $$ \frac{J}{S} = \frac{P_{J}G_{\mu}G_{\nu(SL)} 4\pi R_{Ix}^{4} BW_{R}}{P_{J}G_{\nu(ML)} \circ R_{Ix}^{2} BW_{J}} $$ (ratio form) \[13\]

Note: keep R and $\sigma$ in same units. Converting to dB and using 1010g $4\pi = 10.99$ dB:

$$ 10\log J/S = 10\log P_j - BF + 10\log G_{js} + 10\log G_{r(SL)} - 10\log P_t - 10\log G_t - 10\log G_{r(ML)} - 10\log \sigma + 10.99 \ dB + 40\log R_{Tx} - 20\log R_{Jx} \ [14] $$ (factors in dB)

If simplified radar equations are used:

$$ 10\log J/S = 10\log P_{j} - BF + 10\log G_{j_{k}} + 10\log G_{r(SL)} - \alpha_{j_{k}} - 10\log P_{t} - 10\log G_{t} - 10\log G_{r(ML)} - G_{\sigma} + 2\alpha_{1} \quad (in \, dB) $$

### JAMMING TO SIGNAL (J/S) RATIO - CONSTANT GAIN \[LINEAR\] JAMMING

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>JAMMING TO SIGNAL (J/S) RATIO (MONOSTATIC)</th>
<th></th>
</tr>
&#10;<tr>
<td>$$ \frac{J}{S} = \frac{G_{\mu(Rx)}G_{j}G_{\mu(Rx)}\lambda^{2}}{4\pi\sigma} = \frac{G_{\mu(Rx)}G_{j}G_{\mu(Rx)}c^{2}}{4\pi\sigma f^{2}}  \text{(ratio form)} $$</td>
<td>Target gain factor,<br />
<em>G</em><sub><em>σ</em></sub> = 10log <em>σ</em> + 20log <em>f</em><sub>1</sub> + <em>K</em><sub>2</sub> (in dB)</td>
</tr>
<tr>
<td>G <sub>ja(Rx)</sub> = The Gain of the jammer receive antenna<br />
G <sub>j</sub> = The gain of the jammer<br />
G <sub>ja(Tx)</sub> = The Gain of the jammer transmit antenna</td>
<td>)):<br />
f in MHz <em>f</em></td>
</tr>
<tr>
<td>or 10log <em>J</em>/<em>S</em> = 10log <em>G</em><sub><em>j</em><em>a</em>(<em>R</em><em>x</em>)</sub> + 10log <em>G</em><sub><em>j</em></sub> + 10log <em>G</em><sub><em>j</em><em>a</em>(<em>T</em><em>x</em>)</sub> − 10log (4<em>π</em><em>σ</em>/<em>λ</em><sup>2</sup>) or if simplified radar equations developed in previous sections are used: 10log <em>J</em>/<em>S</em> = 10log <em>G</em><sub><em>j</em><em>a</em>(<em>R</em><em>x</em>)</sub> + 10log <em>G</em><sub><em>j</em></sub> + 10log <em>G</em><sub><em>j</em><em>a</em>(<em>T</em><em>x</em>)</sub> − <em>G</em><sub><em>σ</em></sub>(<em>d</em><em>B</em>)</td>
<td>(units) <em>K</em><sub>2</sub> = <em>K</em><sub>2</sub> = <em>m</em><sup>2</sup> -38.54 21.46 ft <sup>2</sup> -48.86 11.14</td>
</tr>
</tbody>
</table>

Same as the monostatic case except $G_{\sigma}$ will be different since RCS ( $\sigma$ ) varies with aspect angle.

JAMMING TO SIGNAL (J/S) RATIO (BISTATIC)

Note: $\lambda = c/f$

\* Keep $\lambda$ and $\sigma$ in same units.

Since the jammer on the target is amplifying the received radar signal before transmitting it back to the radar, both J and S experience the two way range loss. Figure 1 shows that the range for both the signal and constant gain jamming have a slope that is 40 dB per decade. Once the jamming slope changes to 20 dB per decade since it is only a function of one way space loss and the J/S equations for constant power (saturated) jamming must be used.

Normally the constant gain (linear) region of a repeater jammer occurs only at large distances from the radar and the constant power (saturated) region is reached rapidly as the target approaches the radar. When a constant gain jammer is involved it

[Figure, page 278]

Figure 1. Sample Constant Gain/Constant Power Graph

4-10.2 may be necessary to plot jamming twice - once using J from the constant power (saturated) equation \[1\] on page 4-7.8 and once using the constant gain (linear) equation \[4\], as in the example shown in Figure 1.

### CONSTANT GAIN SELF PROTECTION DECM

of the transmitter (excepting desired ECM modulation). Some jammers also have a constant gain (linear) region. Usually full jammer gain would exceed the maximum available power and the jammer ceases to be constant gain and becomes maximum available (saturated) power output. At some radar to target range, the input signal is sufficiently high that the Most jammers have a constant power output - that is, they always transmit the maximum available power these are coherent repeaters that can amplify a low level radar signal to a power that is below the level that results in

To calculate the power output of a constant gain jammer where:

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| II |  | 11 | II | = The jammer constant gain power output | = The maximum jammer power output | = The jammer receiving line loss; combine with antenna gain $G_{ja(Rx)}$ |
| \$S\_{\rm Ri}\$ | G <sub>ja(Rx)</sub> | 'G | , X | **P** | <u>م</u> ـ | Ļ |

From equation \[10\], Section 4-3, calculate the radar power received by the jammer.

The jammer constant gain power output is: $$ 10\log P_t + 10\log G_t - \alpha_{Tx} + 10\log G_{j_{\mu}(Rx)} $$ (factors in dB) and, by definition:

and, by definition:

$\Xi\Xi$

### MONOSTATIC

The equivalent circuit shown in Figure 2 is different from the constant power equivalent circuit in Figure 4 on page 4-7.7. With constant gain, the jamming signal experiences the gain of the jammer and its antennas plus the same space loss as the radar signal

[Figure, page 280]

Figure 2. Jammer Constant Gain ECM Equivalent Circuit (Monostatic)

4-10.4

Ξ

\<u\>~\</u\>

To calculate J, the one way range equation from page 4-3.1 is used twice:

$$ J = \frac{P_i G_i G_{\mu a(Xx)} \lambda^2}{(4\pi R)^2} \frac{G_j G_{\mu a(Xx)} G_r \lambda^2}{(4\pi R)^2} $$

From the two way range equation on page 4-4.1: $$ S = \frac{P_t G_t G_r \lambda^2 \sigma}{(4\pi)^3 R^4} $$

Terms cancel when combined: $$ \frac{J}{S} = \frac{G_{\rho(x_0)}G_{\rho(x_0)}^2 A_{\rho(x_0)}^2}{4\pi\sigma} $$ Keep $\lambda$ and $\sigma$ in same units

Or in dB form: $$ 10\log J/S = 10\log G_{ja(Rx)} + 10\log G_j + 10\log G_{ja(Tx)} - 10\log (4\pi\sigma/\lambda^2) $$

Since the last term can be recognized as minus G\<sub\>o\</sub\> from equation \[10\] on page 4-4.5, where the target gain factor, G\<sub\>o\</sub\> = 10log $(4\pi\sigma/\lambda^2)$ = 10log $(4\pi\sigma f^2/c^2)$ , it follows that:

10log $$ J/S = 10\log G_{ja(Rx)} + 10\log G_j + 10\log G_{ja(Tx)} - G_\sigma $$ (factors in dB) Target gain factor, $G_\sigma = 10\log \sigma + 20\log f_1 + K_2$ (in dB) $K_2$ Values (dB) $RCS(\sigma)$ $f_1$ in MHz $f_1$ in GHz (dB) $RCS(\sigma)$ $f_2$ in MHz $f_1$ in GHz $\frac{(units)}{f_1}$ $\frac{K_2}{f_2} = \frac{K_2}{48.84}$ 11.46

### BISTATIC

The bistatic equivalent circuit shown in Figure 3 is different from the monostatic equivalent circuit shown in Figure 2 in that the receiver is separately located from the transmitter, R\<sub\>1x\</sub\> \* R\<sub\>kx\</sub\> or R\<sub\>1x\</sub\> and G\<sub\>s\</sub\> will be different since the RCS ( $\sigma$ ) varies with aspect angle.

[Figure, page 282]

Figure 3. Jammer Constant Gain ECM Equivalent Circuit (Bistatic)

4-10.6

\[12\]

\[11\]

\[13\]

To calculate J, the one way range equation from page 4-3.1 is used twice:

$$ J = \frac{P_t G_t G_{\mu(R_t)} \lambda^2}{(4\pi R_{Tx})^2} \frac{G_j G_{\mu(Tx)} G_r \lambda^2}{(4\pi R_{Rx})^2} \qquad (R_{1x} = R_{Rx}) $$

\<u\>6\</u\>

\[10\]

From the two way range equation on page 4-4.1: $$ S = \frac{P_t G_t G_t \lambda^2 \sigma'}{(4\pi)^3 R_{tx}^2 R_{tx}^2} $$ ( $\sigma'$ is bistatic RCS)

Terms cancel when combined: $$ \frac{J}{S} = \frac{G_{\rho(D_0)}G_JG_{\rho(D_0)}\lambda^2}{4\pi\sigma'} $$ Keep $\lambda$ and $\sigma$ in same units

Or in dB form: $$ 10\log J/S = 10\log G_{\mu(Rx)} + 10\log G_j + 10\log G_{\mu(Tx)} - 10\log (4\pi\sigma'/\lambda^2) $$

Since the last term can be recognized as minus G\<sub\>o\</sub\> from equation \[10\] on page 4-4.5, where the target gain factor, G\<sub\>o\</sub\> = 10log $(4\pi\sigma'/\lambda^2)$ = 10log $(4\pi\sigma'f^2/c^2)$ , it follows that:

10log = 10log $$ G_{ja(Rx)} $$ + 10log $G_j$ + 10log $G_{ja(Rx)}$ - $G_\sigma$ (factors in dB) Target gain factor, $G_\sigma$ = 10log $\sigma$ + 20log $f_1$ + $K_2$ (in dB) $K_2$ Values (dB) RCS $(\sigma)$ $f_1$ in MHz $f_1$ in GHz (dB) $\frac{K_2}{mis}$ = $\frac{K_2}{mis}$ = 38.54 11.46

### Linear J/S (Monostatic) Example (Linear Power Jamming)

Assume that a 5 GHz radar has a 70 dBm signal fed through a 5 dB loss transmission line to an antenna that has 45 dB gain. An aircraft that is flying 31 km from the radar has an aft EW antenna with -1 dB gain and a 5 dB line loss to the EW receiver (there is an additional loss due to any antenna polarization mismatch but that loss will not be addressed in this problem). The received signal is fed to a jammer with a gain of 60 dB, feeding a 10 dB loss transmission line which is connected to an antenna with 5 dB gain.

If the RCS of the aircraft is 9 m\<sup\>2\</sup\>, what is the J/S level received at the input to the receiver of the tracking radar?

10log J/S = 10log $$ G_{ja(Rx)} $$ + 10log $G_j$ + 10log $G_{ja(Tx)}$ - $G_a$  
$G_a$ = 10log $\sigma$ + 20log $f_1$ + $K_2$ = 10log 9 + 20log 5 + 21.46 = 44.98 dB

Note: The respective transmission line losses will be combined with antenna gains, i.e. -1 -5 = -6 dB and -10 + 5 = -5 dB

$$ 10\log J/S = -6 + 60 - 5 - 44.98 = 4.02 \text{ dB } @ 5 \text{ GHz} $$

The answer changes to 1.1 dB if the tracking radar operates at 7 GHz provided the antenna gains and aircraft RCS are the same at both 5 and 7 GHz.

$$ G_o = 10\log 9 + 20\log 7 + 21.46 = 47.9 \text{ dB} $$

$$ 10\log J/S = -6 + 60 - 5 - 47.9 = 1.1 dB @ 7 GHz $$

Separate J (-73.5 dBm @ 5 GHz and -79.34 dBm @ 7 GHz) and S (-77.52 dBm @ 5 GHz and -80.44 dBm @ 7 GHz) calculations for this problem are provided on pages 4-3.12 and 4-4.9, respectively. A saturated gain version of this

4-10.8 problem is provided on page 4-7.14.

[Figure, page 284]

[Figure, page 284]

[Figure, page 284]

[Figure, page 284]

### RADAR CROSS SECTION (RCS)

Radar cross section is the measure of a target's ability to reflect radar signals in the direction of the radar receiver, i.e. it is a measure of the ratio of backscatter density in the direction of the radar (from the target) to the power density that is intercepted by the target.

The RCS of a target can be viewed as a comparison of the strength of the reflected signal from a target to the reflected signal from a perfectly smooth sphere of cross sectional area of $1\,\mathrm{m}^2$ as shown in Figure 1.

The conceptual definition of RCS includes the fact that not all of the radiated energy falls on the target. A target's RCS (σ) is most easily visualized as the product of three factors: σ = Projected cross section x Reflectivity x Directivity. RCS(σ) is used in Section 4-4 for an equation representing power reradiated from the target.

Reflectivity: The percent of intercepted power reradiated (scattered) by the target in the direction of the radar.

direction to the power that would have been backscattered had the scattering been uniform in all directions (i.e. isotropically). Directivity: The ratio of the power scattered back in the radar's

[Figure, page 285]

Figure 1. Concept of Radar Cross Section

Figure 2 shows that RCS does not equal geometric area. For a sphere, the RCS, $\sigma = \pi r^2$ , where r is the radius of the sphere.

The RCS of a sphere is independent of frequency if λ\<\< radius (r)\]. Experimentally, radar return measurements since orientation or positioning of the sphere will not affect radar reflection intensity operating in the far field region $[\lambda < < Range$ , and Using the spherical shape aids in field or laboratory reflected from a target is compared to the radar return reflected from a sphere which has a frontal or projected area of one square meter (i.e. diameter of about 44 in) measurements as a flat plate would a 1 m² reference, there may be some perturbations due to creeping waves. See the discussion at the end of this section for further details. RCS can also be expressed in decibels referenced to a square meter (dBsm) which equals 10 $\log$ (RCS in $m^2$ ). 22" diameter may be used instead of the larger 44" sphere, and the reference size is 0.018, 0.099 or 0.245 m\<sup\>2\</sup\> respectively instead of 1 m\<sup\>2\</sup\>. When smaller sized spheres are used for tests you may be operating at or near where $\lambda$ -radius. If the results are then scaled to To reduce drag during tests, towed spheres of 6", 14" or

[Figure, page 286]

Figure 2. RCS vs Physical Geometry

\* See creeping wave discussion for exception when \\\>Range and r\<\<\lambda

4-11.2

For a flat plate which is frequency dependent, the RCS, $\sigma = 4\pi a^2/\lambda^2$ , where a is the area of the plate.

Figure 3 depicts backscatter from common shapes.

A sphere reflects equally in all directions.

A flat plate that is perpendicular to the radar line-of-sight reflects directly back at the radar.

A tilted plate reflects away from the radar.

A corner reflects directly back to the radar somewhat like a flat plate.

[Figure, page 287]

Figure 3. Backscatter From Shapes

In Figure 4, RCS patterns are shown as objects are rotated about their vertical axes (the arrows indicate the direction of the radar reflections).

The sphere is essentially the same in all directions.

The flat plate has almost no RCS except when aligned directly toward the radar.

high as the flat plate but over a wider angle.

The corner reflector has an RCS almost as

Targets such as ships and aircraft often have many effective corners. Corners are sometimes used as calibration targets or as decoys, i.e. corner reflectors.

[Figure, page 288]

Figure 4. RCS Patterns great many reflecting elements and shapes. The RCS of real aircraft must be measured. It varies significantly depending upon An aircraft target is very complex. It has a the direction of the illuminating radar.

[Figure, page 288]

Figure 5 shows a typical RCS plot of a jet aircraft. The plot is an azimuth cut made at zero degrees elevation (on the aircraft horizon). Within the normal radar range of 3-18 GHz, the radar return of an aircraft in a given direction will vary by a few dB as frequency and polarization vary (the RCS may change by a factor of 2-5). It does not vary as much as the flat plate.

As shown in Figure 5, the RCS is highest at the aircraft beam due to the large physical area observed by the radar and perpendicular aspect (increasing reflectivity). The next highest RCS area is the nose/tail area, largely because of reflections off the engines or propellers. Most self-protection jammers cover a field of view of +/-60 degrees about the aircraft nose and tail, thus the high RCS on the beam does not have coverage. Beam coverage is frequently not provided due to inadequate power available to cover all aircraft quadrants, and the side of an aircraft is theoretically exposed to a threat 30% of the time over the average of all scenarios.

Typical radar cross sections are as follows: Missile 0.5 sq m; Tactical Jet 5 to 100 sq m; Bomber 10 to 1000 sq m; and ships 3,000 to 1,000,000 sq m.

[Figure, page 289]

Figure 5. Typical Aircraft RCS

Again, Figure 5 shows that these values can vary dramatically. The strongest return depicted in the example is 200 m\<sup\>2\</sup\> in the beam, and the weakest is slightly less than 1 m\<sup\>2\</sup\> in the 135°/225° positions. These RCS values can be very misleading because other factors may affect the results. For example, phase differences, polarization, surface imperfections, and material type all greatly affect the results. In the above typical bomber example, the measured RCS may be greater than 1000 square meters in certain circumstances (90°, 270°).

### SIGNIFICANCE OF THE REDUCTION OF RCS

If each of the range or power equations that have an RCS (σ) term is evaluated for the significance of decreasing RCS, Figure 6 results. It shows that a 50% RCS reduction means (1) the jammer now only needs 50% of the power to obtain the same jamming effectiveness, (2) the burn-through range (distance from the radar to the target when the J/S just equals the minimum effective J/S) is now 25% closer to the radar, and (3) the radar's detection range is reduced by 6.25%. Therefore, an RCS reduction can increase aircraft survivability. The equations used in Figure 6 are as follows:

Range (radar detection): From the two-way range equation on p 4-4.1: $p_r = \frac{P_i G_i G_r \lambda^2 \sigma}{(4\pi)^3 R^4}$ Therefore, $\mathbb{R}^4 \propto \sigma$ or $\sigma^{1/4} \propto R$

Range (radar burn-through): The crossover equation on p 4-8.1 has: $R_{BT}^2 = \frac{P_t G_t \sigma}{P_j G_j 4\pi}$ Therefore, $R_{BT}^2 \propto \sigma$ or $\sigma^{1/2} \propto R_{BT}$

Power (jammer): Equating the received signal return (P\<sub\>r\</sub\>) in the two way range equation to the received jammer signal (P\<sub\>r\</sub\>) $P_r = \frac{P_t G_t G_r \lambda^2 \sigma}{P_t G_t G_r \lambda^2} = \frac{P_t G_t G_r \lambda^2}{P_t G_t G_r \lambda^2}$ in the one way range equation, the following relationship results:

Therefore, $P_i \propto \sigma$ or $\sigma \propto P_j$ Note: jammer transmission line loss is combined with the jammer antenna gain to obtain $G_t$ .

, e

[Figure, page 290]

[Figure, page 291]

Figure 6. Reduction of RCS Affects Radar Detection, Burn-through, and Jammer Power

OPTICAL / MIE / RAYLEIGH REGIONS - Figure 7 shows the different regions applicable for computing the RCS of a sphere. The far field (optical) region rules apply when $2\pi r/\lambda > 10$ . In this region, the RCS of a sphere is independent of where λ~2πr. This area is known as the Mie or resonance region. If we were using a 6" diameter sphere, this frequency would be 0.6 GHz. (Any frequency ten times higher, or above 6 GHz, would give expected far field results). The largest positive perturbation (point A) occurs at exactly 0.6 GHz where the RCS would be 4 times higher than the RCS computed using the far field formula. Just slightly above 0.6 GHz a minimum occurs (point B) and the actual RCS would be 0.26 times the value calculated by using the far field formula. If we used a one meter diameter sphere, the perturbations would occur at 95 MHz, frequency. Here, the RCS of a sphere, $\sigma = \pi r^2$ . The RCS equation breaks down primarily due to creeping waves in the area so any frequency above 950 MHz (~1 GHz) would give predicted results.

CREEPING WAVES - The initial RCS assumptions presume that we are operating in the far field region ( $\lambda$ \< \< Range) and $\lambda$ \< \< radius. There is a region where specular reflected (mirrored) waves combine with backscattered creeping waves both constructively and destructively as shown in Figure 8. Creeping waves are tangential to a smooth surface and follow the "shadow" region of the body. They occur when the circumference of the sphere ~ $\lambda$ and typically add about 1 m\<sup\>2\</sup\> to the RCS at certain frequencies.

4-11.8

[Figure, page 293]

[Figure, page 294]

Figure 8. Addition of Specular and Creeping Waves

4-11.10

### EMISSION CONTROL (EMCON)

When EMCON is imposed, RF emissions must not exceed -110 dBm/meter\<sup\>2\</sup\> at one nautical mile. It is best if systems meet EMCON when in either the Standby or Receive mode versus just the Standby mode (or OFF). If one assumes antenna gain equals line loss, then emissions measured at the port of a system must not exceed -34 dBm (i.e. the If antenna gain is greater than line loss (i.e. gain 6 dB, line loss 3 dB), then the -34 dBm value would be lowered by the stated requirement at one nautical mile is converted to a measurement at the antenna of a point source - see Figure 1). difference and would be -37 dBm for the example. The opposite would be true if antenna gain is less.

[Figure, page 295]

Figure 1. EMCON Field Intensity / Power Density Measurements

To compute the strength of emissions at the antenna port in Figure 1, we use the power density equation (see Section 4-2)

$$ \frac{r_T}{4\pi R^2} $$ or rearranging $P_tG_t = P_D (4\pi R^2)$

Given that $P_D = -110 \text{ dBm/m}^2 = (10)^{-11} \text{ mW/m}^2$ , and R = 1 NM = 1852 meters.

$P_tG_t = P_D (4\pi R^2) = (10^{-11} \text{mW/m}^2)(4\pi)(1852\text{m})^2 = 4.31(10)^4 \text{ mW} = -33.65 \approx -34 \text{ dBm}$ at the RF system antenna as given.

or, the equation can be rewritten in Log form and each term multiplied by 10:

10log $P_t + 10log G_t = 10log P_D + 10log (4\pi R^2)$ Since the m2 terms on the right side of equation \[3\] cancel, then:

$10\log P_t + 10\log G_t = -110 \text{ dBm} + 76.35 \text{ dB} = -33.65 \text{ dBm} \approx -34 \text{ dBm}$ as given in Figure 1.

If MIL-STD-461B/C RE02 (or MIL-STD-461D RE-102) measurements (see Figure 2) are made on seam/connector leakage of a system, emissions below 70 dB $\mu$ V/meter which are measured at one meter will meet the EMCON requirement. Note that the airframe provides attenuation so portions of systems mounted inside an aircraft that measure 90 $dB\mu V/meter$ will still meet EMCON if the airframe provides 20 dB of shielding (note that the requirement at one nm is converted to what would be measured at one meter from a point source)

The narrowband emission limit shown in Figure 2 for RE02/RE102 primarily reflect special concern for local oscillator leakage during EMCON as opposed to switching transients which would apply more to the broadband limit.

[Figure, page 297]

Figure 2. MIL-STD-461 Narrowband Radiated Emissions Limits

Note that in MIL-STD-461D, the narrowband radiated emissions limits were retitled RE-102 from the previous RE-02 and the upper frequency limit was raised from 10 GHz to 18 GHz. The majority of this section will continue to reference RE02 since most systems in use today were built to MIL-STD-461B/C.

For the other calculation involving leakage (to obtain 70 dB $\mu$ V/m) we again start with $P_D = \frac{P_i G_i}{4\pi R^2}$ and use the previous fact that:

$$ 10\log (P_tG_t) = -33.6 \text{ dBm} = 4.37x10^4 \text{ mW (see page 2-4.4)}. $$

The measurement is at one meter so $R^2 = 1 \text{ m}^2$

we have: $$ \frac{4.37x10^{-4}}{4\pi} $$ mW/m <sup>2</sup> = .348x10 <sup>-4</sup> mW/m <sup>2</sup> = -44.6 dBm/m <sup>2</sup> = P <sub>D</sub> @ 1 meter

Using the field intensity and power density relations (see Section 4-1)

$$ E = \sqrt{P_D Z} = \sqrt{3.48 \times 10^{-6} \cdot 3770} = 36.2 \times 10^{-4} \text{ V/m} $$

......................................

Changing to microvolts (1V = $10^6 \mu V$ ) and converting to logs we have:

20 log (E) = 20 log (10° x 36.2x10\<sup\>4\</sup\>) = 20 log (.362x10\<sup\>4\</sup\>) = 71.18 dB $\mu$ V/m × 70 dB $\mu$ V/m as given in Figure 1.

4-12.4

### Some words of Caution

A common error is to only use the one-way free space loss coefficient at directly from Figure 6, page 4-3.11 to calculate what the output power would be to achieve the EMCON limits at 1 NM. This is incorrect since the last term on the right of equation \[3\] (10 Log(4πR²)) is simply the Log of the surface area of a sphere - it is NOT the one-way free space loss factor $\alpha_1$ . You cannot interchange power (watts or dBW) with power density (watts/m² or dBW/m²).

The equation uses power density (PD), NOT received power (Pr). It is independent of RF and therefore varies only with range. If the source is a transmitter and/or antenna, then the power-gain product (or EIRP) is easily measured and it's readily apparent if 10log (Pt Gt) is less than -34 dBm. If the output of the measurement system is connected to a power meter in place of the system transmission line and antenna, the -34 dBm value must be adjusted. The measurement on the power meter (dBm) minus line loss (dB) plus antenna gain (dB) must not be higher than -34 dBm.

P\<sub\>D\</sub\> must be measured with an antenna and a receiver. The measurements must be made at some RF(s), and received signal strength is a function of the antenna used therefore measurements must be scaled with an appropriate correction factor However, many sources of radiation are through leakage, or are otherwise inaccessible to direct measurement and to obtain correct power density.

### RE-02 Measurements

When RE-02 measurements are made, several different antennas are chosen dependent upon the frequency range under consideration. The voltage measured at the output terminals of an antenna is not the actual field intensity due to actual antenna gain, aperture characteristics, and loading effects. To account for this difference, the antenna factor is AF = E/V where E = Unknown electric field to be determined in V/m (or $\mu V/m$ )

For an antenna loaded by a 50 $\Omega$ line (receiver), the theoretical antenna factor is developed as follows: V = Voltage measured at the output terminals of the measuring antenna

From page 4-3.3 we see that $A_e = G_r \lambda^2 / 4\pi$ , and from page 4-1.1, $E^2 = 377 P_D$ therefore we have:

$P_D A_e = P_r = V^2/R = V_r^2/50$ or $V_r = \sqrt{50P_D A_e}$

$$ AF = \frac{E}{V} = \frac{\sqrt{377 \ P_D}}{\sqrt{50 \ P_D \ (\lambda^2 \ G_r \ / \ 4\pi)}} = \frac{9.73}{\lambda \sqrt{G_r}} $$ \[5\]

Reducing this to decibel form we have:

20 $$ \log AF = 20 \log E - 20 \log V = 20 \log \left[ \frac{9.73}{\lambda \sqrt{G_r}} \right] $$ with $\lambda$ in meters and Gain numeric ratio (not dB)

This equation is plotted in Figure 3.

4-12.6

Since all of the equations in this section were developed using far field antenna theory, use only the indicated region.

[Figure, page 301]

4-12.7 bandpass preselector filter to the measuring antenna, recording the actual reading in volts and applying the antenna factor. In practice the electric field is measured by attaching a field intensity meter or spectrum analyzer with a narrow

20 $$ \log E = 20\log V + 20\log AF $$

E

Each of the antennas used for EMI measurements normally has a calibration sheet for both gain and antenna factor over the frequency range that the antenna is expected to be used. Typical values are presented in Table 1.

Table 1. Typical Antenna Factor Values

|  |  |  |  |
|----|----|----|----|
| Frequency Range | Antenna(s) used | Antenna Factor | Gain(dB) |
| 14 kHz - 30 MHz | 41" rod | 22-58 dB | 0 - 2 |
| 20 MHz - 200 MHz | Dipole or Biconical | 0-18 dB | 0 - 11 |
| 200 MHz - 1 GHz | Conical Log Spiral | 17-26 dB | 0 - 15 |
| $1~\mathrm{GHz}$ - $10~\mathrm{GHz}$ | Conical Log Spiral or Ridged Horn | 21-48 dB | 0 - 28 |
| 1 GHz - 18 GHz | Double Ridged Horn | 21-47 dB | 0 - 32 |
| 18 GHz - 40 GHz | Parabolic Dish | 20-25 dB | 27 - 35 |

The antenna factor can also be developed in terms of the receiving antenna's effective area. This can be shown as follows:

$$ AF = \frac{E}{V} = \frac{\sqrt{377 P_D}}{\sqrt{50P_D A_e}} = \frac{2.75}{\sqrt{A_e}} $$ \[8\]

Or in log form:

$$ 20\log AF = 20\log E - 20\log V = 20\log \frac{2.75}{\sqrt{A_e}} $$ \[9\]

While this relation holds for any antenna, many antennas (spiral, dipole, conical etc.) which do not have a true "frontal capture area" do not have a linear or logarithmic relation between area and gain and in that respect the parabolic dish is unique in that the antenna factor does not vary with frequency, only with effective capture area. Consequently a larger effective area results in a smaller antenna factor.

"standard gain" horn. A standard gain horn is one which was designed such that it closely follows the rules of thumb available, a good procedure is to utilize a flat spiral antenna (such as the AN/ALR-67 high band antennas). These antennas typically have an average gain of 0 dB (typically -4 to +4 dB), consequently the antenna factor would not vary A calibrated antenna would be the first choice for making measurements, followed by use of a parabolic dish or regarding area/gain and has a constant antenna factor. If a calibrated antenna, parabolic dish, or "standard horn" is not a lot and any error would be small

### EXAMPLE:

Suppose that we want to make a very general estimation regarding the ability of a system to meet EMCON requirements. We choose to use a spiral antenna for measurements and take one of our samples at 4 GHz. Since we know the gain of the spiral is relatively flat at 4 GHz and has a gain value of approximately one (0 dB) in that frequency range. The antenna is connected to a spectrum analyzer by 25 feet of RG9 cable. We want to take our measurements at 2 meters from the system so our setup is shown below:

[Figure, page 304]

Our RG9 cable has an input impedance of 500, and a loss of 5 dB (from Figure 5, page 6-1.8).

4-12.10

First, let's assume that we measure -85 dBm at the spectrum analyzer and we want to translate this into the $P_r = -85 \text{ dBm} + 5 \text{ dB line loss} = -80 \text{ dBm}$ equivalent strength at 1 NM. Our power received by the antenna is:

also $$ P_D = P_r/A_e $$ and $A_e = G\lambda^2/4\pi = (G/4\pi) \cdot (c/f)^2 = (1/4\pi) \cdot (3x10^8/4x10^9)^2 = 4.47x10^4 \text{ m}^2$

in log form: 10 Log P\<sub\>D\</sub\> = 10 Log P\<sub\>r\</sub\> - 10 Log A\<sub\>e\</sub\> = -80 dBm + 33.5 = -46.5 dBm/m\<sup\>2\</sup\> at our 2 meter measuring point

$P_t G_t = P_{D \oplus 1 \, nm} \, 4\pi R_1^{\, 2} = P_{D \oplus 2 \, m} \, 4\pi R_2^{\, 2}$ and we solve for $P_{D \oplus 1 \, nm}$ To convert this to a value at 1 NM, we use in log form after cancelling the $4\pi$ terms:

\$10 \text{ Log P}\_{\rm D@1 \\ nm} = 10 \text{ Log P}\_{\rm D@2m} + 10 \text{ Log } (R\_{\rm 2m}/R\_{\rm 1nm})^2 = -46.5 \text{ dBm/m}^2 \cdot 59.3 \text{ dB} = -105.8 \text{ dBm/m}^2 \text{ which is more power than the maximum value of -110 dBm/m}^2 \text{ specified.}\$

If we are making repetitive measurement as we might do when screening an aircraft on the flight line with 1 NM to the maximum you can have at the measuring instrument (in this case a spectrum analyzer), then you could make numerous systems installed, or when we want to improve (reduce) the leakage on a single system by changing antennas, lines, connectors, or EMI gaskets or shielding, this mathematical approach would be unnecessarily time consuming since it would have to be repeated after each measurement. A better approach would be to convert the -110 dBm/m2 value at multiple measurements and know immediately how your system(s) are doing. It should be noted that -90 to -100 dBm is about the minimum signal level that can be detected by a spectrum analyzer, so you couldn't take measurements much further away unless you used an antenna with a much higher gain.

$P_{t}\,G_{t}\,=\,P_{D\otimes 1\,nm}\,4\pi R_{1}^{\,2}\,=\,P_{D\otimes 2\,m}\,4\pi R_{2}^{\,2}\ \ \text{we solve for}\ \ P_{D\otimes 2\,m}\,=\,10^{-11}(1852m)^{2}/(2m)^{2}\,=\,8.57\,\,x\,10^{-6}\,mW/m^{2}\,=\,-50.7\,\,dBm/m^{2}$ In order not to exceed EMCON, the power density must not exceed -110 dBm/m² at 1 NM, which is 10\<sup\>-11\</sup\> mW/m².

We'll be using a spectrum analyzer, so we want to compute what the maximum power or voltage may be.

### Method 1 - Using the Power Density Approach

Using logs/dB and the values of $P_{D \oplus 2m}$ and A\<sub\>e\</sub\> determined previously: 10 Log $P_r = 10$ Log $P_D + 10$ Log $P_c = -50.7 - 33.5 = -84.2$ dBm taking line loss into account we have: -84.2 - 5 dB = -89.2 dBm as the maximum measurement reading.

If we wanted to calculate it in volts, and take into account our line impedance we would have the following:

$$ P_r = P_D A_e = V^2/R = V^2/50\Omega $$ also $A_e = G\lambda^2/4\pi$ so solving for V we have:

$$ V = \sqrt{P_D \left[ \frac{G_r \lambda^2}{4\pi} \right]} R = \sqrt{P_D \left[ \frac{G_f}{4\pi} (\frac{c}{f})^2 \right]} R = \sqrt{8.57 \times 10^{-9} \left[ \frac{1}{4\pi} \left( \frac{3 \times 10^8}{4 \times 10^9} \right)^2 \right] 50\Omega} = 1.38 \times 10^{-5} \text{ volts} \quad (before line loss) $$

since our line loss is 5 dB, we have -5dB = $20 \text{ Log V}_2/\text{V}_1$ . Solving for $\text{V}_2$ we get $7.79x10^6 \text{ volts}$ or -89 dBm as a maximum at our measurement device input. We can see immediately that our value of -85 dBm that we measured on the previous page would not meet specifications, and neither would any signal with more power than -89 dBm.

A-12 12

[Figure, page 307]

Starting with the same value of power density that we obtained above (8.57x10° W/m²), we find the field intensity from Table 1, page 4-1.2 to be approximately 65 dB $\mu$ v/m. Also from Figure 3 in this section, AF = 43 dB @ 4 GHz. (by calculating with equation \[6\], the exact value is 42.3 dB)

From equation \[6\]: $20\log V = 20\log E - 20\log AF$ $20\log V = 65 - 43 = 22 dB\mu\nu/m$ .

must subtract 120 from the dB $\mu$ v/m value so: $V_{dB} = 22 - 120 = -98$ dBv. We then subtract our line loss (-5dB) and we Since $dB\mu v/m = 20 \log (V)(10^6) = 20 \log V + 20 \log 10^6 = 20 \log V + 120$ , we see that to get an answer in dBv we

$$ V = -98 - 5 = -103 \text{ dBv} = 17 \text{ dB}\mu v = \frac{7.1x10^6 \text{ volts}}{2.1x10^6 \text{ volts}} $$

using the fact that $P = V^2/R$ and for the input line $R = 50\Omega$ , $P = 1x10^{-12} W = -120 \text{ dBW} = -90 \text{ dBm}$

Although this method is just as accurate as that obtained using method 1, the values obtained in Table 1, page 4-1.2, and Figure 3 must be interpolated, and may not result in values which are as precise as the appropriate formulas would

Sample Problem: What is the approximate transmit power from a receiver?

|                 |                  |                 |                  |            |
|-----------------|------------------|-----------------|------------------|------------|
| 10 W            | 100 W            | 1 kilowatt (kW) | 10 kW            | 100 kW     |
| ¥               | ij               | M.              | ż                | o\.        |
| 100 и W         | 1 milliwatt (mW) | 10 mW           | 100 mW           | 1 watt (W) |
| **т** .         | ල්                | H.              | **~** i          | J.         |
| 1 nanowatt (nW) | 10 nW            | 100 nW          | 1 microwatt (μW) | 10 μW      |
| Ą               | ë                | ن               | Ö.               | щ          |

signal was injected after the antenna to periodically check the integrity of the microwave path and components. The potential exists for the BIT signal to leak across switches and couple back through the input path and be transmitted by The question may seem inappropriate since a receiver is supposedly a passive device which only receives a signal. If the receiver was a crystal video receiver as shown on page 5-3.2, it wouldn't transmit power unless a built-in-test (BIT) the receiver's antennas.

for processing (such as a superhet shown on page 5-3.2), there is the potential for the CW LO signal to couple back through the signal input path and be transmitted by the receiver's antenna. Normally a mixer has 20 dB of rejection for If the receiver uses a local oscillator (LO) and a mixer to translate the signal to an intermediate frequency (IF) the reverse direction. In addition, the LO may be further attenuated by receiver front end filters.

In both cases, the use of isolators described on page 6-7.2 could be used to further attenuate any signals going in the reverse direction, i.e. back to the antenna. A good receiver design should ensure that any RF leakage radiated by the receiver will not exceed the EMCON level.

Therefore, the real answer may be "A", "B", or "C" if EMCON is met and could be "D" through possibly "G" if EMCON In answer to the initial question, "transmit" leakage power should be less than -34 dBm (0.4 µW) to meet EMCON.

4-12.14

### RADAR AND RECEIVER CHARACTERISTICS & TEST

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| : | Receiver Sensitivity / Noise | Receiver Types and Characteristics | Radar Modes | General Radar Display Types | IFF - Identification - Friend or Foe | Receiver Tests |
|  | • | • | • | • | • |  |
| ٠ | ٠ | • | • | • | • | • |
| : | : | : | : | : | : | : |
|  | · |  |  | · . |  |  |
| • | • | • | • | • | • | • |
| • | • | • | • | • | • | • |
| • | • | • | : | : | : | : |
| : | : | : | : | : | : | : |
| • |  |  |  | • | • | • |
| • | • | • | • | • | • | • |
| • | • | • | • | • | • | • |
| : | : | : | : | : | : | : |
| • | • | • |  | • | • | • |
| • | • | • | • | • | • | • |
| • | : | : | : | : | : | : |
| : | : | : |  |  |  |  |
| • | • | • | • | • | • | • |
| ÞΩ | • | • | • | ٠ | • | • |
| Ŧ | • | • | • | • | • | : |
| Ή. | : | • | : | : | 47 | : |
| ă |  | ೮ |  | • | ŏ |  |
| ۵ | • | Ė. | • | • | Œ, | • |
| $\overline{}$ | • | ٠, | • | • | 느 | • |
| \_ | • | อ | : | Š | 0 | : |
| 믓 | O | ಕ | • | ಹ | ਯੂ |  |
| Ξ | œ. | g | • | , **\>** | 8 | • |
| Þ | ₽ | ਕ | • | L | ٠Ĕ | • |
| ä | Z | 폇 | : | ➣ | 窋 | : |
| Š | / | U |  | 픚 |  |  |
| 7 | \> | d | • | S | d |  |
| ٧, | Ħ | 爿 | • | $\Xi$ | 5 | • |
| .≌ | ٠, |  | • | \- | .च | • |
| H | Ξ | S | • | Ħ | 3 | S |
| ă | ă | Ž, | ន | Ť | Ü | Š |
| ğ | Š | 2 | Ď | ď | <u>.</u> | 2 |
| S | 0, | 5 | 2 | $\alpha$ | 吕 | \_ |
| Ē | 5 | 5 | ≥ | 7 | ŏ |  |
| 킂. | .≊ | .≊ | ы | ij | \_ | .≥ |
| ⋖ | õ | ij | 므 | ഉ | ٠, | ټو |
| Ľ. | ည | ដ | ä | <u>5</u> | Ħ | မ |
| RF Atmospheric Absorption / Ducting | Ž | Ž | Ž | Ö |  | Ž |
| \_ |  |  |  | \_ |  |  |

5-1 5-2 5-3 5-5 5-5 5-7

### RADAR AND RECEIVER CHARACTERISTICS & TEST DR Atmospheric Absorption / Ducting

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| RF Atmospheric Absorption / Ducting5-1 | Receiver Sensitivity / Noise5-2 | Receiver Types and Characteristics5-3 | Radar Modes5-4 | General Radar Display Types 5-5 | IFF - Identification - Friend or Foe5-6 | Receiver Tests5-7 |
| : | : | : | : | : | : | : |
| • |  | • |  | : | : | • |
| : | : | : | : | : | : | : |
| • | • | • | • | • | • | • |
| : | : | : | : | • | : | : |
| • | • | • | • | • | • | • |
| : | : | : | : | : | : | : |
| : | • | • | • | • | : | • |
| • | • | • | • | : | : | : |
| : | : | : | : | : | : | : |
| • | • | • | • | • | • | • |
| : | : | : | • | : | : | : |
| ٠ | • | ٠ | • | • | • | • |
| : | : | : | : | : | : | : |
| • | : | : | : | • | • | • |
| **5** 0 | : | : | : | : | : | : |
| Ĕ. | : | : | : | : | • | : |
| ਹ | • | S | • | • | Ō | • |
| ♬ | : | . <u>2</u> | : | : | 6 | : |
|  | • | <u>.</u> | • | • |  | • |
| \_ | • | <u>5</u> | : | S | \_ | : |
| .₫ | Se | ದ್ದ | : | چ | ы | • |
| þ | <u>.</u> 2 | ä |  | Ε. | Ę. | : |
| o | Z | Ŗ | : | ⋛ | Ŧ | : |
| Š | \\ | $\subseteq$ | • | 뛶 | ŧ | : |
| ₹ | 7 | Ы | : | .IS | ŭ | : |
| ပ္ | .≅ | ਲ | • | Д | Ë | : |
| Ë | sit | es |  | Ħ | g | S |
| Ğ. | Ä | 8 | <u>8</u> | ij | <u>'À</u> | SS |
| S | Š | Ħ. | g | 2 | Ħ | Ĕ |
| n | H | 7 | Ž | $\equiv$ | þ | 7 |
| Ħ | .≚ | .≚ | ы | Ę |  | .≊ |
| ₹. | 8 | ဗ | g | ä | ľτ. | ೪ |
| 7 | Ş | Ş | ۲a | g | 臣 | Ş |
|  | \- |  | \_ | \_ | Ι | \_ |

### RF ATMOSPHERIC ABSORPTION / DUCTING

Signal losses are associated with each stage of signal processing in both the transmitting and receiving portions of the system. The transmitting losses include power transmission efficiency, waveguide and antenna losses, and duplexer losses. In the receiver, losses include antenna, waveguide, RF amplifier, mixer, and IF amplifier.

In addition to these losses, energy traveling through the atmosphere suffers from atmospheric attenuation caused primarily by absorption by the gasses. For lower frequencies (below 10 GHz), the attenuation is reasonably predictable. For high frequencies in the millimeter wave range, the attenuation not only increases, but becomes more dependent upon peculiar absorbing characteristics of H\<sub\>2\</sub\>O, O\<sub\>2\</sub\>, and the like.

Figure 1 shows the areas of peak absorption in the millimeter wave spectrum. Figure 2 shows how the intensity of precipitation can affect atmospheric attenuation.

[Figure, page 312]

Figure 1. Atmospheric Absorption of Millimeter Waves atmosphere (troposphere) as shown in Figure 3. The temperature inversion forms a channel or waveguide (duct) for the waves to travel in, and they can be trapped, not attenuating as would be expected from the radar equation. Ducting may also extend Ducting is an increase in range that an electromagnetic wave will travel due to a temperature inversion of the lower range beyond what might be expected from limitations of the radar horizon (see Section 2-9).

[Figure, page 313]

The ducting phenomena is frequency sensitive. The thicker the duct, the lower the minimum trapped frequency.

[Figure, page 314]

Figure 3. Ducting

A similar occurrence takes place with ionospheric refraction, however the greatest increase in range occurs in the lower frequencies. This is familiar to amateur radio operators who are able to contact counterparts "around the world".

Ξ

### RECEIVER SENSITIVITY / NOISE

### RECEIVER SENSITIVITY

noise power, see equation \[1\]. For a signal impinging on the antenna (system level) sensitivity is known as minimum operational sensitivity (MOS), see equation \[2\]. Since MOS includes antenna gain, it may be expressed in dBLi (dB Sensitivity in a receiver is normally taken as the minimum input signal (Smin) required to produce a specified output signal having a specified signal-to-noise (S/N) ratio and is defined as the minimum signal-to-noise ratio times the mean referenced to a linear isotropic antenna). When specifying the sensitivity of receivers intended to intercept and process pulse signals, the minimum pulse width at which the specified sensitivity applies must also be stated. See the discussion of post-detection bandwidth (B\<sub\>v\</sub\>) on page 5-2.10 for significance of minimum pulsewidth in the receiver design.

ö

radar, missile, and EW receivers, sensitivity is usually stated in dBm. For communications and commercial broadcasting We have a lower MOS if temperature, bandwidth, NF, or S/N\<sub\>min\</sub\> decreases, or if antenna gain increases. For receivers, sensitivity is usually stated in micro-volts or dBµv. See pages 4-1.5 through 4-1.7.

processing signals, the higher the power level at which the sensitivity is set, the fewer the number of false alarms which There is no standard definition of sensitivity level. The term minimum operational sensitivity (MOS) can be used in place of S\<sub\>min\</sub\> at the system level where aircraft installation characteristics are included. The "black box" term minimum detectable signal (MDS) is often used for S\<sub\>min\</sub\> but can cause confusion because a receiver may be able to detect a signal, but not properly process it. MDS can also be confused with minimum discernable signal, which is frequently used when a human operator is used to interpret the reception results. A human interpretation is also required with minimum visible signal (MVS) and tangential sensitivity (page 5-2.17). To avoid confusion, the terms S\<sub\>min\</sub\> for "black box" minimum sensitivity and MOS for system minimum sensitivity are used in this section. All receivers are designed for a certain sensitivity level based on requirements. One would not design a receiver with more sensitivity than required because it limits the receiver bandwidth and will require the receiver to process signals it is not interested in. In general, while will be processed. Simultaneously, the probability of detection of a "good" (low-noise) signal will be decreased.

Sensitivity can be defined in two opposite ways, so discussions can frequently be confusing. It can be the ratio of dBm sensitivity. If the second method is used, the result will be a positive number, with higher being "better." Therefore response to input or input to response. In using the first method (most common in receiver discussions and used herein), it will be a negative number (in dBm), with the more negative being "better" sensitivity, e.g. -60 dBm is "better" than -50 the terms low sensitivity or high sensitivity can be very confusing. The terms S\<sub\>min\</sub\> and MOS avoid confusion.

### SIGNAL-TO-NOISE (S/N) RATIO

power is less than or just equals the noise power it is not detectable. For a signal to be detected, the signal energy plus be increased to lower the MOS. S/N is a required minimum ratio, if N is increased, then S must also be increased to The Signal-to-Noise Ratio (S/N) (a.k.a. SNR) in a receiver is the signal power in the receiver divided by the mean noise power of the receiver. All receivers require the signal to exceed the noise by some amount. Usually if the signal the noise energy must exceed some threshold value. Therefore, just because N is in the denominator doesn't mean it can maintain that threshold. The threshold value is chosen high enough above the mean noise level so that the probability of random noise peaks exceeding the threshold, and causing false alarms, is acceptably low.

Figure 1 depicts the concept of required S/N. It can be seen that the signal at time A exceeds the S/N ratio and indicates a false alarm or target. The signal at time B is just at the threshold, and the signal at time C is clearly below it. In the sample, if the temperature is taken as room temperature (T\<sub\>o\</sub\> = 290°K), the noise power input is -114 dBm for a one MHz bandwidth. Normally S/N\<sub\>min\</sub\> may be set higher than S/N shown in Figure 1 to meet false alarm specifications.

[Figure, page 317]

Figure 1. Receiver Noise Power at Room Temperature background. As shown in Table 1, the setting of an acceptable minimum S/N is highly dependant on the required The acceptable minimum Signal-to-Noise ratio (or think of it as Signal above Noise) for a receiver depends on the intended use of the receiver. For instance, a receiver that had to detect a single radar pulse would probably need a for detection with the same probability of false alarms. Receivers with human operators using a video display may function satisfactorily with low minimum S/N because a skilled operator can be very proficient at picking signals out of a noise higher minimum S/N than a receiver that could integrate a large number of radar pulses (increasing the total signal energy) characteristics of the receiver and of the characteristics of the signal.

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
<th></th>
<th>II</th>
<th>Lable 1. Typical Minimum S/N Required</th>
<th>1</th>
<th></th>
</tr>
<tr>
<th>Skilled Operator</th>
<th>Auto-Detection</th>
<th>Auto-detection with Amplitude,<br />
TOA, and Frequency Measurements</th>
<th>AOA Phase<br />
Interferometer</th>
<th>AOA Amplitude<br />
Comparison</th>
</tr>
&#10;<tr>
<td>3 to 8 dB</td>
<td>10 to 14 dB</td>
<td>14 to 18 dB</td>
<td>14 to 18 dB</td>
<td>16 to 24 dB</td>
</tr>
</tbody>
</table>

have a receiver that we want a certain probability of detecting a single pulse with a specified false alarm probability. We detection, which is beyond the scope of this handbook, however a simplified introduction follows. Let's assume that we A complete discussion of the subject would require a lengthy dissertation of the probability and statistics of signal can use Figure 2 to determine the required signal-to-noise ratio.

### S/N EXAMPLE

If we are given that the desired probability of detecting a single pulse (P\<sub\>d\</sub\>) is 98%, and we want the false alarm rate (P\<sub\>n\</sub\>) to be no more than 10\<sup\>3\</sup\>, then we can see that S/N must be 12 dB (see Figure 2).

[Figure, page 319]

Figure 2. Nomograph of Signal-to-Noise (S/N) Ratio as a Function of Probability of Detection (P\<sub\>d\</sub\>) and Probability of False Alarm Rate (Pa)

### MAXIMUM DETECTION RANGE (ONE-WAY)

$S (or P_R) = \frac{P_i G_i G_r \lambda^2}{(4\pi)^2 R^2}$ From Section 4-3, the one way signal strength from a transmitter to a receiver is:

For calculations involving receiver sensitivity the "S" can be replaced by S\<sub\>min\</sub\>. Since S\<sub\>min\</sub\> = (S/N)\<sub\>min\</sub\> kT\<sub\>o\</sub\>B(NF), given by equation \[1\], the one-way radar equation can be solved for any of the other variables in terms of receiver parameters. In communication, radar, and electronic warfare applications, you might need to solve for the maximum range (R\<sub\>max\</sub\>) where a given radar warning receiver could detect a radiated signal with known parameters. We would then combine and rearrange the two equations mentioned to solve for the following one-way equation:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th><u>~</u></th>
<th>2</th>
</tr>
<tr>
<th>P, G, A,</th>
<th>4π (S/N)mb kT B(NF)</th>
</tr>
<tr>
<th>ŧ</th>
<th>`<br />
S</th>
</tr>
<tr>
<th>P, G, G, c2</th>
<th>$\sqrt{(4\pi f)^2} (S/N)_{min} kT_o B(NF)$</th>
</tr>
<tr>
<th>ŧ</th>
<th>5</th>
</tr>
<tr>
<th>P, G, G, 12</th>
<th>⟨(4<em>π</em>)<sup>2</sup>(<em>S</em>/<em>N</em>)<sub><em>m</em><em>i</em><em>n</em></sub><em>k</em><em>T</em><sub><em>o</em></sub><em>B</em>(<em>N</em><em>F</em>)⟩</th>
</tr>
<tr>
<th>R</th>
<th></th>
</tr>
&#10;</tbody>
</table>

We could use standard room temperature of 290° K as T., but NF would have to be determined as shown on page

In this calculation for receiver R\<sub\>max\</sub\> determination, Pt, Gt, and A are radar dependent, while Gr, S/N\<sub\>min\</sub\>, NF, and B are receiver dependent factors.

Equation \[3\] relates the maximum detection range to bandwidth (B). The effects of the measurement bandwidth can significantly reduce the energy that can be measured from the peak power applied to the receiver input. Additional bandwidth details are provided on pages 4-4.8, 4-7.5, and 5-2.8 through 5-2.10.

### NOISE POWER, KT,B

Thermal noise is spread more or less uniformly over the entire frequency spectrum. Therefore the amount of noise appearing in the output of an ideal receiver is proportional to the absolute temperature of the receiver input system (antenna etc) times the bandwidth of the receiver. The factor of proportionality is Boltzmann's Constant.

Mean noise power of ideal receiver = $$ kT_0B = P_N $$ (Watts)  
Mean noise power of a real receiver = $(NF)kT_0B$ (Watts)

The convention for the temperature of To is set by IEEE standard to be 290°K, which is close to ordinary room temperature. So, assuming T\<sub\>o\</sub\> = 290°K, and for a bandwidth B = 1 Hz, kT\<sub\>o\</sub\>B = 4x10\<sup\>-21\</sup\> W = -204 dBW = -174 dBm.

For any receiver bandwidth, multiply 4x10\<sup\>-21\</sup\> W by the bandwidth in Hz, or if using dB; 10 log kT\<sub\>o\</sub\>B = -174 dBm + 10 Log (actual Bandwidth in Hz)

or -114 dBm + 10 Log (actual Bandwidth in MHz)

Typical values for maximum sensitivity of receivers would be:

RWR -65 dBm Pulse Radar -94 dBm CW Missile Seeker -138 dBm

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
<th>Table</th>
<th>Table 2. Sample Noise Power Values (kTaB)</th>
<th>Noise Power</th>
<th>· Values (kī</th>
<th>r <strong>,B</strong> )</th>
</tr>
<tr>
<th>Bandwidth</th>
<th>Bandwidth<br />
Ratio (dB)</th>
<th>Watts</th>
<th>dBW</th>
<th>щ<br />
В</th>
</tr>
&#10;<tr>
<td>1 Hz</td>
<td>0</td>
<td>4<em>x</em>10<sup>−21</sup></td>
<td>-204</td>
<td>-174</td>
</tr>
<tr>
<td>1 kHz</td>
<td>30</td>
<td>4<em>x</em>10<sup>−18</sup></td>
<td>-174</td>
<td>-144</td>
</tr>
<tr>
<td>1 MHz</td>
<td>09</td>
<td>4x10 <sup>-15</sup></td>
<td>-144</td>
<td>-114</td>
</tr>
<tr>
<td>1 GHz</td>
<td>06</td>
<td>4<em>x</em>10<sup>−12</sup></td>
<td>-114</td>
<td>-84</td>
</tr>
</tbody>
</table>

mean noise power would be -174 dBm + 10 Log(4x10°) = -174 dBm + 96 dB = -78 dBm. A skilled operator might only be able to distinguish a signal 3 dB above the noise floor (S/N=3 dB), or -75 dBm. A typical radar receiver would require down to -53 dBm. Actual pulse receiver detection will be further reduced due to sin x/x frequency distribution and the If antenna contributions are ignored (see note in Table 4) for a CW receiver with a 4 GHz bandwidth, the ideal require a S/N of approximately 25 dB, thus, a receiver may only have sufficient sensitivity to be able to identify targets effect of the measurement bandwidth as discussed on pages 4-4.8 and 4-7.5. Integration will increase the S/N since the a S/N of 3 to 10 dB to distinguish the signal from noise, and would require 10 to 20 dB to track. Auto tracking might signal is coherent and the noise is not.

### Noise Bandwidth

the system requirements. A choice which is available to the designer is the relationship of pre- and post-detection bandwidth. Pre-detection bandwidth is denoted by B\<sub\>IF\</sub\>, where r stands for RF, while post-detection is denoted B\<sub\>V\</sub\>, where pulse width, then choose the pre-detection passband to be as wide as the background interference environment will allow. Recent studies suggest that pre-detection bandwidths in excess of 100 MHz will allow significant loss of signals due to Equivalent Noise Bandwidth (B\<sub\>N\</sub\>) - Set by minimum pulse width or maximum modulation bandwidth needed for V stands for video. The most affordable approach is to set the post-detection filter equal to the reciprocal of the minimum 'pulse-on-pulse" conditions. Equations \[4\] and \[5\] provide B\<sub\>N\</sub\> relationships that don't follow the Table 3 rules of thumb.

|  |  |  |  |
|----|----|----|----|
| N between 0 and 10 to 30 dB) | Square Law Detector | $B_N = 4 B_V \ (> 10 \text{ to } 15 \text{ dB})$ | $$ B_{N} = \sqrt{(2B_{I\!\!P}B_{V} - B_{V}^2) / (S/N)_{out}} $$ |
| ole 3. Rules of Thumb for B <sub>N</sub> a.k.a. B (Doesn't apply for S/N between 0 and 10 to 30 dB) | Linear Detector | $B_N = B_V \ ( > 20 \text{ to } 30 \text{ dB} )$ | $B_N = \sqrt{(2B_B B_V - B_V^2)/4(S/N)_{out}}$ |
| Table 3. Rules of Thun | S/N out | High S/N ( \> 15 to 20 dB) | Low S/N (\< 0 dB) |

$$ B_N = B_V \left[ 2 + \sqrt{4 + \frac{(2 B_W / B_V) - 1}{(S/N)_{out}}} \right] $$

\<u\>\</u\>

At high $(S/N)_{out}$ , the $1/(S/N_{out})$ term goes to zero and we have: $B_N = B_V [2 + \sqrt{4}] = 4 B_V$

At low $(S/N)_{out}$ , the $1/(S/N_{out})$ term dominates, and we have:

$$ B_N = B_V \sqrt{\frac{(2B_{IP}/B_V) - 1}{(S/N)_{out}}} = \sqrt{\frac{2B_{IP}B_V - B_V^2}{(S/N)_{out}}} $$

For a linear detector: (1) $$ B_N = \frac{B_V}{2} + \frac{1}{4} \cdot \left( \frac{1}{4} B_V + \frac{H^2(2B_{IF} - B_V)}{(S/N)_{out}} \right) $$

H is a hypergeometric (statistical) function of $(S/N)_{in}$

$$ H = 2 \text{ for } (S/N)_{in} << 1/ $$ $H = 1 \text{ for } (S/N)_{in} >> 1$

At high $(S/N)_{out}$ , the $1/(S/N_{out})$ term goes to zero and we have: $B_N = \frac{B_V}{2} + \frac{1}{4} \sqrt{B_V (4B_V)} = B_V$

At low $$ (S/N)_{out} $$ , the $1/(S/N_{out})$ term dominates, and we have: $B_N = \frac{1}{4}$ . $B_N H^2(2B_{IP} - B_V) = \frac{2B_{IP}B_V - B_V^2}{4(S/N)_{out}}$

Note (1): From Klipper, Sensitivity of crystal Video Receivers with RF Pre-amplification, The Microwave Journal, August 1965.

TRADITIONAL 'RULE OF THUMB' FOR NARROW BANDWIDTHS (Radar Receiver Applications)

Required IF Bandwidth For Matched Filter Applications:

$$ B_{IF} = \frac{1}{PW_{min}} $$ Where: $PW_{min} = Specified$ minimum pulse width = $\tau$

Matched filter performance gives maximum probability of detection for a given signal level, but: (1) Requires value, and (3) Out-of-band splatter impulse duration equals minimum pulse width. As a result, EW performance with perfect centering of signal spectrum with filter bandwidth, (2) Time response of matched pulse does not stabilize at a final pulses of unknown frequency and pulse width is poor.

$B_V = \frac{0.35}{PW_{min}}$ Where: $B_V = Post-detection bandwidth$ Required Video Bandwidth Post-Detection Traditional "Rule of Thumb"

Some authors define $B_v$ in terms of the minimum rise time of the \<u\>detected\</u\> pulse, i.e., $B_v = (0.35 \text{ to } 0.5)/t$ , min, where $t_r = rise time$ .

REVISED "RULE OF THUMB" FOR WIDE BANDWIDTHS (Wideband Portion of RWRs)

$$ B_H = \frac{2 \text{ to } 3}{PW_{min}} $$ and $B_V = \frac{1}{PW_{min}}$

The pre-detection bandwidth is chosen based upon interference and spurious generation concerns. The post-detection bandwidth is chosen to "match" the minimum pulse width. This allows (1) Half bandwidth mistuning between signal and filter, (2) Half of the minimum pulse width for final value stabilization, and (3) The noise bandwidth to be "matched" to the minimum pulse width. As a result, there is (1) Improved EW performance with pulses of unknown frequency and pulse width, (2) Measurement of in-band, but mistuned pulses, and (3) Rejection of out-of-band pulse splatter.

### NOISE FIGURE / FACTOR (NF)

Electrical noise is defined as electrical energy of random amplitude, phase, and frequency. It is present in the output of every radio receiver. At the frequencies used by most radars, the noise is generated primarily within the input stages of the receiver system itself (Johnson Noise). These stages are not inherently noisier than others, but noise generated at the input and amplified by the receiver's full gain greatly exceeds the noise generated further along the receiver chain. The noise performance of a receiver is described by a figure of merit called the noise figure (NF). The term noise factor is synonymous, with some authors using the term "factor" for numeric and "figure" when using dB notation. (The notation "Fn" is also sometimes used instead of "NF".) The noise figure is defined as:

Noise output of ideal receiver $$ \frac{N_{out}}{GN_{in}} $$ or in dB: $\frac{N_{out}}{N_{out}}$ or in dB: $\frac{N_{out}}{N_{out}}$ or in dB: $\frac{N_{out}}{N_{out}}$ or in dB: $\frac{N_{out}}{N_{out}}$ or in dB: $\frac{N_{out}}{N_{out}}$

A range of NF values is shown in Table 4. An ideal receiver generates no noise internally. The only noise in its agitation in a conductor. Thermal agitation noise is caused by the continuous random motion of free electrons which are output is received from external sources. That noise has the same characteristics as the noise resulting from thermal

|  |  |  |
|----|----|----|
| Table 4. Typical Noise Figure / Factor Value | Decimal | ФВ |
| Passive lossy network (RF transmission line, attenuator, etc.) | Same as reciprocal of Same as dB | Same as dB |
| Example: 20 dB attenuator (gain = 0.01) | gain value ex: 100 | value ex: 20 |
| Solid State Amplifier (see manufacturers specifications) | 7 | 9 |
| Traveling Wave Tube (see manufacturers specifications) | 10 to 100 | 10 to 20 |
| Antennas (Below \* 100 MHz, values to 12 dB higher if pointed at the sun) | 1.012 to 1.4 | 0.05 to 1.5 |
| Note: Unless the antenna is pointed at the sun, its negligible NF can be ignored. Additionally, |  |  |
| antenna gain is not valid for the calculations because the noise is received in the near field. |  |  |

present in every conductor. The amount of motion is proportional to the conductor's temperature above absolute zero. For passive lossy networks, the noise factor equals the loss value for the passive element:

$$ NF = \frac{N_{out}}{G N_{in}} = \frac{kTB}{LTB} = L $$ i.e. For a 3dB attenuator, G=0.5 and L=2 ... $NF = 2$ and $10\log NF = 3dB$

A typical series of cascaded amplifiers is shown in Figure 3.

[Figure, page 326]

Loss (negative gain) can be used for the gain value of attenuators or transmission line loss, etc to calculate the noise out of the installation as shown in the following equation:

$$ N_{out} = N_{in} \ G \ NF_{CA} = kTB_1(G_1G_2G_3...) \left(NF_1 + \frac{B_2(NF_2-1)}{B_1G_1} + \frac{B_3(NF_3-1)}{B_1G_1} + \frac{B_4(NF_4-1)}{B_1G_1G_2} + \dots \right) \qquad (ratio \ form) \ \ [6] $$

If the bandwidths of the amplifiers are the same, equation \[6\] becomes:

$$ N_{out} = N_{in} G NF_{CA} = kTB(G_1G_2G_3...) \left( NF_1 + \frac{NF_2-1}{G_1} + \frac{NF_3-1}{G_1G_2} + \frac{NF_4-1}{G_1G_2} + \dots \right) \quad (ratio form) $$ \[7\]

5-2.12

### Pre-amplifier Location Affects Receiver Input Noise

As shown in Figure 4, if a 2 to 12 GHz receiver installation doesn't have enough sensitivity, it is best to install an additional amplifier closer to the antenna (case 1) instead of closer to the receiver (case 2). In both cases, the line loss (L) and the amplifier gain (G) are the same, so the signal level at the receiver is the same. For case 1, $S_1 = P_{in} + G - L$ . In case 2, $S_2 = P_{in} - L + G$ , so $S_1 = S_2$ . The noise generated by the passive transmission line when measured at the receiver is the same in both cases. However, the noise generated inside the amplifier, when measured at the receiver input, is different.

For this example, case 2 has a noise level at the input to the receiver which is 19.7 dB higher than case 1 (calculations on next page).

[Figure, page 327]

Figure 4. Pre-Amp S/N

|          |       |                                         |             |
|----------|-------|-----------------------------------------|-------------|
|          |       | \###################################### |             |
| ဂ္ဂ       | 0     |                                         |             |
| 100      | 20    |                                         | ¥           |
|          |       |                                         | Η.          |
|          |       | ď                                       | Case 1      |
| 4        | 9     | Ашр                                     | U           |
| 0.01     | -20   | 7                                       | 8           |
| \|°\|    | •     |                                         | Š           |
| $\vdash$ |       |                                         | Case 1 Gain |
| 316.2    | 2     | đι                                      | š           |
| 316      | 25    | Amp                                     | ~           |
|          |       |                                         | 63          |
| ratio    | ~~g~~ | 8                                       | Table       |
| \| =     |       |                                         | Ξ           |

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Amp</th>
<th></th>
<th></th>
<th>۱</th>
</tr>
<tr>
<th>12</th>
<th></th>
<th></th>
<th>ı</th>
</tr>
&#10;<tr>
<td>l el</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Æ</td>
</tr>
<tr>
<td>0,0000</td>
<td></td>
<td></td>
<td>Ł</td>
</tr>
<tr>
<td></td>
<td>*</td>
<td>*</td>
<td>Ł</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td>Case 2 NF</td>
<td>9</td>
<td>4</td>
<td>ı</td>
</tr>
<tr>
<td>- I V I</td>
<td>-</td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>4</td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>CI</td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>STREET, DOORSON !</td>
<td></td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td>0</td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>27.</td>
<td></td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td>**</td>
<td>_</td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td>20</td>
<td>001</td>
<td>1</td>
</tr>
<tr>
<td>Annel St. Co.</td>
<td>∼</td>
<td>∼</td>
<td>1</td>
</tr>
<tr>
<td></td>
<td>• •</td>
<td>_</td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td>1</td>
<td>н</td>
</tr>
<tr>
<td>999994 <strong>F</strong> 999999</td>
<td></td>
<td></td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td>∼</td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td>1,31</td>
<td>П</td>
</tr>
<tr>
<td></td>
<td>S</td>
<td>l vá l</td>
<td>П</td>
</tr>
<tr>
<td>ain<br />
Amp</td>
<td>25</td>
<td>316.2</td>
<td>1</td>
</tr>
<tr>
<td>6-81 62 JB</td>
<td>` '</td>
<td>I 55 I</td>
<td>1</td>
</tr>
<tr>
<td>200</td>
<td></td>
<td>(7)</td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>П</td>
</tr>
<tr>
<td></td>
<td>i</td>
<td></td>
<td>H</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>н</td>
</tr>
<tr>
<td>Case 2 Gain<br />
L Am</td>
<td></td>
<td></td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td>[</td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>П</td>
</tr>
<tr>
<td><strong>∽</strong></td>
<td></td>
<td></td>
<td>и</td>
</tr>
<tr>
<td></td>
<td>$\overline{}$</td>
<td>I <del>~</del> !</td>
<td>1</td>
</tr>
<tr>
<td>f 10 10 10 10 10 10 10 10 10 10 10 10 10</td>
<td>∼</td>
<td></td>
<td>11</td>
</tr>
<tr>
<td><strong>~</strong></td>
<td>នុ</td>
<td>0.01</td>
<td>Н</td>
</tr>
<tr>
<td></td>
<td></td>
<td>. 0</td>
<td>П</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ıŀ</td>
</tr>
<tr>
<td></td>
<td></td>
<td>; I</td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td><strong>:</strong></td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td>L</td>
<td>ı</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ıı</td>
</tr>
<tr>
<td></td>
<td></td>
<td>I |</td>
<td>1</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>ıı</td>
</tr>
<tr>
<td>abl<br />
Sb</td>
<td></td>
<td>ratio</td>
<td>1</td>
</tr>
<tr>
<td></td>
<td>æ</td>
<td>1.2</td>
<td>П</td>
</tr>
<tr>
<td>- IO 1</td>
<td>-</td>
<td>i 76 ∣</td>
<td>ıı</td>
</tr>
<tr>
<td></td>
<td></td>
<td>1 22</td>
<td>Н</td>
</tr>
<tr>
<td>Table<br />
Sb</td>
<td></td>
<td>. ~ .</td>
<td>J</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>и</td>
</tr>
<tr>
<td>300000000000000000000000000000000000000</td>
<td></td>
<td></td>
<td>ıı</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>U</td>
</tr>
<tr>
<td></td>
<td>_</td>
<td></td>
<td>=</td>
</tr>
</tbody>
</table>

<sup>\*</sup> Amplifier NF value from page table on 5-2.11

6a and 6b (the negligible noise contribution from the antenna is the same in both cases and is not included) (also see notes Using equation \[3\] and the data in Tables 5a and 5b, the noise generated by the RF installation is shown in Tables

|  |  |  |  |  |
|----|----|----|----|----|
| Table 6b. Case 2 | $G(NF) = 0.01(316.2)\left(100 + \frac{4-1}{0.01}\right) = 1264.8$ | $10 \log G(NF) = 31 dB$ |  | $N_{out_2} = -74 \text{ dBm} + 31 \text{ dB} = -43 \text{ dBm}$ |
| T. T. | ) = 13.64 |  | Noise at receiver: |  |
| Table 6a. Case 1 | $G(NF) = 316.2(0.01) \left(4 + \frac{100 - 1}{316.7}\right)$ | $10 \log G(NF) = 11.34 dB$ |  | $N_{out_1} = -74 \text{ dBm} + 11.34 \text{ dB} = -62.7 \text{ dBm}$ |

N\<sub\>out 2\</sub\> - N\<sub\>out 1\</sub\> = 19.7 dB. The input noise of -74 dBm was calculated using 10 log (kTB), where B = 10 GHz.

Note that other tradeoffs must be considered: (1) greater line loss between the antenna and amplifier improves (decreases) VSWR as shown on page 6-2.3, and (2) the more input line loss, the higher the input signal can be before causing the pre-amplifier to become saturated (mixing of signals due to a saturated amplifier is addressed in Section 5-7).

### Combining Receive Paths Can Reduce Sensitivity

If a single aircraft receiver processes both forward and aft signals as shown in Figure 5, it is desirable to be able to use the receiver's full dynamic range for both directions. Therefore, one needs to balance the gain, so that a signal applied to the aft antenna will reach the receiver at the same level as if it was applied to the forward antenna.

[Figure, page 328]

[Figure, page 329]

Figure 5. Example of Pre-Amplifier Affecting Overall Gain/Sensitivity

Common adjustable preamplifiers can be installed to account for the excessive transmission line loss. In this if port A of the hybrid is terminated by a perfect 500 load, the forward noise level would be -65.3 dBm. If port B is terminated, the aft noise level would be -60.4 dBm. With both ports connected, the composite noise level would be -59.2 dBm (convert to mw, add, then convert back to dBm). For this example, if the aft preamplifier attenuation value is aft = -65.3 dBm, and composite -62.4 dBm. If there were a requirement to see the forward signals at the most sensitive level, extra attenuation could be inserted in the aft preamplifier. This would allow the forward noise level to predominate example, in the forward installation, the level of the signal at the receiver is the same as the level applied to the antenna. Since the aft transmission line has 5 dB less attenuation, that amount is added to the preamplifier attenuator to balance the gain. This works fine for strong signals, but not for weaker signals. Because there is less loss between the aft preamplifier and the receiver, the aft noise dominates and will limit forward sensitivity. If the bandwidth is 2-12 GHz, and changed to 12 dB, the gain is no longer balanced (7 dB extra loss aft), but the noise is balanced, i.e. forward = -65.6 dBm, and result in greater forward sensitivity where it is needed. Calculations are provided in Tables 7 and 8.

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
<th></th>
<th></th>
<th>RF Line<br />
&amp; hybrid</th>
<th>-23</th>
<th>0.005</th>
<th>23</th>
<th>200</th>
</tr>
<tr>
<th></th>
<th></th>
<th>Amp</th>
<th>10</th>
<th>10</th>
<th>9</th>
<th>4</th>
</tr>
<tr>
<th>ponents</th>
<th>Fwd</th>
<th>Atm</th>
<th>0</th>
<th>0</th>
<th>0</th>
<th>0</th>
</tr>
&#10;<tr>
<td>ure 5 Com</td>
<td></td>
<td>Атр</td>
<td>15</td>
<td>31.6</td>
<td>9</td>
<td>4</td>
</tr>
<tr>
<td>ues for Fig</td>
<td></td>
<td>RF Line</td>
<td>-2</td>
<td>0.63</td>
<td>2</td>
<td>1.585</td>
</tr>
<tr>
<td>Table 7. Summary of Gain and NF Values for Figure 5 Components</td>
<td></td>
<td>RF Line<br />
&amp; hybrid</td>
<td>-13</td>
<td>0.05</td>
<td>13</td>
<td>20</td>
</tr>
<tr>
<td>of Gain</td>
<td></td>
<td>Атр</td>
<td>10</td>
<td>10</td>
<td>9</td>
<td>4</td>
</tr>
<tr>
<td>mmary</td>
<td>Aft</td>
<td>Attn</td>
<td>-5</td>
<td>0.32</td>
<td>$</td>
<td>3.16</td>
</tr>
<tr>
<td>le 7. Su</td>
<td></td>
<td>Атр</td>
<td>15</td>
<td>31.6</td>
<td>9</td>
<td>4</td>
</tr>
<tr>
<td>Tab</td>
<td></td>
<td>RF Line</td>
<td><em>L</em> -</td>
<td>0.2</td>
<td>7</td>
<td>5</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>dВ</td>
<td>ratio</td>
<td>dB</td>
<td>ratio</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>Cain</td>
<td></td>
<td>N.</td>
<td>1,1</td>
</tr>
</tbody>
</table>

Aft NF = 22.79 therefore 10 log NF = 13.58 dB. Input noise level = -74 dBm + 13.58 dB = -60.42 dBm ■ -60.4 dBm Fwd NF = 7.495 therefore 10 log NF = 8.75 dB. Input noise level = -74 dBm + 8.75 dB = -65.25 dBm = -65.3 dBm The composite noise level at the receiver = -59.187 dBm • -59.2 dBm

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
<th>-51.1</th>
<th>-41.1</th>
<th>-51.1</th>
<th>-63.1</th>
<th>-65.3</th>
<th>-67.1</th>
<th>-15</th>
<th>15</th>
</tr>
&#10;<tr>
<td>-50.4</td>
<td>-43.4</td>
<td>-50.4</td>
<td>-62.4</td>
<td>65.3 **</td>
<td>-65.6 **</td>
<td>-12</td>
<td>12</td>
</tr>
<tr>
<td>-49.8</td>
<td>-44.8</td>
<td>-49.8</td>
<td>-61.8</td>
<td>-65.3</td>
<td>-64.4</td>
<td>-10</td>
<td>10</td>
</tr>
<tr>
<td>-47.2 *</td>
<td>-47.2 *</td>
<td>-47.2 *</td>
<td>-59.2</td>
<td>-65.3</td>
<td>-60.4</td>
<td>-5</td>
<td>5</td>
</tr>
<tr>
<td>-43.4 dBm</td>
<td>-48.4 dBm</td>
<td>-43.4 dBm</td>
<td>-55.4 dBm</td>
<td>-65.3 dBm</td>
<td>-55.8 dBm</td>
<td>0 dB</td>
<td>ap o</td>
</tr>
<tr>
<td>Fwd<br />
Input</td>
<td>Aff<br />
Input</td>
<td>Min Signal<br />
Received ***</td>
<td>Composite<br />
Noise</td>
<td>Fwd<br />
Noise</td>
<td>Aft<br />
Noise</td>
<td>Aft Attn<br />
Gain</td>
<td>Aft Attn<br />
NF</td>
</tr>
<tr>
<td>le 7.</td>
<td>r Listed in Tab</td>
<td>8. Effect of Varying the Attenuation (shaded area) in the Aff Preamplifier Listed in Table 7.</td>
<td>ed area) in the</td>
<td>enuation (shad</td>
<td>Varying the Att</td>
<td>e 8. Effect of</td>
<td>Table</td>
</tr>
</tbody>
</table>

Gain Balanced

\*\* Noise Balanced

\*\*\* S/N was set at 12 dB

5-2.16

### TANGENTIAL SENSITIVITY

Tangential sensitivity (TSS) is the point where the top of the noise level with no signal applied is level with the bottom of the noise level on a pulse as shown in Figure 6. It can be determined in the laboratory by varying the amplitude of the input pulse until the stated criterion is reached, or by various approximation formulas.

The signal power is nominally 8±1 dB above the noise level at the TSS point. TSS depends on the RF bandwidth, the video bandwidth, the noise figure, and the detector characteristic.

[Figure, page 331]

Figure 6. Tangential Sensitivity

TSS is generally a characteristic associated with receivers (or RWRs), however the TSS does not necessarily provide a criterion for properly setting the detection threshold. If the threshold is set to TSS, then the false alarm rate is rather high. Radars do not operate at TSS. Most require a more positive S/N for track ( \> 10 dB) to reduce false detection on noise spikes.

### SENSITIVITY CONCLUSION

When all factors effecting system sensitivity are considered, the designer has little flexibility in the choice of receiver parameters. Rather, the performance requirements dictate the limit of sensitivity which can be implemented by the EW receiver.

- 1\. Minimum Signal-to-Noise Ratio (S/N) Set by the accuracy which you want to measure signal parameters and the false alarm requirements.
- 2\. Total Receiver Noise Figure (NF) Set by available technology and system constraints for RF front end performance.
- 3\. Equivalent Noise Bandwidth (B\<sub\>N\</sub\>) Set by minimum pulse width or maximum modulation bandwidth needed to accomplish the system requirements. A choice which is available to the designer is the relationship of pre- (Br) and postdetection (B\<sub\>v\</sub\>) bandwidth. The most affordable approach is to set the post-detection filter equal to the reciprocal of the will allow. Recent studies suggest that pre-detection bandwidths in excess of 100 MHz will allow significant loss of signals minimum pulse width, then choose the pre-detection passband to be as wide as the background interference environment due to "pulse-on-pulse" conditions.
- 4\. Antenna Gain (G) Set by the needed instantaneous FOV needed to support the system time to intercept requirements.

### RECEIVER TYPES AND CHARACTERISTICS

Besides the considerations of noise and noise figure, the capabilities of receivers are highly dependant on the type of receiver design. Most receiver designs are trade-offs of several conflicting requirements. This is especially true of the Electronic Support Measures (ESM) receivers used in Electronic Warfare.

This section consists of a figure and tables that provide a brief comparison of various common ESM receiver types. Figure 1 shows block diagrams of four common ESM receivers. Table 1 is a comparison of major features of receivers. Table 2 shows the receiver types best suited for various types of signals and Tables 3 and 4 compare several direction of arrival (DOA) and emitter location techniques. Table 5 shows qualitative and quantitative comparisons of receiver characteristics.

[Figure, page 334]

Figure 1. Common ESM Receiver Block Diagrams

5-3.2

Table 1. Comparison of Major Features of Receivers

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Receiver</th>
<th>Advantages</th>
<th>Disadvantages</th>
<th>Principal Applications</th>
</tr>
&#10;<tr>
<td>Wideband<br />
crystal video</td>
<td>Simple, inexpensive, instantaneous,<br />
High POI in frequency range</td>
<td>No frequency resolution Poor sensitivity and Poor simultaneous signal performance</td>
<td>RWR</td>
</tr>
<tr>
<td>Turned RF<br />
Crystal Video</td>
<td>Simple, Frequency measurement<br />
Higher sensitivity than wideband</td>
<td>Slow response time<br />
Poor POI</td>
<td>Option in RWR, Frequency<br />
measurement in hybrid</td>
</tr>
<tr>
<td>IFM</td>
<td>Relatively simple Frequency resolution Instantaneous, high POI</td>
<td>Cannot sort simultaneous signals<br />
Relatively poor sensitivity</td>
<td>Shipboard ESM, Jammer power management, SIGINT equipment</td>
</tr>
<tr>
<td>Narrow-band<br />
scanning<br />
Superhet</td>
<td>High sensitivity Good frequency resolution Simultaneous signals don't interfere</td>
<td>Slow response time<br />
Poor POI<br />
Poor against frequency agility</td>
<td>SIGINT equipment Air and ship ESM Analysis part of hybrid</td>
</tr>
<tr>
<td>Wide-band<br />
Superhet</td>
<td>Better response time and POI</td>
<td>Spurious signals generated<br />
Poorer sensitivity</td>
<td>Shipboard ESM<br />
Tactical air warning</td>
</tr>
<tr>
<td>Channelized</td>
<td>Wide bandwidth, Near instantaneous, Moderate frequency resolution</td>
<td>High complexity, cost; Lower reliability; limited sensitivity</td>
<td>SIGINT equipment<br />
Jammer power management</td>
</tr>
<tr>
<td>Microscan</td>
<td>Near instantaneous, Good resolution and dynamic range, Good simultaneous signal capability</td>
<td>High complexity, Limited bandwidth,<br />
No pulse modulation information,<br />
Critical alignment</td>
<td>SIGINT equipment Applications for fine freq analysis over wide range</td>
</tr>
<tr>
<td>Acousto-optic</td>
<td>Near instantaneous, Good resolution,<br />
Good simultaneous signal capability and<br />
Good POI</td>
<td>High complexity, new technology</td>
<td></td>
</tr>
</tbody>
</table>

Table 2. Receiver Types vs. Signal Types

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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Receiver Type</th>
<th>r Type</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Signal<br />
Type</th>
<th>Wide-Band<br />
Crystal Video</th>
<th>TRF Crystal<br />
Video</th>
<th>IFM</th>
<th>Narrow-Band<br />
Superhet</th>
<th>Wide-Band<br />
Superhet</th>
<th>Channelized</th>
<th>Microscan</th>
<th>Acousto-optic</th>
</tr>
&#10;<tr>
<td>CW</td>
<td>Special design<br />
for CW</td>
<td>Special design<br />
for CW</td>
<td>Yes, but<br />
interferes with<br />
pulsed reception</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
</tr>
<tr>
<td>Pulsed</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
</tr>
<tr>
<td>Multiple<br />
Frequency</td>
<td>No</td>
<td>No</td>
<td>No</td>
<td>Yes, but won't<br />
recognize as<br />
same source</td>
<td>N <sub>O</sub></td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
</tr>
<tr>
<td>Frequency<br />
Agile</td>
<td>Yes, doesn't<br />
measure<br />
frequency</td>
<td>No</td>
<td>Yes</td>
<td>No.</td>
<td>Yes (within passband)</td>
<td>Yes</td>
<td>Yes</td>
<td>No/Yes,<br />
depending on<br />
readout time</td>
</tr>
<tr>
<td>PRI<br />
Agile</td>
<td>Yes</td>
<td>Yes</td>
<td>Yes</td>
<td>No/Yes,<br />
depending on<br />
scan rate</td>
<td>Yes</td>
<td>Yes</td>
<td>No/Yes,<br />
imprecision<br />
in TOA</td>
<td>No/Yes,<br />
depending on<br />
readout time</td>
</tr>
<tr>
<td>Chirped</td>
<td>Yes, within<br />
acceptance BW</td>
<td>No</td>
<td>Yes</td>
<td>No/Yes,<br />
depending on<br />
BW</td>
<td>Yes</td>
<td>Yes<br />
(reduced<br />
sensitivity)</td>
<td>No/Yes,<br />
depending<br />
on scan rate</td>
<td>Yes (reduced sensitivity)</td>
</tr>
<tr>
<td>Spread<br />
Spectrum</td>
<td>Yes, within<br />
acceptance BW</td>
<td>No</td>
<td>Yes</td>
<td>No<br />
V</td>
<td>No/Yes,<br />
depending<br />
on BW</td>
<td>Yes<br />
(reduced<br />
sensitivity)</td>
<td>Yes<br />
(reduced<br />
sensitivity)</td>
<td>Yes (reduced sensitivity)</td>
</tr>
</tbody>
</table>

5-3.4

Table 3. Direction of Arrival Measurement Techniques

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<td></td>
<td>Amplitude Comparison</td>
<td>Phase Interferometer</td>
</tr>
<tr>
<td>Sensor Configuration</td>
<td>Typically 4 to 6 Equal spaced Antenna Elements for 360° Coverage</td>
<td>2 or more RHC or LHC Spirals in Fixed Array</td>
</tr>
<tr>
<td>DF Accuracy</td>
<td>$$ DF_{ACC} = \frac{\Theta_{bW}^2 \Delta C_{dB}}{2A S} $$ (Gaussian Antenna Shape)</td>
<td>$DF_{ACC} = \frac{\lambda}{2 \pi d \cos \theta} \Delta \theta$</td>
</tr>
<tr>
<td>DF Accuracy Improvement</td>
<td>Decrease Antenna BW; Decrease Amplitude<br />
Mistrack; Increase Squint Angle</td>
<td>Increase Spacing of Outer Antennas, Decrease<br />
Phase Mistrack</td>
</tr>
<tr>
<td>Typical DF Accuracy</td>
<td>3° to 10° rms</td>
<td>0.1° to 3° rms</td>
</tr>
<tr>
<td>Sensitivity to Multipath/Reflections</td>
<td>High Sensitivity, Mistrack of Several dB Can Cause<br />
Large DF Errors</td>
<td>Relatively Insensitive; Interferometer Can be<br />
Made to Tolerate Large Phase Errors</td>
</tr>
<tr>
<td>Platform Constraints</td>
<td>Locate in Reflection Free Area</td>
<td>Resection Free Area; Real Estate for Array,<br />
Prefers Flat Radome</td>
</tr>
<tr>
<td>Applicable Receivers</td>
<td>Crystal Video; Channelizer, Acousto-Optic;<br />
Compressive; Superheterodyne</td>
<td>Superheterodyne</td>
</tr>
<tr>
<td>ΔC <sub>dB</sub> = Amplitude Monopulse Ratio in dB<br />
S= Squint Angle in degrees<br />
θ <sub>BW</sub> = Antenna Beamwidth in degrees</td>
<td>n dB<br />
s</td>
<td></td>
</tr>
</tbody>
</table>

Table 4. Emitter Location Techniques

|  |  |  |
|----|----|----|
| Measurement Technique | Advantages | Disadvantages |
| Triangulation | Single Aircraft | Non-instantaneous location |
|  |  | Inadequate accuracy for remote targeting |
|  |  | Not forward looking |
| Azimuth/elevation | Single Aircraft | Accuracy degrades rapidly at low altitude |
|  | Instantaneous location possible | Function of range |
| Time Difference of Arrival (Pulsed signals) | of Arrival Very high precision | Very complex, diverse systems required, at least 3 aircraft |
|  | Can support weapon delivery position requirements | High quality receivers, DME (3 sites) very wideband data link |
|  | Very rapid, can handle short on-time threat | Very high performance control processor; requires very high reliability subsystems |

|              |
|--------------|
| Receivers    |
| oť           |
| Comparison o |
| Qualitative  |
| Table 5.     |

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
<th></th>
<th></th>
<th>Tal</th>
<th>Table 5. Qualitative Comparison of Receivers</th>
<th>tive Comparis</th>
<th>son of Receiv</th>
<th>ers</th>
<th>From</th>
<th>From NRL Report 8737</th>
</tr>
<tr>
<th></th>
<th></th>
<th></th>
<th></th>
<th>Receiver Type</th>
<th>r Type</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Feature</th>
<th>Wide-Band<br />
Crystal Video</th>
<th>TRF Crystal<br />
Video</th>
<th>IFM</th>
<th>Narrow-Band<br />
Superhet</th>
<th>Wide-Band<br />
Superhet</th>
<th>Channelized</th>
<th>Microscan</th>
<th>Acousto-optic</th>
</tr>
&#10;<tr>
<td>Instantaneous<br />
Analysis<br />
Bandwidth</td>
<td>Very<br />
wide</td>
<td>Narrow</td>
<td>Very<br />
wide</td>
<td>Narrow</td>
<td>Moderate</td>
<td>Wide</td>
<td>Wide</td>
<td>Moderate</td>
</tr>
<tr>
<td>Frequency<br />
Resolution</td>
<td>Very<br />
poor</td>
<td>Fair</td>
<td>Good</td>
<td>Very<br />
good</td>
<td>Poor</td>
<td>Pair</td>
<td>роод</td>
<td>Good</td>
</tr>
<tr>
<td>Sensitivity</td>
<td>Poor<br />
(No preamp)<br />
Fair (preamp)</td>
<td>Fair/<br />
good</td>
<td>Poor<br />
(No preamp)<br />
Fair (preamp)</td>
<td>Very</td>
<td>Fair</td>
<td>Fair/<br />
good</td>
<td>Very<br />
good</td>
<td>Good</td>
</tr>
<tr>
<td>Dynamic<br />
Range</td>
<td>Fair</td>
<td>Fair/<br />
good</td>
<td>Good</td>
<td>Very<br />
good</td>
<td>Fair</td>
<td>Good</td>
<td>Fair</td>
<td>Poor</td>
</tr>
<tr>
<td>Speed of<br />
Acquisition</td>
<td>Very<br />
Fast</td>
<td>Slow</td>
<td>Very<br />
Fast</td>
<td>Slow</td>
<td>Fast</td>
<td>Very<br />
Fast</td>
<td>Very<br />
Fast</td>
<td>Fast</td>
</tr>
<tr>
<td>Short pulse<br />
Width<br />
Capability</td>
<td>Good</td>
<td>Good</td>
<td>Good</td>
<td>Good</td>
<td>Very<br />
good</td>
<td>Good</td>
<td>Fair</td>
<td>Pair</td>
</tr>
<tr>
<td>Retention of<br />
Signal<br />
Character-<br />
istics</td>
<td>Fair</td>
<td>Fair</td>
<td>Poor</td>
<td>Good</td>
<td>Fair/<br />
good</td>
<td>Good</td>
<td>Poor</td>
<td>Fair/<br />
good</td>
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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Receiver Type</th>
<th>ır Type</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Feature</th>
<th>Wide-Band<br />
Crystal Video</th>
<th>TRF Crystal<br />
Video</th>
<th>IFM</th>
<th>Narrow-Band<br />
Superhet</th>
<th>Wide-Band<br />
Superhet</th>
<th>Channelized</th>
<th>Microscan</th>
<th>Acousto-optic</th>
</tr>
&#10;<tr>
<td>Applicability<br />
to Exotic<br />
Signals</td>
<td>Poor/<br />
fair</td>
<td>Poor</td>
<td>Good</td>
<td>Poor</td>
<td>Fair/<br />
good</td>
<td>Good</td>
<td>Fair/<br />
good</td>
<td>Fair/<br />
good</td>
</tr>
<tr>
<td>High signal<br />
Density<br />
Performance</td>
<td>Poor (high<br />
false alarm<br />
rate from<br />
background)</td>
<td>Fair/<br />
good</td>
<td>Good</td>
<td>Poor</td>
<td>Fair<br />
(depending on<br />
BW)</td>
<td>Fair/good,<br />
depending on<br />
architecture<br />
&amp; processing</td>
<td>Good</td>
<td>Poor</td>
</tr>
<tr>
<td>Simultaneous<br />
Signal<br />
Capability</td>
<td>Poor</td>
<td>Fair/<br />
good</td>
<td>Poor</td>
<td>Good</td>
<td>Fair<br />
(depending on<br />
BW)</td>
<td>Good</td>
<td>Good</td>
<td>Good</td>
</tr>
<tr>
<td>Processing<br />
Complexity</td>
<td>Moderate<br />
depending on<br />
application</td>
<td>Moderate<br />
depending on<br />
application</td>
<td>Moderate</td>
<td>Moderate</td>
<td>Moderate</td>
<td>Low-high<br />
depending on<br />
architecture</td>
<td>Complex</td>
<td>Simple signal processing complex data processing</td>
</tr>
<tr>
<td>Immunity<br />
to Jamming</td>
<td>Poor</td>
<td>Fair</td>
<td>Poor/<br />
Fair</td>
<td>Good</td>
<td>Poor/<br />
Fair</td>
<td>Good</td>
<td>Good</td>
<td>Good</td>
</tr>
<tr>
<td>Power<br />
Requirements</td>
<td>Low</td>
<td>Low/<br />
Moderate</td>
<td>Moderate</td>
<td>Moderate</td>
<td>Moderate</td>
<td>High</td>
<td>Moderate</td>
<td>Moderate/<br />
High</td>
</tr>
<tr>
<td>RF Range<br />
(GHz)</td>
<td>Multi-<br />
octave<br />
(0.5-40)</td>
<td>0.15-18<br />
separate</td>
<td>&gt;0.5 to 40</td>
<td>&lt;0.01 to 40</td>
<td>0.5 to 18</td>
<td>0.5 to 60</td>
<td>&lt;0.5 to 8</td>
<td>0.5-4 (0.5-18 channelized and down conversion)</td>
</tr>
</tbody>
</table>

K-2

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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Receiver Type</th>
<th>r Type</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Feature</th>
<th>Wide-Band<br />
Crystal Video</th>
<th>TRF Crystal<br />
Video</th>
<th>IFM</th>
<th>Narrow-Band<br />
Superhet</th>
<th>Wide-Band<br />
Superhet</th>
<th>Channelized</th>
<th>Microscan</th>
<th>Acousto-optic</th>
</tr>
&#10;<tr>
<td>Max<br />
Instantane-<br />
ous Analysis<br />
Bandwidth</td>
<td>Multi-<br />
octave<br />
(to 17.5<br />
GHz)</td>
<td>As high as desired with equivalent reduction in resolution</td>
<td>Multi-<br />
octave<br />
(1 octave<br />
per unit)</td>
<td>S0 MHz</td>
<td>S00 MHz</td>
<td>~2 GHz without degradation, 17.5 GHz with</td>
<td>0.5 to 2<br />
depending<br />
on PW<br />
limitation</td>
<td>1 GHz</td>
</tr>
<tr>
<td>Frequency<br />
Accuracy</td>
<td>Measurement<br />
accuracy no<br />
better than<br />
analysis BW</td>
<td>Measurement<br />
accuracy no<br />
better than<br />
analysis BW</td>
<td>5-10 MHz</td>
<td>0.5% to 1%</td>
<td>0.5 to 3 MHz</td>
<td>±1 MHz</td>
<td>10 KHz</td>
<td>±1 MHz</td>
</tr>
<tr>
<td>Pulse Width<br />
Range</td>
<td>CW to<br />
50 ns</td>
<td>CW to<br />
50 ns</td>
<td>CW to ~20 ns<br />
(depending<br />
on resolution)</td>
<td>CW to 100 ns<br />
with 20 MHz<br />
resolution</td>
<td>CW to 4 ns<br />
with 500 MHz<br />
resolution</td>
<td>CW to 30 ns (depending on resolution)</td>
<td>CW to 250 ns</td>
<td>CW to 0.5 µs</td>
</tr>
<tr>
<td>Frequency<br />
Resolution</td>
<td>~400 MHz<br />
(no better<br />
than BW)</td>
<td>25 MHz</td>
<td>1 MHz</td>
<td>&lt;0.1 MHz</td>
<td>100-500<br />
MHz</td>
<td>10-125 MHz<br />
(less with<br />
freq vernier)</td>
<td>1 MHz</td>
<td>0.5 to 1<br />
MHz</td>
</tr>
<tr>
<td>Sensitivity<br />
(dBm)</td>
<td>40 to -50<br />
(no preamp)<br />
-80 (with<br />
preamp)</td>
<td>Better<br />
than -80<br />
with<br />
preamp</td>
<td>-40 (no<br />
preamp)<br />
-75 (preamp) 4<br />
GHz BW</td>
<td>-90, 1 MHz<br />
BW</td>
<td>-80, 500 MHz<br />
BW</td>
<td>-70, 10-50<br />
MHz BW</td>
<td>-90, 5-10<br />
MHz BW</td>
<td>-70 to -80</td>
</tr>
<tr>
<td>Maximum<br />
Dynamic<br />
Range (dB)</td>
<td>70</td>
<td>70-80</td>
<td>80 (w/preamp)<br />
100+<br />
(saturated)</td>
<td>8</td>
<td>09</td>
<td>50-80</td>
<td>40-60</td>
<td>25-35</td>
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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Receiver Type</th>
<th>r Type</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>Feature</th>
<th>Wide-Band<br />
Crystal Video</th>
<th>TRF Crystal<br />
Video</th>
<th>IFM</th>
<th>Narrow-Band<br />
Superhet</th>
<th>Wide-Band<br />
Superhet</th>
<th>Channelized</th>
<th>Microscan</th>
<th>Acousto-optic</th>
</tr>
&#10;<tr>
<td>Tuning<br />
Time</td>
<td>•</td>
<td>sm 0S</td>
<td>•</td>
<td>1.0 s<br />
(1 octave)</td>
<td>.12 s<br />
(200 MHz<br />
band)</td>
<td>ı</td>
<td>0.3 µs<br />
LO scan<br />
time</td>
<td>0.5 ms<br />
(integration<br />
time)</td>
</tr>
<tr>
<td>Signal ID<br />
Time</td>
<td>100 ns</td>
<td>50 ms</td>
<td>2-10 ms</td>
<td>~0.1 s</td>
<td>1</td>
<td>2.10ms</td>
<td>~1 µs</td>
<td>•</td>
</tr>
<tr>
<td>Minimum<br />
Weight<br />
(1b)</td>
<td>20 (with<br />
processor)</td>
<td>30</td>
<td>&lt;20 (octave<br />
unit)<br />
65-75 (full<br />
coverage)</td>
<td>60-75</td>
<td>35<br />
(tuner<br />
only)</td>
<td>1309-200<br />
for 0.5<br />
to 18 GHz<br />
coverage</td>
<td>25</td>
<td>$5-62</td>
</tr>
<tr>
<td>Size /<br />
Minimum<br />
Volume (in³)</td>
<td>Small<br />
300<br />
(w/processor)</td>
<td>Small<br />
375</td>
<td>Sm/Moderate<br />
600-1000<br />
~100<br />
miniaturized</td>
<td>Moderate<br />
1500-3000</td>
<td>Moderate<br />
Several<br />
thousand</td>
<td>Large<br />
4000-8000<br />
(0.5-18 GHz<br />
coverage</td>
<td>Moderate<br />
1200-2000</td>
<td>Small<br />
800-1900</td>
</tr>
<tr>
<td>Minimum<br />
Power<br />
(W)</td>
<td>100 (with<br />
processor) &lt;10<br />
without<br />
processor</td>
<td>60 (without<br />
processor)</td>
<td>~50<br />
(octave<br />
unit)</td>
<td>150</td>
<td>150<br />
(tuner<br />
only)</td>
<td>350 to 1200<br />
for 0.5 to<br />
18 GHz<br />
coverage</td>
<td>70-80</td>
<td>200</td>
</tr>
<tr>
<td>Cost</td>
<td>Low</td>
<td>Low/<br />
Moderate</td>
<td>Moderate</td>
<td>Moderate/<br />
High</td>
<td>Moderate/<br />
High</td>
<td>High</td>
<td>Moderate/<br />
High</td>
<td>Low/<br />
Moderate</td>
</tr>
</tbody>
</table>

**6** -3 10

### RADAR MODES

Typical Radar modes are listed below in the general functional category for which they were designed. Not all of these modes are applicable to all radars and certain radars have additional modes.

### • NAVIGATION

Terrain avoidance - A mode in which the radar is set at a fixed depression angle and short range to continuously sweep the ground area directly in front of the aircraft in order to avoid mountains. This is particularly useful during flight into unfamiliar territory when clouds, haze, or darkness obscure visibility.

Ground mapping - A mode in which the radar uses a variety of techniques to enhance ground features, such as rivers, mountains and roads. The mode is unlike air-to-air modes where ground return is rejected from the display.

Precision velocity update / Doppler navigation - A mode in which the radar again tracks ground features, using Doppler techniques, in order to precisely predict aircraft ground speed and direction of motion. Wind influences are taken into account, such that the radar can also be used to update the aircraft inertial navigation system.

### FIGHTER MISSIONS

Pulse scarch - Traditional pulse techniques are used to accurately determine range, angle, and speed of the target. Limitations are easy deception by enemy jamming, and less range when compared to other modes.

aspect targets, giving velocity and azimuth information. Although velocity search can work against tail-on targets, the Velocity search - A high PRF Pulse Doppler waveform is used for long range detection primarily against nose Doppler return is weaker, consequently the maximum detection range is also much less. When the target is in the beam (flying perpendicular to the fighter), the closure (Doppler) is the same as ground return and target return is almost zero. others. Since the radar is sharing it's computing time between targets, the accuracy is less precise than for a single target Track While Scan (TWS) - A system that maintains an actual track on several aircraft while still searching for

Raid assessment - A mode in which the radar has an STT on a single target, but is routinely driven off by a small amount in order to determine if multiple aircraft exists in the immediate vicinity of the target aircraft.

track (STT) mode of operation.

Single-Target-Track (STT) (including air combat maneuvering modes) - Highly precise STT modes are used to plished. The fire control radar continuously directs energy at the target so that the fired missile locates and tracks on the provide the most accurate information to the fire control computer so that accurate missile or gun firing can be accomreflected energy from the target. Air combat maneuvering modes are automatic modes in which the radar has several sweep patterns fixed about the aircraft axis, such that little or no work is required of the pilot in order to lock up a target.

### AIR-TO-GROUND MISSIONS

Weapons delivery - A mode in which ground features are tracked, and particular emphasis is placed on determining range to the ground target, angle of dive, weapons ballistic tables, and aircraft speed

Surveillance/tracking of ground forces/targets - Similar to the above with emphasis on multiple ground features and less on weapons delivery data.

Reconnaissance - A specific navigational mode to aid in identifying specific targets.

### AIR-TO-SURFACE MISSIONS

ASW - Navigational techniques specializing in specific search patterns to aid in detection of enemy submarines.

[Figure, page 344]

### GENERAL RADAR DISPLAY TYPES

There are two types of radar displays in common use today.

### RAW VIDEO

Raw video displays are simply oscilloscopes that display the detected and amplified target return signal (and the receiver noise). Raw video displays require a human operator to interpret the various target noise and clutter signals.

target that usually fades in and out and could be caused by birds, weather, or odd temporary reflections - also referred to On the left hand display of figure 1, an operator could readily identify three targets and a ghost (a ghost is a phony as an angel). Target 3 is a weak return and hidden in the noise - an operator can identify it as a target by the "mouse under the rug" effect of raising the noise base line.

### SYNTHETIC VIDEO

Synthetic video displays use a computer to clean up the display by eliminating noise and clutter and creating it's own precise symbol for each target.

computer validated the ghost as a target. The ghost might be a real target with glint or ECM characteristics that were it is quite clear on the raw video. Target 3 wasn't recognized by the computer because it's to far down in the noise. The On the right hand display target 1 comes and goes because it is barely above the receiver noise level - notice that recognized by the computer but not the operator.

[Figure, page 346]

Figure 1. Radar Display Types

5-5.2

### SEARCH AND ACQUISITION RADARS

They generally use either a PPI or a sector PPI display as shown in figure 2. PPI displays can be either raw video or synthetic video.

PPI scope (plan position indicator). Polar plot of direction and distance. Displays all targets for 360 degrees.

Sector PPI scope. Polar plot of direction and distance.

Displays all targets within a specific sector. Origin may be offset so that "your" radar position may be off the scope.

### TRACKING RADARS

Usually use some combination of A, B, C, or E scope displays. There are many other types of displays that have been used at one time or another - including meters - but those listed here are the most common in use today.

[Figure, page 348]

Figure 2. Common Radar Displays

5-5.4

### A-SCOPE

Target signal amplitude vs range or velocity.

Displays all targets along pencil beam for selected range limits.

Displays tracking gate. Usually raw video. Some modern radars have raw video a-scopes as an adjunct to synthetic video displays.

Must be used with a separate azimuth and elevation display of some sort.

Also called a range scope (R-Scope).

### B-SCOPE

Range vs azimuth or elevation. Displays targets within selected limits.

Displays tracking gate. May be raw or synthetic video.

Surface radars usually have two. One azimuth/one elevation which can result in confusion with multiple

### C-SCOPE

Azimuth vs elevation. Displays targets within selected limits of az and el.

Displays tracking gate. May display bull's-eye or aim dot.

May have range indicator inserted typically as a marker along one side. Usually synthetic video.

Pilots eye view and very common in modern fighter aircraft heads up displays for target being tracked.

Could be used in any application where radar operator needs an "aiming" or "cross hair" view like a rifle

### F-SCOPE

Elevation vs Range similar to a B-scope, with elevation replacing azimuth.

### IFF - IDENTIFICATION - FRIEND OR FOE

Originated in WWII for just that purpose - a way for our secondary radars to identify U.S. aircraft from enemy aircraft by assigning a unique identifier code to U.S. aircraft transponders.

The system is considered a secondary radar system since it operates completely differently and independently of the primary radar system that tracks aircraft skin returns only, although the same CRT display is frequently used for both.

The system was initially intended to distinguish between enemy and friend but has evolved such that the term "IFF" commonly refers to all modes of operation, including civil and foreign aircraft use.

There are four major modes of operation currently in use by military aircraft plus one submode.

- Mode 1 is a nonsecure low cost method used by ships to track aircraft and other ships.
- Mode 2 is used by aircraft to make carrier controlled approaches to ships during inclement weather.
- Mode 3 is the standard system also used by commercial aircraft to relay their position to ground controllers throughout the world for air traffic control (ATC),
- Mode 4 is secure encrypted IFF (the only true method of determining friend or foe)
  - Mode "C" is the altitude encoder.

The non-secure codes are manually set by the pilot but assigned by the air traffic controller.

A cross-band beacon is used, which simply means that the interrogation pulses are at one frequency and the reply pulses are at a different frequency. 1030 MHz and 1090 MHz is a popular frequency pair used in the U.S.

The secondary radar transmits a series of selectable coded pulses. The aircraft transponder receives and decodes the interrogation pulses. If the interrogation code is correct, the aircraft transponder transmits a different series of coded pulses as a reply.

might typically be transmitted at a 10 watt ERP, which is much stronger than the microwatt skin return to the primary The advantage of the transponder is that the coded pulses "squawked" by the aircraft transponders after being interrogated radar. Input power levels may be on the order of several hundred watts.

The transponder antenna is low gain so that it can receive and reply to a radar from any direction.

An adjunct to the IFF beacon is the altitude encoding transponder known as mode C - all commercial and military aircraft have them, but a fair percentage of general aviation light aircraft do not because of cost. The number of transponder installations rises around many large metropolitan areas where they are required for safety (easier identification of aircraft radar tracks).

Air traffic control primary radars are similar to the two dimensional search radar (working in azimuth and range only) and cannot measure altitude.

The expanded display in figure 1 is typical of an ATC IFF response. The aircraft was told to squawk a four digit number such as "4732". The altitude encoded transponder provides the aircraft altitude readout to the ground controllers display along with the coded response identifying that particular aircraft.

[Figure, page 353]

Figure 1. IFF Transponder

### RECEIVER TESTS

Two tone and spurious response (single signal) receiver tests should be performed on EW and radar receivers to evaluate their spurious free dynamic range. A receiver should have three ranges of performance: (1) protection from damage, (2) degraded performance permitted in the presence of a strong interfering signal(s) and no degradation when only a strong desired signal is present, and (3) full system performance.

what is listed in the individual procurement specification. It also places all interfering signals out of band, redesignates each test number with a number "100" higher than previously used, and combines "CS08" as part of CS104. Therefore, to provide meaningful tests for EW and radar systems, the procurement specification must specify the three ranges of performance mentioned in the beginning of this section and that the tests are to be performed with the interfering signal(s) both inband The original MIL-STD-461A design requirement and its companion MIL-STD-462 test requirement specified four receiver tests. These standards allowed the interfering signal(s) to be both inband and out of band, which is meaningful for design and test of EW receivers, however inband testing generally is not meaningful for narrowband communications receivers. These standards were difficult to follow and had to be tailored to properly evaluate the EW and radar system. MIL-STD-461B/C still allowed the interfering signal(s) to be both inband and out of band but deleted the single signal interference test (CS08 Conducted Susceptibility test). MIL-STD-461D/-462D leave the pass/fail criteria entirely up to and out of band. The four tests are as follows (listed in order of likelihood to cause problems):

|  |  |  |
|----|----|----|
|  |  | , |
| Test Name | MIL-STD-461A | MIL-STD-461D |
| Undesired, Single signal interference test | CS08 | Part of CS104 |
| Desired with undesired, two signal interference tests | CS04 | CS104 |
| Two signal intermodulation test | CS03 | CS103 |
| Two signal cross modulation test | CS05 | CS105 |

The rest of this section explains the application of these tests and uses the names of the original MIL-STD-461A tests to separate the tests by function.

### TEST SETUP

A directional coupler used backwards (as shown on page 6-4.5 and in Figure 1) is an easy way to perform two signal tests. The CW signal should be applied to the coupling arm (port B) since the maximum CW signal level is -10 dBm. The pulse signal should be applied to the straight-through path (port C) since the maximum pulse level is +10 dBm being applied to the test unit. This can be accomplished by another directional coupler used in the standard configuration. Dissimilar joints or damaged or corroded microwave components can cause mixing. This can also result if the two signal generators are not isolated from one another. Therefore, even if a directional coupler is used to monitor the signal line, it is still advisable to directly measure the input to the receiver whenever peak. These power levels are achievable with standard laboratory signal generators, therefore one doesn't have to resort to using amplifiers which may distort the signals. Always monitor the output signal to verify spectrally pure signals are Figure 1. Receiver Test Setup When Antenna Can Be Removed

[Figure, page 356]

[Figure, page 356]

Figure 2. Receiver Test Setup When Antenna Is Active

5-7.2 be removed, a modified test as shown in Figure 2 should be performed. The monitoring antenna which is connected to the spectrum analyzer should be the same polarization as the antenna for the receiver being tested. Amplifiers may be there is a suspected receiver failure. This test does not need to be performed in an EMI shielded room and is more suitable for a radar or EW lab where the desired signals are readily available. If the receiver's antenna is active or cannot required for the $F_1$ and $F_2$ signals. It is desirable to perform this test in an anechoic chamber or in free space.

illuminates, the receiver identifies a signal that matches parameters in the User Data File (UDF) or pre-programmed list of emitter identification parameters. If a receiver is different, the following procedures will have to be appropriately tailored. If the UDF does not have entries for very low level signals in the 10% and 90% regions of each band, complete testing is not possible. Most problems due to higher order mixing products and adjacent band leakage are only evident in these regions. In the following tests, the lowest level where the receive light is constantly on is used to identify the minimum receive level. If a receiver has a receive level hysteresis or other idiosyncracy, then using a 50% receive light blinking indicator may be more appropriate. Whatever technique is appropriate, it should be consistently used during the remainder of the test. The maximum frequency for testing is normally 20 GHz. If a millimeter wave receiver is being In the following discussion of CS08, CS04, CS03, and CS05 tests, it is assumed that when the receive light tested, the maximum frequency should be 110 GHz.

### CS08 - UNDESIRED, SINGLE SIGNAL INTERFERENCE TEST

is the most meaningful test for wide band EW receivers which have a bandwidth close to an octave. This test will find false identification problems due to 1) lack of RF discrimination, 2) higher order mixing problems, 3) switch or adjacent channel/band leakage, and 4) cases where the absence of a desired signal causes the receiver to search and be more MIL-STD-461B/C (EMI design requirements) deleted this test. MIL-STD-461D allows a single signal test as part of CS104 (CS04) but specifies it as an out of band test. The original CS08 inband and out of band test is still needed and susceptible. In this latter case, a CS04 two signal test could pass because the receiver is captured by the desired signal, whereas a CS08 test could fail. Examples of the first three failures are as follows:

### EXAMPLE 1

A 2 to 4 GHz receiver which uses video detection (e.g., crystal video) and doesn't measure RF is used for this example. This receiver assumes that if the correct Pulse Repetition Interval (PRI) is measured, it is from a signal in the frequency band of interest. Three cases can cause false identification. Refer to Figure 3.

\(1\) Region A&C. The 2 to 4 GHz band pass filter will pass strong signals in regions A&C. If they have the correct PRI, they will also be identified.

[Figure, page 358]

Figure 3. Frequency Areas in a Sample 2-4 GHz Receiver

- \(2\) Region B. Any other signal besides the desired signal in the 2 to 4 GHz region that has the correct PRI will also be identified as the signal of interest.
- frequencies that are three times the center frequency of the band pass filter. If these signals have the correct PRI, they (3) Region D. Band pass filters with poor characteristics tend to pass signals with only limited attenuation at will be incorrectly identified.

High duty cycle signals (CW or pulse doppler) in regions A, B, C, and D may overload the processing of signals, saturate the receiver, or desensitize the receiver. This case is really a two signal CS04 test failure and will be addressed in the CS04

### EXAMPLE 2

A receiver measuring the carrier frequency of each pulse (i.e. instantaneous pass bands. These unwanted signals result from harmonics of the input RF mixing frequency measurement (IFM)) and the PRI is used for this example. False signal identification can occur due to higher order mixing products showing up in the receiver with harmonics of the Local Oscillator (LO). Refer to Figures 4 and 5.

Mixers are nonlinear devices and yield the sum, difference, and the original signals. Any subsequent amplifier that is saturated will provide additional mixing products.

If a 8.5 GHz signal with a 1 kHz PRI is programmed to be identified in the UDF, measurements are made at the 2.5 GHz Intermediate Frequency (IF), i.e., RF-LO = IF = 8.5-6 = 2.5 GHz.

The same 2.5 GHz signal can result from an RF signal of 9.5 GHz due to mixing with the second harmonic of the LO i.e., 2 X 6 - 9.5 = 2.5 GHz. This signal will be substantially attenuated (approximately 35 dB) when compared to the normal IF of 9.5 - 6 = 3.5 GHz. If the receiver has filters at the IF to reduce the signal density and a filter has minimum insertion loss at 2.5 GHz and maximum insertion loss at 3.5 GHz, then only the low level 2.5 GHz signal will be measured and assumed to be due to a 8.5 GHz input signal whereas the input is really at 9.5 GHz.

[Figure, page 359]

Figure 4. Low Side Mixing

[Figure, page 359]

Figure 5. Low Side Mixing Results

Table 1. Intermodulation Product Suppression result

Mixor

Spurious intermodulation products can also from high side mixing, but generally the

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
<th>000</th>
<th>,</th>
<th>•</th>
</tr>
<tr>
<th>As</th>
<th>ΔΡ-41</th>
<th>7</th>
<th>-</th>
</tr>
<tr>
<th></th>
<th>0</th>
<th>_</th>
<th>1</th>
</tr>
<tr>
<th>input. This</th>
<th>Suppression</th>
<th>¥</th>
<th>9</th>
</tr>
<tr>
<th>case, the L</th>
<th></th>
<th>5 |<br />
2 |<br />
1 |</th>
<th></th>
</tr>
<tr>
<th>suppression</th>
<th></th>
<th>Je Sinc</th>
<th>LICHER</th>
</tr>
&#10;</tbody>
</table>

is shown in Figures 6 and 7.

previously mentioned, the amplitude of intermodulation products is greatly reduced from that of the original signals. Table 1 shows rule of thumb approximate suppression of the LO is a factor. The higher the LO power, the more negative the (reduction), where $\Delta P = P_{RF}(dBm)$ -P\<sub\>LO\</sub\>(dBm). As can be seen, the strength suppression becomes.

2ΔP-18

**AP-32**

2ΔP-14

4-39 -35

-14

ΔP-39

-35

2∆P-11

Courtesy Watkins-Johnson

-17

2∆P-44

-10

**∆P-39**

-20-44 = -64 dB when compared to RF power for full system performance is +10 dBm and the LO power level is If one assumes the maximum +20 dBm, then $\Delta P = -10$ dB minimum. Therefore in this example, the 3RF-2LO mixing product would be $2\Delta P - 44 =$ the desired mixing product.

[Figure, page 360]

Figure 7. High Side Mixing Byproducts

5-7.6

The use of double mixing, as shown in Figure 8, can significantly reduce unwanted signals but it is more expensive. For a 8 GHz signal in, one still generates a 2 GHz IF but by mixing up, then down, unwanted signals are not generated

[Figure, page 361]

5-7.7

Some of these problems can be corrected by:

- \(1\) always having LOs on the high side versus low side of the input RF (but this is more expensive),
- \(2\) using double mixing
- \(3\) software programming the receiver to measure for the potential stronger signal when a weak signal is measured in a certain IF region, and
- \(4\) improved filtering of the LO input to the mixer and the output from the mixer.

### EXAMPLE 3

If the same receiver discussed in example 2 had additional bands (Figure 9) and used a switch at the IF to select individual bands, a strong signal in an adjacent band could be inadvertently measured because:

- \(1\) the switch, which may have 80 dB of isolation when measured outside the circuit, may only have 35 dB isolation when installed in a circuit because of the close proximity of input and output lines,
- \(2\) the strong signal in one band may have the same IF value that is being sought in an adjacent band, and
  - \(3\) the additional parameters such as PRI may be the same.

[Figure, page 362]

As shown in Figure 9, assume that in band 2 we are looking for a 4.5 GHz signal that has a PRI of 1 kHz. Measurements are made at an IF of $3.5 \, \text{GHz} \text{ since LO-RF} = \text{IF} = 8-4.5 = 3.5 \, \text{GHz}$ . If a 6.5 GHz signal is applied to band 3, its IF also equals 3.5 since LO-RF = 10-6.5 = 3.5 GHz. If to band 2. The receiver measures an IF of 3.5 GHz and since the switch is pointed to band 2, it scales the measured IF using the LO of band 2 i.e., LO-IF = RF = 8-3.5 = 4.5 GHz. Therefore, a 4.5 GHz signal is assumed to be measured when a 6.5 this is a strong signal, has a PRI of 1 kHz, and there is switch leakage, a weak signal will be measured and processed when the switch is pointed GHz signal is applied. Similarly this 6.5 GHz signal would appear as a weak 3.5 GHz signal from band 1 or a 9.5 GHz signal from band 4.

[Figure, page 363]

Figure 9. Multi Band Receiver with Common IF supposed to illuminate, i.e., if a test in one band used a PRI corresponding to a PRI in another band where the receive entries of the UDF for each band i.e., show each resulting IF, its PRI, and the sensitivity level that the receive light is threshold is programmed to not be sensitive this will negate the effectiveness of a cross coupling test. Mapping the UDF will facilitate applying a strong signal to one band using the PRI of a desired signal in an adjacent band. In performing this test it is important to map the

Figure 10. Receiver Band with Multiple UDF Entries

### CS08 TEST PROCEDURE

Assume that the receiver band is 2 to 4 GHz as shown in Figure 10. Pick the UDF entry that has the greatest sensitivity. UDF \#1 entry is for a 3±.05 GHz signal with a PRI of 1 kHz. If the test signal is set for the UDF \#1 PRI, a receive light will also occur at the frequencies of UDF \#2 if it also has the same PRI (this is not a test failure). If adjacent bands don't also have entries with the same PRI, then the test should be repeated for the band being tested with at least one of the adjacent band PRI values.

[Figure, page 364]

- \(2\) Raise this signal to its maximum specified level for full system performance. If a maximum level is not specified, use +10 dBm peak for a pulse signal or -10 dBm for a CW signal.
- \(3\) Tune this strong RF signal outside the UDF \#1 range and record any RF frequency where the receive light comes on. If another inband UDF has the same PRI, this is not a failure.

[Figure, page 364]

-7.10

- \(4\) This test is performed both inband and out of band. Out of band tests should be performed on the high end to five times the maximum inband frequency or 20 GHz, whichever is less, and on the low end to IF/5 or 0.05 F\<sub\>n\</sub\>, whichever is less, unless otherwise specified. The out of band power level is +10 dBm peak for a pulse signal or -10 dBm for a CW signal, unless otherwise specified.
- \(5\) If a receive light comes on when it is not supposed to, record the RF and reduce the power level to where the receive light just stays on constantly. Record this level P\<sub\>1\</sub\>. The interference rejection level is P\<sub\>1\</sub\>-P\<sub\>0\</sub\>= P\<sub\>IR\</sub\>
- \(6\) Repeat this test for each type of signal the receiver is supposed to process, i.e. pulse, PD, CW, etc.

### CS04 - DESIRED WITH UNDESIRED, TWO SIGNAL INTERFERENCE TEST

The intent is for a weak desired signal to be received in the presence of an adjacent CW signal. The desired signal is kept tuned at minimal power level and a strong unmodulated signal is tuned outside the UDF region. Radar and EW receivers without preselectors are likely to experience interference when this test is performed inband. Receivers with nonlinear devices before their passive band pass filter, or filters that degrade out of band, are likely to experience susceptibility problems when this test is performed out of band.

and CW signals, this test is performed inband. If the pulse receiver is supposed to desensitize in order to only process pulse signals above the CW level, then only this limited function is tested inband i.e., normally the levels correspond, if a Tests performed inband - An unmodulated CW signal is used. If the receiver is supposed to handle both pulsed CW signal of -20 dBm is present, then the receiver should process pulse signals greater than -20 dBm.

### CS04 TEST PROCEDURE

- \(1\) As shown in Figure 11, initially the pulse signal is tuned to F\<sub\>0\</sub\> and the minimum receive level P\<sub\>0\</sub\> is recorded, i.e., minimum level where the receive light is constantly on.
- \(2\) The pulse signal is raised to the maximum specified level for full system performance and tuned on either side of F\<sub\>0\</sub\> to find the frequencies on both sides (F\<sub\>High\</sub\> and F\<sub\>Low\</sub\>) where the receive light goes out. If a maximum pulse power level is not specified, then +10 dBm peak is used.

In some receivers F\<sub\>L\</sub\> and F\<sub\>H\</sub\> are the band skirts.

[Figure, page 366]

Figure 11. CS04 Test Signals level for full system performance is tuned above F\<sub\>H\</sub\> and below F\<sub\>L\</sub\>. If a maximum CW power level is not specified, then off to verify that the pulse signal can still be received in the absence of interference. If the pulse signal is still being -10 dBm is used. Anytime the receive light is lost, the tuned CW RF value is recorded. The CW signal should be turned received, then the interfering CW signal should be reapplied and decreased to the lowest power level where the receive (3) The pulse signal is returned to the level found in step 1. A CW signal at the maximum specified CW power light stays on constantly. Record this level $P_1$ . The interference rejection level is $P_1 - P_0 = P_{IR}$ .

\(4\) Out of band tests should be performed to five times the maximum inband frequency or 20 Ghz, whichever is less, and on the low end to IF/5 or 0.05 F\<sub\>0\</sub\>, whichever is less, unless otherwise specified. The out of band CW power level is -10 dBm unless otherwise specified.

### Failures - Out of band test

- activate the limiter and cause interference with the inband signal. The solution is to place all non-linear or active (1) If a non-linear device such as a limiter is placed before a band pass filter, a strong out of band signal can devices after a passive band pass filter.
- are three times the center frequency of the band pass filter. Passage of a CW or high duty cycle signal that is out (2) Band pass filters with poor characteristics tend to pass signals with only limited attenuation at frequencies that of band may desensitize or interfere with the processing of a weak inband signal.

### CS03 INTERMODULATION TEST

occurs, the CW signal is tuned to the upper inband limit and then tuned out of band. A similar test is performed below these two signals will mix and produce sum and difference signals. Subsequent mixing will result in a signal at the desired UDF frequency F\<sub\>0\</sub\> since F\<sub\>1\</sub\> - (F\<sub\>2\</sub\>-F\<sub\>1\</sub\>) = F\<sub\>0\</sub\>. These two signals are raised equally to strong power levels. If no problem This two signal interference test places a pulse signal far enough away (Af) from the desired UDF frequency (F\<sub\>0\</sub\>) that it won't be identified. A CW signal is initially placed 2Af away. If an amplifier is operating in the saturated region,

### CS03 TEST PROCEDURES

- \(1\) Set the receiver or jammer to the receive mode. Verify it is working at a desired signal frequency, (F\<sub\>0\</sub\>), and record the minimum signal level i.e., lowest level where the receive light is constantly on (record this level P\<sub\>0\</sub\>).
- \(2\) The modulated signal is raised to the maximum specified level for full system performance and tuned on either side of F\<sub\>0\</sub\> to find the frequency F\<sub\>1\</sub\> on both sides where the receive light goes out. If a maximum power level is not specified, +10 dBm peak is used. The difference between F\<sub\>1\</sub\> and F\<sub\>0\</sub\> is Af as shown in Figure 12.

[Figure, page 368]

Figure 12. Initial CS03 Test Signal (3) As shown in Figure 13, a pulse signal is tuned to $F_1$ and a CW signal is tuned to $F_2$ where $F_2 = F_1 + \Delta f$ on for full system performance are reached. If maximum power levels are not specified, then +10 dBm peak is used for the pulse signal and -10 dBm is used for the CW signal. Whenever the receive light comes on, the two signals should be turned off individually to verify that the failure is due to a combination of the two signals versus (1) a single signal (CS08) type failure or (2) another inband UDF value has been matched. If the failure is due to the two signal operation, then the the high side. The power level of the two signals is initially set to P\<sub\>0\</sub\> and raised together until the maximum specified levels power level (P, and P,) of F, and F, should be recorded. If P\<sub\>1\</sub\>=P\<sub\>2\</sub\>, the intermodulation rejection level is P\<sub\>1\</sub\>-P\<sub\>0\</sub\>=P\<sub\>IM\</sub\>. If P\<sub\>1\</sub\>≠P\<sub\>2\</sub\>, it is desirable to readjust them to be equal when the receive light just comes on.

maximum power test levels described in step 3 without a failure, then F\<sub\>2\</sub\> is tuned to the upper limit of the band. F\<sub\>2\</sub\> should also be tuned out of band to five times the maximum inband frequency or 20 GHz whichever is less unless otherwise specified. The out of band power level is -10 dBm unless otherwise specified. Whenever the receive light comes on, F\<sub\>2\</sub\> should be turned off to verify that the failure is due to a two signal test. If it is, turn F\<sub\>2\</sub\> back on and equally drop the power levels of F\<sub\>1\</sub\> and F\<sub\>2\</sub\> to the lowest level where the receive light just comes on. Record the power levels (P\<sub\>1\</sub\> and P\<sub\>2\</sub\>).

[Figure, page 369]

when performing this test to ensure that the initial placements of F\<sub\>1\</sub\> and F\<sub\>2\</sub\> do not result in either of the signals being (6) Normally if a failure is going to occur it will occur with the initial setting of F\<sub\>1\</sub\> and F\<sub\>2\</sub\>. Care must be taken identified directly.

[Figure, page 369]

Figure 13. CS03 Testing Signal

As shown in Figure 14, if F\<sub\>1\</sub\> was placed at 3.2 GHz it would be identified directly and if F\<sub\>2\</sub\> was placed at 3.4 GHz it would be identified directly. Whereas, if F\<sub\>1\</sub\> was at 3.1 GHz and F\<sub\>2\</sub\> was at 3.2 GHz neither interfering signal would be identified directly but their intermodulation may result in an improper identification at F\<sub\>0\</sub\>. Later when F\<sub\>2\</sub\> is tuned higher, the receive light will come on around 3.4 GHz and 3.6 GHz. This is not a test failure just a case of another inband UDF value being matched.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>3.6 GHz<br />
CW</th>
<th>3.4 GHz<br />
CW</th>
<th>32 GHz 3</th>
<th>3 GHz 3</th>
</tr>
<tr>
<th>-</th>
<th>-</th>
<th>_</th>
<th>-</th>
</tr>
&#10;<tr>
<td>-<br />
-</td>
<td>-</td>
<td>-</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>F <sub>0</sub></td>
</tr>
</tbody>
</table>

Figure 14. Sample UDF Entries

Amplifier Linear

### CS05 - CROSS MODULATION

This two signal interference test places a weak CW signal where the receiver is programmed for a pulse signal and tunes a strong pulse signal elsewhere. As shown in Figure 15, when an amplifier is saturated, lower level signals are suppressed. When an amplifier is operated in the linear region all signals receive the rated linear gain. In this test the pulse signal will cause the amplifier to kick in and out of saturation and modulate the weak CW signal. The receiver may measure the modulation on the CW signal and incorrectly identify it as a pulse signal.

[Figure, page 370]

Figure 15. Cross Modulation Example

### CS05 TEST PROCEDURE

\(1\) Initially the pulse signal is tuned to $F_0$ and the minimum power level $P_0$ where the receive light is constantly on is recorded.

\(2\) As shown in Figure 16, the signal is raised to the maximum specified level for full system performance for a pulse signal and tuned on either side of F\<sub\>0\</sub\> to find the frequencies on both sides, (F\<sub\>High\</sub\> and F\<sub\>Low\</sub\>) where the receive light goes out. If a maximum pulse power level is not specified, then +10 dBm peak is used.

that is 10 dB stronger than the peak power level (P\<sub\>0\</sub\>) measured is step 1. The receive light should not come on. Figure 16. Initial CS05 Test Signals (3) The pulse signal from step 2 is turned off and a second signal is placed at F\<sub\>0\</sub\>. It is a CW signal

[Figure, page 371]

5-7.17 (4) As shown in Figure 17, the strong pulse signal of step 2 is turned back on and tuned above F\<sub\>H\</sub\> and then tuned below Fr. Out of band tests should be performed to the maximum RF of the system + maximum IF or 20 GHz whichever is less and on the low end to the minimum RF of the system minus the maximum IF, unless otherwise specified.

\(5\) If a receive light occurs, turn off the weak CW signal since the "failure" may be due to the tuned pulsed signal, i.e. a CS08 failure or another inband UDF value has been matched.

If the light extinguishes when the weak CW signal is turned off, then turn the signal back on, reduce the value of the high level pulse signal until the minimum level is reached where the light stays on constantly. Record this level as $P_1$ . The cross modulation rejection level is $P_1$ - $P_0$ -10 dB = $P_{CM}$ .

[Figure, page 372]

Figure 17. Final CS05 Test Signals

### Z

### MICROWAVE / RF COMPONENTS

|  |  |  |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|
| Microwave Waveguides and Coaxial Cable6-1 |  | 6-2 | Microwave Coaxial Connectors6-3 | Power Dividers and Directional Couplers6-4 | Attenuators / Filters / DC Blocks | Terminations / Dummy Loads6-6 | Circulators and Diplexers6-7 | Mixers and Frequency Discriminators6-8 | Detectors | Microwave Measurements6-10 |
| : |  | Return Loss / Mismatch Loss | : | : | : | : | : | : | : | Ĭ. |
| : |  | : | : | : | : | : | : | : | : | : |
| • |  | • | • | • | • | • | • | • | • | • |
|  | يد | : | : | : | : | : | : | : | : | : |
| : | <u>6</u> | : | : | : | : | : | : | : | : | : |
| • | <u>;</u> 5 | • | • | • | • | • | • | • | • | • |
| : | Voltage Standing Wave Ratio (VSWR) / Reflection Coefficient | : | : | : | : | : | : | : | : | : |
| : | ٦ | : | : | : | : | : | : | : | : | : |
| • | 7 | • | • | • | • | • | • | • | • | • |
| : | Ö | : | : | : | : | : | : | : | : | : |
| • | .끔 | • | • | • | • | • | • | ٠ | • | • |
| : | <u>B</u> | : | : | : | : | : | : | : | : | : |
| ٠ | छ | : | : | : | : |  | : | : | : | : |
| <u>9</u> | 124 | • | • |  | • |  | • |  | • | • |
| æ | \_ | : | : | SIC | : | : | : | • | : | : |
| Ü | ~ | • | ٠ | ă | ٠ | • | • | S | • | • |
| ┲ | 3 | : | : | 2 | • | : | : | Ö | : | : |
| ij | S | : | : | ŏ | ks | : | : | at | : | • |
| Ö |  | \- | S | ਾਰ | ဗ | 70 | : | \- 🚆 | : | : |
| $\circ$ | .⊇ | SS | o | Ä | B | ğ | : | .月 | : | : |
| þ | at | ្ន | 젔 | ·ặ | Ö | Ÿ | ٠ | Š | • |  |
| ਕ | $\simeq$ | <u>,</u> | ğ | 5 | Ă | \_ | LS | ä | : | 품 |
| cs | Š | Ę | 9 | Ä | \_ | B | × | <u>~</u> | : | ទ្ច |
| Ę | /a | Ë | O | = | S | B | 矣 | 5 | • | 8 |
| ಹ |  | .E | ਫ਼ | Ä | Ē | ₹ | <u>ښ</u> | ē | : | Ĭ |
| 8 | 80 | Σ | .≅ | æ | 团 | Н | Ξ. | ਨੁੱ | • | as |
| Va | ÷ | \\ | õ | SI | $\subseteq$ | \`. | Б | ŗ | : | Ţ |
| \> | ä | SS | O | <u>ಕ</u> | S | ū | ď |  | • | 2 |
| Š | S | Ğ | Š | Ξ. | ö | 9 | īS | ם | S. | Š |
| ž | (J | I | κa | Д | at | Jai | ¥ | ď | ö | ζ |
| Ó | 80 | = | Ó | er | 3 | ·a | 픱 | Š | ್ಷ | ó |
| .₫ | 共 | 픘 | <u>.</u> 5 | ₹ | Ę | Ę | ភ | ž. | ¥ | <u>5</u> |
| Σ | ĭ | ž | Σ | Po | ¥ | Ę | $\ddot{\mathbf{c}}$ | Ź | ۵ | Σ |
|  | • | • |  | . , | • | \- | \_ |  |  |  |

### MICROWAVE WAVEGUIDES and COAXIAL CABLE

In general, a waveguide consists of a hollow metallic tube of arbitrary cross section uniform in extent in the direction of propagation. Common waveguide shapes are rectangular, circular, and ridged. The rectangular waveguide has a width a and height b as shown in figure 1. Commonly used rectangular waveguides have an aspect ratio b/a of approximately 0.5. Such an aspect ratio is used to preclude generation of field variations with height and their attendant unwanted modes. Waveguides are used principally at frequencies in the microwave range; inconveniently large guides would be required to transmit radio-frequency power at longer wavelengths. In the X-Band frequency range of 8.2 to 12.4 GHz, for example, the U.S. standard rectangular waveguide, WR-90, has an inner width of 2.286 cm (0.9 in.) and an inner height of 1.016 cm (0.4 in.).

[Figure, page 375]

Figure 1. The Rectangular Waveguide

In waveguides the electric and magnetic fields are confined to the space within the guides. Thus no power is lost to radiation. Since the guides are normally filled with air, dielectric losses are negligible. However, there is some I2R power lost to heat in the walls of the guides, but this loss is usually very small.

variation in a waveguide for the TE\<sub\>10\</sub\>, TE\<sub\>20\</sub\>, and TE\<sub\>30\</sub\> modes. As can be seen, the first index indicates the number of half wave loops across the It is possible to propagate several modes of electromagnetic width of the guide and the second index, the number of loops across the waves within a waveguide. The physical dimensions of a waveguide determine the cutoff frequency for each mode. If the frequency of the particular mode with minimal attenuation. Otherwise the electromagnetic cable, where cutoff frequency is for the highest useable frequency. The cutoff frequency. For rectangular waveguide this is the TE,0 mode. The TE (transverse electric) signifies that all electric fields are transverse to present. There is a longitudinal component of magnetic field and for this reason the TE\<sub\>m\</sub\> waves are also called H\<sub\>m\</sub\> waves. The TE designation is usually preferred. Figure 2 shows a graphical depiction of the E field impressed signal is above the cutoff frequency for a given mode, the electromagnetic energy can be transmitted through the guide for that energy with a frequency \<u\>below\</u\> cutoff for that particular mode will be attenuated to a negligible value in a relatively short distance. This grammatical use of cutoff frequency is opposite that used for coaxial dominant mode in a particular waveguide is the mode having the lowest the direction of propagation and that no longitudinal electric field is

[Figure, page 376]

Relative Magnitude

Figure 2. TE modes a given input signal, only the energy of the dominant mode can be transmitted through the guide. For example, if for a particular frequency, the width of a rectangular guide is too large, then the TE\<sub\>20\</sub\> mode can propagate causing a myriad of height of the guide - which in this case is zero. It is advisable to choose the dimensions of a guide in such a way that, for problems. For rectangular guides of low aspect ratio the TE\<sub\>20\</sub\> mode is the next higher order mode and is harmonically related to the cutoff frequency of the TE\<sub\>10\</sub\> mode. It is this relationship together with attenuation and propagation considerations that determine the normal operating range of rectangular waveguide.

The discussion on circular waveguides will not be included because they are rarely used in the EW area. Information regarding circular waveguides can be found in numerous textbooks on microwaves.

### CHARACTERISTICS OF STANDARD RECTANGULAR WAVEGUIDES

dimensions are regulated by the frequency of the signal being transmitted. Table 1 tabulates the characteristics of the standard rectangular waveguides. It may be noted that the number following the EIA prefix "WR" is in inside dimension Rectangular waveguides are commonly used for power transmission at microwave frequencies. Their physical of the widest part of the waveguide, i.e. WR90 has an inner dimension of 0.90".

### DOUBLE RIDGE RECTANGULAR WAVEGUIDE

Another type of waveguide commonly used in EW systems is the double ridge rectangular waveguide. The ridges in this waveguide increase the bandwidth of the guide at the expense of higher attenuation and lower power-handling capability. The bandwidth can easily exceed that of two contiguous standard waveguides. Introduction of the ridges mainly lowers the cutoff frequency of the TE\<sub\>10\</sub\> mode from that of the unloaded guide, which is predicated on width alone. The reason for this can easily be explained when the field configuration in the guide at cutoff is investigated. At cutoff there is no longitudinal propagation down the guide. The waves simply travel back and forth between the side walls of the guide. In fact the guide can be viewed as a composite parallel plate waveguide of infinite width where the width corresponds to the direction of propagation of the normal guide. The $TE_{10}$ mode cutoff occurs where this composite guide has its lowest-order resonant frequency. This occurs when there is only one E field maximum across the guide which occurs at the center for a symmetrical ridge. Because of the reduced height of the guide under the ridge, the effective $TE_{10}$ mode resonator is heavily loaded as though a shunt capacitor were placed across it. The cutoff frequency is thus lowered considerably. For the $TE_{20}$ mode the fields in the center of the guide will be at a minimum. Therefore the loading will have a negligible effect. For guides of proper aspect ratio, ridge height, and ridge width, an exact analysis shows that the $TE_{10}$ mode cutoff can be lowered substantially at the same time the $TE_{20}$ and $TE_{20}$ mode cutoffs are raised slightly. Figure 3 shows a typical double

[Figure, page 378]

Figure 3. Double Ridge Waveguide (Table 2 Lists Dimensions A, B, C, D, E, & F)

specifications. In the case of ridged waveguides, in the EIA designation, (WRD350 D36) the first "D" stands for double ridged waveguide shape and Table 2 shows double ridged waveguide

The physical dimensions and characteristics of a WRD350 D24 and WRD350 D36 are radically different. A waveguide ridged ("S" for single ridged), the 350 is the starting frequency (3.5 GHz), and the "D36" indicates a bandwidth of 3.6:1.

with a MIL-W-23351 dash number beginning in 2 (i.e. 2-025) is a double ridge 3.6:1 bandwidth waveguide. Likewise a 1- is a single ridge 3.6:1, a 3- is a single ridge 2.4:1, and a 4- is a double ridge 2.4:1 waveguide.

Figure 4 shows a comparison of the frequency /attenuation characteristics of various waveguides. The attenuation is based on real waveguides which is higher than the theoretical values listed in Tables 1 and 2. Figure 5 shows attenuation characteristics of various RF coaxial cables.

[Figure, page 379]

[Figure, page 379]

Table 1. Rectangular Waveguide Specifications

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
<th></th>
<th></th>
<th></th>
<th></th>
<th>Frec</th>
<th>Frac</th>
<th>ď</th>
<th>Power</th>
<th>Insertion</th>
<th>Dimensions (Inches)</th>
<th>(Inches)</th>
</tr>
<tr>
<th>Waveguide<br />
Size</th>
<th>JAN WG<br />
Desig</th>
<th>MIL-W-85<br />
Dash *</th>
<th>Material</th>
<th>Range<br />
(5H5)</th>
<th>S. Ling</th>
<th>(at 1 Atm</th>
<th>(fig</th>
<th>sson<br />
(#CV) dR/</th>
<th>Outside</th>
<th>Wall</th>
</tr>
<tr>
<th></th>
<th>,</th>
<th></th>
<th></th>
<th>9</th>
<th><strong>1</strong> 2</th>
<th>ફે</th>
<th>Peak</th>
<th>(non /an)</th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<td>WR284</td>
<td>RG48/U<br />
RG75/U</td>
<td>1-039<br />
1-042</td>
<td>Copper<br />
Auminum</td>
<td>2.60 - 3.95</td>
<td>2.08</td>
<td>36<br />
36</td>
<td>7650</td>
<td>.742508<br />
1.116764</td>
<td>3.000x1.500</td>
<td>0.08</td>
</tr>
<tr>
<td>WR229</td>
<td>RG340/U<br />
RG341/U</td>
<td>1-045<br />
1-048</td>
<td>Copper<br />
Auminum</td>
<td>3.30 - 4.90</td>
<td>2.577</td>
<td>30<br />
24</td>
<td>5480</td>
<td>.946671<br />
1.422-1.009</td>
<td>2.418x1.273</td>
<td>0.064</td>
</tr>
<tr>
<td>WR187</td>
<td>RG49/U<br />
RG95/U</td>
<td>1-051<br />
1-054</td>
<td>Copper<br />
Auminum</td>
<td>3.95 - 5.85</td>
<td>3.156</td>
<td>18<br />
14.5</td>
<td>3300</td>
<td>1.395967<br />
2.097-1.454</td>
<td>1.000x1.000</td>
<td>0.064</td>
</tr>
<tr>
<td>WR159</td>
<td>RG343/U<br />
RG344/U</td>
<td>1-057<br />
1-060</td>
<td>Copper<br />
Auminum</td>
<td>4.90 - 7.05</td>
<td>3.705</td>
<td>15<br />
12</td>
<td>2790</td>
<td>1.533-1.160 2.334-1.744</td>
<td>1.718x0.923</td>
<td>0.064</td>
</tr>
<tr>
<td>WR137</td>
<td>RG50/U<br />
RG106/U</td>
<td>1-063<br />
1-066</td>
<td>Copper<br />
Aluminum</td>
<td>5.85 - 8.20</td>
<td>4.285</td>
<td>£<br />
8</td>
<td>1980</td>
<td>1.987-1.562<br />
2.955-2.348</td>
<td>1.500x0.750</td>
<td>0.064</td>
</tr>
<tr>
<td>WR112</td>
<td>RG51/U<br />
RG68/U</td>
<td>1-069<br />
1-072</td>
<td>Copper<br />
Auminum</td>
<td>7.05 - 10.0</td>
<td>5.26</td>
<td>6<br />
4.8</td>
<td>1280</td>
<td>2.776-2.154<br />
4.173-3.238</td>
<td>1.250x0.625</td>
<td>0.064</td>
</tr>
<tr>
<td>WR90</td>
<td>RG52/U<br />
RG67/U</td>
<td>1-075<br />
1-078</td>
<td>Copper<br />
Aluminum</td>
<td>8.2 - 12.4</td>
<td>6.56</td>
<td>3.4</td>
<td>760</td>
<td>4.238-2.995<br />
6.506-4.502</td>
<td>1.000x0.500</td>
<td>0.05</td>
</tr>
<tr>
<td>WR75</td>
<td>RG346/U<br />
RG347/U</td>
<td>1-081<br />
1-084</td>
<td>Copper<br />
Aluminum</td>
<td>10.0 - 15.0</td>
<td>7.847</td>
<td>2.8</td>
<td>620</td>
<td>5.121-3.577<br />
7.698-5.377</td>
<td>0.850x0.475</td>
<td>0.05</td>
</tr>
<tr>
<td>WR62</td>
<td>RG91/U<br />
RG349/U</td>
<td>1-087<br />
1-091</td>
<td>Copper<br />
Auminum</td>
<td>12.4 - 18.0</td>
<td>9.49</td>
<td>1.8</td>
<td>460</td>
<td>6.451-4.743<br />
9.700-7.131</td>
<td>0.702x0.391</td>
<td>0.04</td>
</tr>
<tr>
<td>WR51</td>
<td>RG352/U<br />
RG351/U</td>
<td>1-094<br />
1-098</td>
<td>Copper<br />
Aluminum</td>
<td>15.0 - 22.0</td>
<td>11.54</td>
<td>1.2</td>
<td>310</td>
<td>8.812-6.384<br />
13.250-9.598</td>
<td>0.590x0.335</td>
<td>0.04</td>
</tr>
<tr>
<td>WR42</td>
<td>RG53/U</td>
<td>1-100</td>
<td>Copper</td>
<td>18.0 - 26.5</td>
<td>14.08</td>
<td>9.0</td>
<td>170</td>
<td>13.80-10.13</td>
<td>0.500x0.250</td>
<td>0.0</td>
</tr>
<tr>
<td>WR34</td>
<td>RG354/U</td>
<td>1-107</td>
<td>Copper</td>
<td>2.0 - 33.0</td>
<td>17.28</td>
<td>9.0</td>
<td>140</td>
<td>16.86-11.73</td>
<td>0.420x0.250</td>
<td>0.04</td>
</tr>
<tr>
<td>WR28</td>
<td>RG271/U</td>
<td>3-007</td>
<td>Copper</td>
<td>26.5 - 40.0</td>
<td>21.1</td>
<td>0.5</td>
<td>8</td>
<td>23.02-15.77</td>
<td>23.02-15.77 0.360x0.220</td>
<td>0.04</td>
</tr>
</tbody>
</table>

Table 2. Double Ridge Rectangular Waveguide Specifications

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
<th>ı</th>
<th>nnmann</th>
<th>0727</th>
<th></th>
<th>T</th>
<th></th>
<th>_</th>
<th></th>
<th></th>
<th></th>
<th></th>
</tr>
&#10;<tr>
<th></th>
<td></td>
<td>ŭ.</td>
<td>0.15</td>
<td>0.292</td>
<td>0.215</td>
<td>0.063</td>
<td>0.136</td>
<td>0.136</td>
<td>0.093</td>
<td>0.057</td>
</tr>
<tr>
<th></th>
<td></td>
<td>ш</td>
<td>0.44</td>
<td>0.37</td>
<td>0.272</td>
<td>0.188</td>
<td>0.173</td>
<td>0.173</td>
<td>0.118</td>
<td>0.072</td>
</tr>
<tr>
<th></th>
<td>(seuches)</td>
<td>٥</td>
<td>-</td>
<td>0.816</td>
<td>0.606</td>
<td>0.423</td>
<td>0.421</td>
<td>0.421</td>
<td>0.299</td>
<td>0.214</td>
</tr>
<tr>
<th>runt 2: Double ininge rectaingulat Waveguide Specifications</th>
<td>Dimensions (inches)</td>
<td>၁</td>
<td>2</td>
<td>1.608</td>
<td>1.19</td>
<td>0.852</td>
<td>0.821</td>
<td>0.791</td>
<td>0.551</td>
<td>0.368</td>
</tr>
<tr>
<th>nade an</th>
<td></td>
<td>8</td>
<td>0.715</td>
<td>0.688</td>
<td>0.506</td>
<td>0.323</td>
<td>0.321</td>
<td>0.321</td>
<td>0.219</td>
<td>0.134</td>
</tr>
<tr>
<th>w avegu</th>
<td></td>
<td>A</td>
<td>1.655</td>
<td>1.48</td>
<td>1.09</td>
<td>0.752</td>
<td>0.721</td>
<td>0.691</td>
<td>0.471</td>
<td>0.288</td>
</tr>
<tr>
<th>tangnai</th>
<td>Insertion<br />
Loss</td>
<td>(dB/ft)</td>
<td>0.025<br />
0.025<br />
0.018<br />
0.019</td>
<td>0.0307<br />
0.0303<br />
0.0204</td>
<td>0.0487<br />
0.0481<br />
0.0324</td>
<td>0.146<br />
0.141<br />
0.095</td>
<td>0.106<br />
0.105<br />
0.07</td>
<td>0.0964<br />
0.0951<br />
0.0641</td>
<td>0.171<br />
0.169<br />
0.144</td>
<td>0.358<br />
0.353<br />
0.238</td>
</tr>
<tr>
<th>27.17.2</th>
<td>Power<br />
(at 1 Atm)</td>
<td>Peak</td>
<td>120</td>
<td>150</td>
<td>82</td>
<td>15</td>
<td>22</td>
<td>35</td>
<td>15</td>
<td>ນ</td>
</tr>
<tr>
<th></th>
<td>Pc<br />
(at 1</td>
<td>Š</td>
<td>%</td>
<td>18</td>
<td>œ</td>
<td>4</td>
<td>4</td>
<td>4.8</td>
<td>1.4</td>
<td>0.8</td>
</tr>
<tr>
<th>Conce</th>
<td>Freq<br />
Cutoff</td>
<td>(GHz)</td>
<td>2.093</td>
<td>2.915</td>
<td>3.961</td>
<td>4.222</td>
<td>5.348</td>
<td>6.239</td>
<td>9.363</td>
<td>14.995</td>
</tr>
<tr>
<th>TOTAL WIN</th>
<td>Freq<br />
Range</td>
<td>(GHz)</td>
<td>2.60 -<br />
7.80</td>
<td>3.50 -<br />
8.20</td>
<td>4.75 -<br />
11.00</td>
<td>5.00 -<br />
18.00</td>
<td>6.50 -<br />
18.00</td>
<td>7.50 -</td>
<td>11.00 -<br />
26.50</td>
<td>18.00 -<br />
40.00</td>
</tr>
<tr>
<th></th>
<td>Material</td>
<td></td>
<td>Alum<br />
Brass<br />
Copper<br />
Silver Al</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
<td>Alum<br />
Brass<br />
Copper</td>
</tr>
<tr>
<th></th>
<td></td>
<td>Dash #</td>
<td></td>
<td>4-029<br />
4-303<br />
4-031</td>
<td>4-033<br />
4-034<br />
4-035</td>
<td>2-025<br />
2-026<br />
2-027</td>
<td></td>
<td>4-037<br />
4-038<br />
4-039</td>
<td>4-041<br />
4-042<br />
4-043</td>
<td>4-045<br />
4-046<br />
4-047</td>
</tr>
<tr>
<th></th>
<td>Waveguide</td>
<td>Size</td>
<td>WRD250</td>
<td>WRD350<br />
D24</td>
<td>WRD475<br />
D24</td>
<td>WRD500<br />
D36</td>
<td>WRD650</td>
<td>WRD750<br />
D24</td>
<td>WRD110<br />
D24</td>
<td>WRD180<br />
D24</td>
</tr>
</tbody>
</table>

[Figure, page 382]

Figure 5. Attenuation vs Frequency for a Variety of Coaxial Cables

×1.5

VOLTAGE STANDING WAVE RATIO (VSWR) / REFLECTION COEFFICIENT RETURN LOSS / MISMATCH LOSS

When a transmission line is terminated with an impedance, Z\<sub\>1\</sub\>, that is not equal to the characteristic impedance of the transmission line, Zo, not all of the incident power is absorbed by the termination. Part of the power is reflected back so that phase addition and subtraction of the incident and reflected waves creates a voltage standing wave pattern on the transmission line. The ratio of the maximum to minimum voltage is known as the Voltage Standing Wave Ratio (VSWR) and successive maxima and minima are spaced by $180^{\circ} (\lambda/2)$ .

VSWR = $$ \frac{E_{max}}{E_{min}} = \frac{E_i + E_r}{E_i - E_r} $$ where $\frac{E_{max}}{E_{min}} = \frac{E_i + E_r}{E_{min}}$ where $\frac{E_{max}}{E_{min}} = \frac{E_i + E_r}{E_{min}}$ where $\frac{E_{min}}{E_{min}} = \frac{E_i + E_r}{E_{min}}$ minimum voltage on the standing wave $\frac{E_i}{E_r} = \frac{E_i + E_r}{E_r} = \frac{E_i + E_r}{E_r}$ reflected voltage wave amplitude

The reflection coefficient, $\rho$ , is defined as $E_r/E_i$ and in general, the termination is complex in value, so that $\rho$ will be a complex number.

Additionally we define: $$ \Gamma = \frac{Z_L - Z_O}{Z_L + Z_O} $$ The refection coefficient, p, is the absolute value of the magnitude of $\Gamma$ . The reflection coefficient it is found that

If the equation for VSWR is solved for the reflection coefficient, it is found that:

Reflection = $$ \rho = |\Gamma| = \frac{VSWR-1}{VSWR+1} $$

Consequently, $$ VSWR = \frac{1+\rho}{1-\rho} $$

The return loss is related through the following equations:

Return = 10 log $$ \left| \frac{P_i}{P_r} \right| = -20 \log \left| \frac{E_r}{E_i} \right| = -20 \log \left| \frac{VSWR-1}{VSWR+1} \right| = -20 \log \rho $$

wave to that in the reflected wave, and as defined above always has a Return loss is a measure in dB of the ratio of power in the incident positive value. For example if a load has a Return Loss of 10 dB, then 1/10 of the incident power is reflected. The higher the return loss, the less power is actually lost.

Also of considerable interest is the Mismatch Loss. This is a measure of how much the transmitted power is attenuated due to reflection. It is given by the following equation:

Mismatch Loss = $$ -10 \log (1 - \rho^2) $$

Divide % Voltage loss by 100 to obtain p (reflection coefficient) coefficient of 0.333, a mismatch loss of 0.51 dB, and a return loss of For example, an antenna with a VSWR of 2:1 would have a reflection need for components with low VSWR.

9.54 dB (11% of your transmitter power is reflected back). In some systems this is not a trivial amount and points to the

If 1000 watts (60 dBm/30 dBW) is applied to this antenna, the return loss would be 6.54 dB. Therefore, 112.2 watts would be reflected and 888.8 watts (59.488 dBm/29.488 dBW) would be transmitted, so the mismatch loss would be 0.512 dB.

[Figure, page 384]

Transmission line attenuation improves the VSWR of a load or antenna. For example, a transmitting antenna with a VSWR of 10:1 (poor) and a line loss of 6 dB would measure 1.5:1 (okay) if measure dat the transmitter. Figure 1 shows this effect.

Therefore, if you are interested in determining the performance of antennas, the VSWR should always be measured at the antenna connector itself rather than at the output of the transmitter. Transmit cabling will load the line and create an illusion of

[Figure, page 385]

Figure 1. Reduction of VSWR by Attenuation having a better antenna VSWR. Transmission lines should have their insertion loss (attenuation) measured in lieu of VSWR, but VSWR measurements of transmission lines are still important because connection problems usually show up considerable computing power in the network analyzer, the return loss is calculated from the equation given previously, voltage, the reflection coefficient and terminating impedance could be calculated. This was a time consuming process since Problems with detector characteristics also made the process less accurate. The modern network analyzer system sweeps very large frequency bandwidths and measures the incident power, P,, and the reflected power, P,. Because of the Historically VSWR was measured by probing the transmission line. From the ratio of the maximum to minimum the measurement was at a single frequency and mechanical adjustments had to be made to minimize coupling into circuits. and displayed in real time. Optionally, the VSWR can also be calculated from the return loss and displayed real time.

If a filter is needed on the output of a jammer, it is desirable to place it approximately half way between the jammer and antenna. This may allow the use of a less expensive filter, or a reflective filter vs an absorptive filter.

and zero dB return loss even though there is a 180° phase difference between the reflection coefficients. These two Special cases exist when comparing open and shorted circuits. These two conditions result in the same $\infty$ VSWR conditions are used to calibrate a network analyzer.

### MICROWAVE COAXIAL CONNECTORS

distortion. Except for the sexless APC-7 connector, all other connectors are identified as either male (plugs) which have a center conductor that is a probe or female (jacks) which have a center conductor that is a receptacle. Sometimes it is hard to distinguish them as some female jacks may have a hollow center "pin" which appears to be male, yet accepts a smaller male contact. An adapter is an " zero loss interface between two connectors and is called a barrel when both connectors are identical. Twelve types of coaxial connectors are described below, however other special purpose connectors For high-frequency operation, the average circumference of a coaxial cable must be limited to about one wavelength in order to reduce multimodal propagation and eliminate erratic reflection coefficients, power losses, and signal exist, including blind mate connectors where spring fingers are used in place of threads to obtain shielding (desired connector shielding should be at least 90 dB). Figure 1 shows most of these connectors pictorially (\* actual size) and Figure 2 shows their frequency range.

- 1\. APC-2.4 (2.4mm) The 50 $\Omega$ APC-2.4 (Amphenol Precision Connector-2.4 mm) is also known as an OS-50 connector. It was designed to operate at extremely high microwave frequencies (up to 50 GHz).
- or female end of this 50 \Q connector can mate with the opposite type of SMA connector. The APC-3.5 APC-3.5 (3.5mm) - The APC-3.5 was originally developed by Hewlett-Packard (HP), but is now manufactured by Amphenol. The connector provides repeatable connections and has a very low VSWR. Either the male connector can work at frequencies up to 34 GHz.
- APC-7 (7mm) The APC-7 was also developed by HP, but has been improved and is now manufactured by repeatable connecting device used for very accurate 50 $\Omega$ measurement applications. Its VSWR is extremely Amphenol. The connector provides a coupling mechanism without male or female distinction and is the most low up to 18 GHz. Other companies have 7mm series available. 6

<!-- -->

- BNC (OSB) The BNC (Bayonet Navy Connector) was originally designed for military system applications during World War II. The connector operates best at frequencies up to about 4 GHz; beyond that it tends to radiate electromagnetic energy. The BNC can accept flexible cables with diameters of up to 6.35 mm (0.25 in.) and characteristic impedance of 50 to 75 Q. It is now the most commonly used connector for frequencies under 1 GHz.
- SC (OSSC) The SC coaxial connector is a medium size, older type constant 50 \\\Omega\\ impedance. It is larger than the BNC, but about the same as Type N. It has a frequency range of 0-11 GHz. Ś
- C The C is a bayonet (twist and lock) version of the SC connector.
- SMA (OSM/3mm) The SMA (Sub-Miniature A) connector was originally designed by Bendix Scintilla connector) and many other electronic companies. It is a 50 \\\textstyle threaded connector. The main application of SMA connectors is on components for microwave systems. The connector normally has a frequency range Corporation, but it has been manufactured by the Omni-Spectra division of M/ACOM (as the OSM to 18 GHz, but high performance varieties can be used to 26.5 GHz.
- SSMA (OSSM) The SSMA is a microminiature version of the SMA. It is also 50 \Quad and operates to 26.5 GHz with flexible cable or 40 GHz with semi-rigid cable.
- SMC (OSMC) The SMC (Sub-Miniature C) is a 50 $\Omega$ or 75 $\Omega$ connector that is smaller than the SMA. The connector can accept flexible cables with diameters of up to 3.17 mm (0.125 in.) for a frequency range of up 6

<!-- -->

- 10\. SMB (OSMB) The SMB is like the SMC except it uses quick disconnect instead of threaded fittings. It is a 50 / 75 \alpha connector which operates to 4 GHz with a low reflection coefficient and is useable to 10 GHz.
- TNC (OST) The TNC (Threaded Navy Connector) is merely a threaded BNC. The function of the thread is to stop radiation at higher frequencies, so that the connector can work at frequencies up to 12 GHz (to 18 GHz when using semi-rigid cable). It can be 50 or 75 Ω.
- Type N (OSN) The 50 or 75 \\\Omega Type N (Navy) connector was originally designed for military systems during World War II and is the most popular measurement connector for the frequency range of 1 to 11 GHz. The precision 50 \\\Omega APC-N and other manufacturers high frequency versions operate to 18 GHz. 77

Note: Always rotate the movable coupling nut of the plug, not the cable or fixed connector, when mating connectors. Since the center pin is stationary with respect to the jack, rotating the jack puts torque on the center pin. With TNC and smaller connectors, the center pin will eventually break off.

An approximate size comparison of these connectors is depicted below (not to scale).

Large ==================================== 3.5mm SMA 2.4mm SSMA

[Figure, page 390]

Figure 1. Microwave Coaxial Connectors (Connector Orientation Corresponds to Name Below It)

Type N Plug - TNC Jack

SSMA Jack - BNC Jack

SMA Plug - TNC Plug

[Figure, page 391]

Double ridge Waveguide - SMA Jack

[Figure, page 391]

SMC Plug - SMA Jack

[Figure, page 391]

7mm - 3.5mm Plug

Waveguide - 7mm

Standard

Figure 1. Microwave Coaxial connectors (Continued)

[Figure, page 391]

[Figure, page 392]

Figure 2. Frequency Range of Microwave Connectors

6-3.6

### POWER DIVIDERS AND DIRECTIONAL COUPLERS

A directional coupler is a passive device which couples part of the transmission power by a known amount out through another port, often by using two transmission lines set close enough together such that energy passing through one is coupled to the other. As shown in Figure 1, the device has four ports: input, transmitted, coupled, and isolated. The term "main line" refers to the section between ports 1 and 2. On some directional couplers, the main line is designed for high power operation (large connectors), while the coupled port may use a small SMA

[Figure, page 393]

Figure 1. Directional Coupler connector. Often the isolated port is terminated with an internal or external matched load (typically 50 ohms). It should be pointed out that since the directional coupler is a linear device, the notations on Figure 1 are arbitrary. Any port can be the input, (as in Figure 3) which will result in the directly connected port being the transmitted port, adjacent port being the will limit port operation. The coupled output from the directional coupler can be used to obtain the information (i.e., frequency and power level) on the signal without interrupting the main power flow in the system (except for a power reduction see Figure 2). When the power coupled out to port three is half the input power (i.e. 3 dB below the input power level), the referred to as a 90 degree hybrid, hybrid, or 3 dB coupler. The frequency range for coaxial couplers specified by coupled port, and the diagonal port being the isolated port. Physical considerations such as internal load on the isolated port power on the main transmission line is also 3 dB below the input power and equals the coupled power. Such a coupler is manufacturers is that of the coupling arm. The main arm response is much wider (i.e. if the spec is 2-4 GHz, the main arm could operate at 1 or 5 GHz - see Figure 3). However it should be recognized that the coupled response is periodic with frequency. For example, a $\lambda/4$ coupled line coupler will have responses at $n\lambda/4$ where n is an odd integer.

impedance match at all ports when the other ports are terminated in matched loads. These performance characteristics of Common properties desired for all directional couplers are wide operational bandwidth, high directivity, and a good hybrid or non-hybrid directional couplers are self-explanatory. Some other general characteristics will be discussed below.

### COUPLING FACTOR

The coupling factor is defined as: Coupling factor (dB) = -10 log $\frac{P_3}{P_1}$

where P\<sub\>1\</sub\> is the input power at port 1 and P\<sub\>3\</sub\> is the output power from the coupled port (see Figure 1).

The coupling factor represents the primary property of a directional coupler. Coupling is not constant, but varies with frequency. While different designs may reduce the variance, a perfectly flat coupler theoretically cannot be built. Directional couplers are specified in terms of the coupling accuracy at the frequency band center. For example, a 10 dB coupling ± 0.5 dB means that the directional coupler can have 9.5 dB to 10.5 dB coupling at the frequency band center. The accuracy is due to dimensional tolerances that can be held for the spacing of the two coupled lines. Another coupling specification is frequency sensitivity. A larger frequency sensitivity will allow a larger frequency band of operation. Multiple quarter-wavelength coupling sections are used to obtain wide frequency bandwidth directional couplers. Typically this type of directional coupler 2:1 frequency bandwidth coupler design that produces a 10 dB coupling with a ±0.1 dB ripple would, using the previous is designed to a frequency bandwidth ratio and a maximum coupling ripple within the frequency band. For example a typical accuracy specification, be said to have 9.6 ± 0.1 dB to 10.4 ± 0.1 dB of coupling across the frequency range.

[Figure, page 395]

In an ideal directional coupler, the main line loss port 1 to port 2 $(P_1 - P_2)$ due to power coupled to the coupled output port is:

Insertion loss (dB) = 10 log $$ \left| 1 - \frac{P_3}{P_1} \right| $$

The actual directional coupler loss will be a combination of coupling loss, dielectric loss, conductor loss, and VSWR loss. Depending on the frequency range, coupling loss becomes less significant above 15 dB coupling where the other losses constitute the majority of the total loss. A graph of the theoretical insertion loss (dB) vs coupling (dB) for a dissipationless coupler is shown in Figure 2.

[Figure, page 395]

Figure 2. Coupling Insertion Loss

### ISOLATION

Isolation of a directional coupler can be defined as the difference in signal levels in dB between the input port and the isolated port when the two output ports are terminated by matched loads, or: Isolation (dB) = -10 log $\frac{P_4}{P_1}$

Isolation can also be defined between the two output ports. In this case, one of the output ports is used as the input; the other is considered the output port while the other two ports (input and isolated) are terminated by matched loads. Consequently: Isolation (dB) = -10 $\log \frac{P_3}{P_2}$

The isolation between the input and the isolated ports may be different from the isolation between the two output ports. For example, the isolation between ports 1 and 4 can be 30 dB while the isolation between ports 2 and 3 can be a different value such as 25 dB. If both isolation measurements are not available, they can assumed to be equal. If neither are available, an estimate of the isolation is the coupling plus return loss (see VSWR section). The isolation should be as high as possible. In actual couplers the isolated port is never completely isolated. Some RF power will always be present. Waveguide directional couplers will have the best isolation.

tone receiver tests. In Figure 3, one signal enters port $P_3$ and one enters port $P_2$ , while both exit port $P_1$ . The signal from port $P_3$ to port $P_1$ will have 0.5 dB loss. The internal load If isolation is high, directional couplers are excellent for combining signals to feed a single line to a receiver for twoon the isolated port will dissipate the signal losses from port P\<sub\>3\</sub\> and port P\<sub\>2\</sub\>. If the isolators in Figure 3 are neglected, the isolation measurement (port P\<sub\>2\</sub\> to port P\<sub\>3\</sub\>) determines the amount of power from the signal generator F\<sub\>2\</sub\> that will be injected into the signal generator F\<sub\>1\</sub\>. As the injection level increases, it may cause modulation of signal generator F\<sub\>1\</sub\>, or even injection phase locking. Because of the symmetry of the directional coupler, the reverse injection will happen with the same possible modulation problems of signal generator F\<sub\>2\</sub\> by F\<sub\>1\</sub\>. Therefore the isolators are used in Figure 3 to effectively increase the isolation (or directivity) of the directional coupler. Consequently the injection loss will be the isolation of the isolator.

[Figure, page 397]

Figure 3. Two-Tone Receiver Tests

### DIRECTIVITY

Directivity is directly related to Isolation. It is defined as:

Unrectivity (dB) = -10 $$ \log \frac{P_4}{P_4} = -10 \log \frac{P_4}{P_1} + 10 \log \frac{P_3}{P_1} $$

where: P\<sub\>3\</sub\> is the output power from the coupled port and P\<sub\>4\</sub\> is the power output from the isolated port.

The directivity should be as high as possible. Waveguide directional couplers will have the best directivity. Directivity is not directly measurable, and is calculated from the isolation and coupling measurements as:

### HYBRIDS

The hybrid coupler, or 3 dB directional coupler, in which the two outputs are of equal amplitude takes many forms. Not too long ago the quadrature (90 degree) 3 dB coupler with outputs 90 degrees out of phase was what came to mind when If 180 degrees, it is a 180 degree hybrid. Even the Wilkinson power divider which has 0 degrees phase difference is actually a hybrid coupler was mentioned. Now any matched 4-port with isolated arms and equal power division is called a hybrid or hybrid coupler. Today the characterizing feature is the phase difference of the outputs. If 90 degrees, it is a 90 degree hybrid. a hybrid although the fourth arm is normally imbedded.

Applications of the hybrid include monopulse comparators, mixers, power combiners, dividers, modulators, and phased array radar antenna systems.

### AMPLITUDE BALANCE

This terminology defines the power difference in dB between the two output ports of a 3 dB hybrid. In an ideal hybrid circuit, the difference should be 0 dB. However, in a practical device the amplitude balance is frequency dependent and departs from the ideal 0 dB difference.

### PHASE BALANCE

the type used. However, like amplitude balance, the phase difference is sensitive to the input frequency and typically will vary The phase difference between the two output ports of a hybrid coupler should be 0, 90, or 180 degrees depending on a few degrees.

The phase properties of a 90 degree hybrid coupler can be used to great advantage in microwave circuits. For example in a balanced microwave amplifier the two input stages are fed through a hybrid coupler. The FET device normally has a very poor match and reflects much of the incident energy. However, since the devices are essentially identical the reflection coefficients from each device are equal. The reflected voltage from the FETs are in phase at the isolated port and are 180° different at the input port. Therefore, all of the reflected power from the FETs goes to the load at the isolated port and no power goes to the input port. This results in a good input match (low VSWR).

If phase matched lines are used for an antenna input to a 180° hybrid coupler as shown in Figure 4, a null will occur directly between the antennas. If you want to receive a signal in that position, you would have to either change the hybrid type or line length. If you want to reject a signal from a given direction, or create the difference pattern for a monopulse radar, this is a good approach.

[Figure, page 399]

Figure 4. Balanced Antenna Input

### OTHER POWER DIVIDERS

Both in-phase (Wilkinson) and quadrature (90°) hybrid couplers may be used for coherent power divider applications. The Wilkinson's power divider has low VSWR at all ports and high isolation between output ports. The input and output impedances at each port is designed to be equally between the output ports. Dividers are made up of multiple couplers, and like couplers, may be reversed and used as multiplexers. The drawback is that for a four channel multiplexer, the output consists of only 1/4 the power from each, and is relatively inefficient. Lossless multiplexing power divider is shown in Figure 5. Ideally, input power would be divided equal to the characteristic impedance of the microwave system. A typical can only be done with filter networks.

anti-phase for the E-Plane tee. The combination of these two tees to form a hybrid tee allowed the realization of a four-port component which could perform the vector sum $(\Sigma)$ and difference $(\Delta)$ of two coherent microwave signals. This device is equally, but because of the different field configurations at the junction, the electric fields at the output arms are in-phase for the H-Plane tee and are Coherent power division was first accomplished by means of simple Tee junctions. At microwave frequencies, waveguide tees have two possible forms - the H-Plane or the E-Plane. These two junctions split power known as the magic tee.

[Figure, page 400]

Figure 5. Power Divider

### POWER COMBINERS

then recombine to feed a single antenna with high power as shown in Figure 6. This approach allows the use of numerous Since hybrid circuits are bi-directional, they can be used to split up a signal to feed multiple low power amplifiers, tower power amplifiers in the less expensive and circuitry instead of approach is to antenna and let the a lens which is a single high power TWT. Yet another amplifier combined in space or be used to feed have each solid (See page 3-4.7) (SSA) feed attached power antenna. state

[Figure, page 401]

Figure 6. Combiner Network

### Sample Problem:

If two 1 watt peak unmodulated RF carrier signals at 10 GHz are received, how much peak power could one measure?

The phase error could be due to a hybrid being used to combine the same signal received from two aircraft antennas.

[Figure, page 402]

- A. 0 watts
- B. 0.5 watts
- C. 1 watt
- D. 2 watts
- E. All of these

[Figure, page 402]

Figure 7. Sinewaves Combined Using Various Phase Relationships

Figure 7.

### ATTENUATORS / FILTERS / DC BLOCKS

### ATTENUATORS

An attenuator is a passive microwave component which, when inserted in the signal path of a system, reduces the order to reduce measurement uncertainties. They are sometimes used simply to absorb power, either to reduce it to a signal by a specified amount. They normally possess a low VSWR which makes them ideal for reducing load VSWR in measurable level, or in the case of receivers to establish an exact level to prevent overload of following stages.

Attenuators are classified as either fixed or variable and either reflective or non-reflective. The fixed and variable attenuators are available in both waveguide and coaxial systems. Most of the receivers under 20 GHz use coaxial type attenuators.

### FIXED

The performance characteristics of a fixed attenuator are:

- . input and output impedances
- flatness with frequency
- 3\. average and peak power handling capability
- . temperature dependence

### VARIABLE

The variable attenuator can be subdivided into two kinds: step attenuator and continuously variable attenuator. In a step attenuator, the attenuation is changed in steps such as 10 dB, 1 dB or 0.5 dB. In a continuously variable attenuator, the attenuation is changed continuously and a dial is usually available to read the attenuation either directly or indirectly from a calibration chart.

For a variable attenuator, additional characteristics should be considered, such as:

- amount or range of attenuations
- insertion loss in the minimum attenuation position
  - incremental attenuation for step attenuator
- accuracy of attenuation versus attenuator setting
  - attenuator switching speed and switching noise.

### REFLECTIVE

A reflective attenuator reflects some portion of the input power back to the driving source. The amount reflected is a function of the attenuation level. When PIN diodes are zero or reverse biased, they appear as open circuits when shunting a transmission line. This permits most of the RF input power to travel to the RF output. When they are forward biased, they absorb some input, but simultaneously reflect some back to the input port. At high bias current, most RF will be reflected back to the input resulting in a high input VSWR and high attenuation.

### ABSORPTIVE

This is accomplished by configuring the diodes in the form of a Pi network that remains matched for any bias state or by The VSWR of a non-reflective (absorptive) PIN diode attenuator remains good at any attenuation level (bias state). use of a 90° hybrid coupler to cancel the waves reflected to the input connector.

### MICROWAVE FILTERS

frequency. A good example for the latter application is the channelized receiver in which banks of filters are used to separate input signals. Sometimes filters are also used for impedance matching. Filters are almost always used before and noise and signals. There are many books which are devoted to filter designs. There are many kinds of filters used in Microwave filters are one of the most important components in receivers. The main functions of the filters are: (1) to reject undesirable signals outside the filter pass band and (2) to separate or combine signals according to their after a mixer to reduce spurious signals due to image frequencies, local oscillator feedthrough, and out-of-frequency band microwave receivers, so it is impossible to cover all of them.

If a filter is needed on the output of a jammer, it is desirable to place it approximately half way between the jammer and antenna vs adjacent to either. The transmission line attenuation improves the VSWR of the filter at the transmitter. This may allow use of a less expensive filter, or use of a reflective filter vs an absorptive filter

A filter is a two-port network which will pass and reject signals according to their frequencies. There are four kinds of filters according to their frequency selectivities. In the examples that follow, f\<sub\>L\</sub\> = low frequency, f\<sub\>M\</sub\> = medium frequency, and f\<sub\>H\</sub\> = high frequency. Their names reflect their characteristics, and they are:

A low-pass filter which passes the low frequency signals below a predetermined value as shown in figure 1.

[Figure, page 406]

Figure 1. Low-Pass Filter

A high-pass filter which passes the high frequency signals above a predetermined value as in figure 2.

[Figure, page 407]

A band-pass filter which passes signals between two predetermined frequencies as shown in figure 3.

[Figure, page 408]

Figure 3. Band-Pass Filter asymmetrical filter. In this filter the sharpness of the rejection band attenuation is significantly different above and below the center frequency. One additional note regarding band-pass filters or filters in general, their performance should always A band-pass filter with different skirt slopes on the two sides of the pass band is sometimes referred to as an be checked in the out-of-band regions to determine whether or not they posses spurious responses. In particular they should be checked at harmonics of the operating frequency.

4\. A band reject filter (sometimes referred to as a bandstop or notch filter) which rejects signals between two predetermined frequencies such as high power signals from the aircraft's own radar as shown in Figure 4.

[Figure, page 409]

In general, filters at microwave frequencies are composed of resonate transmission lines or waveguide cavities that, when combined, reflect the signal power outside the filter frequency pass band and provide a good VSWR and low loss within the frequency pass band. As such, specifications for filters are maximum frequency, pass band loss, VSWR, and rejection level at a frequency outside of the pass band. The trade-offs for filters are a higher rejection for a fixed frequency pass band or a larger frequency pass band for a fixed rejection, which requires a filter with more resonators, which produce higher loss, more complexity, and larger size.

### C BLOCKS

DC Blocks are special connectors which have a capacitor (high pass filter) built into the device. There are three basic types:

- 1\. INSIDE The high pass filter is in series with the center conductor as shown in figure 5. DC is blocked on the center conductor.
- 2\. OUTSIDE The high pass filter is in series with the cable shield as shown in figure 6.
- 3\. INSIDE/OUTSIDE A high pass arrangement is connected to both the inner and outer conductors.

DC Blocks are ideal for filtering DC, 60 Hz, and 400 Hz from the RF line.

proportional to size, a large size produces more capacitance with more In general, capacitors with a large value of capacitance do not have the least loss at microwave frequencies. Also, since capacitance is inductance. Because of these reasons, D.C. blocks are typically available with a high pass frequency band starting in the region of 0.1 to 1 GHz.

[Figure, page 410]

Figure 5. Inside DC Block

[Figure, page 410]

Figure 6. Outside DC Block

[Figure, page 410]

### TERMINATIONS / DUMMY LOADS

directional coupler and the unused port of a power divider (i.e., only three ports of a four-way power divider are used) be A termination is a one-port device with an impedance that matches the characteristic impedance of a given transmission line. It is attached to a certain terminal or port of a device to absorb the power transmitted to that terminal or to establish a reference impedance at that terminal. Important parameters of a termination are its VSWR and power handling capacity. In a receiver, terminations are usually placed at various unconnected ports of components such as hybrid and power dividers to keep the VSWR of the signal path low. It is extremely important that the isolated port in a properly terminated. All of the design considerations of directional couplers and power dividers are based on the fact that all ports are terminated with matched loads. If an unused port is not properly terminated, then the isolation between the output ports will be reduced which may severely degrade the performance of the receiver.

A termination is the terminology used to refer to a low power, single terminal device intended to terminate a transmission line. Similar devices designed to accommodate high power are generally termed dummy loads.

### TERMINATIONS:

They are useful as dummy antennas and as terminal loads for impedance measurements of transmission devices such as Terminations are employed to terminate unconnected ports on devices when measurements are being performed. filters and attenuators.

elements provide compact, rugged terminations suitable for the most severe environmental conditions with laboratory The resistive elements in most terminations are especially fabricated for use at microwave frequencies. Two types are commonly employed: (1) resistive film elements, and (2) molded resistive tapers. The resistive film is very thin compared to the skin depth and normally very short relative to wavelength at the highest operating frequency. The molded taper consists of a dissipative material evenly dispersed in a properly cured dielectric medium. Both forms of resistive stability and accuracy.

Terminations should be properly matched to the characteristic impedance of a transmission line. The termination characteristics of primary concern are:

a\. operating frequency range b. average power handling capability c. operating temperature range d. VSWR e. size f. weight

Many microwave systems employ directional couplers which require terminations on at least one port, and most have various modes of operation or test where terminations are needed on certain terminals.

A matched termination of a generalized transmission line is ideally represented by an infinite length of that line having small, but non-zero loss per unit length so that all incident energy is absorbed and none is reflected.

Standard mismatches are useful as standards of reflection in calibrating reflectometer setups and other impedance measuring equipment. They are also used during testing to simulate specific mismatches which would be encountered on the terminals of components once the component is installed in the actual system. The following table shows common mismatches with the impedance that can provide the mismatch.

|  |  |  |  |  |  |
|----|----|----|----|----|----|
|  | Z <sub>L</sub> (lower) | 50 $\Omega$ (matched) | **Q** 04 | 33.3 0 | Ω 52 |
| Common Mismatches ( $Z_0 = 50 \Omega$ ) | \$Z\_{\rm L}\$ (higher) | 50 \Q (matched) | 62.5 **Q** | 75 Q | 100 **Q** |
|  | Ratio | 1.0:1 | 1.25:1 | 1.50:1 | 2.00:1 |

### DUMMY LOADS

A dummy load is a high power one port device intended to terminate a transmission line. They are primarily employed to test high power microwave systems at full power capacity. Low power coaxial loads are generally termed terminations and typically handle one watt or less.

Most radars or communications systems have a dummy load integrated into them to provide a non-radiating or EMCON mode of operation, or for testing (maintenance).

Three types of dissipative material are frequently employed in dummy loads: (1) lossy plastic, (2) refractory, and (3) water.

The lossy plastic consists of particles of lossy material suspended in plastic medium. This material may be designed to provide various attenuations per unit length but is limited as to operating temperature. It is employed primarily for low

The refractory material is a rugged substance that may be operated at temperatures up to 1600°F. It is virtually incapable of being machined by ordinary means but is often fabricated through diamond wheel grinding processes. Otherwise material must be fired in finished form. Such material is employed in most high power applications.

coupled through a leaky wall to the water which flows alongside the main guide. Water loads are employed for extremely The dissipative properties of water are also employed for dummy load applications. Energy from the guide is high power and calorimetric applications.

While dummy loads can operate over full waveguide bands, generally a more economical unit can be manufactured for use over narrower frequency ranges.

The power rating of a dummy load is a complex function dependent upon many parameters, including average and peak power, guide pressure, external temperature, guide size, air flow, and availability of auxiliary coolant. The average and peak powers are interrelated in that the peak power capacity is a function of the operating temperature which in turn is a function of the average power.

### CIRCULATORS AND DIPLEXERS

contains three or more ports. The input from port n will come out at port n available in either rectangular waveguide or strip- line forms. The signal flow A microwave circulator is a nonreciprocal ferrite device which + 1 but not out at any other port. A three-port ferrite junction circulator, usually called the Y-junction circulator, is most commonly used. They are in the three-port circulator is assumed as 1-2, 2-3, and 3-1 as shown in from 1 to 3 is referred to as isolation. A typical circulator will have a few When the input is port 2, the signal will come out of port 3 and port 1 is the If port 1 is the input, then the signal will come out of port 2; in an ideal situation, no signal should come out of port 3 which is called the isolated port. The insertion loss of the circulator is the loss from 1 to 2, while the loss tenths of a dB insertion loss from port 1 to 2 and 20 dB of isolation from port 1 to 3 for coaxial circulators (30 dB or more for waveguide circulators). isolated port. Similar discussions can be applied to port 3.

[Figure, page 415]

Figure 1. Symbolic Expression for a Y-Junction Circulator

Since circulators contain magnets, they should not be mounted near ferrous metals since the close proximity of metals like iron can change the frequency response.

As shown in Figure 2, if one port of a circulator is loaded, it becomes an isolator, i.e. power will pass from ports one to two, but power reflected back from port two will go to the load at port three versus going back to port one.

[Figure, page 416]

Figure 3. Diplexer From A Circulator

[Figure, page 416]

Figure 2. Isolator From A Circulator

As shown in Figure 3 this circulator is made into a diplexer by adding a high pass filter to port two. Frequencies from port one that are below 10 GHz will be through port two. At the 10 GHz crossover frequency of the diplexer, a 10 GHz signal will be passed to both ports two reflected by port two. Frequencies above 10 GHz will pass and three but will be half power at each port. Diplexers or triplexers (one input and three output bands), must be specifically designed for the application.

6-7.7

Another useful device is the 4-port Faraday Rotator Circulator shown symbolically in Figure 4. These waveguide devices handle very high power and provide excellent isolation properties. It is useful when measurements must be made during high power application as shown. A water load is used to absorb the high power reflections so that a reasonable power level is reflected to the receiver or measurement port.

a Measurement Device - The ideal input to a measurement device is in the 0 to 10 dBm (1 to 10 mW) range. Check manufacturer's specification for specific maximum value.

[Figure, page 417]

Figure 4. Faraday Rotator Circulator

AFI hybrid, etc.) can support the wider frequency range, circulators could be used to increase the number of interconnecting RF ports from two as shown in Figure 5, to four as shown in Figure 6. Figure 7 shows If the RF transmission lines and their components (antenna, an alternate configuration using diplexers which could actually be made from circulators as shown previously in Figure 3.

[Figure, page 418]

E M

AFI

\* High power device

Hybrid

Figure 6. Low/High Band Configuration Figure 7.

Low Low Tx

Figure 7. Alternate Low/High Band Configuration

[Figure, page 418]

### MIXERS AND FREQUENCY DISCRIMINATORS

Mixers are used to convert a signal from one frequency to another. This is done by combining the original RF signal with a local oscillator (LO) signal in a non-linear device such as a Schottky-barrier diode.

The output spectrum includes:

- · The original inputs, LO and RF
- All higher order harmonics of LO and RF
- The two primary sidebands, LO ± RF (m,n = 1)
- All higher order products of mLO ± nRF (where m,n are integers)
  - A DC output level

The desired output frequency, commonly called the intermediate frequency (IF), can be either the lower (LO-RF) or upper (LO+RF) sideband. When a mixer is used as a down converter, the lower sideband is the sideband of interest.

A microwave balanced mixer makes use of the 3 dB hybrid to divide and recombine the RF and LO inputs to two mixing diodes. The 3 dB hybrid can be either the 90° or 180° type. Each has certain advantages which will be covered later. The critical requirement is that the LO and RF signals be distributed uniformly (balanced) to each mixer diode.

Figure 1 is a typical balanced mixer block diagram. The mixer diodes are reversed relative to each other; the desired frequency (IF) components of each diode are then in-phase while the DC outputs are positive and negative respectively.

The two diode outputs are summed in a tee where the DC terms cancel and only the desired IF component exists at the IF port.

Other types of mixers exist, including the double-balanced mixer, and the Ortho-Ouad® (quadrature fed dual) mixer. The relative advantages and disadvantages of each of the four types are summarized in Table 1.

[Figure, page 420]

6-8.2

Table 1 Miver Comparison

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
<th></th>
<th></th>
<th>10</th>
<th>table is initial comparison</th>
<th>our par raour</th>
<th></th>
<th></th>
</tr>
<tr>
<th>Mixer Type</th>
<th>VSWR 1</th>
<th>Conversion<br />
Loss <sup>2</sup></th>
<th>LO/RF<br />
Isolation 3</th>
<th>Harmonic<br />
Suppression</th>
<th>Dynamic<br />
Range</th>
<th>IF<br />
Bandwidth</th>
</tr>
&#10;<tr>
<td>90° Hybrid</td>
<td>good</td>
<td>lowest</td>
<td>poor</td>
<td>poor-fair</td>
<td>high</td>
<td>wide</td>
</tr>
<tr>
<td>180° Hybrid</td>
<td>poor</td>
<td>low</td>
<td>good</td>
<td>good</td>
<td>high</td>
<td>wide</td>
</tr>
<tr>
<td>Double-<br />
Balanced</td>
<td>poor</td>
<td>low</td>
<td>Very good - excellent</td>
<td>very good</td>
<td>high</td>
<td>extremely<br />
wide</td>
</tr>
<tr>
<td>Ortho Quad</td>
<td>pood</td>
<td>low</td>
<td>very good</td>
<td>fair</td>
<td>high</td>
<td>wide</td>
</tr>
</tbody>
</table>

- 
- Poor = 2.5:1 typical; Good = 1.3:1 typical Conversion loss: lowest: 5-7 dB typical; Low 7-9 dB typical Poor: 10 dB typical; Good: 20 dB typical; Very Good: 25-30 dB typical; Excellent: 35-40 dB typical Poor: partial rejection of LO/RF even harmonice
  - Fair: slightly better

Good: can reject all LO even harmonics

Very Good: can reject all LO and RF even harmonics

Used in various circuits, mixers can act as modulators, phase detectors, and frequency discriminators.

The phase discriminators can serve as a signal processing network for systems designed to monitor bearing, polarization, and frequency of AM or FM radiated signals.

delay (T) creates a phase difference (0) between the two signals which is a linear function of frequency (f) and is given discriminator and adds a power divider and delay line at the RF input as shown in Figure 2. The unknown RF signal "A" is divided between a reference and delay path. The differential A frequency discriminator uses a phase

P cos e V P SIN 0 Differential Amplifiers Phase Discriminator Figure 2. Frequency Discriminator Delay Line of time Divider Power Signal "A" at \> Frequency "f"

When the two output signals are fed to the horizontal and vertical input of an oscilloscope, the resultant display angle will be a direct function of frequency.

A detector is used in receiver circuits to recognize the presence of signals. Typically a diode or similar device is used as a detector. Since this type of detector is unable to distinguish frequency, they may be preceded by a narrow band-pass filter.

[Figure, page 423]

Figure 2. Demodulated Envelope Output

[Figure, page 423]

Figure 1. Typical Diode Detector Circuit

A typical simplistic circuit is shown in Figure 1.

To integrate a pulse radar signal, we can add capacitance to the circuit in parallel with the output load R\<sub\>L\</sub\> to store energy and decrease the bleed rate. Figure 2 shows a typical input/output waveform which detects the envelope of the pulse radar signal. From this information pulse width and PRF characteristics can be determined for the RWR UDF comparison.

When the diode is reverse biased, very little current passes through unless the reverse breakdown voltage is exceeded.

When forward biased and after exceeding the cut-in voltage, the diode begins to conduct as shown in Figure 3. At low voltages, it first operates in a square law region. signal type. If the voltage is higher, the detector operates Detectors operating in this region are known as small in a linear region, and is known as the large signal type.

The power/voltage characteristics for a typical diode detector is shown in Figure 4.

### Square Law Detector

In the square law region, the output voltage V, is proportional to the square of the input voltage V,, thus Vo is proportional to the input power.

$$ V_o = nV_i^2 = nP_i $$ or $P_i \propto V_o$  
Where n is the constant of proportionality

### Linear Detector

In the linear detection region, the output voltage $V_o = mV_i$ and since $P = V^2/R$ , $P_i \propto V_o^2$ is given by:

Where m is the constant of proportionality

[Figure, page 424]

Figure 3. Diode Electrical Characteristics

### Log Detector Amplifier

Another type of detector arrangement is the Log detector amplifier circuit shown in Figure 5. It is formed by using a series of amplifiers and diode detectors. Due to the nature of the amplifier/diode characteristics, the output voltage is related to the power by:

$P_i \propto 10^{pvo+q}$

Where p and q are constants of proportionality

[Figure, page 425]

Figure 5. Log Detector

[Figure, page 425]

The Log detector has good range, but is hampered by large size when compared to a single diode detector.

### Pulse Width Measurements

If the pulse width of a signal was specified at the one-half power point, the measurements of the detected signal on an oscilloscope would vary according to the region of diode operation. If the region of operation is unknown, a 3 dB attenuator should be inserted in the measurement line. This will cause the power to decrease by one-half. That point on the oscilloscope becomes the measurement point for the pulse width when the external 3 dB attenuator is removed.

These voltage levels for half power using the three types of detectors are shown in Table 1.

Table 1. Detector Characteristics

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Log</th>
<th>A very small value. ~ 0.15 V <sub>in</sub> for typical 5 stage log amplifier</th>
<th>Poorest sensitivity<br />
Greatest dynamic range (to 80 dB)</th>
</tr>
&#10;<tr>
<td>Linear</td>
<td>0.707 V <sub>in</sub></td>
<td>Less sensitivity<br />
Greater dynamic range</td>
</tr>
<tr>
<td>Square Law</td>
<td>0.5 V <sub>in</sub></td>
<td>Good sensitivity<br />
Small dynamic range</td>
</tr>
<tr>
<td></td>
<td>Output Voltage When<br />
Input Power is reduced<br />
by Half (3 dB)</td>
<td>Sensitivity &amp;<br />
Dynamic Range</td>
</tr>
</tbody>
</table>

Also see Section 6-10, Microwave / RF Testing, subsection entitled "Half Power or 3 dB Measurement Point".

### MICROWAVE MEASUREMENTS

### Measurement Procedures

Calculate your estimated power losses before attempting to perform a measurement. The ideal input to a measurement device is in the 0 to 10 dBm (1 to 10 mW) range.

### Linearity Check

To verify that a spectrum measurement is accurate and signals are not due to mixing inside the receiver, a linearity check should be performed, i.e. externally insert a 10 dB attenuator - if measurements are in the linear region of the receiver, all measurements will decrease by 10 dB. If the measurements decrease by less than 10 dB, the receiver is saturated. If the measurements disappear, you are at the noise floor.

### Half-Power or 3 dB Measurement Point

To verify the half power point of a pulse width measurement on an oscilloscope, externally insert a 3 dB attenuator in the measurement line, and the level that the peak power decreases to is the 3 dB measurement point (Note: you cannot just divide the peak voltage by one-half on the vertical scale of the oscilloscope).

### VSWR Effect on Measurement

Try to measure VSWR (or reflection coefficient) at the antenna terminals. Measuring VSWR of an antenna through it's transmission line can result in errors. Transmission lines should be measured for insertion loss not VSWR.

### High Power Pulsed Transmitter Measurements

When making power measurements on a high power pulsed transmitter using a typical 40 dB directional coupler, an additional attenuator may be required in the power meter takeoff line, or the power sensor may be burnt out.

For example, assume we have a 1 megawatt transmitter, with PRF = 430 pps, and PW = 13 $\mu$ s. Further assume we use a 40 dB directional coupler to tap off for the power measurements. The power at the tap would be:

$10 \log(10^9 \text{mW}) - 10 \log(13x10^4)(430) - 40 \text{ dB} =$ 90 dBm - 22.5 dB - 40 dB = 27.5 dBm (too high for a power meter) 10 log(P\<sub\>n\</sub\>) - 10 log(DC) - Coupler reduction =

Adding a 20 dB static attenuator to the power meter input would give us a value of 7.5 dBm or 5.6 mW, a good level for the power meter.

### High Power Measurements With Small Devices

When testing in the presence of a high power radar, it is normally necessary to measure the actual field intensity. The technique shown in Figure 4, on page 6-7.3 may not be practical if the measurement device must be small. An alternate approach is the use of a rectangular waveguide below its cutoff frequency. In this manner, the "antenna" waveguide provides sufficient attenuation to the frequency being measured so it can be coupled directly to the measurement device or further attenuated by a low power attenuator. The attenuation of the waveguide must be accurately measured since attenuation varies significantly with frequency.

[Figure, page 428]

[Figure, page 428]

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
<th>111</th>
<th>1.4<br />
1.8</th>
<th>10</th>
<th>16</th>
<th>19</th>
<th>ଞ</th>
<th>.37</th>
<th>37</th>
</tr>
&#10;<tr>
<td>Introduction</td>
<td>l'erminology7-1.4<br />
Photometric Quantities7-1.8</td>
<td>7-1.10</td>
<td>7-1.16</td>
<td>. 7-1.19</td>
<td>7-1.30</td>
<td>Fiber Optics</td>
<td>Electro-Optical Systems7-1.37</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>•</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>•</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td>: :</td>
<td>: :</td>
<td>Ħ</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>: :</td>
<td>g</td>
<td>•</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>: :</td>
<td>2</td>
<td>On</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>•</td>
</tr>
<tr>
<td>: :</td>
<td>: s</td>
<td>ū</td>
<td>issi</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>ms</td>
</tr>
<tr>
<td>: :</td>
<td>: :=</td>
<td>·5</td>
<td>Sm</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>'ste</td>
</tr>
<tr>
<td>: ॿ</td>
<td>: nan</td>
<td>š</td>
<td>ran</td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>્ટ<br />
ડે</td>
</tr>
<tr>
<td>: इ</td>
<td>ĹŌ</td>
<td>ă</td>
<td>Ë</td>
<td>:</td>
<td>:</td>
<td></td>
<td><u>ड</u></td>
</tr>
<tr>
<td><u>.5</u> <u>2</u></td>
<td>89.5</td>
<td>5</td>
<td>er.</td>
<td></td>
<td>:</td>
<td>tics</td>
<td>)pt</td>
</tr>
<tr>
<td>uct<br />
1 S</td>
<td>를 들</td>
<td>겵</td>
<td>ď</td>
<td>or</td>
<td>•</td>
<td>o</td>
<td>Ç</td>
</tr>
<tr>
<td><u></u></td>
<td>買豆</td>
<td>er</td>
<td>op</td>
<td>5</td>
<td>ers</td>
<td>er</td>
<td>븅</td>
</tr>
<tr>
<td>H C</td>
<td>를 전<br />
전</td>
<td>Generalized Detection Problem</td>
<td>Atmospheric Transmission</td>
<td>Detectors</td>
<td>Lasers</td>
<td>댪</td>
<td>Ele</td>
</tr>
<tr>
<td>, J</td>
<td>. –</td>
<td>_</td>
<td>٦</td>
<td></td>
<td></td>
<td></td>
<td>_</td>
</tr>
</tbody>
</table>

Laser Safety ...

### ELECTRO-OPTICS AND IR

|                                |
|--------------------------------|
| Introduction                   |
| Optical Spectrum7-1.1          |
| Terminology7-1.4               |
| Photometric Quantities7-1.8    |
| Generalized Detection Problem  |
| Atmospheric Transmission7-1.16 |
| Detectors7-1.19                |
| Lasers                         |
| Fiber Optics7-1.37             |
| Electro-Optical Systems7-1.37  |
| Laser Safety                   |

### ELECTRO-OPTICS

EW systems. These EO EW systems operate in the optical portion of the electromagnetic spectrum. Electro-optics (EO), as the name implies, is a combination of electronics and optics. By one definition EO is the science and technology of the There are many electro-optical (EO) electronic warfare (EW) systems which are analogous to radio frequency (RF) generation, modulation, detection and measurement, or display of optical radiation by electrical means. Most infrared (IR) sensors, for example, are EO systems. In the popularly used term "EO/IR," the EO is typically used to mean visible or laser systems. The use of EO in this context is a misnomer. Actually, almost all "EO/IR" systems are EO systems as defined above. Another often used misnomer is referring to an EO spectrum. EO systems operate in the optical spectrum, which is from 0.01 to 1000 micrometers. EO includes lasers, photometry, infrared, and other types of visible, and UV imaging systems.

### OPTICAL SPECTRUM

radiation. However, radiation of the same wavelength (or 300 gigahertz) which is generated by an electric discharge and is The optical spectrum is that portion of the electromagnetic spectrum (see Figure 1) from the extreme ultraviolet (UV) through the visible to the extreme IR (between 0.01 and 1000 micrometers $(\mu m)$ ). Figure 2 shows the optical spectrum in more detail. The end points of the spectrum are somewhat arbitrary. On the long wavelength end of the spectrum IR radiation and microwaves overlap. Similarly, x-rays and the extreme UV overlap on the short wavelength end of the spectrum. How the division is made depends on one's point of reference. For example, radiation having a wavelength of 1000 $\mu$ m which is emitted from a very hot body and is detected by an energy measuring device such as a super-cooled bolometer is called IR detected by a bolometer in a waveguide is called microwave radiation.

[Figure, page 432]

Older texts may refer to the terms near, middle, far, and far-far IR, the frequency limits of which differ from the newer divisions shown below. Notice that the preferred terminology no longer uses the term "middle IR".

[Figure, page 433]

### TERMINOLOGY

term) or radiant exitance (newer term), radiance, and radiant intensity. They refer to how much radiation is given off by a term is then called "Spectral ...X...", i.e. Ie is radiant intensity, while I\<sub\>$\ell$\</sub\> is spectral radiant intensity. These quantities in terms body. The parameter measured by the detector (or collecting object/surface) is the irradiance. Any of these quantities can be expressed per unit wavelength in which case the subscript is changed from e (meaning energy derived units) to $\lambda$ and the The common terms used to describe optical radiation are the source parameters of power, radiant emittance (older of currently preferred "Système International d'Unités" (SI units) are defined in Table 1.

Table 1. Radiometric SI Units.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<th>Symbol</th>
<th>Name</th>
<th>Description</th>
<th>Inite</th>
</tr>
<tr>
<th>0</th>
<th>Radiant Energy</th>
<th></th>
<th>J (ioules)</th>
</tr>
<tr>
<th>Φ</th>
<th>Radiant Power (or flux)</th>
<th>Rate of transfer of radiant energy</th>
<th>W (watts)</th>
</tr>
&#10;<tr>
<td>Me</td>
<td>Radiant Exitance</td>
<td>Radiant power per unit area emitted from a surface</td>
<td>W m <sup>-2</sup></td>
</tr>
<tr>
<td>L</td>
<td>Radiance</td>
<td>Radiant power per unit solid angle<br />
per unit projected area</td>
<td>W m <sup>-2</sup> sr <sup>-1</sup></td>
</tr>
<tr>
<td>Je</td>
<td>Radiant Intensity</td>
<td>Radiant power per unit solid angle from a point source</td>
<td>W sr <sup>-1</sup></td>
</tr>
<tr>
<td>э́<br />
Э</td>
<td>Irradiance</td>
<td>Radiant power per unit area incident upon a surface</td>
<td>W m-2</td>
</tr>
<tr>
<td>γx</td>
<td>SpectralX</td>
<td>(Quantity) per unit wavelength interval</td>
<td>(Units) nm <sup>-1</sup> or <em>μ</em> m <sup>-1</sup></td>
</tr>
<tr>
<td>Where X</td>
<td>is generalized for each unit on a per</td>
<td>Where X, is generalized for each unit on a per wavelength basis; for example, L, would be called "spectral radiance" instead of radiance.</td>
<td>adiance" instead of radiance.</td>
</tr>
</tbody>
</table>

In common usage, irradiance is expressed in units of watts per square centimeter and wavelengths are in $\mu$ m instead of nanometers (nm). These previously accepted units and the formerly used symbols are known as the Working Group on Infrared Background (WGIRB) units, and are shown in Table 2. The radiant intensity is in watts per steradian in both

|                          |
|--------------------------|
| VGIRB Radiometric Units. |
| Table 2. Older WG        |
| L                        |

|  |  |  |  |
|----|----|----|----|
|  | The second secon |  |  |
| Symbol | Name | Description | Units |
| ū | Solid Angle |  | SR |
| ۲ | Wavelength |  | mπ |
| Ь | Radiant Power | Rate of transfer of radiant energy | W |
| M | Radiant Emittance | Radiant power per unit area emitted from a surface | W cm <sup>-2</sup> |
| Z | Radiance | Radiant power per unit solid angle per unit projected area | W cm <sup>-2</sup> sr <sup>-1</sup> |
| ſ | Radiant Intensity | Radiant power per unit solid angle from a point source | W sr <sup>-1</sup> |
| Н | Irradiance | Radiant power per unit area incident upon a surface | W cm <sup>-2</sup> |
| X | SpectralX | (Quantity) per unit wavelength | (Units) $\mu m^{-1}$ |

### Other radiometric definitions are shown in Table 3.

Table 3. Other Radiometric Definitions

|  |  |  |  |
|----|----|----|----|
| Symbol | Name | Description | Units |
| α | Absorptance <sup>1</sup> | $\alpha = (*)$ absorbed / (\*) incident | numeric |
| ρ | Reflectance | ρ = (\*) reflected / (\*) incident | numeric |
| τ | Transmittance | $\tau = (*)$ transmitted / (\*) incident | numeric |
| Ė | Emissivity | $\epsilon = (*)$ of specimen / | numeric |
|  |  | (\*) of blackbody @ same temperature |  |

Note (1) Radiant absorptance should not be confused with absorption Where (\*) represents the appropriate quantity Q, Ф, M, E, or L coefficient.

The processes of absorption, reflection (including scattering), and transmission account for all incident radiation in any particular situation, and as shown in Figure 3. $a+p+\tau=1$ , the total must add up to one:

A few words may be needed about the unit of solid angle, the steradian. Occasionally this unit is confusing when it is first encountered. This confusion

[Figure, page 436]

Figure 3. Radiation Incident on a Body may be partly due to difficulty in visualization and partly due to steradian being apparently a dimensionless unit (which is in itself a contradiction). Three solid angles are easy to visualize - these are the sphere, the hemisphere, and the corner of a cube (see Figure 4). There are $4\pi$ steradians surrounding the center of a sphere, $2\pi$ steradians in a hemisphere, and $42\pi$ steradians in the corner of a cube (that is, the solid angle subtended by two walls and the floor of a room is $\frac{1}{2}\pi$ steradians).

The problem of dimensions enters in calculating the steradiancy of a given area on a spherical surface. The number of steradians intercepted by an area A on the surface of a sphere of radius R is A/R\<sup\>2\</sup\>. If length is measured in centimeters, the dimensions of the solid angle is cm\<sup\>2\</sup\>/cm\<sup\>2\</sup\>. So, steradian appears to be dimensionless. However, it is the unit, steradian, that is dimensionless (in terms of units of length), not the solid angle itself. One steradian is the solid angle intercepted by an area of one square centimeter on a spherical surface of one centimeter radius (or one square foot at one foot).

IR wavelengths are typically expressed in $\mu$ m, visible wavelengths in $\mu$ m or nm, and UV wavelengths in nm or angstroms. Table 4 lists conversion factors for converting from one unit of wavelength to another. The conversion is from column to row. For example, to

[Figure, page 437]

Figure 4. Steradian Visualization convert from $\mu$ m to nm, multiply the value expressed in $\mu$ m by 10\<sup\>3\</sup\>. IR wavelengths are also sometimes expressed in a frequency-like unit called wavenumbers or inverse centimeters. A wavenumber value can be found by dividing 10,000 by the wavelength expressed in $\mu$ m. For example, 2.5 $\mu$ m converts to a wavenumber of 4000 or 4000 inverse centimeters (cm\<sup\>-1\</sup\>).

Table 4. Wavelength Conversion Units

|  |  |  |  |  |
|----|----|----|----|----|
| Micrometers - µm |  | 104 | 103 | 1 |
| Nanometers - nm | Multiply by | 10 | 1 | 10-3 |
| Angstroms - A |  | 1 | $10^{-1}$ | 10-4 |
| From → | To get 1 | Angstroms - Å | Nanometers - nm | Micrometers - $\mu$ m |

### PHOTOMETRIC OUANTITIES

Whereas the radiometric quantities $\Phi_e$ , $M_e$ , $I_e$ , $L_e$ , and $E_e$ have meaning throughout the entire electromagnetic spectrum, their photometric counterparts $\Phi_{\nu}$ , $M_{\nu}$ , $L_{\nu}$ and $E_{\nu}$ are meaningful only in the visible spectrum (0.38 $\mu$ m thru 0.78

The standard candle has been redefined as the new candle or candela (cd). One candela is the luminous intensity of 1/60th of 1 cm\<sup\>2\</sup\> of the projected area of a blackbody radiator operating at the temperature of the solidification of platinum (2045 °K). The candela (by definition) emits one lumen (lm) per steradian.

Table 5 displays the photometric quantities and units. These are used in dealing with optical systems such as aircraft television camera systems, optical trackers, or video recording. Table 5. Photometric SI Units.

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
<th>. VIVISA</th>
<th>Audic 5: 1 notometric 5t Omis.</th>
<th></th>
</tr>
<tr>
<th>Symbol</th>
<th>Name</th>
<th>Description</th>
<th>Units</th>
</tr>
&#10;<tr>
<td>^O</td>
<td>Luminous energy</td>
<td></td>
<td>lumen sec (lm s)</td>
</tr>
<tr>
<td>Φ^</td>
<td>Luminous flux</td>
<td>Rate of transfer of luminant energy</td>
<td>lumen</td>
</tr>
<tr>
<td>M <sub>v</sub></td>
<td>Luminous Excitance or flux density (formerly luminous emittance)</td>
<td>Luminant power per unit area</td>
<td>lm m <sup>-2</sup></td>
</tr>
<tr>
<td>L <sub>v</sub></td>
<td>Luminance<br />
(formerly brightness)</td>
<td>Luminous flux per unit solid<br />
angle per unit projected area</td>
<td>nit (nt) or candela/m <sup>2</sup> or lm/sr·m <sup>2</sup></td>
</tr>
<tr>
<td>L,</td>
<td>Luminous Intensity (formerly candlepower)</td>
<td>Luminous power per unit solid angle from a point source</td>
<td>candela or<br />
lm/sr</td>
</tr>
<tr>
<td>Ę</td>
<td>Illuminance<br />
(formerly illumination)</td>
<td>Luminous power per unit area incident upon a surface</td>
<td><em>l</em><em>u</em><em>x</em><em>o</em><em>r</em><em>l</em><em>x</em> or <em>l</em><em>m</em>/<em>m</em><sup>2</sup></td>
</tr>
<tr>
<td>К</td>
<td>Luminous efficacy</td>
<td>$K = \Phi_{_{\bf V}}/\Phi_{_{\bf C}}$</td>
<td>lm / w</td>
</tr>
</tbody>
</table>

Table 6 displays conversion factors for commonly used illuminance quantities.

Table 6. Illuminance Conversion Units

|  |  |  |  |
|----|----|----|----|
| Phot (ph) | 1 x 10 <sup>-4</sup> | 0.001076 | 1 |
| Footcandle (fc) | 676'0 | 1 | 929 |
| Lux (lx) | 1 | 10.764 | 1 x 10 <sup>4</sup> |
|  | 1 lux (lm m <sup>-2</sup> ) = | 1 footcandle (lm ft <sup>-2</sup> ) = | 1 phot (lm cm <sup>-2</sup> ) = |

### GENERALIZED DETECTION PROBLEM

Figure 5 shows a generalized detection problem. On the left of the diagram are the radiation sources - the sun, background, and the target of interest. In the middle is the intervening atmosphere, which attenuates the radiation as it travels to the detection system shown on the right of the diagram.

Anything at temperatures above absolute zero radiates energy in the electromagnetic spectrum. This radiation is a product of molecular motion, and the spectral distribution of the radiation is characterized by the temperature of the body.

[Figure, page 440]

Figure 5. Generalized Detection Problem

The four basic laws of IR radiation are Kirchhoff's law, Planck's law, the Stefan-Boltzmann law, and Lambert's cosine law. Kirchhoff found that a material that is a good absorber of radiation is also a good radiator. Kirchhoff's law states that the ratio temperature, and (3) is independent of the shape or material of the radiator. If a body absorbs all radiation falling upon it, it is said to be "black." For a blackbody the radiated power is equal to the absorbed power, and the emissivity (ratio of emitted power to absorbed power) equals one. One can also have a graybody - one which emits with the spectral distribution of a of radiated power and the absorption coefficient: (1) is the same for all radiators, (2) is dependent on wavelength and blackbody but at a lower intensity level because it has an emissivity of something less than one.

The radiation from a blackbody at a specific wavelength can be calculated from Planck's law:

$$ W_{\lambda} = \frac{C_1}{C_1} \qquad \text{Where: } C_1 = 2\pi c^2 h = 3.7416 \times 10^{-12} \text{W cm}^2 $$ $$ C_2 = \text{ch/k} = 1.4389 \text{ cm}^{\circ} \text{K} $$ $$ C_3 = \text{ch/k} = 1.4389 \text{ cm}^{\circ} \text{K} $$ $$ C_4 = \text{speed of light; } h = \text{Plank's constant; } k = \text{Boltzman's constant} $$ $$ C_5 = \text{with } \lambda \text{ in cm and T in }^{\circ} \text{K} (= {}^{\circ}\text{C} + 273) $$

Figure 6 shows the spectral radiant emittance of blackbody radiators at several temperatures as calculated from this equation. $[W_{\lambda}$ is in W/cm\<sup\>3\</sup\> so multiply by 10\<sup\>-4\</sup\> to get W/cm\<sup\>2\</sup\>micron\].

Wein's displacement law takes the derivative of the Plank's law equation (above) to find the wavelength for maximum spectral exitance (emittance) at any given temperature (or the temperature of maximum output at a given wavelength):

\$\$ \mu\_{\rm m} \\ {\rm I} = 2897.8 \\ \mu \$\$

For example, given that $T = 568^{\circ}$ K, then \$\lambda\_{\rm m} = 5.1\mu\$ as verified by examining Figure 6.

[Figure, page 442]

Figure 6. Blackbody Spectral Radiant Emittance

According to the Stefan-Boltzmann law, the total radiant emittance of a blackbody is proportional to the fourth power of the temperature:

$$ V = \sigma T^4 $$ Where: $\sigma = \frac{2\pi^5 k^4}{15c^2 h^3} = 5.67 \times 10^{-12} W \text{ cm}^{-2} \, {}^{\circ} K^{-4}$

This is Plank's radiation law integrated over all values of $\lambda$ .

A blackbody is a perfectly diffuse radiator. According to Lambert's law of cosines, the radiation emitted by a perfectly diffuse radiator varies as the cosine of the angle between the line of sight and the normal to the surface. As a consequence of Lambert's law, the radiance of a blackbody cavity is $1/\pi$ times the radiant emittance (a conical blackbody cavity emits into a solid angle of $\pi$ steradians). The radiation from a flat plate is emitted into $2\pi$ steradians. The radiation pattern for these sources are shown in Figure 7. Notice that the conical cavity has the highest radiation straight ahead, and nothing at $\theta$ angles approaching $90^\circ$ whereas the flat plate has a uniform radiation pattern at all angles in front of the surface

[Figure, page 443]

Figure 7. Blackbody Radiation Patterns

The interrelationship of the various quantities that describe source and received radiation in a vacuum are: WGIRB RECEIVER SOURCE where A is the radiating area and D is the distance between source and $\pi/M = N$ W = P/AWGIRB ö $M_e = \Phi/A$

$H = J/D^2$

In actual practice the intervening atmosphere attenuates the radiation passing from the source to the receiver. When atmospheric transmission is accounted for, the receiver equation becomes:

receiver.

where t is the atmospheric transmittance.

may be another person's background. The target is the radiation source of interest - for example, an aircraft, a missile, a structure on the ground, or a ship at sea. The backgrounds are the non-target sources included within the field of view of the clouds, terrain, the sea, blue sky, night sky, and stars. Figure 8 shows the spectral distribution of radiation from several targets The sources of radiation encountered outside the laboratory are either targets or backgrounds. One person's target detection system which produce what amounts to noise - background noise. Possible background sources include the sun, and background sources. Spectral and spatial means are generally used to discriminate the target from the background. Spectral discrimination can be used because the targets are often characterized by spectral line or band emissions which yield a high signal to background ratio within a selected wavelength band. Also the target is usually small compared to the background so spatial discrimination can be used.

[Figure, page 445]

7-1.15

### ATMOSPHERIC TRANSMISSION

The radiation emitted or reflected from the targets and backgrounds must pass through the intervening atmosphere before reaching the detection system. The radiation is absorbed and re-emitted by molecular constituents of the atmosphere and scattered into and out of the path by various aerosol components. In the IR, atmospheric attenuation follows an exponential relationship expressed by the following equation: $I = I_{c}^{-kD}$ where Io is the radiation incident on the attenuating medium, k is the extinction coefficient, and D is the path length.

The molecules that account for most of the absorption in the IR region are water, carbon dioxide, nitrous oxide, ozone, carbon monoxide, and methane. Figure 9 shows the transmission of radiation over a 1 NM level path. The curve shows absorptions due to: 1) both water and carbon dioxide at 1.4 $\mu$ m, 1.85 $\mu$ m, and 2.7 $\mu$ m; 2) due to water only at 6 $\mu$ m; and 3) due to carbon dioxide only at 4.3 $\mu$ m.

Inspection of Figure 9 reveals the presence of atmospheric windows, i.e. regions of reduced atmospheric attenuation. IR detection systems are designed to operate in these windows. Combinations of detectors and spectral bandpass filters are selected to define the operating region to conform to a window to maximize performance and minimize background contributions. Figure 10 shows an expanded view of the infrared portion of the spectrum.

Since water vapor generally decreases with altitude, transmission generally increases and path length becomes the determining The transmission in a window is greatly dependent on the length and characteristics of the path. Figure 11 shows the in the windows is greatly reduced over the longer path compared to the transmission for the shorter path shown in Figure 9. transmission for a 15 NM path at 10,000-foot altitude with 100% relative humidity. As is readily apparent, the transmission factor. However, path length does not affect transmission of all wavelengths the same.

[Figure, page 447]

7-1.17

[Figure, page 448]

Figure 10. Transmittance of Atmosphere Over 1 NM Sea Level Path (Infrared Region)

7-1.18

[Figure, page 449]

Figure 11. Atmospheric Transmission Over a 15 NM Path at 10,000 ft Altitude

### DETECTORS

a form which can be more easily detected. In the detectors of interest to EW the electromagnetic radiation is converted into an electrical signal. In some systems the signal is processed entirely within the system to perform its function. In others the A detector is a transducer which transforms electromagnetic radiation into signal is converted to a form to allow the human eye to be used for the final detection and signal analysis.

### Detection Mechanisms

The physical effects by which electromagnetic radiation is converted to be divided into internal photo effects and external photo effects. The external photo effect is known as photoemission. In the photoemissive effect, photons impinging on a photocathode drive electrons from its surface. These electrons may then be collected by an external electrode and the photocurrent thus obtained is a measure electrical energy are divided into two categories: photon effects and thermal effects. EW systems primarily use detectors dependent on photon effects. These effects can of the intensity of the received radiation.

Internal photoeffects of interest are the photoconductive effect and the photovoltaic effect. In the photoconductive effect, absorbed photons cause an increase in the conductivity of a semiconductor. The change is detected as a decrease in the resistance in an electrical circuit. In the photovoltaic effect, absorbed photons excite electrons to produce a small potential difference across a p-n junction in the semiconductor. The photovoltage thus produced may be amplified by suitable electronics and measured directly.

The pyroelectric effect is a thermal effect that is applicable to EW systems. The pyroelectric effect is a change in polarization in a crystal due to changes in temperature. Radiation falling on such a crystal is detected by observing the change in polarization as a build up of surface charge due to local heating. When coated with a good black absorber, the crystal will be sensitive to a wide band of wavelengths.

Figure 12 shows the spectral sensitivity range of typical detectors using these effects.

### Detector Types

Photon detectors exhibit sharp long wavelength cutoffs. The principle photoemissive detector type in EW systems is the photomultiplier. Current amplification is obtained in photomultipliers by secondary emission. A series of electrodes known as dynodes lie between the cathode and the anode. The structure of side-on and end-on type photomultipliers is shown in Figure 13.

[Figure, page 450]

Figure 12. Spectral Range of Various Detectors

The photoelectrons from the cathode are accelerated and focused onto the first dynode. Secondary electrons from the first dynode are accelerated and focused onto the second dynode, which emits more secondaries. This process is continued through from 4 to 16 stages in commercial tubes. Current gains of 10 million can be obtained with 16 stages. Typical response times (electron transit time) are tens of nanoseconds.

[Figure, page 451]

Figure 13. Multiplier Phototubes

Photoconductive detectors consist of a body of semiconductor - single or arrays- having electrodes attached to opposite ends. In operation they are used in electronic circuits as resistors whose resistance depends on the radiation upon the sensitive surface. Typical cooled and uncooled configurations are shown in Figure 14.

[Figure, page 452]

Figure 14. Photoconductive Detector systems are usually operated cooled for greater sensitivity. N-type material contains a large number of excess electrons and Photovoltaic detector configurations are shown in Figure 15. Photoconductive and photovoltaic detectors in EW

**GROWN JUNCTION** few "holes", while P-type material contains few electrons and many holes. N or P TYPE P or N TYPE RADIATION -DIFFUSED JUNCTION

Figure 15. Photovoltaic Detector Configurations

Diode phototubes and photomultipliers are commonly used detectors for UV systems. The typical IR system uses arrays of photoconductive or photovoltaic detectors. Many state-of-the-art IR systems use what is known as focal plane arrays. The advantage of focal plane detectors is the ability to integrate processing electronics elements right on the same chip as the detector elements. Most visible band systems of interest are televisions. An example of a typical television camera tube is the vidicon (Figure 16). The vidicon is a storage type camera tube in which a charge-density pattern is formed by the imaged scene surface which is then scanned by a beam of low velocity electrons. The fluctuating being imaged. Pyroelectric voltage coupled out to a to reproduce the scene photocathodes can be used vidicon video amplifier can be used broad photoconductive portion of the IR. sensitive over produce radiation

[Figure, page 454]

Figure 16. Vidicon

Another type of camera tube is the image orthicon which uses a photoemissive sensitive element (Figure 17). Small, light weight television cameras can now be made using charge-coupled device (CCD) or charge-injection device (CID) technology. CCD cameras are the basis of the popular hand-held camcorders.

[Figure, page 455]

Figure 17. Image Orthicon

Other known detector material includes:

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
<td>Germanium doped with Copper -</td>
<td>Ge:Cu</td>
<td>Germanium doped with Zinc</td>
<td></td>
<td>Ge:Zn</td>
</tr>
<tr>
<td>Germanium doped with Gold -</td>
<td>Ge:Au</td>
<td>Indium Arsenide</td>
<td>•</td>
<td>InAs</td>
</tr>
<tr>
<td>Germanium doped with Mercury -</td>
<td>Ge:Hg</td>
<td>Lead Telluride</td>
<td>ı</td>
<td>PbTe</td>
</tr>
<tr>
<td>Mercury Cadmium Telluride -</td>
<td>HgCdTe</td>
<td></td>
<td></td>
<td>)<br />
|<br />
|</td>
</tr>
</tbody>
</table>

Some detectors (such as InSb) have multiple modes of operation, including: Photoconductive (PC), Photovoltaic (PV), or Photoelectromagnetic (PEM) modes of operation. Typical spectral detectivity characteristics for various detectors are shown in Figure 18.

### Detector Parameters and Figures of Merit

The important parameters in evaluating a detector are the spectral response, time constant, the sensitivity, and the 70.7 % of the maximum value. The time constant is related to the lifetime of free carriers in photoconductive and photovoltaic noise figure. The spectral response determines the portion of the spectrum to which the detector is sensitive. The time constant is a measure of the speed of response of the detector. It is also indicative of the ability of the detector to respond to modulated radiation. When the modulation frequency is equal to one over the time constant, the response has fallen to detectors and to the thermal coefficient of thermal detectors. The time constant in photoemissive devices is proportional to the transit time of photoelectrons between the photocathode and anode.

[Figure, page 457]

Figure 18. Spectral Detectivity of Various Detectors

Responsivity, by itself, is not a measure of sensitivity. Detector sensitivity is indicated by various figures of merit, which are The sensitivity of a detector is related to its responsivity. The responsivity is the ratio of the detected signal output to the radiant power input. For photoconductive and photovoltaic detectors the responsivity is usually measured in volts per watt -- more correctly, RMS volts per RMS watt. However, the sensitivity of a detector is limited by detector noise. analogous to the minimum detectable signal in radar. Such a quantity is the noise equivalent power (NEP). The NEP is a measure of the minimum power that can be detected. It is the incident power in unit bandwidth which will produce a signal voltage equal to the noise voltage. That is, it is the power required to produce a signal-to-noise ratio of one when detector noise is referred to unit bandwidth. The units of NEP are usually given as watts, but, more correctly, are watts/Hz\<sup\>17\</sup\> or

Another figure of merit is the noise equivalent input (NEI). The NEI is defined as the radiant power per unit area of the detector required to produce a signal-to-noise ratio of one. The NEI is obtained by dividing the NEP by the sensitive area of the detector. The units of NEI are watts per square centimeter. An NEI for photoemissive devices is commonly given

The NEP has the disadvantage that better detectors have smaller NEP's, but the human psyche is such that a figure of merit that increases for improvements in detector performance is preferable. A figure of merit which has that feature is the detectivity (D), which is defined as the reciprocal of the NEP. The units of D are watts -1 sec-14. A higher value of detectivity measure, known as D-star (D\*). D\* is the detectivity measured with a bandwidth of one hertz and reduced to a detectivity indicates an improvement in detection capability. The dependence on detector area is removed in another responsive area of one square centimeter. The units of D\* are cm watts-1 sec-14. D\* is the detectivity usually given in detector specification sheets. The spectral detectivity is the parameter used in Figure 18.

Besides the NEI mentioned above, the quantum efficiency of the photocathode is also a figure of merit for photoemissive devices. Quantum efficiency is expressed as a percent -- the ratio of the number of photoelectrons emitted per quantum of received energy expressed as a percent. A quantum efficiency of 100 percent means that one photoelectron is emitted for each incident photon.

There are other figures of merit for television cameras. The picture resolution is usually described as the ability to are common. Another resolution quantity is the gray scale, which is the number of brightness levels between black and white distinguish parallel black and white lines and is expressed as the number of line pairs per millimeter or TV lines per picture resolution element and is the smallest distinguishable and resolvable area in an image. CCD cameras with 512 x 512 elements height. The number of pixels in the scene also defines the quality of an image. A pixel, or picture element, is a spatial

### Noise in Detectors

The performance of a detector is limited by noise. The noise is the random currents and voltages which compete with is electrical noise due to random motions of charge carriers in a resistive material. Temperature noise arises from radiative or conductive exchange between the detector and its surroundings, the noise being produced by fluctuations in the temperature of the surroundings. Temperature noise is prominent in thermal detectors. Shot noise occurs due to the discreetness of the electronic charge. In a photoemissive detector shot noise is due to thermionic emission from the photocathode. Shot noise also occurs in photodiodes and is due to fluctuations in the current through the junction. Generation-recombination noise is due to the random generation and recombination of charge carriers (holes and electrons) in semiconductors. When the or obscure the signal or information content of the radiation. Five types of noise are most prominent in detectors: thermal, temperature, shot, generation-recombination, and 1/f noise. Thermal noise, also known as Johnson noise or Nyquist noise, fluctuations are caused by the random arrival of photons impinging upon the detector, it is called photon noise. When it is due to interactions with phonons (quantized lattice vibrations), it is called generation-recombination noise. Johnson noise is predominant at high frequencies, shot noise predominates at low frequencies, and generation-recombination and photon of the surface. In semiconductors 1/f noise is also called modulation noise. Here it is apparently due to surface imperfections noise are predominant at intermediate frequencies. As the name implies, 1/f noise has a power spectrum which is inversely proportional to frequency. It is dominant at very low frequencies. In photoemissive detectors it is called flicker noise and has been attributed to variation in the emission from patches of the photocathode surface due to variation in the work function and ohmic contacts (which are a form of surface imperfection).

### LASERS

The word laser comes from Light Amplification by Stimulated Emission of Radiation. The lasing medium may be a solid, a gas, or a liquid. Lasing action has been achieved using atoms, ions, and molecules. The emission may be pulsed or

Figure 19 shows the spectral output of several laser types.

The first laser was a pulsed, solid state laser, the ruby laser. In the ruby laser a xenon flash lamp is used to excite the atoms in a ruby rod to higher energy levels. The highly polished and mirrored ends of the rod form a resonant cavity. One end of the rod has a slightly lower reflectivity. The lamp excitation produces an inverted population of excited atoms which are stimulated to relax to lower energy levels releasing their extra energy as photons. Repeated reflections off the mirrored ends of the rod causes the photons to bounce back and forth through the rod stimulating further emissions at the same wavelength and phase producing a highly coherent beam which finally passes through the lower reflectivity end.

[Figure, page 461]

Figure 19. Spectral Lines / Ranges of Available Lasers schematic

[Figure, page 462]

Gas lasers are of several kinds chemical reaction. In the electric rise produced by accelerating the gas lasers the inversion is produced by a discharge laser the lasing medium is electrically pumped. The gas can also be a transparent cylinder. The cylinder is in and can be pulsed or CW. The gas dynamic laser obtains its inverted population through a rapid temperature gas laser the lasing medium is contained in a resonant cavity formed by two highly through a supersonic nozzle. In chemical optically pumped. In an optically pumped configuration is shown in Figure 21 reflective mirrors.

[Figure, page 463]

Figure 21. Gas Laser

Many gas lasers use carbon dioxide as the lasing medium (actually a mixture of CO\<sub\>2\</sub\> and other gases). These are the basis for most high energy or high power lasers. The first gas laser was an optically pumped CW helium-neon laser. The common laser pointer is a helium-neon laser operating at 0.6328 $\mu$ m. The lasing medium is a mixture of helium and neon gas in a gas discharge or plasma tube as shown in Figure 22.

[Figure, page 464]

Figure 22. Helium-Neon Laser

The dye laser is an example of a laser using a liquid for the lasing medium. The lasing medium is an organic dye dissolved in a solvent such as ethyl alcohol. Dye lasers operate from the near UV to the near IR, are optically pumped, and are tunable over a fairly wide wavelength range.

Mention should also be made of semiconductor or injection lasers, also known as laser diodes. The junctions of most Entanal layer semiconductor diodes will emit some radiation if the devices are forward biased. This radiation is the result of energy released when electrons and holes recombine in the junction. There are two kinds of semiconductor diode emitters: (1) the beyond a threshold current and which has a narrow spectral width (\< 10 angstrom). In the laser diode the end faces of the junction region operate CW at room temperatures, but pulsed operation is more common. Figure 23 shows a ight emitting diode (LED), which produces incoherent spontaneous emission when forward maintains a coherent emission when pulsed are polished to form mirror surfaces. They can biased and which has a broad (800 angstrom) spectral output, and (2) the laser diode, which typical diode laser structure.

[Figure, page 465]

Figure 23. Diode Laser

O-switching is a means of obtaining short intense pulses from lasers. The O-switch inhibits lasing until a very large An active O-switch is controlled by external timing circuits or mechanical motion. The switch is placed between the rod (or inverted population builds up. The switch can be active or passive. A passive O-switch switches at a predetermined level. lasing medium) and the 100 percent mirror. Figure 24 shows an arrangement using a Pockels cell as an active Q-switch.

[Figure, page 466]

Figure 24. Q-switch Arrangement

### FIBER OPTICS

Fiber optic cables are the optical analogue of RF waveguides. Transmission of radiation through an optical fiber is due to total internal reflection of the radiation from the walls of the fiber. A plain fiber has leakage through the walls. This is controlled by coating, or cladding, the fiber with a lower refractive index material. Fibers with the best transmission characteristics (lowest attenuation) operate in the near infrared (out to $1.7 \mu m$ ). Typical attenuations vary from two to ten dB/km in the visible to 0.2 to 0.5 dB/km in the near infrared. Developmental fibers for use in the 2 to 20 $\mu$ m wavelength range have attenuations of hundreds of dBs/km.

Optical fibers are not used in any current EO systems. Potential applications include use with smart skins where radiation is collected on the skin and piped by fiber optics to detectors elsewhere in the aircraft. Use of fiber optics in a high speed data bus for EW systems will probably come first.

### ELECTRO-OPTICAL SYSTEMS

the field of view, a reticle or chopper to modulate and encode the radiation, optical filters to define the wavelength region of consists of a window, collecting optics which gathers the incident radiation and focusses it on the detector, a field stop to define response, a detector to convert the incident radiation into an electrical signal, and a preamplifier to increase the signal level from the detector before further handling or processing. The system electronics consist of amplifiers, signal processors, and A basic EO system is composed of an optical head, an electronics package, and an output unit. The optical head system controls. The output unit consists of indicators or displays.

### Windows/Domes

dome of optically transmissive material. The window operates both as a weather seal and, in some cases, helps to define the Figure 25. The end points given are for the 10 percent transmission wavelengths. Not shown in Figure 25 are the various UV For most applications of EO systems in EW the detection system is protected from the environment by a window or spectral response region of the system. The transmission bands of a representative sample of window materials is shown in transmissive glasses such as Pyrex, Corex, and Vycor.

### Optical Filters

bandpass filter. By selecting absorption characteristics of absorption filters combined with the response of a detector, the Most optical radiation detectors have a wider sensitivity band than desired for the particular application. To further define the system sensitivity, band interference filters or absorption filters are used. An absorption filter is a bulk material with a sharp cut-on or cut-off in its transmission characteristic. A cut-on and a cut-off filter can be combined to make a desired system response can be obtained. An interference filter is composed of dielectric coatings on an appropriate substrate combined in such a way to produced cut-on, cut-off, or bandpass filters. Interference filters allow more control of the final response characteristics and smaller elements.

Besides bandpass filters, EO system optics often have antireflection (or AR) coatings to eliminate or greatly reduce unwanted reflections between optical elements.

[Figure, page 469]

### Detector Coolers

of the Stirling cycle design and utilize the expansion of a gas (helium) to cool a cold finger attached to the detector. These a thermoelectric junction. Multi-stage coolers can cool a detector down to below 200°K. Closed-cycle coolers typically are Many IR detectors have to be cooled for proper operation. Most systems use closed-cycle coolers or thermoelectric coolers. Thermoelectric coolers use the Peltier effect, which produces a reduced temperature by passing a d-c current through generally operate at liquid nitrogen temperature (77°K).

### Displays

output. Future EW systems may incorporate flat panel displays of some type. Possible types are liquid crystal displays Imaging systems such Forward Looking Infrared (FLIR) systems use cathode ray tubes (CRTs) to display their (LCDs), LED arrays, or gas plasma displays.

### ypes of Systems

EO systems of interest to EW include the following:

scan approach. A FLIR could be used with a 10.6 $\mu$ m laser target designator to determine if the proper target is being FLIR systems - A passive thermal imager which typically uses the emitted radiation of a target in the 8 to 14 $\mu m$ atmospheric window to produce a picture of the scene. Figure 26 shows the configuration of a typical FLIR using the serial

Infrared Search and Track Systems (IRSTS) - The IRSTS is an EO analogue of a radar system. A focal plane array detector is scanned across the field of regard, and the locations of detected targets are displayed on a CRT. Although without direct range measuring capability, triangulation techniques can be used for passive ranging. If combined with a laser rangefinder, an IRSTS could function just like an optical radar. An IRST provides better angular resolution but poorer range accuracy than a RF radar system.

Missile Warning Receivers/Sets - These may have either scanning or staring optical systems to detect and process the radiation from missile motors and alert the pilot that the aircraft is under attack.

[Figure, page 471]

Figure 26. Serial Scan FLIR

Laser Warning Sets - These typically have staring optics. They detect and process received laser radiation. The pilot is alerted of the type and the direction of the laser detected.

Infrared Countermeasure (IRCM) Systems - The EO analogue of RF jammers. They radiate a modulated IR signal designed to confuse the detection/tracking system of an attacking IR guided missile and cause it to miss.

Television Camera Sets - High resolution TV camera systems primarily used for the identification friend or foe

Laser Rangefinders - A laser coupled with timing circuits to measure time of travel of laser pulses to and from a target. They can give very accurate ranges.

Laser Target Designators - Laser systems used to illuminate targets being attacked by laser guided munitions.

### LASER SAFETY

Lasers are divided into the following classes:

|                 |                         |
|-----------------|-------------------------|
| / non-hazardous | / minor controls necess |
| Low power /     | Low power               |
| Class 1         | Class 2/2a              |

Emit less than 1 mW visible CW radiation. Not considered hazardous for momentary (\<0.25 sec) unintentional exposure. Class 2a lasers are those class 2 lasers not intended to be viewed, i.e. supermarket scanners.

|  |  |
|----|----|
|  | and the second s |
| Class 3a/3b | Class 3a/3b Medium power / direct viewing hazard / little diffuse reflection hazard. |
|  | Class 3a is visible lasers with 1-5 mW power output, invisible lasers, and those having |
|  | 1-5 times the Accessible Emission Limit (AEL) of class 1 lasers. Class 3b is all other |
|  | class 3 lasers at all wavelengths which have a power output less than 500 mW. |
| Class 4 | High power / eye and skin hazard / potential diffuse reflection hazard or fire hazard |

There are several pertinent instructions and guidelines regarding laser use. They are:

- SPAWARINST 5100.12B, Navy Laser Hazards Control Program
  - MIL-HDBK-828, Laser Range Safety
- ANSI Z136.1-1993, American National Standard for the Safe Use of Lasers

categories of LSSOs, and each command should determine which type is appropriate considering their mission, types of Every Navy command which uses lasers must have a Laser System Safety Officer (LSSO). There are two lasers being used, and size of the laser safety program.

The CAT I LSSO must attend formal training at Naval Safety School. They are qualified to (a) Calculate and/or measure laser safety parameters, such as Nominal Ocular Hazard Distance (NOHD), and required optical densities for laser eye wear, (b) Train CAT II LSSO's, (c) Conduct hazard surveys, (d) Classify lasers and laser systems, and (e) Conduct laser incident investigations, and (f) Perform all the tasks of a CAT II LSSO.

The CAT II LSSO does not have the technical capability to calculate or measure laser safety parameters, and (d) Manage incidents investigations, (e) Conduct laser range safety compliance inspections, (f) Maintain a medical surveillance program, (g) Maintain an inventory of military exempt and class 3b and class 4 lasers, and (h) Post lasers cannot serve as an instructor of other LSSO's. They are qualified to (a) Approve/disapprove the use of local lasers, (b) Instruct employees and supervisors on the safe use of lasers, (c) Supervise laser operations and maintenance,

The hazard ranges of interest are the NOHD for direct viewing of a beam and the r\<sub\>1(nate)\</sub\> or r\<sub\>2(nate)\</sub\> for viewing a beam reflected off an object such as a wall. These are depicted in figure 1. The hazard range for a laser can be calculated using the information from enclosure (5) of SPAWARINST 5100.12B. The Maximum Permissible Exposure (MPE) values present laser safety levels as a function of exposure time, laser PRF, pulse duration, and wavelength. Different tables are used for eye safety while directly viewing a beam, for viewing a diffusely reflected beam, and for skin exposure. For repeated pulses the following equation is used to calculate the maximum permissible exposure (MPE).

\[1\] MPE (repeated pulse) = $$ \frac{MPE(single pulse)}{(PRF x t_s)^{1/4}} $$

where PRF is the pulse repetition frequency of the laser and t is the exposure duration. For visible lasers t is usually taken as 1/4 second and for non-visible lasers a value of 10 seconds is used.

Figure 1 depicts some of the laser hazard distances discussed in SPAWARINST 5100.12B.

[Figure, page 475]

Range laser safety officers shall be designated for external operations. Range test plans shall specify:

- Permissible aircraft flight paths, and ship or vehicle headings.
- Hazard areas to be cleared.
- Operational personnel locations.
- Types of surveillance to be used to ensure a clear range.
- Radio / communications procedures.

During laser operations no portion of the laser beam may extend beyond the controlled target area unless adequate surveillance can prevent radiation of unprotected areas. Class 3 and class 4 lasers shall not be directed above the horizon unless coordinated with those responsible for the given airspace (FAA, Navy, Air Force, etc).

In an industrial environment, warning and hazard signs and lights will be posted, a hazard zone shall be designated when lasers are in operation, and training shall be provided to operators in the proper eye and body (skin) protection required. Interlocks to laser operation shall be provided when there is the possibility of unauthorized personnel entering

Fiber optic cables usually have laser power sources so appropriate warnings or labels need to be applied to connections or possible breakage points.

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
<th></th>
<th>Free Fall / Aircraft Drag</th>
<th>Mach Number and Airspeed vs Altitude8-2</th>
<th>Maneuverability8-3</th>
<th>EMP / Aircraft Dimensions8-4</th>
</tr>
&#10;<tr>
<td></td>
<td>œ</td>
<td>00</td>
<td>8</td>
<td>00</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td></td>
<td></td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td></td>
<td></td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>٠</td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>٠</td>
<td></td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>•</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>:</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>43</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>ğ</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>2</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>Ξ</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>≺</td>
<td>:</td>
<td>:</td>
</tr>
<tr>
<td></td>
<td>٠</td>
<td>ģ</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>•</td>
<td>&gt;</td>
<td>•</td>
<td>•</td>
</tr>
<tr>
<td></td>
<td>:</td>
<td>꼇</td>
<td>:</td>
<td>S</td>
</tr>
<tr>
<td></td>
<td><strong>.</strong></td>
<td>ซ</td>
<td></td>
<td>5</td>
</tr>
<tr>
<td></td>
<td>æ</td>
<td>g</td>
<td>•</td>
<td>·Š</td>
</tr>
<tr>
<td></td>
<td>≍</td>
<td>Ë.</td>
<td>:</td>
<td>뭐</td>
</tr>
<tr>
<td>1</td>
<td>_</td>
<td>⋖</td>
<td>•</td>
<td>ă</td>
</tr>
<tr>
<td>•</td>
<td>#</td>
<td>7</td>
<td>•</td>
<td><u>.</u> =</td>
</tr>
<tr>
<td></td>
<td>23</td>
<td>Ĕ</td>
<td></td>
<td>□</td>
</tr>
<tr>
<td></td>
<td>H</td>
<td></td>
<td>₹</td>
<td>Ħ</td>
</tr>
<tr>
<td>•</td>
<td>7</td>
<td>Ş</td>
<td>譜</td>
<td>ra<br />
La</td>
</tr>
<tr>
<td>,</td>
<td></td>
<td><del>م</del></td>
<td><strong>-</strong></td>
<td>5</td>
</tr>
<tr>
<td></td>
<td>_</td>
<td>Ξ.</td>
<td>ĸ</td>
<td>7</td>
</tr>
<tr>
<td>•</td>
<td>ਰ</td>
<td>ヺ</td>
<td>×</td>
<td>_</td>
</tr>
<tr>
<td>-</td>
<td>Ť</td>
<td></td>
<td>Ħ</td>
<td>_</td>
</tr>
<tr>
<td></td>
<td>ç</td>
<td>딩</td>
<td>ă</td>
<td></td>
</tr>
<tr>
<td></td>
<td>5</td>
<td>Į</td>
<td>Z</td>
<td>Σ</td>
</tr>
<tr>
<td>١</td>
<td>L</td>
<td>2</td>
<td>2</td>
<td>П</td>
</tr>
</tbody>
</table>

### AIRCRAFT DYNAMICS CONSIDERATIONS

### FREE FALL / AIRCRAFT DRAG

The purpose of this section is to get an awareness of the distance traveled by a flare or other object such as a bomb, which is jettisoned or dropped by an aircraft. This will give the reader an appreciation for the significance of aircraft

From Newton's second law of motion:

$F = m_o a$

("G" is also used instead of "K" in some references) $F = K \frac{m_o m_e}{r^2}$ and the law of gravitation:

where: F = Force of attraction

Newton 6.67x10\<sup\>-11\</sup\> m³/kg-sec² kg $lb_t$ 3.44x10 $^8$ ft $^4$ /lb-sec $^4$ **English Units** r = distance between center of gravity of objects mo, me = Masses (not weight) of object & earth K = universal constant

Combining the two equations and solving for "a":

$$ a = \frac{Km_e}{r^2} = g $$ , the familiar constant acceleration due to gravity.

Since K and me are fixed and the variation in r (the distance from the earth's center) is small except for satellites, "g" is considered fixed at 32.2 ft/sec\<sup\>2\</sup\>.

For objects with a constant acceleration (g), it can be shown that:

$$ d = v_t t + \frac{1}{2} at^2 $$ where $v_i = Initial velocity$ $t = time$ \$a = acceleration = "g"\$

For a falling object, Figure 1 on the following page may be used to estimate time/distance values.

- The upper curve is for an object shot upward with an initial velocity of 50 ft/sec.
- The middle curve is for an object shot horizontally with an initial velocity of 50 ft/sec or one that is a freefalling object dropped with no initial vertical velocity.
- The lower curve is for an object with a downward initial velocity of 50 ft/sec.

Notes:

- 50 ft/sec is the typical cartridge ejection velocity of a flare/chaff expendable.
- The top curve actually goes up 39 feet before starting back down, but this is difficult to see due to the graph scale. This simplification ignores the effects of air drag or tumbling effects on a falling object which will result in a
  - maximum terminal velocity, with resultant curve straightening.

[Figure, page 480]

[Figure, page 481]

Figure 1. Object Fall Rate

Let us assume that we want to know how far a bomb or other object has fallen after 13 seconds if it had been dropped from an aircraft traveling at 450 kts which was in a 40° dive.

$$ d = V_1 t + \frac{1}{2}at^2 = -489(13) + \frac{1}{2}(-32.2)(13)^2 = -6355 - 2721 = -9,076 \text{ ft.} $$

Remember to keep the signs (+/-) of your calculations in agreement with whatever convention you are using. Gravity pulls downward, so we used a minus sign for "a" (acceleration). Also the initial velocity was downward.

In reality, any object may well have reached terminal velocity before the time indicated using the above formula 13% less than the above calculation would indicate. The drag characteristics of the object determine how much shorter or Figure 1. In this example, the actual distance determined from ballistics tables would have been 8,000 ft, which is about the distance will be. In any case, it will not have dropped farther.

Each store has a different drag load which affects range. The pilot needs to know the total drag load in order to determine his aircraft range on a particular mission. Adding up the total drag in pounds of force for wind resistance would be cumbersome. Therefore, the drag of the stores is compared to a known reference drag (usually the aircraft), and expressed as a percentage of aircraft drag multiplied by some constant. This ratio is variously called drag count, drag index, or drag points. For instance, if a missile has 100 pounds of drag and the reference aircraft drag is 50,000 pounds, the ratio is 100/50,000 = 0.002. Multiply this by a constant of 100 (for example) and the drag index point is 0.2. The pilot only needs to look on a chart to see what the drag index points are for his stores, add up the drag points, and look on a chart to see AIRCRAFT DRAG INDEX POINTS - Tactical aircraft carry stores in various combinations depending upon the mission. what his aircraft range and best range (or endurance) speed will be.

R.1 4

### MACH NUMBER and AIRSPEED vs ALTITUDE

MACH NUMBER is defined as a speed ratio, referenced to the speed of sound, i.e.

MACH NUMBER = Velocity of Interest Velocity of Sound (at the given atmospheric conditions)

Ξ

Since the temperature and density of air decreases with altitude, so does the speed of sound, hence a given true velocity results in a higher MACH number at higher altitudes.

AIRSPEED is a term that can be easily confused. The unqualified term airspeed can mean any of the following:

- a\. Indicated airspeed (IAS) the airspeed shown by an airspeed indicator in an aircraft. Indicated airspeed is expressed in knots and is abbreviated KIAS.
- b\. Calibrated airspeed (CAS) indicated airspeed corrected for static source error due to location of pickup sensor on aircraft. Calibrated airspeed is expressed in knots and is abbreviated KCAS. Normally it doesn't differ much from IAS.
- c\. True airspeed (TAS) IAS corrected for instrument installation error, compressibility error, and errors due to variations from standard air density. TAS is expressed in knots and is abbreviated KTAS. TAS is approximately equal to CAS at sea level but increases relative to CAS as altitude increases. At 35,000 ft, 250 KIAS (or KCAS) is approximately 430 KTAS.

IAS (or CAS) is important in that aircraft dynamics (such as stall speed) responds largely to this quantity. TAS is important for use in navigation (True airspeed ± windspeed = groundspeed).

Figures 1 and 2 depict relations between CAS and TAS for various altitudes and non-standard temperature conditions. The first graph depicts lower speed conditions, the second depicts higher speeds.

"A" and go horizontally to our flight altitude at point "B" (25,000 ft in this case). To find our Mach, we go down vertically to point "C" to obtain 0.86 Mach. To get our TAS at our actual environmental conditions, we go from point "B" vertically temperature (-20°C at altitude) at point "E", then go up vertically to read our actual TAS from the scale at point "F" (535 As an example of use, consider the chart on the next page. Assume we are in the cockpit, have read our IAS from the airspeed indicator, and have applied the aircraft specific airspeed correction to obtain 370 KCAS. We start at point until we hit the Sea Level (S.L.) reference line at point "D", then travel horizontally until we reach our actual outside air KTAS). If we wanted our TAS at "standard" temperature and pressure conditions, we would follow the dashed lines slanting upward from point "B" to point "G" and read 515 KTAS from the scale. Naturally, we could go into the graph at any point and go "backwards" to find CAS from true Mach or TAS.

Figure 3 shows a much wider range of Mach numbers. It contains only TAS and Mach, since aircraft generally do not fly above Mach 2, but missiles (which don't have airspeed indicators) do. The data on this graph can be obtained directly from the following formula for use at altitudes of 36,000 ft and below:

Where A = altitude (K f)Speed of Sound (KTAS)= 29.06 \\ 518.7 - 3.57A

The speed of sound calculated from this formula can be used with the equation on the first page to obtain Mach number. This equation uses the standard sea level temperature of 59° F and a lapse rate of -3.57/1000 ft altitude. Temperature stabilizes at -69.7° F at 36,000 ft so the speed of sound stabilizes there at 573 knots. See the last page of this section for a derivation of equation \[2\].

[Figure, page 485]

Figure 1. TAS and CAS Relationship with Varying Altitude and Temperature

[Figure, page 486]

Figure 2. TAS and CAS Relationship with Varying Altitude and Temperature (Continued)

[Figure, page 487]

Figure 3. Mach Number vs TAS Variation with Altitude

\<u\> 2\</u\>

T = absolute temperature ("Rankine) = "F + 459.7 $w = \text{specific weight (lb/ft}^3) = 1/v$ The following is a derivation of equation \[2\] for the speed of sound: $v = \text{specific volume (ft}^3/\text{lb)}$ Given: $p = \text{pressure (lb/ft}^2)$

R = a constant (for air: R = 53.3) $$ \rho = density = w/g = 1/gv :: v = 1/g\rho $$  
From Boyle's law of gasses: $pv = RT$ , therefore we have: $p/\rho = gRT = (32.2)(53.3)T = 1718 T$

$\Xi$ **3** 5

It can also be shown that: $$ p/p^{\gamma} = \text{constant} $$ ; for air $\gamma = 1.4$

From the continuity equation applied to a sound wave: $$ \rho AV_a = (\rho + dp)A(V_a + dV_a) $$

Expanding and dropping insignificant terms gives: $$ dV_a = -V_a d\rho/\rho $$ Using Newton's second law $(n + \rho V_a) = 2$ constant) and taking derivatives: $dn = -\rho V_a dV_a$

Using Newton's second law $$ (p + \rho V_a/2 = a \text{ constant}) $$ and taking derivatives: $4p = -\rho V_a dV_a$

substituting into \[6\] gives: $V_a^2 = dp/d\rho$

Then taking derivatives of \[4\] and substituting in \[7\] gives: $$ V_a = \sqrt{\frac{\Upsilon P}{\rho}} $$ \[8\]

Then using \[3\] gives: $$ V_a = \sqrt{\gamma gRT} = \sqrt{1.4(1718)T} = 49\sqrt{T} $$

Using a "Standard" atmosphere of 59° F @ Sea Level (S.L.) and a lapse rate of -3.57/1000 ft altitude: $$ V_{\pi} = 49\sqrt{459.7 + 59 - 3.574} $$ \# $\frac{\hbar}{3600 \text{ sec}} \frac{nm}{n} = 29.06\sqrt{518.7 - 3.574}$ which is equation \[2\]

$$ V_a = 49\sqrt{459.7 + 59 - 3.57A} $$ $\frac{\hbar}{\text{sec}} \left[ \frac{3600 \sec nm}{hr} \right] = 29.06\sqrt{518.7 - 3.57A}$ which is equation \[2\]

### MANEUVERABILITY

A useful function is to determine how many "G's" an aircraft might require to make a given turn without altitude loss. From Newton's laws, F $\cos \phi = W$ , where F = force applied to an aircraft, W = weight, and $\phi$ = bank angle. By definition "G's" is the ratio of the force on an object to it's weight, i.e., $G = F/W = 1/\cos \phi$

Simple calculations will show the results presented in table 1, to the right.

Given that the average structural limit of an aircraft is about 7 G's, the maximum bank angle that can be achieved in level (non-descending) flight is 81.8°.

may also be used in the reverse context. It should be noted that not all aircraft can fly at the speeds depicted - they may stall beforehand or may be incapable of attaining such speeds due to power/structural limitations. Figure 1 can be used to determine the turn radius and rate-of-turn for any aircraft, given speed and angle of bank (assuming the aircraft maintains level flight). It of bank turn. We wonder what his turn radius is so we can approximate his flight path over the ground, and what his rate In the example shown on Figure 1, we assume an aircraft is traveling at 300 kts, and decides to make a 30° angle of turn will be. We enter the chart at the side at 300 kts and follow the line horizontally until we intercept the 30° "bank continue horizontally to the 30° bank angle for turn radius" line. We can then go down vertically to determine the radius angle for rate of turn" line. We then go down vertically to determine the 2.10°/sec rate of turn. To get radius, we

Table 1. G vs Angle of Bank

|     |     |     |     |     |     |      |
|-----|-----|-----|-----|-----|-----|------|
| ф   | 0   | 45  | 8   | 75  | 82  | 85   |
| 9   | 1.0 | 1.4 | 2.0 | 3.9 | 7.2 | 11.5 |

[Figure, page 490]

The exact formulas to use are:

Rate of Turn = $$ \frac{1091 \tan(\phi)}{V} $$

Radius of Turn = $\frac{V^2}{11.26 \tan(\phi)}$

Where: V = Velocity (Kts) and $\phi = Angle of Bank$

Another interesting piece of information might be to determine the distance a typical aircraft might travel during a maneuver to avoid a missile.

Figure 2 shows a birds-eye view of such a typical aircraft in a level (constant altitude) turn.

To counter many air-toair missiles the pilot might make a level turn, however in countering a SAM, altitude is usually lost for two reasons: (1) the direction of maneuvering against the missile may be downward, and (2) many aircraft are unable to maintain altitude without also losing speed.

[Figure, page 491]

Figure 2. Maneuvering Aircraft

These aircraft may have insufficient thrust for their given weight or may be at too high an altitude. The lighter an aircraft is (after dropping bombs/burning fuel), the better the performance. Likewise, the higher the altitude, the poorer the thrust-to-weight ratio. Maximum afterburner is frequently required to maintain altitude at maximum "G" level.

### REFERENCE AXES (Roll, Pitch, Yaw):

The rotational or oscillating movement of an aircraft, missile, or other object about a longitudinal axis is called roll, about a lateral axis is called pitch, and about a vertical axis is called yaw as shown in Figure 3.

### SAMPLE CALCULATIONS:

If we want to determine the rate of turn or turn radius more precisely than can be interpolated from the chart in Figure 1, we use the formulas. For our initial sample problem with an aircraft traveling 300 kts, in a 30° angle of bank turn, we have:

Rate of Turn = $$ \frac{1091 \tan(\phi)}{V} $$ = $\frac{1091 \tan(30)}{300}$ = 2.1°/sec

Radius of Turn = $$ \frac{V^2}{11.26 \tan(\phi)} = \frac{300^2}{11.26 \tan(30)} = 13,844 \text{ ft} $$

These are the same results as we determined using Figure 1.

[Figure, page 492]

Figure 3. Reference Axes

### EMP / AIRCRAFT DIMENSIONS

An aircraft flying in the vicinity of an electromagnetic pulse (EMP) acts like a receiving antenna and picks up EMP radiation in relation to size like a dipole (or half-wavelength dipole). The electromagnetic pulse spectrum decreases above 1 MHz as shown in Figure 1, so an F-14 aircraft that is an optimum 1/2 wavelength antenna at \*8 MHz will pick up less EMP voltage than a B-52 or an aircraft with a trailing wire antenna. A rule of thumb for the voltage picked up is:

V\<sub\>EMP\</sub\> = 8.1 volts/ft times the maximum dimension of the aircraft in feet

This rule of thumb was generated because a single linear relationship between voltage and aperture seemed to exist and compared favorably with more complex calculations for voltage picked up by various aircraft when subjected to matches the selected aircraft dimension for maximum "antenna reception effect". This should be a design consideration Table 1 shows various aircraft and the frequencies they would be most susceptible to, using $f = c/\lambda$ , where $\lambda$ when trying to screen onboard avionics from the effects of EMP.

|  |  |  |  |  |  |
|----|----|----|----|----|----|
|  | The following is a partial listing | of aircr | The following is a partial listing of aircraft types vs identifying prefix letters (several are used in Table 1): | (several | are used in Table 1): |
| \_ | Attack | × | Tanker | H | Trainer |
| ~ | Bomber | 0 | Observation | n | Utility |
| **7** ) | Cargo | Д | Patrol | \> | Vertical or Short Takeoff |
| ſτÌ | Electronic Surveillance | 0 | Special mission |  | and Landing (V/STOL) |
| ſτ | Fighter | ~ | Reconnaissance | × | Experimental |
| .T. | Helicopter | S | Anti Sub/Ship | **\>** | Prototype |

Table 1. AIRCRAFT DIMENSIONS AND EQUIVALENT ANTENNA APERTURE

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
<th>MISSION</th>
<th>AIRCRAFT</th>
<th>HEIGHT<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>BQUENCY<br />
(MHz)</th>
<th>LENGTH<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>EQUENCY<br />
(MHz)</th>
<th>WING<br />
SPAN<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>JENCY<br />
E)</th>
</tr>
<tr>
<th></th>
<th>IYPE</th>
<th>Υ</th>
<th>Į</th>
<th>7/3</th>
<th>¥</th>
<th>J</th>
<th>1/2</th>
<th>٧</th>
<th>J</th>
<th>£/2</th>
</tr>
&#10;<tr>
<td>ATTACK</td>
<td>A-6C</td>
<td>15.58</td>
<td>63.16</td>
<td>31.58</td>
<td>54.58</td>
<td>18.03</td>
<td>9.02</td>
<td>53.0</td>
<td>18.57</td>
<td>9.29</td>
</tr>
<tr>
<td></td>
<td>A-7E</td>
<td>16.00</td>
<td>61.50</td>
<td>30.75</td>
<td>46.07</td>
<td>21.36</td>
<td>10.68</td>
<td>38.73</td>
<td>25.41</td>
<td>12.71</td>
</tr>
<tr>
<td></td>
<td>A-10</td>
<td>14.66</td>
<td>67.05</td>
<td>33.52</td>
<td>53.33</td>
<td>18.43</td>
<td>9.21</td>
<td>57.5</td>
<td>17.1</td>
<td>8.55</td>
</tr>
<tr>
<td>ELECTRONIC<br />
WARFARE</td>
<td>EA-6B</td>
<td>16.50</td>
<td>59.64</td>
<td>29.82</td>
<td>59.34</td>
<td>16.58</td>
<td>8.29</td>
<td>53.0</td>
<td>18.57</td>
<td>67.6</td>
</tr>
<tr>
<td>FIGHTER</td>
<td>F4J</td>
<td>16.3</td>
<td>60.37</td>
<td>30.19</td>
<td>58.2</td>
<td>16.91</td>
<td>8.46</td>
<td>38.4</td>
<td>25.63</td>
<td>12.82</td>
</tr>
<tr>
<td></td>
<td>F-14</td>
<td>16.0</td>
<td>61.50</td>
<td>30.75</td>
<td>62.0</td>
<td>15.87</td>
<td>7.g</td>
<td>64.1</td>
<td>15.33</td>
<td>79.7</td>
</tr>
<tr>
<td></td>
<td>F-15</td>
<td>18.4</td>
<td>53.42</td>
<td>26.71</td>
<td>63.75</td>
<td>15.42</td>
<td>7.71</td>
<td>42.8</td>
<td>22.97</td>
<td>11.48</td>
</tr>
<tr>
<td></td>
<td>F-16</td>
<td>16.66</td>
<td>29.00</td>
<td>29.5</td>
<td>49.25</td>
<td>19.96</td>
<td>86.6</td>
<td>31.0</td>
<td>31.71</td>
<td>15.85</td>
</tr>
<tr>
<td></td>
<td>FA-18</td>
<td>15.3</td>
<td>64.31</td>
<td>32.16</td>
<td>96.0</td>
<td>17.57</td>
<td>8.79</td>
<td>40.70</td>
<td>24.18</td>
<td>12.09</td>
</tr>
<tr>
<td></td>
<td>F-117</td>
<td>12.42</td>
<td>79.15</td>
<td>39.57</td>
<td>65.92</td>
<td>14.91</td>
<td>7.46</td>
<td>43.33</td>
<td>22.69</td>
<td>11.34</td>
</tr>
<tr>
<td>ASW</td>
<td>P-3C</td>
<td>33.75</td>
<td>29.16</td>
<td>14.58</td>
<td>116.42</td>
<td>8.45</td>
<td>4.23</td>
<td>29.66</td>
<td>78.6</td>
<td>4.94</td>
</tr>
<tr>
<td></td>
<td>S-3A</td>
<td>22.75</td>
<td>43.25</td>
<td>21.63</td>
<td><u>x</u> .3</td>
<td>18.45</td>
<td>9.23</td>
<td>29.89</td>
<td>14.33</td>
<td>7.17</td>
</tr>
<tr>
<td></td>
<td>SH-3D</td>
<td>16.42</td>
<td>59.93</td>
<td>29.97</td>
<td>72.67</td>
<td>13.54</td>
<td>6.77</td>
<td>62.00</td>
<td>15.87</td>
<td>7.84</td>
</tr>
<tr>
<td>AEW</td>
<td>E-2C</td>
<td>18.4</td>
<td>53.48</td>
<td>26.74</td>
<td>56.50</td>
<td>17.42</td>
<td>8.71</td>
<td>80.58</td>
<td>12.21</td>
<td>6.11</td>
</tr>
</tbody>
</table>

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
<th>NOISSIM</th>
<th>AIRCRAFT</th>
<th>HEIGHT<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>JENCY<br />
E)</th>
<th>LENGTH<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>JENCY<br />
Hz)</th>
<th>WING<br />
SPAN<br />
(ft.)</th>
<th>FREQUENCY<br />
(MHz)</th>
<th>ENCY<br />
E)</th>
</tr>
<tr>
<th></th>
<th>TYPE</th>
<th>A</th>
<th>ł</th>
<th>1/2</th>
<th>Y</th>
<th>Į</th>
<th>1/2</th>
<th>٧</th>
<th>f</th>
<th>z/J</th>
</tr>
&#10;<tr>
<td>V/STOL</td>
<td>OV-10A</td>
<td>15.0</td>
<td>09:59</td>
<td>32.80</td>
<td>41.58</td>
<td>23.67</td>
<td>11.84</td>
<td>40.0</td>
<td>24.60</td>
<td>12.30</td>
</tr>
<tr>
<td></td>
<td>AV-8B<br />
AV-8B</td>
<td>11.64</td>
<td>84.45</td>
<td>42.23</td>
<td>46.3</td>
<td>21.23</td>
<td>10.62</td>
<td>30.3</td>
<td>32.44</td>
<td>16.22</td>
</tr>
<tr>
<td></td>
<td>V-22</td>
<td>18.1</td>
<td>54.3</td>
<td>27.2</td>
<td>57.3</td>
<td>17.17</td>
<td>8.58</td>
<td>84.5</td>
<td>11.64</td>
<td>5.82</td>
</tr>
<tr>
<td>HELICOPTERS<br />
TROOP/CARGO</td>
<td>CH-46D</td>
<td>16.75</td>
<td>58.75</td>
<td>29.38</td>
<td>84.34</td>
<td>11.67</td>
<td>5.84</td>
<td>50.0</td>
<td>19.68</td>
<td>9.84</td>
</tr>
<tr>
<td>TRANSPORT</td>
<td>CH-53A</td>
<td>24.91</td>
<td>39.50</td>
<td>19.75</td>
<td>88.16</td>
<td>11.16</td>
<td>5.58</td>
<td>72.25</td>
<td>13.62</td>
<td>6.81</td>
</tr>
<tr>
<td>UTILITY</td>
<td>UH-1E</td>
<td>12.75</td>
<td>71.18</td>
<td>35.59</td>
<td>52.91</td>
<td>18.60</td>
<td>9.30</td>
<td>44.0</td>
<td>22.36</td>
<td>11.18</td>
</tr>
<tr>
<td></td>
<td>UH-2A</td>
<td>15.41</td>
<td>63.85</td>
<td>31.93</td>
<td>52.5</td>
<td>18.74</td>
<td>9.37</td>
<td>44.0</td>
<td>22.36</td>
<td>11.18</td>
</tr>
<tr>
<td>TRANSPORT</td>
<td>C-2A</td>
<td>15.92</td>
<td>61.81</td>
<td>30.91</td>
<td>9:95</td>
<td>17.39</td>
<td>8.70</td>
<td>80.58</td>
<td>12.21</td>
<td>6.11</td>
</tr>
<tr>
<td>TANKERS</td>
<td>KC-130F</td>
<td>38.1</td>
<td>25.83</td>
<td>12.92</td>
<td>97.8</td>
<td>10.06</td>
<td>5.03</td>
<td>132.5</td>
<td>7.43</td>
<td>3.72</td>
</tr>
<tr>
<td>SPECIAL</td>
<td>EC-1300</td>
<td>38.5</td>
<td>25.56</td>
<td>12.78</td>
<td>99.34</td>
<td>9.91</td>
<td>4.96</td>
<td>132.58</td>
<td>7.42</td>
<td>3.71</td>
</tr>
<tr>
<td>ELECT RONICS</td>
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
<tr>
<td>TRAINER</td>
<td>T-2B</td>
<td>14.8</td>
<td>66.49</td>
<td>33.25</td>
<td>38.7</td>
<td>25.43</td>
<td>12.72</td>
<td>37.85</td>
<td>26.00</td>
<td>13.0</td>
</tr>
<tr>
<td></td>
<td>T-39D</td>
<td>16.0</td>
<td>61.50</td>
<td>30.75</td>
<td>43.75</td>
<td>22.49</td>
<td>11.25</td>
<td><u>4</u> .8</td>
<td>22.19</td>
<td>11.10</td>
</tr>
<tr>
<td></td>
<td>TC-4C</td>
<td>23.34</td>
<td>42.16</td>
<td>21.08</td>
<td>6.79</td>
<td>14.49</td>
<td>7.25</td>
<td>%.¥</td>
<td>12.56</td>
<td>6.28</td>
</tr>
</tbody>
</table>

Table 1. (Continued)

[Figure, page 496]

Figure 1. EMP as a Function of Frequency

8-4.4

RS-232 Interface 9-2 RS-422 Balanced Voltage Interface 9-3 RS-485 Interface 9-4 IEEE-488 Interface Bus (HP-IB/GP-IB) 9-5 Data Busses ...... MIL-STD-1553 & 1773 Data Bus ...... DATA TRANSFER BUSSES

### DATA TRANSFER BUSSES

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| Data Busses9-1 | RS-232 Interface9-2 | 9-3 | RS-485 Interface9-4 | IEEE-488 Interface Bus (HP-IB/GP-IB)9-5 | MIL-STD-1553 & 1773 Data Bus9-6 |
| 9 | 9 | 9 | 9 | 9 | 6 |
| : | : | : | : | : | : |
| • | • | ٠ | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | : | : |
| • | • | • | • | • | • |
| : | : | : | : | • | : |
| • | • | • | • | \- | . • |
| : | : | : | : | 8 | : |
| • | • |  |  | Ъ. | • |
| : | : | မွ | : | D | • |
| • | • | ž | • | ~ | ES |
| : | : | E | : | Ħ | $\overline{\mathbf{\alpha}}$ |
| • | • | Ħ | • | Ė | g |
| : | : |  | : | $\Xi$ | ਕੁ |
| • | • | 98 | • | S |  |
| : | : | ta | : | Ž | 73 |
| • | • | ত | • |  | $\Box$ |
| : | • | \> | • | ಶ್ವ | \- 23 |
| • | ė | Ď | ည | æ | ∞ |
| : | ğ | ಶ್ವ | ğ | <u>5</u> | 53 |
| Ś | E | ar | E | 亘 | 5 |
| SS | ă | ਫ਼ | Ħ | 8 | $\ddot{\prec}$ |
| ä |  | щ | Ξ. | **ॐ** | 본 |
| $\mathbf{\alpha}$ | 32 | RS-422 Balanced Voltage Interface | 85 | 1 | S |
| ta | Ģ | 4 | 4 | $\Xi$ | 7 |
| Sa | S | S | S | $\Xi$ | ¥ |
| \_ | щ | 1 | 1 | \_ | 4 |

### DATA BUSSES

The avionics systems on aircraft frequently contain general purpose computer components which perform certain processing functions, then relay this information to other systems. Some common examples are the mission computers, the radar processors, RWRs, and Jammers. Each system is frequently laid out as shown in Figure 1.

The Input/Output (I/O) modules will vary in function, but all serve the same purpose - to translate the electrical signals from one protocol to one of another in order to exchange information. I/O modules are used similarly in general purpose computers in laboratories to test equipment

[Figure, page 499]

Figure 1. Avionics Block Diagram and/or tie computers together via a local area network (LAN) to exchange information. Some of the methodologies include a star, ring, or bus type network (see terminology at the end of this section). The high speed data busses on avionics/computers do not operate as fast as the CPU clock speed, but they are much faster than the interface busses they connect to. There are a number of interface busses which are widely used by aircraft, avionics systems and test equipment. The most common include the RS-232, the RS-422, the RS-485, the IEEE-488 (GP-IB/HP-IB) and the MIL-STD-1553A/B. The MIL-STD-1773 bus is a fiber optic implementation of the 1553 bus and may be used in the future when technology requires it to reduce susceptibility to emissions or other reasons. A summary follows in Table 1, then a brief description of each follows immediately, while a section covering each in more detail is provided later.

Table 1. Summary of Bus Characteristics

See notes on next page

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
<th></th>
<th></th>
<th></th>
<th></th>
<th>-O. J</th>
</tr>
<tr>
<th>Bus</th>
<th>Max Length</th>
<th>Max Number of<br />
Terminals <sup>(1)</sup></th>
<th>Туре</th>
<th># of<br />
Lines <sup>(2)</sup></th>
<th>Data Rate</th>
<th>Rise<br />
Time <sup>(3)</sup></th>
<th>Data<br />
Format</th>
</tr>
&#10;<tr>
<td>RS-232C</td>
<td>100 feet max<br />
50 ft at 20k BPS</td>
<td>1</td>
<td>Serial</td>
<td>3-20</td>
<td>150 - 19,200<br />
baud per sec</td>
<td></td>
<td>5- to 8- bit<br />
serial</td>
</tr>
<tr>
<td>RS-422</td>
<td>1.2 km <sup>(4)</sup></td>
<td>10 <sup>(5)</sup></td>
<td>Serial</td>
<td>3</td>
<td>see figure in<br />
RS-232 section</td>
<td>&lt;0.1 T <sub>b</sub></td>
<td>unspecified</td>
</tr>
<tr>
<td>RS-485</td>
<td>unspecified</td>
<td>32</td>
<td>Serial</td>
<td>3</td>
<td>10 MHz</td>
<td>&lt;0.3 T <sub>b</sub></td>
<td>unspecified</td>
</tr>
<tr>
<td>IEEE-488<br />
(GP-IB/HP-IB)</td>
<td>20 meters</td>
<td>14</td>
<td>Parallel</td>
<td>16</td>
<td>500 kHz <sup>(6)</sup></td>
<td></td>
<td>8-bit<br />
parallel</td>
</tr>
<tr>
<td>HP-IL</td>
<td>100 meters</td>
<td>30</td>
<td>Serial</td>
<td>2</td>
<td>20 k BPS</td>
<td></td>
<td>serial</td>
</tr>
<tr>
<td>MIL-STD-1553B<br />
MIL-STD-1773</td>
<td>300 feet<br />
N/A</td>
<td>32(7)</td>
<td>Serial</td>
<td>3</td>
<td>1 MHz</td>
<td>100-300 ns</td>
<td>100-300 ns 20-bit serial</td>
</tr>
</tbody>
</table>

### NOTES FROM TABLE:

- \(1\) Max Number of Terminals does not include the bus controller.
- \(2\) Including ground/shield
- \(3\) $T_b$ = time duration of the unit interval at the applicable data signalling rate (pulse width)
- \(4\) Length is function of data signalling rate influenced by the tolerable signal distortion, amount of longitudinally coupled noise and ground potential difference introduced between the controller and terminal circuit grounds as well as by cable balance. See RS-422 section for graph.
- \(5\) Physical arrangement of multiple receivers involves consideration of stub line lengths, fail-safe networks, location of termination resistors, data rate, grounding, etc.
  - \(6\) Rate can go up to 1 MHz if special conventions are followed.
- \(7\) Max Number of Terminals includes terminal reserved for broadcast commands.

### BUS TERMINOLOGY

ADDRESS: A unique designation for the location of data or the identity of an intelligent device; allows each device on a single communications line to respond to its own message.

Pronounced asky. A seven-bit-plus-parity code ASCII (American Standard Code for Information Interchange): established by ANSI to achieve compatibility between data services.

ASYNCHRONOUS OPERATION: Asynchronous operation is the use of an independent clock source in each terminal for message transmission. Decoding is achieved in receiving terminals using clock information derived from the message.

BAUD: Unit of signalling speed. The speed in baud is the number of discrete events per second. If each event represents one bit condition, baud rate equals bits per second (BPS). When each event represents more than one bit, baud rate does

BIT: Contraction of binary digit: may be either zero or one. A binary digit is equal to one binary decision or the designation of one or two possible values of states of anything used to store or convey information.

BIT RATE: The number of bits transmitted per second.

BROADCAST: Operation of a data bus system such that information transmitted by the bus controller or a remote terminal is addressed to more than one of the remote terminals connected to the data bus.

[Figure, page 502]

BUS CONTROLLER: The terminal assigned the task of initiating information transfers on the data bus.

BUS MONITOR: The terminal assigned the task of receiving bus traffic and extracting selected information to be used

BYTE: A binary element string functioning as a unit, usually shorter than a computer "word." Eight-bits per byte are most common. Also called a "character".

COMMAND/RESPONSE: Operation of a data bus system such that remote terminals receive and transmit data only when commanded to do so by the bus controller.

CRC: Cyclic Redundancy Check; a basic error-checking mechanism for link-level data transmissions; a characteristic linklevel feature of (typically) bit-oriented data communications protocols. The data integrity of a received frame or packet is checked via a polynomial algorithm based on the content of the frame and then matched with the result that is performed by a sender and included in a (most often, 16-bit) field appended to the frame.

DATA BUS: Whenever a data bus or bus is referred to in MIL-STD-1553B, it shall imply all the hardware including twisted shielded pair cables, isolation resistors, transformers, etc., required to provide a single data path between the bus controller and all the associated remote terminals.

DCE (Data Communications Equipment): Devices that provide the functions required to establish, maintain, and terminate a data-transmission connection; e.g., a modem.

DTE (Data Terminal Equipment): Devices acting as data source, data sink, or both.

DYNAMIC BUS CONTROL: The operation of a data bus system in which designated terminals are offered control of the data bus.

EIA (Electronic Industries Association): A standards organization in the U.S.A. specializing in the electrical and functional characteristics of interface equipment.

FDM (Frequency-Division Multiplexor: A device that divides the available transmission frequency range into narrower banks, each of which is used for a separate channel.

FDX (Full Duplex): Simultaneous, two-way, independent transmission in both directions (4-wire).

GPIB: General Purpose Interface Bus (see section 9-5)

HALF DUPLEX: Operation of a data transfer system in either direction over a single line, but not in both directions on that line simultaneously.

HANDSHAKING: Exchange of predetermined signals between two devices establishing a connection. Usually part of a communications protocol.

HPIB / HPIL: Hewlett-Packard Interface Bus / Hewlett-Packard Interface Loop

[Figure, page 504]

[Figure, page 504]

IEEE (Institute of Electrical and Electronic Engineers): An international professional society that issues its own standards and is a member of ANSI and ISO.

the middle of the bit period designates a binary "1," while a positive-to-negative transition represents a "0". The encoding MANCHESTER ENCODING: Digital encoding technique (specified for the IEEE 802.3 Ethernet baseband network standard) in which each bit period is divided into two complementary halves; a negative-to-positive (voltage) transition in technique also allows the receiving device to recover the transmitted clock from the incoming data stream (self-clocking).

MESSAGE: A single message is the transmission of a command word, status word, and data words if they are specified. For the case of a remote terminal to remote terminal (RT to RT) transmission, the message shall include the two command words, the two status words, and data words.

MODE CODE: A means by which the bus controller can communicate with the multiplex bus related hardware, in order to assist in the management of information flow.

MODEM (Modulator-Demodulator): A device used to convert serial digital data from a transmitting terminal to a signal suitable for transmission over a telephone channel, or to reconvert the transmitted signal to serial digital data for acceptance by a receiving terminal.

MULTIPLEXOR: A device used for division of a transmission into two or more subchannels, either by splitting the frequency band into narrower bands (frequency division) or by allotting a common channel to several different transmitting devices one at a time (time division).

NETWORK: An interconnected group of nodes; a series of points, nodes, or stations connected by communications channels; the assembly of equipment through which connections are made between data stations.

[Figure, page 506]

NODE: A point of interconnection to a network. Normally, a point at which a number of terminals or tail circuits attach to the network.

PARALLEL TRANSMISSION: Transmission mode that sends a number of bits simultaneously over separate lines (e.g., eight bits over eight lines) to a printer. Usually unidirectional.

[Figure, page 506]

PHASE MODULATION: One of three ways of modifying a sine wave signal to make it "carry" information. The sine wave or "carrier" has its phase changed in accordance with the information to be transmitted.

POLLING: A means of controlling devices on a multipoint line.

PROTOCOL: A formal set of conventions governing the formatting and relative timing of message exchange between two communicating systems.

PULSE CODE MODULATION (PCM): The form of modulation in which the modulation signal is sampled, quantized, and coded so that each element of information consists of different types or numbers of pulses and spaces.

REMOTE TERMINAL (RT): All terminals not operating as the bus controller or as a bus monitor.

SERIAL TRANSMISSION: The most common transmission mode; in serial, information bits are sent sequentially on a single data channel.

STUBBING: Stubbing is the method wherein a separate line is connected between the primary data bus line and a terminal. The direct connection of stub line causes a mismatch which appears on the waveforms. This mismatch can be the fault. These networks are also used for stubs that are of such length that the mismatch and reflection degrades bus operation. The preferred method of stubbing is to use transformer coupled stubs. The method provides the benefits of reduced by filtering at the receiver and by using bi-phase modulation. Stubs are often employed not only as a convenience in bus layout but as a means of coupling a unit to the line in such a manner that a fault on the stub or terminal will not greatly affect the transmission line operation. In this case, a network is employed in the stub line to provide isolation from

DC isolation, increased common mode protection, a doubling of effective stub impedance, and fault isolation for the entire stub and terminal. Direct coupled stubs should be avoided if at all possible. Direct coupled stubs provide no DC isolation or common mode rejection for the terminal external to its subsystem. Further, any shorting fault between the subsystems' internal isolation resistors (usually on the circuit board) and the main bus junction will cause failure of that entire bus. It can be expected that when the direct stub length exceeds 1.6 feet, that it will begin to distort the main bus waveforms. Note that this length includes the cable runs internal to a given subsystem.

SUBSYSTEM: The device or functional unit receiving data transfer service from the data bus.

SYNCHRONOUS TRANSMISSION: Transmission in which data bits are sent at a fixed rate, with the transmitter and receiver synchronized. Synchronized transmission eliminates the need for start and stop bits.

TERMINAL: The electronic module necessary to interface the data bus with the subsystem and the subsystem with the data bus. Terminals may exist as separate units or be contained within the elements of the subsystem.

TIME DIVISION MULTIPLEXING (TDM): The transmission of information from several signal sources through one communication system with different signal samples staggered in time to form a composite pulse train.

WORD: A set of bits or bytes comprising the smallest unit of addressable memory. In MIL-STD-1553B, a word is sequence of 16 bits plus sync and parity.

### RS-232 INTERFACE

### Introduction:

Three wires are sufficient: send data, receive data, and signal ground. The remaining lines can be hardwired on or off data between two devices. It was initially developed by the EIA to standardize the connection of computers with telephone line modems. The standard allows as many as 20 signals to be defined, but gives complete freedom to the user. The RS-232 interface is the Electronic Industries Association (EIA) standard for the interchange of serial binary permanently. The signal transmission is bipolar, requiring two voltage, from 5 to 25 volts, opposite polarity.

### Communication Standards:

parity bit and one or two stop bits. The baud rate at which the word sent is device-dependent. The baud rate is usually 150 times an integer power of 2, ranging from 0 to 7 (150, 300, 600, ...., 19,200). Below 150 baud, many system-unique rates are used. The standard RS-232-C connector has 25 pins, 21 pins which are used in the complete standard. Many of the modem signals are not needed when a computer terminal is connected directly to a computer, and Figure 1 illustrates The industry custom is to use an asynchronous word consisting of: a start bit, seven or eight data bits, an optional how some of the "spare" pins should be linked if not needed.

Specifying compliance to RS-232 only establishes that the signal levels in two devices will be compatible and that if both devices use the suggested connector, they may be able to be connected. Compliance to RS-232 does not imply that the devices will be able to communicate or even acknowledge each other's presence.

[Figure, page 510]

Figure 1. Direct-to-computer RS-232 Interface

Table 1 shows the signal names, and functions of the RS-232 serial port pinout. Table 2 shows a complete pin description

Table 1. RS-232 Serial Port Pinout

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<td>Name Pi</td>
<td>Pin</td>
<td>Signal Name</td>
<td>Function</td>
</tr>
<tr>
<td>AA 1</td>
<td>1</td>
<td>PG<br />
Protective Ground</td>
<td>This line is connected to the chassis ground of the GPIB-232CV. Since the GPIB-232CV chassis ground is not connected to earth ground, pin 1 should be connected on both serial devices.</td>
</tr>
<tr>
<td>BA 2</td>
<td>7</td>
<td>TxD<br />
Transmit Data</td>
<td>This line carries serial data from the GPIB-232CV to the serial host.</td>
</tr>
<tr>
<td>BB 3</td>
<td>3</td>
<td>RxD<br />
Receive Data</td>
<td>This line carries serial data from the serial host to the GPIB-232CV.</td>
</tr>
<tr>
<td>CA 4</td>
<td>4</td>
<td>RTS<br />
Request to Send</td>
<td>This signal line is driven by the GPIB-232CV and when asserted indicates that the GPIB-232CV is ready to accept serial data. The GPIB-232CV unasserts RTS when it is no longer ready to accept serial data because of a buffer full condition.</td>
</tr>
<tr>
<td>cB s</td>
<td>S</td>
<td>CTS<br />
Clear to Send</td>
<td>This signal line is asserted by the serial host and sensed by the GPIB-232CV. When asserted, it indicates that the serial host is ready to accept serial data. When unasserted, it indicates that data transmission should be disabled.</td>
</tr>
<tr>
<td>AB 7</td>
<td>7</td>
<td>SG<br />
Signal Ground</td>
<td>This line establishes a reference point for all interface voltages.</td>
</tr>
<tr>
<td>CD %</td>
<td>80</td>
<td>DTR<br />
Data Terminal Ready</td>
<td>This signal line is asserted by the GPIB-232CV to signal that it has been powered on, and is ready to operate.</td>
</tr>
</tbody>
</table>

Table 2. RS-232C Interface Signals.

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| Pm | Pin Description | Pin | Pin Description | Pin | Pin Description |
| 1 | Protective Ground | 10 | 10 (Reserved for Data Set Testing) | 19 | 19 Secondary Request to Send |
| 2 | Transmitted Data | 11 | Unassigned | 82 | 20 Data Terminal Ready |
| 3 | Received Data | 12 | 12 Sec. Rec'd. Line Sig. Detector | 21 | Signal Quality Detector |
| 4 | Request to Send | 13 | Sec. Clear to Send | 22 | Ring Indicator |
| ς. | Clear to Send | 14 | Secondary Transmitted Data | 23 | Data Signal Rate Selector (DTE/DCE Source) |
| 9 | Data Set Ready | 15 | 15 Transmission Signal Element Timing (DCE Source) | \* | 24 Transmit Signal Element Timing (DTE Source) |
| 7 | Signal Ground (Common Return) | 16 | (Common Return) 16 Secondary Received Data | 22 | 25 Unassigned |
| 8 | Received Line Signal Detector | 17 | 17 Receiver Signal Element Timing (DCE Source) |  |  |
| ۵ | (Reserved for Data Set Testing) | 18 | 18 Unassigned |  |  |

Electrical Characteristics: The RS-232-C specifies the signaling rate between the DTE and DCE, and a digital signal is used on all interchange circuits. The RS-232 standard specifies that logic "1" is to be sent as a voltage in the range -15 to -5 V and that logic "0" is to sent as a voltage in the range +5 to +15 V. The standard specifies that voltages of at least 3 V in amplitude will always be recognized correctly at the receiver according to their polarity, so that appreciable distance and data rates are possible with good design, but it is reasonable to assume that these limits apply in practice as well as in theory. The load impedance of the terminator side of the interface must be between 3000 and 7000 ohms, and attenuation along the line can be tolerated. The transfer rate is rated \> 20 kbps and a distance of \< 15m. Greater not more than 2500pF.

Table 3, summarizes the functional specifications of the most important circuits.

Table 3. RS-232-C Circuit Definitions

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Name</th>
<th>Direction<br />
to:</th>
<th>Punction</th>
</tr>
&#10;<tr>
<td>Data Signals<br />
Transmitted Data (BA)<br />
Received Data (BB)</td>
<td>DCE</td>
<td>Data generated by DTE Data Received by DTE</td>
</tr>
<tr>
<td>Timing signals Transmitter Signal Element Timing (DA) Transmitter Signal Element Timing (DB) Receiver Signal Element Timing (DD)</td>
<td>DCE<br />
DTE<br />
DTE</td>
<td>Clocking signal, transitions to ON and OFF occur at center of each signal element Clocking signal, as above; both leads relate to signals on BA Clocking signal, as above, for circuit BB</td>
</tr>
<tr>
<td>Control Signals<br />
Request to Send (CA)</td>
<td>DCE</td>
<td>DTE wishes to transmit</td>
</tr>
<tr>
<td>Clear to Send (CB) Data Set Ready (CC)</td>
<td>DTE<br />
DTE</td>
<td>DCE is ready to transmit; response to request to send DCE is ready to enerate</td>
</tr>
<tr>
<td>Data Terminal Ready (CD)</td>
<td>DCE</td>
<td>DTE is ready to operate</td>
</tr>
<tr>
<td>Ring Indicator (CE) Carrier Detect (CF)</td>
<td>DIE</td>
<td>Indicates that DCE is receiving a ringing signal on the communication channel</td>
</tr>
<tr>
<td>Signal Quality Detector (CG)</td>
<td>DIE</td>
<td>Asserted when there is reason to believe there is an error in the received data</td>
</tr>
<tr>
<td>Data Signal Rate Selector (CH)</td>
<td>DCE</td>
<td>Asserted to select the higher of two possible data rates</td>
</tr>
<tr>
<td>Data Signal Rate Selector (CI)</td>
<td>DITE</td>
<td>Asserted to select the higher of two possible data rates</td>
</tr>
<tr>
<td>Ground</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Protective Ground (AA)</td>
<td>Ą</td>
<td>Attached to machine frame and possibly external grounds</td>
</tr>
<tr>
<td>Signal Ground (AB)</td>
<td>Ş</td>
<td>Establishes common ground reference for all circuits</td>
</tr>
</tbody>
</table>

Range: The RS-232-C standard specifies that the maximum length of cable between the transmitter and receiver should not exceed 100 feet, Although in practice many systems are used in which the distance between transmitter and receiver exceeds this rather low figure. The limited range of the RS-232C standard is one of its major shortcomings compared with other standards which offer greater ranges within their specifications. One reason why the range of the RS-232C standard is limited is the need to charge and discharge the capacitance of the cable connecting the transmitter and receiver.

or computer. The DCE is a device that provides the functions required to establish, maintain, and terminate a data-transmission connecting, as well as the signal conversion, and coding required for communication between data In theory, a 25 wire cable could be used to connect the Data Terminal Equipment (DTE) to the Data Communication Equipment (DCE). The DTE is a device that is acting as a data source, data sink, or both, e.g. a terminal, peripheral terminal equipment and data circuit; e.g. a modem. Table 4, shows the complete summary of the RS-232-C, e.g., Mechanical Characteristics: The connector for the RS-232-C is a 25 pin connector with a specific arrangement of wires. descriptor, sponsor, data format, etc.

### Fable 4. Summary of the RS-232-C

|  |  |
|----|----|
| Data Format Transfer Type Error Handling Connector Length | 5- to 8- bit serial Asynchronous Optional Parity Bit 25-pin female connector on DCE; 25-pin male connector on DTE 20 meters 20 kb/s |
| Remarks | RS-232 is used in the microcomputer world for communications between two DTEs. The null-modem is included into one or both connecting devices, and/or cable and is seldom documented. As a result, establishing an RS-232 connection between two DTEs is frequently a difficult task. |

### RS-422 BALANCED VOLTAGE INTERFACE

only defines the characteristic requirements for the balanced line drivers and receivers. It does not specify one specific connector, signal names or operations. RS-422 interfaces are typically used when the data rate or distance criteria cannot be met with RS-232. The RS-422 standard allows for operation of up to 10 receivers from a single transmitter. The It does not indicate that the signal functions or operations between the two devices are compatible. The RS-422 standard Specifying compliance to RS-422 only establishes that the signal between the specified devices will be compatible. standard does not define operations of multiple tristated transmitters on a link.

The RS-422-A interfaces between the Data Terminal Equipment (DTE) and Data Communication Equipment (DCE) or in any point-to-point interconnection of signals between digital equipment. It employs the electrical characteristics of balanced-voltage digital interface circuits.

The balanced voltage digital interface circuit will normally be utilized on data, timing, or control circuits where the data signalling rate is up to 10 Mbit/s. While the balanced interface is intended for use at the higher data signalling rate, it may ( in preference to the unbalanced interface circuit ) generally be required if any of the following conditions

- The interconnecting cable is too long for effective unbalanced operation.
- of + 1 volt measured differentially between the signal conductor and circuit common at the load end of the cable The interconnecting cable is exposed to an extraneous noise source that may cause an unwanted voltage in excess with a 50 ohm resistor substituted for the generator.
- It is necessary to minimize interference with other signals.
- Inversion of signals may be required, i.e. plus to minus MARK may be obtained by inverting the cable pair.

[Figure, page 516]

Figure 1. Applications of a RS-422 Circuit

While a restriction on maximum cable length is not specified, guidelines are given later with respect to conservative operating distances as function of data signalling rate.

For a binary system in which the RS-422-A is designed, the data signalling rate in bit/s and the modulation in bauds are numerically equal when the unit interval used in each determination is the minimum interval.

### Electrical Characteristics:

interconnecting cable, and the load. The load is comprised of one or more receivers (R) and an optional cable termination The balanced voltage digital interface circuit consists of three parts: the generator (G), the balanced resistance (RT). The balanced voltage interface circuit is shown in figure 2.

### Environmental Constraints:

Balanced voltage digital interface conforming to this standard will perform satisfactorily at data signalling rates up to 10 Mbit/s providing that the following operational constraints are satisfied:

- The interconnecting cable length is within that recommended for the applicable data signalling rate ( see figure 3) and the cable is appropriately terminated.
- The common mode voltage at the receiver is less than 7 volts (peak). The common mode voltage is defined to be any uncompensated combination of generator-receiver ground potential difference, the generator offset voltage (Vos), and longitudinally coupled peak noise voltage measured between the received circuit ground and cable within the generator ends of the cable short-circuited to ground.

[Figure, page 518]

Figure 2. Balanced Digital Interface Circuit

### Interconnecting Cable Guidelines:

introduced between the generator and load circuit as well as by cable balance. The curve of cable length versus signalling The maximum permissible length of cable separating the generator and the load is a function of data signalling rate and is influenced by the tolerable signal distortion, the amount of coupled noise and ground potential difference rate is given in Figure 3. This curve is based upon using 24 AWG copper, twisted-pair cable with a capacitance of 52.5 pF/meter terminated in a 100 ohm load. As data signalling rate is reduced below 90 kbit/s, the cable length has been limited at 1200 meters by the assumed maximum allowable 6 dBV signal loss.

Industry customs are not nearly as well established for RS-422 interfaces as they are for RS-232. The standard specifies use of the 37-pin "D"; the 9-pin "D" is specified for use with the secondary channel. Most data communications equipment uses the 37-pin "D"; many computer applications use a 9-pin "D" only. Some equipment applications use the 25-pin "D" defined for RS-232.

Compatibility With Other Interfaces:

Since the basic differential receivers of RS-423-A and RS-422-A are electrically identical, it is possible to interconnect an equipment using RS-423-A receivers and generators on one side of the interface with an equipment using RS-422-A generators and receivers on the other side of the interface, if the leads of the receivers and generators are properly configured to accommodate such an arrangement and the cable is not terminated.

This circuit is not intended for interoperation with other interface electrical circuits such as RS-232-C, MIL-STD-188C, or CCITT (Comite Consultatif Internationale Telegraphique et Telephonique), recommendations V.28 and V.35. Under certain conditions, the above interfaces may be possible but may require modification of the interface or equipment; therefore satisfactory operation is not assured and additional provisions not specified herein may be required.

[Figure, page 520]

Figure 3. Data Signalling Rate vs Cable Length

9-3.6

### RS-485 INTERFACE

STANDARD FOR ELECTRICAL CHARACTERISTICS OF GENERATORS AND RECEIVERS FOR USE IN BALANCED DIGITAL MULTIPOINT SYSTEMS

Introduction: The RS-485 is the recommend standard by the Electronic Industries Association (EIA) that specifies the receivers may be attached to a common interconnecting cable. An interchange system includes one or more generators electrical characteristics of generators and receivers that may be employed for the interchange of binary signals in multipoint interconnection of digital equipments. When implemented within the guidelines, multiple generators and connected by a balanced interconnecting cable to one or more receivers and terminating resistors.

loads. Each generator can drive up to 32 unit loads consisting of both receivers and generators in the passive state. The number or fractions of "unit loads". The AC loading is not standardized but must be considered in the design of a system Electrical Characteristics: The electrical characteristics that are specified are measured at an interconnect point supplied by the devices manufacturer. Figure 1 shows an interconnection application of generators and receivers having the electrical parameters specified. The elements in the application are: generators, receivers, transmission cables, and termination resistances (Rt). The loads on the system caused by each receiver and passive generator shall be defined in terms of unit oading caused by receivers and passive generators on the interconnect must be considered in defining the device electrical characteristics. Two areas are of concern: the DC load and the AC load characteristics. The DC load is defined as a using the devices meeting this standard.

General System Configuration: The generators and receivers conforming to the RS-485 standard can operate with a common mode voltage between -7 volts and +7 volts (instantaneous). The common mode voltage is defined to be any uncomponsated combination of generator-receiver ground potential difference and longitudinally coupled peak noise voltage measured between the receiver circuit ground and cable with the generator ends of the cable short circuited to ground, plus the generator offset voltage (Vos)

Grounding Arrangements: Proper operation of the generator and receiver circuits requires the presence of a signal return path between the circuit grounds are Some of the equipment at each end of circuit reference is provided by a third conductor must contain some shown in Figure 2. Where the third conductor, the connection between circuit common and the resistance (e.g., 100 ohms) to limit circulating currents when other ground connections are applications may require the use of shielded interconnecting cable for EMI or other purposes. The shield shall be connected to frame ground at either or both ends, depending on the application. grounding arrangements provided for safety. interconnection.

[Figure, page 522]

Figure 1. Multipoint Interconnect Application

[Figure, page 523]

Figure 2. Grounding Arrangements

### Similarity with RS-422-A:

RS-422-A and of RS-485. Table 1 depicts the differences in parameter specifications which exist between the two In certain instances, it may be possible to produce generators and receivers that meet the requirements of both documents.

Table 1. Comparison of RS-422-A and RS-485 Characteristics

|  |  |  |
|----|----|----|
| Characteristic | RS-42:-A | RS-485 |
| Min. output voltage | 2V into 100 ohm \> 1/2 open circuit V | 1.5 V into 54 ohms |
| Ishon to ground | 150 mA maximum |  |
| Ishor to -7, +12 volts |  | 250 mA peak |
| t <sub>rise</sub> time | \< 0.1 t <sub>6</sub> , 100 ohm load | \< 0.3 t <sub>5</sub> , 54 ohm, 50 pF load |

Where t\<sub\>b\</sub\> = time duration of the unit interval at the applicable data signalling rate (pulse width).

### IEEE-488 INTERFACE BUS (HP-IB/GP-IB)

In the early 1970's, Hewlett-Packard came out with a standard bus (HP-IB) to help support their own laboratory 488-1975. The IEEE-488 Interface Bus (HP-IB) or general purpose interface bus (GP-IB) was developed to provide a measurement equipment product lines, which later was adopted by the IEEE in 1975. This is known as the IEEE Std. means for various instruments and devices to communicate with each other under the direction of one or more master controllers. The HP-IB was originally intended to support a wide range of instruments and devices, from the very fast to the very slow.

### Description:

The HP-IB specification permits up to 15 devices to be connected together in any given setup, including the controller if it is part of the system. A device may be capable of any other three types of functions: controller, listener, devices will be talkers and listeners. The bus will allow multiple controllers, but only one may be active at a given time. or talker. A device on the bus may have only one of the three functions active at a given time. A controller directs which Each device on the bus should have a unique address in the range of 0-30. The maximum length of the bus network is limited to 20 meters total transmission path length. It is recommended that the bus be loaded with at least one instrument or device every 2 meter length of cable (4 meters is maximum). The use of GP-IB extenders may be used to exceed the maximum permitted length of 20 meters.

### Electrical Interface:

16 wires are shown in the figure - eight data lines and eight control lines. The bus cables actually have 24 wires, providing The GP-IB is a bus to which many similar modules can be directly connected, as is shown in figure 1. A total of eight additional for shielding and grounds.

[Figure, page 526]

The GP-IB defines operation of a three-wire handshake that is used for all data transfers on the bus. The bus up 1 MHz if special conventions are followed. Each transaction carries 8 bits, the maximum data bandwidth is on the order of 4 to 8 megabits (1 M byte) per second. The bus is a two way communications channel and data flows in both operation is asynchronous in nature. The data-transfer rate of the GP-IB is 500 kHz for standard applications and can go directions. Figure 2 illustrates the structure of the GP-IB bus and identifies the 16 connections of the interconnecting cable.

[Figure, page 527]

Figure 2. GP-IB Instrumentation Bus Structure

The cabling limitations make it a less-than-ideal choice for large separation between devices. These limitations can be overcome with bus extenders. Those attempting to use bus extenders should be aware that few extenders are as transparent as claimed. This is especially true in handling of continuous data and interrupts. In nonextended environments, it provides an excellent means for high-speed computer control of multiple devices.

The following table shows the various interface functions, the mnemonics and the descriptions.

### Table 1. GP-IB Interface Functions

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
<th>Interface Function Mnemonic Description Falker (extended talker) T (TE) Device must be able to transmit</th>
<th>L (LE)Device must receive commands and data</th>
<th>Device must properly transfer a multiline message</th>
<th>Device must properly receive remote multiline messages</th>
<th>Device must be able to operate from front panel and remote information from bus</th>
<th>Device can asynchronously request service from the controller</th>
<th>Upon controller request, device must uniquely identify itself if it requires service</th>
<th>Device can be initialized to a predetermined state</th>
<th>A device function can be initiated by the talker on the bus</th>
<th>Device can send addresses, universal commands, address commands, and conduct polls</th>
<th>This code describes the type of electrical drivers in a device</th>
</tr>
&#10;<tr>
<td>Mnemoni<br />
T (TE)</td>
<td>ier)</td>
<td>SH</td>
<td>ΑH</td>
<td>RL</td>
<td>SR</td>
<td>PP</td>
<td>DC</td>
<td>DT</td>
<td>ပ</td>
<td>田</td>
</tr>
<tr>
<td>Interface Function<br />
Talker (extended talker)</td>
<td>Listener (Extended listener)</td>
<td>Source Handshake</td>
<td>Acceptor Handshake</td>
<td>Remote/Local</td>
<td>Service Request</td>
<td>Parallel Poli</td>
<td>Device Clear</td>
<td>Device Trigger</td>
<td>Controller</td>
<td>Drivers</td>
</tr>
</tbody>
</table>

The cabling specifications of the GP-IB interface system permit interconnecting all devices together in a star or linear configuration. The GP-IB connector is a 24-pin ribbon-type connector.

In summary, Table 2 on this page and the next shows the complete description of the GP-IB data bus.

Table 2. GP-IB Data Bus Description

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
<th>IEEE-488, GP-IB,</th>
<th>IEEE 488, GP-IB, HP-IB, or IEC-625</th>
<th></th>
<th></th>
</tr>
<tr>
<th>Descriptor</th>
<th>8-bit parallel, monodirectional, multi-master (token passing) One controller, one talker, several listeners</th>
<th>Arbitration</th>
<th>Token passing: the controller addresses the next controller SRQ Service request when the controller assigns modes</th>
<th>Connector</th>
<th>Amphenol connector or ent chassis. 18 813 28 814 38 815 48 816</th>
</tr>
&#10;<tr>
<td>Sponsor</td>
<td>Hewlett-Packard</td>
<td>Error handling</td>
<td>Parity bit DI07 when<br />
7-bit ACSII characters</td>
<td></td>
<td>S</td>
</tr>
<tr>
<td>Standard</td>
<td>IEEE 488, IEC 625</td>
<td>Bus length</td>
<td>15 m</td>
<td></td>
<td>C 8 20 10 10 10 10 10 10 10 10 10 10 10 10 10</td>
</tr>
<tr>
<td>Address space</td>
<td>31 devices</td>
<td>Driver</td>
<td>Special 24 mA drivers</td>
<td></td>
<td>AIN 11 23 Gnd Shid 12 24 Gnd</td>
</tr>
<tr>
<td>Data format</td>
<td>8-bit parallel</td>
<td>Speed</td>
<td>1 MByte/s</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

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
<th>IEEE-488, GP-IB,</th>
<th>IEEE-488, GP-1B, HP-1B, or IEC-625</th>
<th></th>
<th></th>
</tr>
<tr>
<th>Transfer type</th>
<th>Write only, talker toward listener(s) or commander toward all others</th>
<th></th>
<th></th>
<th>Remarks</th>
<th>The 488 is most commonly used for data acquisition of H-P peripherals.</th>
</tr>
&#10;<tr>
<td>Timing</td>
<td>Handshaken 3-wire<br />
broadcast transfer:<br />
DAV data valid<br />
NDAC Not data<br />
accepted<br />
NRFD Not ready for<br />
data</td>
<td>References</td>
<td>IEEE Computer<br />
Society</td>
<td></td>
<td>Programmable interfaces and drivers exist and simplify the development of microprocessor interfaces.</td>
</tr>
</tbody>
</table>

### HP-IL Variation:

Since introduction of the IEEE-488, technology produced a generation of medium-speed, low-power, The HP-IL and GP-IB provide the same basic functions in interfacing controllers, instruments, and peripherals, but they differ in many other respects. HP-IL is suitable for use in low-power, portable applications (typically used for interface of battery-power systems ). The GP-IB is not practical to operate from battery power. The HP-IL maximum data rate is 20K bytes per second. This is a high rate compared to the RS-232C, but much slower than GP-IB. The HP-IL can instrumentation which had a need to operate in an automatic test system such as the GP-IB. The HP-IL (Hewlett-Packard Interface Loop), was introduced to meet this need. The HP-IL is a low-cost, low-power alternative to the GP-IB system. operate over distances of up to 100 meters between any two devices. Since it is a loop environment, there is no maximum system cable restriction. The basic device-addressing scheme allows for up to 30 devices on a loop.

### MIL-STD-1553 & 1773 DATA BUS

### PURPOSE

In recent years, the use of digital techniques in aircraft equipment has greatly increased, as have the number of avionics subsystems and the volume of data processed by them.

Because analog point-to-point wire bundles are inefficient and cumbersome means of interconnecting the sensors, computers, actuators, indicators, and other equipment onboard the modern military vehicle, a serial digital multiplex data bus was developed. MIL-STD-1553 defines all aspects of the bus, therefore, many groups working with the military triservices have chosen to adopt it.

The 1553 multiplex data bus provides integrated, centralized system control and a standard interface for all equipment connected to the bus. The bus concept provides a means by which all bus traffic is available to be accessed with interconnects multiple devices via a twisted, shielded pair of wires. The system implements a command-response format. a single connection for testing and interfacing with the system. The standard defines operation of a serial data bus that

MIL-STD-1553, "Aircraft Internal Time-Division Command/Response Multiplex Data Bus," has been in use since for the user to define as required. It was found that when the standard did not define an item, there was no coordination in its use. Hardware and software had to be redesigned for each new application. The primary goal of the 1553B was to 1973 and is widely applied. MIL-STD-1553 is referred to as "1553" with the appropriate revision letter (A or B) as a suffix. The basic difference between the 1553A and the 1553B is that in the 1553B, the options are defined rather than being left provide flexibility without creating new designs for each new user. This was accomplished by specifying the electrical interfaces explicitly so that compatibility between designs by different manufacturers could be electrically interchangeable.

The Department of Defense chose multiplexing because of the following advantages:

- Weight reduction
  - Simplicity
- Standardization
  - Flexibility

Some 1553 applications utilize more than one data bus on a vehicle. This is often done, for example, to isolate a Stores bus from a Communications bus or to construct a bus system capable of interconnecting more terminals than a single bus could accommodate. When multiple buses are used, some terminals may connect to both buses, allowing for communication between them.

### MULTIPLEXING

Multiplexing facilitates the transmission of information along the data flow. It permits the transmission of several signal sources through one communications system.

### BUS

The bus is made up of twisted-shielded pairs of wires to maintain message integrity. MIL-STD-1553 specifies that all devices in the system will connect to a redundant pair of buses. This provides a second path for bus traffic should one of the buses be damaged. Signals are only allowed to appear on one of the two buses at a time. If a message cannot be completed on one bus, the bus controller may switch to the other bus. In some applications more than one 1553 bus may be implemented on a given vehicle. Some terminals on the bus may actually connect to both buses.

### BUS COMPONENTS

There are only three functional modes of terminals allowed on the data bus: the bus controller, the bus monitor, and the remote terminal. Devices may be capable of more than one function. Figure 1 illustrates a typical bus configuration.

[Figure, page 533]

- controllers, but only one may be active at a time. Other requirements, according to 1553, are: (1) it is "the It sends commands to the remote terminals which reply with a response. The bus will support multiple key part of the data bus system," and (2) "the sole control of information transmission on the bus shall reside Bus Controller - The bus controller (BC) is the terminal that initiates information transfers on the data bus. with the bus controller."
- Bus Monitor 1553 defines the bus monitor as "the terminal assigned the task of receiving bus traffic and extracting selected information to be used at a later time." Bus monitors are frequently used for
- Remote Terminal Any terminal not operating in either the bus controller or bus monitor mode is operating in the remote terminal (RT) mode. Remote terminals are the largest group of bus components.

### MODIJI.ATION

The signal is transferred over the data bus using serial digital pulse code modulation.

### DATA ENCODING

The type of data encoding used by 1553 is Manchester II biphase.

- A logic one (1) is transmitted as a bipolar coded signal 1/0 (in other words, a positive pulse followed by a negative pulse)
- A logic zero (0) is a bipolar coded signal 0/1 (i.e., a negative pulse followed by a positive pulse).

[Figure, page 534]

A transition through zero occurs at the midpoint of each bit, whether the rate is a logic one or a logic zero. Figure 2 compares a commonly used Non Return to Zero (NRZ) code with the Manchester II biphase level code, in conjunction

[Figure, page 535]

5 y-0

### BIT TRANSMISSION RATE

The bit transmission rate on the bus is 1.0 megabit per second with a combined accuracy and long-term stability of +/-0.1%. The short-term stability is less than 0.01%.

There are 20 1.0-microsecond bit times allocated for each word. All words include a 3 bit-time sync pattern, a 16-bit data field that is specified differently for each word type, and 1 parity check bit.

### WORD FORMATS

times consisting of a 3 bit-time sync wave form, 16 bits of data, and 1 parity check bit. This is the word as it is transmitted on the bus; 1553 terminals add the sync and parity before transmission and remove them during reception. Therefore, the Bus traffic or communications travels along the bus in words. A word in MIL-STD-1553 is a sequence of 20 bit and data. A packet is defined to have no intermessage gaps. The time between the last word of a controller message and the return of the terminal status byte is 4-12 microseconds. The time between status byte and the next controller message nominal word size is 16 bits, with the most significant bit (MSB) first. There are three types of words: command, status, is undefined. Figure 3 illustrates these three formats.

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
<th></th>
<th>1 2 3</th>
<th>4 5 6 7 8</th>
<th></th>
<th>10</th>
<th>12</th>
<th>9 10 11 12 13 14 15 16 17 18</th>
<th>4</th>
<th>5</th>
<th>9</th>
<th>7 18</th>
<th>19</th>
<th>ଷ</th>
</tr>
&#10;<tr>
<td>Command</td>
<td></td>
<td>2</td>
<td>-</td>
<td></td>
<td>2</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>5</td>
<td></td>
<td><u></u></td>
</tr>
<tr>
<td></td>
<td>Sync</td>
<td>Remote Terminal<br />
Address</td>
<td>Ħ</td>
<td></td>
<td>addre</td>
<td>Subaddress/Mode</td>
<td></td>
<td>Σ Sat</td>
<td><strong>₹</strong></td>
<td>Data Word Count /<br />
Mode Code</td>
<td>tun /</td>
<td><u>a</u></td>
</tr>
<tr>
<td>Data<br />
Word</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>16</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>二</td>
</tr>
<tr>
<td></td>
<td>Sync</td>
<td></td>
<td></td>
<td></td>
<td>Data</td>
<td><strong>6</strong></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>a.</td>
</tr>
<tr>
<td>Status</td>
<td></td>
<td>5</td>
<td>-</td>
<td>-</td>
<td>_</td>
<td>က</td>
<td></td>
<td>·</td>
<td><u>|</u></td>
<td></td>
<td>-</td>
<td><u></u></td>
</tr>
<tr>
<td></td>
<td>Sync</td>
<td>Remote Terminal<br />
Address</td>
<td><br />
e Enor</td>
<td></td>
<td>Į</td>
<td>Resereved</td>
<td></td>
<td>ł</td>
<td>Ysua<br />
Pela n</td>
<td>S</td>
<td>Į</td>
<td>gar ra<br />
Vaints 9</td>
</tr>
<tr>
<td>T/R - Trans<br />
P - Parity</td>
<td>Transmit/Receive<br />
Parity</td>
<td>зіvе</td>
<td><strong>GasseM</strong></td>
<td>muntani<br />
A ociaca</td>
<td>A soivie?</td>
<td></td>
<td>proadcast</td>
<td>Sommand Rec</td>
<td>notovadi 12</td>
<td>Subsysten Subsysten Dynamic Bus</td>
<td>Control Accp</td>
<td></td>
</tr>
</tbody>
</table>

Figure 3. 1553 Word Formats

### COMMAND WORD

Command words are transmitted only by the bus controller and always consist of:

- 3 bit-time sync pattern
  - 5 bit RT address field
- 1 Transmit/Receive (T/R) field
  - 5 bit subaddress/mode field
- 5 bit word count/mode code field
- 1 parity check bit.

### DATA WORD

Data words are transmitted either by the BC or by the RT in response to a BC request. The standard allows a maximum of 32 data words to be sent in a packet with a command word before a status response must be returned. Data words always consist of:

- 3 bit-time sync pattern (opposite in polarity from command and status words)
  - 16 bit data field
- 1 parity check bit.

### STATUS WORD

Status words are transmitted by the RT in response to command messages from the BC and consist of:

3 bit-time sync pattern (same as for a command word)

- 5 bit address of the responding RT
- 11 bit status field
- 1 parity check bit.

The 11 bits in the status field are used to notify the BC of the operating condition of the RT and subsystem.

### INFORMATION TRANSFERS

Three basic types of information transfers are defined by 1553: Bus Controller to Remote Terminal transfers

Remote Terminal to Bus Controller transfers

Remote Terminal to Remote Terminal transfers

These transfers are related to the data flow and are referred to as messages. The basic formats of these messages are shown in Figure 4.

address. The RT either accepts or transmits data depending on the type (receive/transmit) of command issued by the BC. A status word is transmitted by the RT in response to the BC command if the transmission is received without error and The normal command/response operation involves the transmission of a command from the BC to a selected RT

[Figure, page 540]

Figure 4. 1553 Data Message Formats

9-6.10

[Figure, page 541]

[Figure, page 541]

Figure 5. Typical Bus Architecture

### MIL-STD-1773

not specify power levels, noise levels, spectral characteristics, optical wavelength, electrical/optical isolation or means of MIL-STD-1773 contains the requirements for utilizing a fiber optic "cabling" system as a transmission medium for the MIL-STD-1553B bus protocol. As such, the standard repeats MIL-STD-1553 nearly word-for-word. The standard does distributing optical power. These must be contained in separate specifications for each intended use.

Data encoding and word format are identical to MIL-STD-1553, with the exception that pulses are defined as transitions between 0 (off) and 1 (on) rather than between + and - voltage transitions since light cannot have a negative

Since the standard applies to cabling only, the bus operates at the same speed as it would utilizing wire. Additionally, data error rate requirements are unchanged.

Different environmental considerations must be given to fiber optic systems. Altitude, humidity, temperature, and age affects fiber optics differently than wire conductors. Power is divided evenly at junctions which branch and connectors have losses just as wire connectors do.

GLOSSARY.

GLOSSARY.

# GLOSSARY

ACCEPTABLE DEGRADATION - The allowable reduction in system performance. For a fire control radar, the acceptable degradation is usually expressed as a reduction in range; for example, the maximum lock-on range might be degraded by 25 percent without loss of essential defense capability.

ACOUISITION - A procedure by which a fire control tracking radar attains initial lock-on. Usually, the approximate target coordinates are supplied to the tracking radar and it searches a predetermined volume of space to locate

AEROSOLS - Solid particles dispersed in the atmosphere having resonant size particles with a high index of refraction. The particles both scatter and absorb visual and laser directed energy so as to cut down on weapon systems directed by these techniques.

AFC (AUTOMATIC FREQUENCY CONTROL) - An arrangement whereby the frequency of an oscillator or the tuning of a circuit is automatically maintained within specified limits with respect to a reference frequency. A magnetron drifts in frequency over a period of time. The AFC of a radar makes the local oscillator shift by an equal amount so the IF frequency will remain constant.

AGC (AUTOMATIC GAIN CONTROL) - A method for automatically obtaining an essentially constant receiver output amplitude. The amplitude of the received signal in the range gate determines the AGC bias (a DC voltage) which controls the receiver gain so as to maintain a nearly constant output even though the amplitude of the input signal changes.

AMPLIFIER - An electronic device used to increase signal magnitude or power. See also GaAs FET Amplifier, Klystron Amplifier, Traveling-Wave Tube Amplifier.

AMPLITUDE MODULATION (AM) - A method of impressing a message upon a carrier signal by causing the carrier amplitude to vary proportionally to the message waveform.

AMPLITUDE SHIFT KEYING (ASK) - A method of impressing a digital signal upon a carrier signal by causing the carrier amplitude to take different values corresponding to the different values of the digital signal.

ANGLE JAMMING - ECM technique, when azimuth and elevation information from a scanning fire control radar is jammed by transmitting a jamming pulse similar to the radar pulse, but with modulation information out of phase with the returning target angle modulation information.

The interfering antenna axis must be separated, throughout the critical portion of the missile flight, from the missile by ANGULAR SEPARATION - This term is frequently used to indicate a protective (from EMI) zone for a missile. the specified angle. The vertex of the angle is at the interference source antenna.

nulls (BWFN)\]. See also Antenna Pattern. The figure illustrates vertical profile for antenna displaying a 10-degree beam-When so indicated, the term may refer to the angular width of the mainlobe between first nulls \[beamwidth between first ANTENNA BEAMWIDTH - The angle, in degrees, between the half-power points (-3 dB) of an antenna beam. This angle is also nearly that between the center of the mainlobe and the first null. The angle is given for both horizontal and vertical planes unless the beam is circular.

ANTENNA CROSS TALK - A measure of undesired power transfer through space from one antenna to another. Ratio of power received by one antenna to power transmitted by the other, usually expressed in decibels.

width characteristic. The values can vary dramatically with frequency.

[Figure, page 546]

ANTENNA ISOLATION - The ratio of the power input to one antenna to the power received by the other. It can also be viewed as the insertion loss from transmit antenna input to receive antenna output to circuitry.

ANTENNA LOBING - Two lobes are created that overlap and intercept at -1 to -3dB. The difference between the two lobes produces much greater spatial selectivity than provided by either lobe alone.

\<u\>ANTENNA NUTATING\</u\> - An antenna, as used in automatic-tracking radar systems, consisting of a parabolic reflector combined with a radiating element which is caused to move in a small circular orbit about the focus of the antenna with or without change of polarization. The radiation pattern is in the form of a beam that traces out a cone centered on the reflector axis. The process is also known as nutating conical scanning.

ANTENNA PATTERN - A cross section of the radiating pattern (representing antenna gain or loss) in any plane that includes the origin (source reference point) of the pattern. Both horizontal and vertical polar plots are normally used to describe the pattern. Also, termed "polar diagram" and "radiation pattern."

ANTENNA, PENCIL-BEAM - A highly directional antenna designed that cross sections of the major lobe are approximately circular, with a narrow beamwidth.

[Figure, page 547]

[Figure, page 547]

ANTI-CLUTTER CIRCUITS (IN RADAR) - Circuits which attenuate undesired reflections to permit detection of targets otherwise obscured by such reflections.

direction of maximum radiation through which the major portion of the radiation passes. The effective and/or scattering APERTURE - In an antenna, that portion of the plane surface area near the antenna perpendicular to the aperture area can be computed for wire antennas which have no obvious physical area.

A-SCOPE - A cathode-ray oscilloscope used in radar systems to display vertically the signal amplitude as a function of time (range) or range rate. Sometimes referred to as Range (R)-Scope.

ASYNCHRONOUS PULSED JAMMING - An effective form of pulsed jamming. The jammer nearly matches the pulse repetition frequency (PRF) of the radar; then it transmits multiples of the PRF. It is more effective if the jammer pulsewidth is greater than that of the radar. Asynchronous pulsed jamming is similar to synchronous jamming except that the target lines tend to curve inward or outward slightly and appear fuzzy in the jammed sector of a radar scope.

ATTENUATION - Decrease in magnitude of current, voltage, or power of a signal in transmission between two points. May be expressed in decibels.

AUTOMATIC FREQUENCY CONTROL - See AFC.

**AUTOMATIC GAIN CONTROL** - See AGC.

BACKWARD WAVE OSCILLATOR (BWO) - A cross-field device in which an electron stream interacts with a backward wave on a nonreentrant circuit. This oscillator may be electronically tuned over a wide range of frequencies, is relatively unaffected by load variations and is stable. BWO is commonly pronounced "be woe".

balanced. In a double-balanced mixer, four Schottky diodes and two wideband transformers are employed to provide BALANCED MIXERS - The two most frequently encountered mixer types are single-balanced and doubleisolation of all three ports.

BALLISTIC MISSILE - Any missile which does not rely upon aerodynamic surfaces to produce lift and

Attenuation consequently follows a ballistic trajectory when thrust is terminated. Strength Input signals F\<sub\>b\</sub\>, and F\<sub\>l\</sub\>. The upper and lower frequencies other frequencies outside of the pass region. The are usually specified to be the half power (-3dB) or BANDPASS FILTER - A type of frequency discrimination network designed to pass a band or illustrates a typical bandpass filter, and much higher rejection to the adjacent undesired range of frequencies and produce attenuation to all incorporating a bandpass region of (F\<sub\>1\</sub\>)-(F\<sub\>1\</sub\>), offering no rejection (0 dB) to desired signal (F\<sub\>m\</sub\>) half voltage points (-6dB). figure

[Figure, page 549]

BANDWIDTH - An expression used to define the actual operational frequency range of a receiver when it is tuned is reduced to some fraction of its maximum response (such as 3 dB, 6 dB, or some other specified level). The frequencies to a certain frequency. For a radar receiver, it is the difference between the two frequencies at which the receiver response between which "satisfactory" performance is achieved. Two equations are used:

Narrowband by % $$ (\frac{F_u - F_l}{F_c})(100) $$ ; Broadband by ratio $\frac{F_u}{F_l}$  
Where $F_u = Upper$ ; $F_l = lower$ ; $F_c = center = (F_u + F_l)/2$

See also Receiver Bandwidth and Spectrum Width.

BARRAGE NOISE JAMMING - Noise jamming spread in frequency to deny the use of multiple radar frequencies to effectively deny range information. Although this is attractive because it enables one jammer to simultaneously jam several radars of different frequencies, it does have the inherent problem that the wider the jamming spread, the less jamming power available per radar, i.e. the watts per MHz bandwidth is low.

BATTERY, MISSILE - A missile battery consists of a missile launcher and its associated missile fire control systems (such as a MK 11 MOD 0 Missile Launcher and two MK 74 MOD 0 Missile Fire Control Systems).

BEACON - A system wherein a transponder in a missile receives coded signals from a shipboard radar guidance tion. The missile beacon transmitter and shipboard radar beacon receiver are tuned to a frequency different from that of transmitter and transmits reply signals to a shipboard radar beacon receiver to enable a computer to determine missile posithe guidance transmitter.

BEAM - See Lobe, antenna. The beam is to the side of an aircraft or ship.

BEAM, CAPTURE - See Capture Beam.

BEAM.TO-BEAM CORRELATION (BBC) - BBC is used by frequency scan radars to reject pulse jamming and jamming at a swept frequency. Correlation is made from two adjacent beams (pulses). The receiver rejects those targets (signals) that do not occur at the same place in two adjacent beams.

BEAMWIDTH - See Antenna Beamwidth.

BEAT FREQUENCY OSCILLATOR (BFO) - Any oscillator whose output is intended to be mixed with another signal to produce a sum or difference beat frequency. Used particularly in reception of CW transmissions.

BINGO - The fuel state at which an aircraft must leave the area in order to return and land safely. Also used when chaff/flares reach a preset low quantity and automatic dispensing is inhibited.

BIPOLAR VIDEO - Unrectified (pre-detection) IF (both positive and negative portions of the RF envelope) signals that arise from the type of detection and console display employed in pulse Doppler and MTI receivers.

BISTATIC RADAR - A radar using antennas at different locations for transmission and reception.

BLANKING - The process of making a channel, or device non-effective for a certain interval. Used for retrace sweeps on CRTs or to mask unwanted signals such as blanking ones own radar from the onboard RWR.

### BOGEY - Unknown air target

BURN-THROUGH RANGE - The ability of a radar to see through jamming. Usually, described as the point when the radar's target return is a specified amount stronger than the jamming signal. (typical values are 6dB manual and 20 dB automatic). See Section 4-8.

BUTT LINE - Line used for reference in measurement of left/right location. One of several aircraft references. See also fuselage station and water line.

capture transmitters of beam rider (command guided) missile systems to facilitate gaining initial control of a missile immediately after launch. Upon capture, the system then centers the missile in the narrow guidance beam. The figure illustrates a launched missile at point of capture.

[Figure, page 552]

CAPTURE TRANSMITTER - A transmitter employing a wide beam antenna to gain initial control of in-flight missile for the purpose of centering the missile in the guidance transmitter antenna beam. See also Capture Beam.

CARRIER FREQUENCY - The basic radio frequency of the wave upon which modulations are impressed. Also called "Carrier" or f\<sub\>c\</sub\>. See figure at right.

\<u\>CATCH-22\</u\> - A lose-lose situation, from the book of the same name.

Surface used as a resonant circuit at microwave frequencies. Cavity space geometry determines the resonant frequency. A storage area for oscillating electromagnetic energy.

CENTER FREQUENCY - The tuned or operating frequency. Also referred to as center operating frequency. In frequency diversity systems, the midband frequency of the operating range. See also Carrier Frequency.

to mask or screen other "targets". The radar reflections off the chaff may cause a tracking radar to break lock on the CHAFF - Ribbon-like pieces of metallic materials or metallized plastic which are dispensed by aircraft or ships target. The foil materials are generally cut into small pieces for which the size is dependent upon the radar interrogation frequency (approximately 1/2 wave length of the victim radar frequency). Being this length, chaff acts as a resonant dipole and reflects much of the energy back to the radar. Also see rainbow, rope, stream chaff, and window.

CHANNEL - A frequency or band of frequencies. In guided missile systems, an assigned center frequency and a fixed bandwidth around it. Designates operating frequency of track radars and frequency/code assignments of X-band CW illuminators.

[Figure, page 553]

CHIRP - A pulse compression technique which uses frequency modulation (usually linear) on pulse transmission.

### CHIRP RADAR - See PC.

CIRCULARLY POLARIZED JAMMING - The techniques of radiating jamming energy in both planes of polarization simultaneously. With this method, there is a loss of 3 dB of effective power in either linear plane, and substantial loss if the opposite sense of circular polarization is used (i.e. left vs right). See section 3-2.

CLUTTER, RADAR - Undesired radar returns or echoes resulting from man-made or natural objects including chaff, sea, ground, and rain, which interfere with normal radar system observations. The figure illustrates a target being masked by ground clutter

[Figure, page 554]

CO-CHANNEL - This term is used to indicate that two (or more) equipments are operating on the same

COHERENT - Two signals that have a set (usually fixed) phase relationship.

COINCIDENCE DETECTOR - This radar video process requires more than one hit in a range cell before a target is displayed. This prevents video interference from pulses coming from another radar, because such interference is unlikely to occur twice in the same range cell.

COLLIMATION - The procedure of aligning fire control radar system antenna axes with optical line of sight, thereby ensuring that the radars will provide for correct target illumination and guidance beam positioning.

COMMAND CODE - Modulations superimposed upon transmitter carrier signals to provide electronic instructions to an airborne guided missile or pilotless aircraft. The receiver of the remotely guided vehicle is preset to accept only a selected transmitter code to eliminate the possibility of the vehicle responding to commands of extraneous signals. Missile command codes include instructions such as arm, warhead detonate, and self destruct.

COMMAND GUIDANCE - A guidance system wherein intelligence transmitted to the missile from an outside source causes the missile to traverse a directed flight path.

CONICAL SCAN - See Antenna, Nutating.

CONTINUOUS WAVE and CONTINUOUS WAVE ILLUMINATOR - See CW and CWI.

COOPERATIVE COUNTERMEASURES - (CO-OP) Generic term for jamming the same threat radar from two or more separate platforms that are in the same radar resolution cell.

COUPLING FACTOR - A multiplying factor, expressed in dB, used to express the change in EM energy intensity by the distance between the antennas. The factor will usually be a negative dB figure (a reduction in intensity) because from a radar transmitter to a receiver. The factor includes the antenna gains and the loss (basic transmission loss) caused basic transmission loss is always a large negative value. The antenna gains may be positive (pointed toward each other) or negative (no main beam interactions).

CROSS MODULATION - Intermodulation caused by modulation of the carrier by an undesired signal wave.

is transmitted to give erroneous angle data to the radar. The component of the jamming signal with the same polarization CROSS POLARIZATION - or "Cross Pole", is a monopulse jamming technique where a cross-polarized signal as the radar must be very small.

CW (CONTINUOUS WAVE) - In radar and EW systems this term means that the transmitter is on constantly; has the ability to distinguish moving targets against a stationary background while conserving spectrum bandwidth compared i.e., not pulsed (100% duty cycle). These systems may frequency or phase modulate the transmitter output. A CW radar to pulsed radar requirements. A CW radar extracts accurate target range-rate data but cannot determine target range.

CWI (CONTINUOUS WAVE ILLUMINATOR) - A surface or aircraft-based CW transmitter employed in semiactive homing missile systems where the transmitter illuminates the target and the missile senses the reflected energy. The transmitter also provides a reference signal to the missile rear receiver to allow determination of range-rate data and target identification. CW transmitter emissions are sometimes coded corresponding to the associated missile receiver codes to reduce the possibility of the "missile accepting commands of extraneous signals.

\<u\>DECIBEL (dB)\</u\> - A dimensionless unit for expressing the ratio of two values of power, current, or voltage. The Normally, used for expressing transmission gains, losses, levels, and similar quantities. See section 2-4. $dB = 10 \log P_2/P_1 = 20 \log V_2/V_1 = 20 \log I_2/I_1$ number of decibels being equal to:

\<u\>DECEPTION\</u\> - The deliberate radiation, reradiation, alteration, absorption or reflection of electromagnetic energy in a manner intended to mislead the enemy interpretation or use of information received by his electronic systems.

\<u\>dB\</u\> - See Decibel, or Decibel section 2-4.

dBc - Decibels referenced to the carrier signal.

dBi - Decibels referenced to an isotropic radiator. (dBLi indicating linear isotropic radiator is sometimes used).

dBm - Decibels relative to 1 mW. dBm is calculated by using the ratio of some power (expressed in mW) to 1 mW. For example, 1 mW is 0 dBm and 10 mW is +10 dBm.

dBsm - Decibel referenced to one square meter.

$\frac{dBv}{dB\mu v}$ - Decibels referenced to one volt or microvolt, i.e. 0 dBv is 1 volt or 120 dB $\mu v$ .

dBW / dBμW - Decibels referenced to 1 watt or one microwatt, i.e. 0 dBW is 1 watt or 30 dBm or 60 dBμW.

\<u\>DEMODULATOR\</u\> - A device employed to separate the modulation signal from its associated carrier, also called Second Detector. See also Detection.

\<u\>DESIGNATION\</u\> - The assignment of a fire control radar to a specific target by supplying target coordinate data to the radar system.

\<u\>DETECTION\</u\> - Usually refers to the technique of recovering the amplitude modulation signal (envelope) superimposed on a carrier. See figure at right.

[Figure, page 557]

DICKE FIX - This type of radar processing occurs in the IF amplifier. A limiter follows a wideband amplifier, short (interference). The "DICKE FIX" is a technique that is specifically designed to protect the receiver from ringing and then the signal goes to a matched filter amplifier. This discriminates against pulses that are too long (clutter) or too caused by noise, fast-sweep, or narrow pulse jamming. The basic configuration consists of a broadband limiting IF amplifier, followed by an IF amplifier of optimum bandwidth. The limit level is preset at approximately the peak amplitude of receiver noise, the bandwidth may vary from 10 to 20 MHz, depending on the jamming environment. This device dB, without appreciable loss in sensitivity. However, strong CW jamming will seriously degrade the performance of the provides excellent discrimination against fast sweep jamming (10-500 MHz), usually something on the order of 20 to 40 DICKE FIX because the CW signal captures the radar signal in the limiter.

DIELECTRICALLY STABILIZED OSCILLATOR - The DSO uses a dielectric resonator as the frequency determining element. When the dielectric material is properly selected and used, the variations in dielectric constant vs temperature and the dimensions of the resonant structure vs temperature tend to cancel out, providing relatively good frequency vs temperature stability. The DSO offers frequency accuracy and stability, low power consumption and high reliability. Some of the commonly used materials are barium, zirconium, or tin tinates. The composition of these materials may be controlled to achieve any frequency variation with temperature with close tolerances.

DIODE - An electronic device which restricts current flow chiefly to one direction. See also Gunn diode, IMPATT diode, PIN diode, point contact diode, Schottky barrier diode, step recovery diode, tunnel diode, varactor diode.

the isolated state. While both types of switches can provide high isolation and short transition times, the reflective switch DIODE SWITCH - PIN-diode switches provide state-of-the-art switching in most present-day microwave receivers. These switches are either reflective or nonreflective in that the former reflect incident power back to the source when in offers multioctave bandwidth in the all shunt diode configuration, while the non-reflective switch offers an octave bandwidth.

DIPLEX - The simultaneous transmission or reception of two signals using a common feature such as a single antenna or carrier. Typically, two transmitters operate alternately at approximately the same RF and using a common antenna. See section 6-7 for a discussion of diplexers.

DIRECTIONAL COUPLER - A 4-port transmission coupling device used to sample the power traveling in one direction through the main line of the device. There is considerable isolation (typically 20 dB) to signals traveling in the reverse direction. Because they are reciprocal, the directional coupler can also be used to directively combine signals with good reverse isolation. The directional coupler is implemented in waveguide and coaxial configurations. See section 6-4.

DIRECTIVITY - For antennas, directivity is the maximum value of gain in a particular direction. (Isotropic point source has directivity = 1). For directional couplers, directivity is a measure (in dB) of how good the directional coupling is and is equal to the isolation minus the coupling. See section 6-4.

DISH - A microwave reflector used as part of a radar antenna system. The surface is concave and is usually parabolic shaped. Also called a parabolic reflector, received from a target approaching the radar site to the transmitted reference signal. An apparent frequency decrease would be noted for targets departing the radar location. Differences can be calibrated to provide target range-rate data. increase that would be realized by comparing the signal DOPPLER EFFECT - The apparent change in frequency of an electromagnetic wave caused by a change in distance between the transmitter and the receiver during transmission/reception. The figure illustrates the Doppler

[Figure, page 559]

AVERAGE POWER

4-INTERPULSE PERIOD-

-PULSE WIDTH

POWER

### DRY RUN - A test run with aircraft/ship armament and/or EW switches off.

DUCTING - The increase in range that an electromagnetic wave will travel due to a temperature inversion of the atmosphere. The temperature inversion forms a channel or waveguide (duct) for the waves to travel in, and they can be trapped, not attenuating as would be expected from the radar equation.

radiating into free space. Dummy loads are commonly used during EMCON conditions or when troubleshooting a DUMMY LOAD (Radio Transmission) - A dissipative but essentially nonradiating substitute device having impedance characteristics simulating those of the antenna. This allows power to be applied to the radar transmitter without transmitter at a workbench away from it's normal environment.

\<u\>DUPLEXER\</u\> - A switching device used in radar to permit alternate use of the same antenna for both transmitting

DUTY CYCLE - The ratio of average power to peak power, or See section 2-5.

ratio of pulse length to interpulse period for pulsed transmitter systems. Interpulse period is equal to the reciprocal of the pulse repetition rate.

The duty cycle of a radar having a pulse length of 0.3 µsec and a PRF of 2000 pulses/sec is computed as follows:

Interpulse Period, $T = PRI = 1/PRF = 500 \mu sec$

[Figure, page 560]

[Figure, page 560]

Duty Cycle = $$ \frac{\text{Pulse length}}{\text{Interpulse Period}} $$ = $\frac{0.3 \, \text{usec}}{500 \, \mu\text{sec}}$ = 0.0006 (or 0.06%) or Duty Cycle in dB = 10log(Duty cycle) = -32.2 dB

An output tube providing an average power of only 90 watts for such a system would, therefore, provide a peak power of:

Peak Power = $$ \frac{\text{Average Power}}{\text{Duty Cycle}} $$ = 90/6 x 10 <sup>4</sup> = 150,000 W or 52 dBW or 82 dBm

EFFECTIVE RADIATED POWER (ERP) - Input power to the antenna in watts times the gain ratio of the antenna. When expressed in dB, ERP is the transmitter power (P\<sub\>T\</sub\>), in dBM (or dBW) plus the antenna gain (G\<sub\>T\</sub\>) in dB. The term EIRP is used sometimes and reiterates that the gain is relative to an isotropic radiator.

EGRESS - Exit the target area.

ELECTROMAGNETIC COUPLING - The transfer of electromagnetic energy from one circuit or system to another circuit or system. An undesired transfer is termed EMI (electromagnetic interference).

perform their intended function without experiencing degradation from, or causing degradation to other electrical/electronic systems. More simply stated, EMC is that condition which exists in the absence of EMI. See also Intersystem and EMC (ELECTROMAGNETIC COMPATIBILITY) - That condition in which electrical/electronic systems can

EME (ELECTROMAGNETIC ENVIRONMENT) - The total electromagnetic energy in the RF spectrum that exists at any given location.

EMI (ELECTROMAGNETIC INTERFERENCE) - Any induced, radiated, or conducted electrical emission, disturbance, or transient that causes undesirable responses, degradation in performance, or malfunctions of any electrical or electronic equipment, device, or system. Also synonymously referred to as RFI (Radio Frequency Interference).

EMI MODEL - Usually a set of equations or logical concepts designed to illustrate the interactions, the detailed parameters considerations, and mathematical procedures necessary for proper analysis of a given EMI situation.

EMITTER - Any device or apparatus which emits electromagnetic energy.

EMP (ELECTROMAGNETIC PULSE) - The generation and radiation of a very narrow and very high-amplitude pulse of electromagnetic noise. It is associated with the high level pulse as a result of a nuclear detonation and with intentionally generated narrow, high-amplitude pulse for ECM applications. In the case of nuclear detonations, EMP consists of a continuous spectrum with most of its energy distributed through the low frequency band of 3 KHz to 1 MHz.

ERROR SIGNAL - In servomechanisms, the signal applied to the control circuit that indicates the degree of misalignment between the controlling and the controlled members. In tracking radar systems, a voltage dependent upon the signal received from a target whose polarity and magnitude depend on the angle between the target and the center axis of the scanning beam.

### FAST TIME CONSTANT - See FTC.

FEET DRY / WET - Aircraft has crossed from water to shore / aircraft has crossed from shore to water.

[Figure, page 562]

FERRET - An aircraft, ship, or vehicle especially equipped for the detection, location, recording, and analyzing of electromagnetic radiations.

FIELD STRENGTH - The magnitude of a magnetic or electric field at any point, usually expressed in terms of ampere turns per meter or volts per meter. Sometimes called field intensity and is expressed in volts/meter or $dB\mu v/meter$ . Above 100 MHz, power density terminology is used more often. See section 4-1.

### FIRST HARMONIC - The fundamental (original) frequency.

FREQUENCY AGILITY - A radar's ability to change frequency within its operating band, usually on a pulse-topulse basis. This is an ECCM technique employed to avoid spot jamming and to force the jammer to go into a less

FREQUENCY AGILITY RADAR - A radar that automatically or semiautomatically tunes through a discrete set of operating frequencies in its normal mode of operation.

FREQUENCY DIVERSITY RADAR - A radar system technique, employed primarily as an antijamming feature, where the transmitter output frequency varies randomly from pulse to pulse over a wide frequency range.

band of frequencies over which the device may be considered useful with various circuit and operating conditions; (3) of a transmission system, the frequency band in which the system is able to transmit power without attenuating or distorting FREQUENCY RANGE - (1) A specifically designated portion of the frequency spectrum; (2) of a device, the it more than a specified amount.

FREQUENCY SHIFT KEYING (FSK) - A form of FM where the carrier is shifted between two frequencies in accordance with a predetermined code. In multiple FSK, the carrier is shifted to more than two frequencies. FSK is used principally with teletype communications.

"FRUIT" - In a radar beacon system, there is a type of interference called "FRUIT", caused by beacon replies to interrogation asynchronous with the observer's interrogator. The largest amount of this interference is received through the sidelobes of the interrogating antenna, but it can become dense enough to cause false target indications.

FTC (FAST TIME CONSTANT) - An antijam feature employed in radar systems where receiver circuits may be selected to provide a short time constant to emphasize signals of short duration to produce discrimination against the low frequency components of clutter.

FUNDAMENTAL FREQUENCY - Used synonymously for tuned frequency, carrier frequency, center frequency, output frequency, or operating frequency.

FUSELAGE STATION or just STATION - A reference point (usually the nose of an aircraft) used to measure or identify fore and aft locations. One of several aircraft location designations - also see butt line and water line.

GaAs FET AMPLIFIER - Because of their low noise, field-effect transistors are often used as the input stage of wideband amplifiers. Their high input resistance makes this device particularly useful in a variety of applications. Since the FET does not employ minority current carriers, carrier storage effects are eliminated giving the device faster operating characteristics and improved radiation resistant qualities.

GAIN: - For antennas, the value of power gain in a given direction relative to an isotropic point source radiating equally in all directions. Frequently expressed in dB (gain of an isotropic source = 0 dB). The formula for calculating $G = \frac{4\pi P(\theta, \phi)}{D}$ ; where $P_{in} = Power$ into lossless antenna radiating uniformly in all directions $P(\theta, \phi) = Radiation$ intensity in given direction (1) If radiation efficiency is unity, then gain = directivity i.e. if directivity = 2, then gain = 3 dB, etc. Note:

\(2\) interference losses within an array also affect gain (3) See section 3-1 for further details

For amplifiers, gain is the ratio of the output power to input power (usually in dB).

GATE (RANGE) - A signal used to select radar echoes corresponding to a very short range increment. Range is computed by moving the range gate or marker to the target echo; an arrangement which permits radar signals to be received in a small selected fraction of the time period between radar transmitter pulses.

GATING - (1) The process of selecting those portions of a wave which exist during one or more selected time intervals; (2) the application of a square waveform of desired duration and timing to perform electronic switching; (3) the application of receiver operating voltages to one or more stages only during that portion of a cycle of operation when reception is desired. See also Gate (Range).

GCI (GROUND-CONTROLLED INTERCEPT) - vectoring an interceptor aircraft to an airborne target by means of information relayed from a ground-based radar site which observes both the interceptor and the target.

GIGA - A prefix meaning 10° (times a billion). For example, gigahertz (GHz).

may have peak values corresponding to locations beyond the true target extent in the measured coordinate. 2. Electronic GLINT (In Radar) - 1. The random component of target location error caused by variations in the phase front of the target signal (as contrasted with Scintillation Error). Glint may affect angle, range of Doppler measurements, and countermeasures that uses the scintillating, or flashing effect of shuttered or rotating reflectors to degrade tracking or seeking functions of an enemy weapons system.

GUARDBAND - A frequency band to which no other emitters are assigned as a precaution against interference to equipments susceptible to EMI in that band.

GUIDANCE, BEAM RIDER - A missile guidance technique which is dependent on the missile's ability to determine its positions with reference to the center of scan of the guidance radar beam and thus correct its trajectory on the basis of detected errors.

GUIDANCE CODE - A technique of modulating guidance transmitter carriers with coded pulses compatible with the receiver code of the missile assigned that system, thus reducing the possibility of the missile accepting erroneous commands of other transmissions.

GUIDANCE, COMMAND - A guidance system wherein intelligence transmitted to the missile from an outside source causes the missile to traverse a directed path in space.

GUIDANCE, HOMING, ACTIVE - A system of homing guidance wherein both the transmitter and receiver are carried within the missile.

10 - 1.22

GUIDANCE, HOMING, PASSIVE - A form of homing guidance, which is dependent on a missile's ability to detect energy emitted by the target. Frequently termed Home-On-Jam (HOJ).

GUIDANCE, HOMING, SEMIACTIVE - A system of homing guidance wherein the missile uses reflected signals from the target which has been illuminated by a source other than within the missile. See also CWI.

GUIDANCE, INERTIAL - A self-contained system independent of information obtained from outside the missile, usually using Newton's second law of motion.

GUNN DIODE - The Gunn diode is a transferred electron device which because of its negative resistance can be used in microwave oscillators or amplifiers. When the applied voltage exceeds a certain critical value, periodic fluctuations in current occur. The frequency of oscillation depends primarily upon the drift velocity of electrons through the effective length of the device. This frequency may be varied over a small range by means of mechanical tuning.

multiple of the fundamental frequency. For example, a component which is twice the fundamental frequency is called the HARMONIC - A sinusoidal component of a periodic wave or quantity having a frequency that is an integral second harmonic. (the fundamental is the first harmonic, which is frequently misunderstood).

HERTZ - The unit of frequency equal to one cycle per second.

HOME-ON-JAM (HOJ) - See Guidance, Homing, Passive.

HORN ANTENNA - A flared, open-ended section of waveguide used to radiate the energy from a waveguide into space. Also termed "horn" or "horn radiator." Usually linearly polarized, it will be vertically polarized when the feed probe is vertical, or horizontally polarized if the feed is horizontal. Circular polarization can be obtained by feeding a square horn at a 45° angle and phase shifting the vertical or horizontal excitation by 90°.

HYPERABRUPT VARACTOR OSCILLATOR . Due to a non-uniform concentration of N-type material (excess electrons) in the depletion region, this varactor produces a greater capacitance change in tuning voltage and a far more linear voltage-vs-frequency tuning curve. As a result, this device has an improved tuning linearity and low tuning voltage.

IF (INTERMEDIATE FREQUENCY) - The difference frequency resulting from mixing (beating) the received signal in a superheterodyne receiver with the signal from the local oscillator. The difference frequency product provides the advantages inherent to the processing (amplification, detection, filtering, and such) of low frequency signals. The receiver local oscillator may operate either below or above the receiver tuned frequency. A single receiver may incorporate multiple IF detection.

IF = $F_{LO}$ - $F_O$ . (for a local oscillator operating above the fundamental) where: F\<sub\>o\</sub\> = Received fundamental frequency

F\<sub\>LO\</sub\> = Local oscillator frequency

The simplified block diagram illustrates a typical mixing procedure employed in radar systems to obtain desired IF frequencies. The local oscillator is tuned above the fundamental frequency in this example. It should be noted that an undesired signal received at the receiver image frequency of 1170 MHz will also produce the desired

So MHz IF Desired received signal (1050 MHz) Local Oscillator (1110 MHz)

60 MHz IF frequency; this relationship provides the receiver image. See also Image Frequency.

[Figure, page 568]

by friendly forces automatically responds by emitting a unique characteristic series of pulses thereby distinguishing IFF (IDENTIFICATION FRIEND OR FOE) - A system using radar transmission to which equipment carried themselves from enemy forces. It is the "Mode IV" for the aircraft transponder. See also transponder.

which a given superheterodyne receiver is inherently susceptible, thereby rendering such a receiver extremely vulnerable to EMI at that frequency. The image frequency is located at the same frequency difference (Δf) to one side of the local oscillator as the tuned (desired) frequency is to the other side. An undesired signal received at the image frequency by a superhetrodyne receiver not having preselection would, therefore, mix (beat) with the oscillator, produce the proper receiver IF, and be processed in the same manner as a signal at the desired frequency. See also receiver selectivity.

[Figure, page 569]

effective by generating energy at both the normal operating and image frequency of the radar. Image jamming inverts the IMAGE JAMMING - Jamming at the image frequency of the radar receiver. Barrage jamming is made most phase of the response and is thereby useful as an angle deception technique. Not effective if the radar uses image rejection.

microwave frequencies. Because of this property, Impatt diodes are used in oscillators and amplifiers. Usually the IMPATT DIODE - The IMPATT (IMPact Avalanche and Transit Time) diode acts like a negative resistance at frequency range is in the millimeter wave region where other solid state devices cannot compete.

INGRESS - Go into the target area.

INSERTION LOSS - The loss incurred by inserting an element, device, or apparatus in an electrical/electronic circuit. Normally expressed in decibels determined as 10 log of the ratio of power measured at the point of insertion prior to inserting the device $(P_1)$ to the power measured after inserting the device $(P_2)$ . Insertion loss $(dB) = 10 \log P_1/P_2$ .

NTEGRATION EFFECT - Pulse radars usually obtain several echoes from a target. If these echoes are added to each other, they enhance the S/N ratio, making a weak target easier to detect. The noise and interference do not directly add from pulse to pulse, so the ratio of target strength to undesired signal strength improves making the target more detectable. Random noise increases by the square root of the number of integrations, whereas the signal totally correlates and increases directly by the number of integrations, therefore the S/N enhancement is equal to the square root of the number of integrations.

INTERFERENCE - See EMI.

INTERFERENCE PARAMETERS - Equipment and propagation characteristics necessary for the proper evaluation of a given EMI situation.

INTERFERENCE/SIGNAL RATIO = See I/S Ratio.

[Figure, page 570]

[Figure, page 570]

[Figure, page 570]

[Figure, page 570]

INTERFERENCE THRESHOLD - The level of interference normally expressed in terms of the I/S (interference/signal) ratio at which performance degradation in a system first occurs as a result of EMI.

INTERFEROMETER - When two widely spaced antennas are arrayed together, they form an interferometer. The radiation pattern consists of many lobes, each having a narrow beamwidth. This antenna can provide good spatial selectivity if the lobe-to-lobe ambiguity can be solved such as using amplitude comparison between the two elements.

transmitted through the element; or, the modulation of the components of a complex wave by each other, producing INTERMODULATION - The production, in a nonlinear element (such as a receiver mixer), of frequencies corresponding to the sums and differences of the fundamentals and harmonics of two or more frequencies which are frequencies equal to the sums and differences of integral multiples of the component frequencies of the complex wave.

INTERSYSTEM EMC - EMC between the external electromagnetic environment (EME) and an aircraft with it's installed systems. Generally, only system BIT must operate properly on the carrier deck while all system functions must operate properly in the operational EME.

INTRASYSTEM EMC - EMC between systems installed on an aircraft, exclusive of an external environment.

INVERSE CON SCAN - One method of confusing a radar operator or fire control radar system is to provide amplifier gain so the weak portion of the radar signal is amplified by the jammer, while the strong portion is not, so the weapons systems will fire at some bearing other than the true target bearing. The angle deception technique is used to erroneous target bearings. This is accomplished by first sensing the radar antenna scan rate and then modulating repeater break lock on CONSCAN radars.

INVERSE GAIN - Amplification, inverse modulation, and re-radiation of a radar's pulse train at the rotation rate of the radar scan. Deceives a conical scanning radar in angle.

ISOTROPIC ANTENNA - A hypothetical antenna which radiates or receives energy equally in all directions.

employed as a tool in prediction of electronic receiving system performance degradation for a wide range of interference to desired signal level that exists at a specified point in a receiving system. The ratio, normally expressed in dB, is I/S RATIO (INTERFERENCE-TO-SIGNAL RATIO) (ISR) - The ratio of electromagnetic interference level receiver input levels. Performance evaluations compare actual I/S ratios to minimum acceptable criteria.

JAFF - Expression for the combination of electronic and chaff jamming.

JAMMING - The deliberate radiation, reradiation, or reflection of electromagnetic energy with the object of impairing the use of electronic devices, equipment, or systems by an enemy.

JINK - An aircraft maneuver which sharply changes the instantaneous flight path but maintains the overall route of flight. More violent than a weave.

JITTERED PRF - An antijam feature of certain radar systems which varies the PRF consecutively, and randomly, from pulse to pulse to prevent enemy ECM equipment from locking on, and synchronizing with, the transmitted PRF. PRF is synonymous with pulse repetition rate (PRR).

KILO - A prefix meaning 10\<sup\>3\</sup\> (times one thousand). For example, kilohertz.

[Figure, page 572]

KLYSTRON AMPLIFIER - An electron beam device which achieves amplification by the conversion of periodic interaction of an RF signal in an input resonant cavity and are coupled out through an RF output cavity. Several variations velocity variations into conduction-current modulation in a field-free drift region. Velocity variations are launched by the including reflex and multicavity klystrons are used.

KLYSTRON, MULTICAVITY - An electron tube which employs velocity modulation to generate or amplify electromagnetic energy in the microwave region. Since velocity modulation employs transit time of the electron to aid in the bunching of electrons, transient time is not a deterrent to high frequency operations as is the case in conventional electron tubes. See also Velocity Modulation.

to serve as both input and output, which simplifies the tuning operation. This type of klystron is well adapted for use as KLYSTRON, REFLEX - A klystron which employs a reflector (repeller) electrode in place of a second resonant cavity to redirect the velocity-modulated electrons through the resonant cavity. The repeller causes one resonant circuit an oscillator because the frequency is easily controlled by varying the position of the repeller. See also Velocity Modulation.

\<u\>LEAKAGE\</u\> - Undesired radiation or conduction of RF energy through the shielding of an enclosed area or of an electronic device.

LENS. RADAR (MICROWAVE) - The purpose of any such lens is to refract (focus) the diverging beam from an RF feed into a parallel beam (transmitting) or vice versa (receiving). The polarization is feed dependent.

LIGHT AMPLIFICATION BY STIMULATED EMISSION OF RADIATION (LASER) - A process of generating coherent light. The process utilizes a natural molecular (and atomic) phenomenon whereby molecules absorb incident electromagnetic energy at specific frequencies, store this energy for short but usable periods, and then release the stored energy in the form of light at particular frequencies in an extremely narrow frequency-band.

LIMITING - A term to describe that an amplifier has reached its point of saturation or maximum output voltage swing. Deliberate limiting of the signal is used in FM demodulation so that AM will not also be demodulated.

### LITTORAL - Near a shore.

LOBE, ANTENNA - Various parts of the antenna's radiation pattern are referred to as lobes, which may be subclassified into major and minor lobes. The major lobe is the lobe of greatest gain and is also referred to as the main lobe or main beam. The minor lobes are further subclassified into side and back lobes as indicated in the figure to the right. The numbering of the side lobes are from the main lobe to the back lobe.

[Figure, page 574]

LOCAL OSCILLATOR FREQUENCY - An internally generated frequency in a superheterodyne receiver. This frequency differs from the receiver operating frequency by an amount equal to the IF of the receiver. The local oscillator frequency may be designed to be either above or below the incoming signal frequency.

\<u\>LOG VIDEO\</u\> - This receiver process, generally implemented in the IF, compresses the dynamic range of the signal so both weak and strong signals are displayed without changing the gain setting. Output voltage can be calibrated in volts/dB of input power.

\<u\>LONG PULSE MODE\</u\> - Many pulsed radars are capable of transmitting either long or short pulses of RF energy. When the long pulses of RF energy are selected manually (or sometimes automatically), the radar is said to be operating in the long pulse mode. In general, "long pulse mode" is used to obtain high average power for long-range search or tracking, and "short pulse mode" gives low average power for short-range, high-definition, tracking or search.

LOOSE DEUCE - General term for two aircraft working in mutual support of each other.

LORO (LOBE-ON-RECEIVE-ONLY) - A mode of operation generally consisting of transmitting on one nonscanning antenna system and receiving the reflected energy on another scanning system (The receiver could be TWS, Conical, or monopulse).

MACH NUMBER - The ratio of the velocity of a body to the speed of sound in the medium that is being considered. In the atmosphere, the speed of sound varies with temperature and atmospheric pressure, hence, so does mach

MAGNETIC ANOMALY DETECTOR - A means of detecting changes in the earth's magnetic field caused by the presence of metal in ships and submarines.

400 MHz. A magnetron has two concentric cylindrical electrodes. On a conventional magnetron, the inner one is the MAGNETRON - A magnetron is a thermionic vacuum tube which is constructed with a permanent magnet forming a part of the tube and which generates microwave power. These devices are commonly used as the power output stage of radar transmitters operating in the frequency range above 1000 MHz and are used less commonly down to about cathode and the outer one is the anode. The opposite is true for a coaxial magnetron.

a resonant system converts direct current power into ac power, usually at microwave frequencies. The magnetron has good MAGNETRON OSCILLATOR - A high-vacuum tube in which the interaction of an electronic space charge and efficiency, is capable of high power outputs, and is stable.

MATCHED FILTER - This describes the bandwidth of an IF amplifier that maximizes the signal-to-noise ratio in the receiver output. This bandwidth is a function of the pulsewidth of the signal.

MDS (MINIMUM DETECTABLE/DISCERNIBLE SIGNAL) - The receiver input power level that is just sufficient to produce a detectable/discernible signal in the receiver output. The detectable term is interchangeable with S\<sub\>min\</sub\> and the discernable term is interchangeable with MVS. See page 5-2.2.

MEACONING - A system receiving radio signals and rebroadcasting them (or just transmitting) on the same frequency to confuse navigation. The meaconing station attempts to cause aircraft to receive inaccurate range or bearing

MEATBALL - Visual light "ball" seen in Fresnel lens optical landing system (FLOLS) by pilot during carrier or Navy field landing. Used as a reference to determine if flight path is high or low.

MEGA - A prefix meaning 106 (times one million). For example megahertz (MHz)

MICROVOLT PER METER - A commonly used unit of field strength at a given point. The field strength is measured by locating a standard receiving antenna at that point, and the "microvolts per meter" value is then the ratio of the antenna voltage in microvolts to the effective antenna length in meters. Usually used below 100 MHz. Above 100 MHz, power density terminology is normally used.

MICROWAVE AMPLIFICATION BY STIMULATED EMISSION OF RADIATION (MASER) - A low-noise radio-frequency amplifier. The emission of energy stored in a molecular or atomic system by a microwave power supply is stimulated by the input signal,

MISS DISTANCE - Used variously in different contexts. The distance from the missile to the geometric center of the aircraft, or the closest point of approach (CPA) of the missile to any portion of the aircraft such as the aircraft nose or telemetry pod, etc.

MISSILE SYSTEMS FUNCTIONS - Examples of missile system functions are: "acquisition" (ability to lock-on a desired target); "tracking" of a target; "guidance" of a missile toward a target; "illumination" of a target so that a homing missile can home on the reflected RF illumination; and "command" signal transmission to a missile to cause it to arm, to detonate, to commence homing, or to destroy itself.

### MIXERS - See Balanced and Schottky Diode Mixers.

carrier wave of tracking and guidance transmitters by using a pulsed wave MODULATION - The process whereby some characteristic of one wave is varied in accordance with some characteristic of another wave. The of phase and frequency modulation) and amplitude modulation. In missile for modulating, and to frequency module the transmitted RF carrier wave basic types of modulation are angle modulation (including the special cases radars, it is common practice to amplitude modulate the transmitted RF of illuminator transmitters by using a sine wave.

[Figure, page 577]

MODULATION, AMPLITUDE - This type of modulation changes the amplitude of a carrier wave in responses to the amplitude of a modulating wave. This modulation is used in radar and EW only as a switch to turn on or turn off the carrier wave; i.e., pulse is a special form of amplitude modulation.

MODULATION, FREQUENCY - The frequency of the modulated carrier wave is varied in proportion to the amplitude of the modulating wave and therefore, the phase of the carrier varies with the integral of the modulating wave. See also Modulation.

MODULATION, PHASE - The phase of the modulated carrier is varied in proportion to the amplitude of the modulating wave. See also Modulation.

MONOPULSE - (See figure to right) A type of tracking radar that permits the extracting of tracking error information from each received pulse and offers a reduction in tracking errors as compared to a conical-scan system of similar power and size. Multiple (commonly four) receiving antennas or feeds are placed symmetrically about the center axis and operate simultaneously to receive each RF pulse reflected from the target. A comparison of the output signal amplitude or phase among the four antennas indicates the location of the target with respect to the radar beam center line. The output of the comparison circuit controls a servo system that reduces the tracking error to zero and thereby causes the antenna to track the target.

[Figure, page 578]

MOS (MINIMUM OPERATIONAL SENSITIVITY) - The minimum signal which can be detected and automatically digitally processed by a radar without human discrimination.

MTI (MOVING TARGET INDICATOR) - This radar signal process shows only targets that are in motion. Signals from stationary targets are subtracted out of the return signal by a memory circuit.

These paths are usually the main direct path, and at least one reflected path. The signals combine either constructively MULTIPATH - The process by which a transmitted signal arrives at the receiver by at least two different paths. or destructively depending upon phase, and the resultant signal may be either stronger or weaker than the value computed

MULTIPLEX - Simultaneous transmission of two or more signals on a common carrier wave. The three types of multiplex are called time division, frequency division, and phase division.

MULTIBAND RADAR - A type of radar which uses simultaneous operation on more than one frequency band through a common antenna. This technique allows for many sophisticated forms of video processing and requires any jammer to jam all channels at the same time in order to be effective.

MVS (MINIMUM VISIBLE SIGNAL) - The minimum input pulse signal power level which permits visibility of the output pulse, such as on a radar A-scope display. This level is determined by initially setting the input level above the visible detection threshold, and then slowly decreasing the amplitude.

ratio at the input, S\<sub\>i\</sub\> / N\<sub\>i\</sub\>, divided by the signal-to-noise ratio at the output, S\<sub\>o\</sub\> / N\<sub\>o\</sub\>. It essentially expresses the ratio of NOISE FIGURE, RECEIVER - A figure of merit (NF or F) of a system given by the ratio of the signal-to-noise output noise power of a given receiver to that of a theoretically perfect receiver which adds no noise.

Noise Figure = $$ \frac{S_i/N_i}{S_o/N_o} = \frac{N_o}{G N_i} $$

Where $S_0 = GS_1$ and G is the gain of the system.

Noise figure is usually expressed in dB and given for an impedance matched condition. Impedance mismatch will increase the noise figure by the amount of mismatch loss. NF is usually given at room temperature; 17°C or 290°K. See section 5-2.

[Figure, page 580]

NOISE JAMMING - A continuous random signal radiated with the objective of concealing the aircraft echo from the enemy radar. In order for it to be effective, it must have an average amplitude at least as great as the average amplitude of the radar echo. There are three major categories of noise jamming which are grouped by how jamming power is concentrated: Spot, barrage, and swept jamming. (See individual definitions)

NONCOHERENT - Two signals that have no set phase relationship.

NOTCH - The portion of the radar velocity display where a target disappears due to being notched out by the zero doppler filter. If not filtered (notched), ground clutter would also appear on the display. A notch filter is a narrow bandreject filter. A "notch maneuver" is used to place a tracking radar on the beam of the aircraft so it will be excluded.

[Figure, page 580]

COMPOSITE PATTERN OF MAIN PLUS ANCILLARY ANTENNA (NULL PILL)

PATTERN OF ANCILLARY ANTENNA

PATTERN OF MAIN ANTENNA (PRE-NULL FILL)

1 2 2

NULL, ANTENNA PATTERN - The directions of minimum transmission (or reception) of a directional antenna. See also Lobe, Antenna.

NULL FILL - The nulls in an antenna pattern may be reduced (filled) by using a second ancillary (spoiler) antenna whose pattern is such that it fills in the nulls of the main antenna pattern.

NUTATION - As applied to current missile system radars, this term refers to the mechanical motion of an antenna feed to produce a conical scan (fixed polarization)

by the main beam of a tracking antenna, thus providing a means of developing tracking error signals. See also Antenna, Nutating. By analogy, "Nutation" also is used to denote the electrical switching of the quadrants of a seeker antenna. See also Interferometer. The effect is similar to that of a conical scan.

NUTATOR - A motor-driven rotating antenna feed used to produce a conical scan for a tracking radar. See also Antenna, Nutating. Also, the electrical circuits necessary to effect nonmechanical conical scans. See also Nutation.

missile systems on a ship or between missile systems in a formation of ships under operational conditions. These limitations consist of such things as limited frequency bands or channels in which the radars may be tuned, limited sectors of space into which radar beams may be pointed, limits on minimum spacing between ships, limits on what codes may be OPERATIONAL CONSTRAINTS - Limitations on operating procedures in order to prevent interference between used by radars and missiles on each ship, and limits on minimum interval between firing of certain missiles.

OSCILLATORS - Devices which generate a frequency. See also Backward Wave, Dielectrically Stabilized Oscillator, Hyperabrupt Varactor Oscillator, Magnetron Oscillator, Varactor Tuned Oscillator, and YIG tuned oscillator.

OSCILLATOR, LOCAL - See Local Oscillator Frequency.

PALMER SCAN - Conical scan superimposed on another type of scan pattern - usually a spiral pattern.

sion. In the present case, some examples of parameters; would be: radar frequency, limited by the tuning range of the radar; missile range, limited by the maximum operating range of the missile; or a missile code, limited by the number of PARAMETER - A quantity which may have various values, each fixed within the limits of a stated case or discuscodes available and by the codes that the ship radars are set up to operate on.

PASSIVE ANGLE TRACKING - Tracking of a target using radiation from the target (such as jamming), with no radiation from the radar itself. Only angular tracking is possible under these conditions since no measurement of time of travel of radiation to the target is possible, as is required to obtain target range.

PC (PULSE COMPRESSION) - The process used in search and tracking pulse radars whereby the transmitted receiver to compress it to a fraction of the duration of the transmitted pulse to obtain high definition and signal strength The returned signal is then passed through a frequency-dependent delay line. The leading edge of the pulse is therefore pulse is long, so as to obtain high average transmitter output power, and the reflected pulse is processed in the radar enhancement. Pulse compression may be accomplished by sweeping the transmitted frequency (carrier) during the pulse. delayed so that the trailing edge catches up to the leading edge to produce effectively a shorter received pulse than that transmitted. Pulse compression radars are also referred to as CHIRP radars. Other more sophisticated pulse compression techniques are also possible and are becoming more popular.

10-1 38

PENCIL BEAM - A narrow circular radar beam from a highly directional antenna (such as a parabolic reflector).

relationship. The direction of the beam can be changed as rapidly as the phase relationships (usually less than 20 microseconds). Thus, the antenna typically remains stationary while the beam is electronically scanned. The use of many antenna elements allows for very rapid and high directivity of the beam(s) with a large peak and/or average power. There is also a potential for greater reliability over a conventional radar since the array will fail gracefully, one element at a time. PHASED ARRAY RADAR - Radar using many antenna elements which are combined in a controlled phase

PIN DIODE - A diode with a large intrinsic (I) region sandwiched between the P- and N- doped semiconducting The most important property of the PIN diode is the fact that it appears as an almost pure resistance at RF. The value of this resistance can be varied over a range of approximately one-10,000 ohms by direct or low frequency current control. When the control current is varied continuously, the PIN diode is useful for attenuating, leveling and amplitude modulation of an RF signal. When the control current is switched on and off or in discrete steps, the device is useful in switching, pulse modulating, and phase shifting an RF signal.

frequencies. Consisting of a spring-loaded metal contact on a semiconducting surface, this diode can be considered an early POINT CONTACT DIODE - This was one of the earliest semiconductor device to be used at microwave version of the Schottky barrier diode. Generally used as a detector or mixer, the device is somewhat fragile and limited

POLARIZATION - The direction of the electric field (E-field) vector of an electromagnetic (EM) wave. See section 3-2. The most general case is elliptical polarization with all others being special cases. The E-field of an EM wave radiating from a vertically mounted dipole antenna will be vertical and the wave is said to be vertically polarized. In like manner, a horizontally mounted dipole will produce a horizontal electric field and is horizontally polarized. Equal vertical and horizontal E-field components produce circular polarization.

### PORT - The left side of a ship or aircraft when facing the bow (forward)

POWER (AVERAGE) FOR PULSED RADARS - Average power for a pulse radar is the average power transmitted between the start of one pulse and the start of the next pulse (because the time between pulses is many times greater than the pulse duration time, the average power will be a small fraction of peak power).

For this example: Peak Power = 1 MW, Pulse Time (t) = 0.5 micro-second, and Interval Between Pulses (T) = 1000 microseconds (1000 pps).

Peak Power = Pwr during pulse time (t) = 1 MW = 106 Watts = 90 dBm.

$= 10^6 \text{ x } 0.5/1000 = 0.5 \text{ x } 10^3 = 0.5 \text{ kilowatt} = 57 \text{ dBm or } 27 \text{ dBW}$ Avg Power = Average Power During Time (T) = 10° x t/T t = pulse width T = pulse interval = 1/PRF

[Figure, page 584]

POWER OUTPUT - Power output of a transmitter or transmitting antenna is commonly expressed in dBW or dBm. One megawatt would be expressed as 60 dBW or 90 dBm:

10 log (1 megawatt / 1 milliwatt) $= 10 \log (10^6/10^6)$ 10 log (1 megawatt / 1 watt)

$= 10 \log (10^6/10^3)$ $= 10 \times 9 = 90 \text{ dBm}$

POWER (PEAK) FOR PULSED RADARS - Peak power for a pulsed radar is the power radiated during the actual pulse transmission (with zero power transmitted between pulses).

POWER FOR CW RADARS - Since the power output of CW transmitters (such as illuminator transmitters) usually have a duty cycle of one (100%), the peak and average power are the same.

POWER DENSITY - The density of power in space expressed in Watts/meter\<sup\>2\</sup\>, dBW/m\<sup\>2\</sup\>, etc. Generally used in measurements above 100 MHz. At lower frequencies, field intensity measurements are taken. See section 4-1.

PPI-SCOPE - A radar display yielding range and azimuth (bearing) information via an intensity modulated display and a circular sweep of a radial line. The radar is located at the center of the display.

\<u\>PRESELECTOR\</u\> - A device placed ahead of the mixer in a receiver, which has bandpass characteristics such that the desired (tuned) RF signal, the target return, is allowed to pass, and other undesired signals (including the image frequency) are attenuated.

atmosphere in getting from a transmitting antenna to a receiving antenna, or the path through the waveguides and other as the propagation path (such as the path through the by the wave in getting from one point to another is known of waves through or along a medium. The path traveled PROPAGATION - In electrical practice, the travel

Pressiscion \* Misser \* Amplifier of the forecample of the forecamp

PULSE COMPRESSION - See PC.

microwave devices in getting from an antenna to a receiver).

It transmits pulses (instead of CW) which permits accurate range measurement. This is an inherent advantage of pulsed radars. Also, it detects the Doppler frequency shift produced by target range rate which enables it to discriminate between targets of only slightly different range rate and also enables it to greatly reduce clutter from stationary targets. See also PULSED DOPPLER (PD) - A type of radar that combines the features of pulsed radars and CW Doppler radars.

### PULSE LENGTH - Same meaning as Pulsewidth.

PULSE MODULATION - A special case of amplitude modulation wherein the carrier wave is varied at a pulsed The result is a short, powerful burst of electromagnetic radiation which can be used for measuring the distance from a rate. Pulse Modulation - The modulation of a carrier by a series of pulses generally for the purpose of transmitting data. radar set to a target.

PULSE REPETITION FREQUENCY (PRF) - The rate of occurrence of a series of pulses, such as 100 pulses per second. It is equal to the reciprocal of the pulse spacing (T) or PRT. (PRF = 1/T = 1/PRI). Sometimes the term pulse repetition rate (PRR) is used.

PULSE REPETITION FREQUENCY (PRF) STAGGER - The technique of switching PRF (or PRI) to different values on a pulse-to-pulse basis such that the various intervals follow a regular pattern. This is useful in compensating for blind speeds in pulsed MTI radars. Interpulse intervals which differ but follow a regular pattern.

PULSE REPETITION INTERVAL (PRI) or TIME (PRT) - Time between the beginning of one pulse and the beginning of the next.

[Figure, page 586]

PULSE SPACING - The interval of time between the leading edge of one pulse and the leading edge of the next pulse in a train of regularly recurring pulses. See also Pulse Repetition Frequency. Also called "the interpulse period."

specified to be measured at any level. See page 6-10.1 for measurement techniques. power or 70% voltage level) of the pulse, but may be PULSEWIDTH - The interval of time between the leading edge of a pulse and the trailing edge of a pulse radar). Usually measured at the 3 dB midpoint (50-percent (measured in microseconds for the short pulses used in

PULSE LEADING EDGE SOWNIDTH TRAILING EDGE SOWNIDTH TRAILING EDGE

QUANTIZE - The process of restricting a variable to a number of discrete values. For example, to limit varying antenna gains to three levels.

RADAR - Radio detection and ranging.

RADAR CROSS SECTION - A measure of the radar reflection characteristics of a target. It is equal to the cross section is the area of the cross section of the sphere that would reflect the same energy back to the radar if the power reflected back to the radar divided by power density of the wave striking the target. For most targets, the radar sphere were substituted. RCS of sphere is independent of frequency if operating in the far field region. See section 4-11,

RADAR RANGE EQUATION - The radar range equation is a basic relationship which permits the calculation of received echo signal strength, if certain parameters of the radar transmitter, antenna, propagation path, and target are as the basic two-way radar equation (see sections 4-4 through 4-6) (freespace)

$$ P_r = \frac{P_t G_t G_r \lambda^2 \sigma}{(4\pi)^3 R^4} \quad \text{(free)} $$

Transmitted signal level (power) Peak power at receiver input

Gain of transmitting antenna (dimensionless ratio) Gain of receiving antenna (dimensionless ratio)

ŭ

Ħ

Wavelength of signal (length) = c/f

Range of target to radar (distance) Radar cross section of target

In practical use, the radar range equation is often written in logarithmic form, all terms expressed in decibels, so that the results can be found by simple processes of addition and subtraction. Using the above equation and $\lambda = c/f$

10 $\log P_r = 10 \log P_t + 10 \log G_t + 10 \log G_r + 10 \log \sigma - 40 \log R - 20 \log f + 20 \log c - 30 \log 4\pi$ where: $f = Signal frequency (cycles {dimensionless}/time) c = Speed of light (length/time)$

$10 \log P_r = 10 \log P_t + 10 \log G_t + 10 \log G_r + G_o - 2\alpha_1$

where $\alpha_1$ and G, are factors containing the constants and conversion factors to keep the equations in consistent units. Refer to sections 4-4 through 4-6

RADAR TRIGGER KILL - see Trigger Kill, Radar

### RADIATION PATTERN - See Antenna Pattern.

RADIO FREQUENCY - See RF.

### RADIO FREQUENCY INTERFERENCE - See RFI.

RAIL KEEPING - Ability of countermeasures to keep the missile on the launch rail, i.e., prevent launch.

RAINBOW - A technique which applies pulse-to-pulse frequency changing to identifying and discriminating against decoys and chaff.

RANGE CELL - In a radar, a range cell is the smallest range increment the radar is capable of detecting. If a radar has a range resolution of 50 yards and a total range of 30 nautical miles (60,000 yds), there are: 60000/50 = 1,200

RANGE GATE - A gate voltage used to select radar echoes from a very short range interval.

RANGE GATE PULL OFF (RGPO) - Deception technique used against pulse tracking radars using range gates. Jammer initially repeats the skin echo with minimum time delay at a high power to capture the AGC circuitry. The delay is progressively increased, forcing the tracking gates to be pulled away ("walked off") from the target echo. Frequency memory loops (FML's), or transponders provide the variable delay.

RANGE RATE - The rate at which a radar target is changing its range with respect to the radar (in feet per second for example). Note that this rate is not the same as target velocity unless the target is moving straight toward or straight away from the radar.

### RANGE SCOPE - See A-Scope or PPI.

RECEIVER BANDWIDTH - The difference between the limiting frequencies within which receiver performance in respect to some characteristic falls within specified limits. (In most receivers this will be the difference between the two frequencies where the intermediate frequency (IF) amplifier gain falls off 3 dB from the gain at the center IF frequency.) See also Receiver Selectivity.

RECEIVER SELECTIVITY - The degree to which a receiver is capable of differentiating between the desired signal and signals or interference at other frequencies. (The narrower the receiver bandwidth, the greater the selectivity.)

REFLECTION - The turning back (or to the side) of a radio wave as a result of impinging on any conducting surface which is at least comparable in dimension to the wavelength of the radio wave.

[Figure, page 590]

[Figure, page 590]

RESOLUTION - In radar, the minimum separation in angle or in range between two targets which the radar is capable of distinguishing.

RF (RADIO FREQUENCY) - A term indicating high frequency electromagnetic energy.

RFI (RADIO FREQUENCY INTERFERENCE) - Any induced, radiated, or conducted electrical disturbance or transient that causes undesirable responses or malfunctioning in any electrical or electronic equipment, device, or system. Same as EMI. Not to be confused with the logistic term ready for issue (also RFI).

RING AROUND - A condition in which a repeater jammer's total gain, from receiver antenna to transmitter antenna, exceeds the antenna isolation resulting in the repeater amplifying it's own internal noise. Akin to positive feedback in an amplifier that causes unwanted oscillations.

RING AROUND (RADAR-TO-MISSILE) - The condition where radio frequency interference signals from a transmitter of one missile radar enter the receiving circuits of a missile under the control of another missile radar.

RING AROUND (RADAR-TO-RADAR) - The condition where radio frequency interference signals from a transmitter of one radar enter the receiving circuits of another radar.

ROPE - An element of chaff consisting of a long roll of metallic foil or wire which is designed for broad, lowfrequency response. See Chaff.

R-SCOPE - (RANGE SCOPE) See A-scope or PPI.

SAFETY OF FLIGHT (SOF) TEST - A flight test to verify that a new or modified subsystem will not cause a major problem with the aircraft, i.e., interference can occur, but will not be such that required navigational systems will fail or which might potentially cause the loss of an aircraft under all normally expected weather conditions.

SCAN - To transverse or sweep a sector or volume of airspace with a recurring pattern, by means of a controlled directional beam from a radar antenna. See also Conical Scan, Search Radar.

SCHOTTKY BARRIER DIODE - The Schottky barrier diode is a simple metal-semiconductor boundary with no P-N junction. A depletion region between the metal contact and the doped semiconductor region offers little capacitance at microwave frequencies. This diode finds use as detectors, mixers, and switches.

SCHOTTKY DIODE MIXER - The mixer is a critical component in modern RF systems. Any nonlinear element can perform the mixing function, but parameters determining optimal mixing are noise figure, input admittance, and IF noise and impedance. The Schottky diode is particularly effective because of its low noise figure and nearly square law

SCHOTTKY DIODE SWITCH - Standard P-N diodes are limited in switching ability at high frequencies because of capacitance provided by the minority carriers. The Schottky diode overcomes this problem by use of the metalsemiconductor junction with inherently low carrier lifetimes, typically less than 100 picoseconds.

SEARCH RADAR - A radar whose prime function is to scan (search) a specified volume of space and indicate the presence of any targets on some type of visual display, and, in some cases, to provide coordinates of the targets to a fire control system to assist in target acquisition and tracking.

10.1 48

[Figure, page 592]

SEEKER - The seeker consists of circuitry in a homing missile which detects, electronically examines, and tracks the target; provides data for controlling the flight path of the missile; and provides signals for destroying the missile or for detonating it at intercept. (The seeker function is similar to that of an interferometer.)

SELF-SCREENING JAMMING (SSI) - Each aircraft carries it's own jamming equipment for it's own protection.

SENSITIVITY - The sensitivity of a receiver is taken as the minimum signal level required to produce an output signal having a specified signal-to-noise ratio. See also Minimum Visible Signal and Minimum Discernible Signal (MDS).

### SENSITIVITY TIME CONTROL - See STC.

SENSOR - The receiver portion of a transmitter/receiver pair used to detect and process electromagnetic energy.

is a housing, screen, or other material, usually conducting, that substantially reduces the effect of electric or magnetic fields SHIELDING - The physical arrangement of shields for a particular component, equipment, or system, (A shield on one side of the shield upon devices or circuits on the other side.) Examples are tube shields, a shielded enclosure or cabinet for a radar receiver, and the screen around a screen room.

SHORT PULSE MODE - See Long Pulse Mode.

SIDEBAND - A signal either above or below the carrier frequency, produced by the modulation of the carrier wave by some other wave. See figure at right →

SIDELOBE - See Lobe, Antenna.

SIGNAL STRENGTH - The magnitude of a signal at a particular location. Units are volts per meter or dRV/m distinguish one emitter from another. Signature parameters include the radio frequency of the carrier, the modulation SIGNATURE - The set of parameters which describe the characteristics of a radar target or an RF emitter and characteristics (typically the pulse modulation code), and the scan pattern.

[Figure, page 594]

SILICON CONTROLLED SWITCH - A P-N-P-N device able to operate at sub-microsecond switching speeds by the application of gate signals. Because it is a four layer device, this switch is also known as a tetrode thyristor.

SLANT POLARIZATION - Technique of rotating a linear antenna 45° so it can receive or jam both horizontal and vertical polarization although there is a 3 dB loss. See section 3.2.

SOLID STATE STAMO - A stable master oscillator constructed using transistors and other solid state devices as opposed to vacuum tubes. See also STAMO.

[Figure, page 594]

\<u\>SPECTRUM\</u\> - The distribution of power versus frequency in an electromagnetic wave. See also Spectrum Signature Analysis and illustrations under Sideband.

SPECTRUM ANALYZER - An electronic device for automatically displaying the spectrum of the electromagnetic radiation from one or more devices. A cathode ray tube display is commonly used to display this power-versus frequency spectrum. For examples of two types of displays, see illustrations under Sideband.

SPECTRUM SIGNATURE ANALYSIS - The analysis of the electromagnetic radiation from an electronic device to determine the relative power in each sideband, harmonic, and spurious emission compared to the carrier frequency. This particular distribution (or spectrum) is peculiar to the device and can identify this type of device, thereby acting as an identifying "signature."

SPECTRUM WIDTH (TRANSMITTER) - The difference between the frequency limits of the band which contains all the spectrum frequency components of significant magnitude.

SPOILER ANTENNA - An antenna used to change (spoil) the antenna pattern of a second antenna so as to reduce the nulls in the pattern of the second antenna. See also Null Fill.

SPOKING (RADAR) - Periodic flashes of the rotating radial display. Sometimes caused by mutual interference.

"SPOOFING" - A type of deception by using an electronic device to transmit a "target" echo. The spoofing transmitter must operate at the same frequency and PRF as the radar to be deceived. The radar main pulse triggers the spoofing transmitter which, after a delay, transmits a false echo.

SPOT JAMMING - Narrow frequency band jamming concentrated against a specific radar at a particular frequency. The jamming bandwidth is comparable to the radar bandpass. Can deny range and angle information.

for satisfactory transmission of the required waveform. Spurious emissions include harmonics, parasitic emissions, and SPURIOUS EMISSION - Electromagnetic radiation transmitted on a frequency outside the bandwidth required intermodulation products, but exclude necessary modulation sidebands of the fundamental carrier frequency.

SOUINT ANGLE - The angular difference between the axis of the antenna mainlobe and the geometric axis of the antenna reflector, such as the constant angle maintained during conical scan as the mainlobe rotates around the geometric axis of the reflector.

Antenna (

"blind speed" or occurrence of a zero in the velocity response is multiplied by a factor which is a function of the ratio of in MTI blind speeds such that no zeros exist in the velocity response at lower velocities. In a two-period mode, the usual STAGGERED PRF - Staggered PRF allows an increase the two repetition periods.

radar where a precise difference between transmitted and received signals must be measured to determine accurately the STAMO (STABLE MASTER OSCILLATOR) - A very stable (drift free) oscillatory used to provide a precise frequency for transmission and for comparison with the reflected radar signal returned to the receiver, such as in a Doppler Doppler frequency.

STAND-FORWARD JAMMING - A method which places the jamming vehicle between the enemy sensors and attack aircraft.

STAND-IN JAMMING (SII) - Similar to stand-forward jamming but usually using an UAV with a lower powered jammer instead of a jammer aircraft.

STAND-OFF JAMMING (SOJ) - An ECM support aircraft orbits in the vicinity of the intended target. As the fighter-bomber pilot starts his strike penetration, the ECM aircraft directs jamming against all significant radars in the area. This technique provides broad frequency band ECM without affecting performance of the strike aircraft.

STARBOARD - The right side of a ship or airplane when facing the bow (forward).

STC (SENSITIVITY TIME CONTROL) - Gain control that reduces the radar receiver gain for nearby targets as compared to more distant targets. STC prevents receiver saturation from close-in targets.

STEP RECOVERY DIODE - A charge-controlled switch which ceases current conduction so rapidly that it can be used to produce an impulse. Cyclic operation of the diode can produce a train of impulses which when used with a resonant circuit can produce a single frequency output at any harmonic of the pulse frequency.

STERADIAN - Unit of solid angle. An entire sphere has $4\pi$ steradians.

STREAM CHAFF - Operational technique of dropping large quantities of chaff for a continuous period of time. This results in a "ribbon" or "stream" of returns many miles in lengths on radarscopes. The penetrating strike force can then use the resulting chaff corridor to mask their penetration.

SUBHARMONIC - A frequency which is an integral submultiple of another frequency. For example, a sine wave whose frequency is one-third of the frequency of another sine wave is called the third subharmonic. (3 MHz is the third

SUPERHETERODYNE RECEIVER - A receiver that mixes the incoming signal with a locally generated signal (local oscillator) to produce a fixed, low intermediate frequency (IF) signal for amplification in the IF amplifiers.

SUPPRESSION - Elimination or reduction of any component of an emission, such as suppression of a harmonic of a transmitter frequency by band rejection filter.

SUPPRESSION OF ENEMY AIR DEFENSES (SEAD) - Activity which neutralizes, destroys, or temporarily degrades enemy air defense systems by using physical attack or electronic means (SEAD pronounced "seed" or "C add").

SUSCEPTIBILITY - The degree to which an equipment or a system is sensitive to externally generated

SWEPT JAMMING - Narrowband jamming which is swept through the desired frequency band in order to maximize power output. This technique is similar to sweeping spot noise to create barrage jamming, but at a higher power.

SWITCHES - See also Diode Switch, Silicon Controlled Switch, Schottky Diode Switch.

SYNCHRODYNE - A klystron mixer amplifier stage in a transmitter, where two signal frequencies are applied as inputs and a single amplified signal is taken out.

[Figure, page 598]

[Figure, page 598]

TARGET SIZE - A measure of the ability of a radar target to reflect energy to the radar receiving antenna. The parameter used to describe this ability is the "radar cross section" of the target. The size (or radar cross section) of a target, such as an aircraft, will vary considerably as the target maneuvers and presents different views to the radar. A side view will normally result in a much larger radar cross section than a head-on view. See also Radar Cross Section.

TERMINAL IMPEDANCE: - The equivalent impedance as seen by the transmitter/receiver.

TERRAIN BOUNCE - Term for jamming that is directed at the earth's surface where it is reflected toward the threat radar. Reflected jamming creates a virtual image of the jamming source on the earth as a target for HOJ missiles.

THERMISTOR - A resistor whose resistance varies with temperature in a defined manner. The word is formed from the two words "thermal" and "resistor,"

THRESHOLD ISR - The interference to signal ratio (ISR) at which the performance of a receiver starts undergoing degradation. It must be determined by tests.

TRACKING RADAR - A radar whose prime function is to track a radar target and determine the target coordinates (in range and angular position) so that a missile may be guided to the target, or a gun aimed at the target.

TRACKING RADAR RECEIVER - These are of two primary types: conical scan and monopulse.

\(1\) The conical scan system directs the radar signal in a circle around the target. The radar paints this circle 15 to 40 times per second. As the target moves out of the center of this circle, the radar develops aim error voltages and re-aims the antenna. (2) The monopulse system directs four beams at the target simultaneously. The target is in the middle of the four beams. If the target is not in the center, the radar return develops an aim error voltage to re-aim the antenna.

TRACK WHILE SCAN (TWS) RADAR - Although it is not really a tracking radar in the true sense of the word, it does provide complete and accurate position information for missile guidance. In one implementation it would utilize two separate beams produced by two separate antennas on two different frequencies. The system utilizes electronic computer techniques whereby raw datum is used to track an assigned target, compute target velocity, and predict its future position, while maintaining normal sector scan. Most aircraft use only a single antenna.

TRADE-OFF TABLES - A set of tables showing the various combinations of two or more variables that are related in that making one variable better will make the other variable worse. The trade-off helps find the best solution considering all combinations. (For example, how a no-interference condition can be maintained if two emitter platforms are brought close together, if at the same time the frequency separation between their radar transmitters is increased.)

\<u\>TRANSIENT\</u\> - A phenomenon (such as a surge of voltage or current) caused in a system by a sudden change in conditions, and which may persist for a relatively short time after the change (sometimes called ringing).

TRANSPONDER - A transmitter-receiver capable of accepting the electronic challenge of an interrogator and automatically transmitting an appropriate reply. There are four modes of operation currently in use for military aircraft. Mode 1 is a nonsecure low cost method used by ships to track aircraft and other ships. Mode 2 is used by aircraft to make carrier controlled approaches to ships during inclement weather. Mode 3 is the standard system used by commercial aircraft to relay their position to ground controllers throughout the world. Mode 4 is IFF. See also IFF.

TRAVELING-WAVE TUBE AMPLIFIER - The TWT is a microwave amplifier capable of operation over very structure. The near synchronism of the beam and RF wave velocities results in amplification. Bandwidths of 3:1 are wide bandwidths. In operation, an electron beam interacts with a microwave signal which is traveling on a slow wave helical possible. Operation at high powers or at millimeter wavelengths is possible at reduced bandwidths.

[Figure, page 600]

TRIGGER KILL (RADAR) - A method employed to momentarily disable certain radar system circuits to reduce or eliminate RF emissions which may cause an EMI/EMC or RADHAZ situation such as on the deck of a ship.

TUNNEL DIODE - The tunnel diode is a heavily doped P-N junction diode that displays a negative resistance over a portion of its voltage-current characteristic curve. In the tunneling process, electrons from the p-side valence bands are able to cross the energy barrier into empty states in the N-side conduction band when a small reverse bias is applied. This diode is used as a microwave amplifier or oscillator.

\<u\>UPLINK\</u\> - The missile guidance signal which passes midcourse correction command guidance intelligence from the guidance radar site to the missile.

\<u\>VARACTOR DIODE\</u\> - A P-N junction employing an external bias to create a depletion layer containing very few charge carriers. The diode effectively acts as a variable capacitor.

VARACTOR TUNED OSCILLATOR - A varactor diode serves as a voltage-controlled capacitor in a tuned circuit to control the frequency of a negative resistance oscillator. The major feature of this oscillator is its extremely fast tuning speed. A limiting factor is the ability of the external voltage driver circuit to change the voltage across the varactor diode, which is primarily controlled by the driver impedance and the bypass capacitors in the tuning circuit.

VELOCITY GATE PULL-OFF (VGPO) - Method of capturing the velocity gate of a doppler radar and moving it away from the skin echo. Similar to the RGPO, but used against CW or doppler velocity tracking radar systems. The CW or pulse doppler frequency, which is amplified and retransmitted, is shifted in frequency (velocity) to provide an apparent rate change or doppler shift.

VELOCITY MODULATION - Velocity modulation is modification of the velocity of an electron beam by alternately accelerating and decelerating the electrons at a frequency equal to the input frequency. Thus, the electrons are segregated in bunches, each bunch causing a cycle or current as it passes an output electrode. The velocity of the electrons is thus a function of the modulation voltage. See also Klystron, Multicavity and Klystron, Reflex.

\<u\>VICTIM\</u\> - A receiver (radar or missile) that suffers degradation due to ECM or EMI effects.

VIDEO - Receiver RF signals that have been converted (post detection) into a pulse envelope that can be seen when applied to some type of radar visual display; also used to describe the actual display itself (such as the video on an

\<u\>WARM\</u\> - Acronym for Wartime Reserve Mode. Any mode of operation of a radar or ECM that is held in reserve, and never used, except in actual combat.

WATER LINE - A reference line used for vertical measurements. When used with an aircraft it is usually the ground with the landing gear extended normally. One of several aircraft location designations, also see butt line and

WAVEGUIDE - A transmission line consisting of a hollow conducting tube of arbitrary geometry (usually rectangular, but may be circular) within which electromagnetic waves may propagate.

WAVELENGTH (1) - The distance traveled by a wave in one period (the period is the time required to complete one cycle). $\lambda = c/f$ . In the atmosphere, electromagnetic waves travel at c, the speed of light (300 million meters per second or 30 cm/nsec). At 5 GHz, one wavelength = 6 cm. At 10 GHz, one wavelength = 3 cm.

### 10-1 58

WAVEMETER - An instrument for measuring the frequency of a radio wave. The wavemeter is a mechanically tunable resonant circuit. It must be part of a reflection of transmission measurement system to measure the maximum response of a signal. Below 20 GHz, the wavemeter has been replaced by the frequency counter with much greater accuracy and ease of use.

WEAVE - An aircraft maneuver that smoothly changes the instantaneous flight path but maintains the overall route of flight. Not as violent as a jink.

WET RUN - A test run with ship / aircraft armament and/or EW switches on.

WILD WEASEL - USAF aircraft (F-4Gs during Desert Storm) used for suppression of enemy air defense (SEAD) mission.

WINDOW - WWII name for chaff

YIG TUNED OSCILLATOR - A YIG (yttrium iron garnet) sphere, when installed in the proper magnetic environment with suitable coupling will behave like a tunable microwave cavity with Q on the order of 1,000 to 8,000. Since spectral purity is related to Q, the device has excellent AM and FM noise characteristics.

a very narrow range in reverse voltage. This characteristic permits a highly stable reference voltage to be maintained across ZENER DIODE - A diode that exhibits in the avalanche-breakdown region a large change in reverse current over the diode despite a wide range of current.

# About this edition

NAWCWPNS TP 8347 — NAWCWPNS TP 8347 — Electronic Warfare and Radar Systems Engineering Handbook

Approved for public release; distribution is unlimited.

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://everyspec.com/USN/NAVY-General/NAWCWPNS_TP-8347_1997_47423/
