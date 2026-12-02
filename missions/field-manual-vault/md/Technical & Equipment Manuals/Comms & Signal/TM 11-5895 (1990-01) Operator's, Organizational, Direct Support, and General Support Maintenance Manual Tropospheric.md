---
id: "tm_11-5895_1990-01"
designation: "TM 11-5895"
title: "Operator's, Organizational, Direct Support, and General Support Maintenance Manual: Tropospheric Scatter Tactical Radio Relay System"
edition_date: "1990-01-01"
status: "superseded"
branch: "army"
pub_type: "TM"
collection: "recent-archive"
family: "Technical & Equipment Manuals"
group: "Comms & Signal"
category: "comms-signal"
distribution_statement: "Public domain (U.S. Government work)"
source_url: "https://archive.org/details/Tm11-5895-459-14"
pdf: "https://files.trex-arms.com/pdf/army/legacy/tm/tm_11-5895_1990-01.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=tm_11-5895_1990-01"
---

> Text-only Markdown of *TM 11-5895 Operator's, Organizational, Direct Support, and General Support Maintenance Manual: Tropospheric Scatter Tactical Radio Relay System*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=tm_11-5895_1990-01

# TM 11-5895 — Operator's, Organizational, Direct Support, and General Support Maintenance Manual: Tropospheric Scatter Tactical Radio Relay System

2 TM 11-5895-459-14

## TECHNICAL MANUAL

UNIVERSITY OF VIRGINIA \| ALDERMAN LIBRARY

JAN 3 1991

GOVERNMENT DOCUMENTS

OPERATOR'S, ORGANIZATIONAL, DIRECT SUPPORT, - AND GENERAL SUPPORT <sup>b</sup> MAINTENANCE MANUAL

This copy is a reprint which includes current pages from Change 1.

OF esaanrens DEPARTMENT OF THE ARMY » OCTOBER 1975

[Figure, page 1]

CHANGE

HEADQUARTERS DEPARTMENT OF THE ARMY WASHINGTON, DC, 14 October 1977

TM 11-5895-459-14, 23 October 1975, is changed as follows: 1. A vertical bar appears opposite changed material. 2. Remove and insert pages as outlined in the page list below. Remove 1-1 Oe ee ee ee ee ee ee ee ee a re 2 Luxert cece cece cece cc ccceccsce 1-1(1-2 blank) cece cect ecco ree scaccees 6-7 and 6-8 File this change sheet in front of manual for reference purposes. By Order of the Secretary of the Army: OfÏcial: J.C. PENNINGTON Brigadier General, United States Army The Adjutant General Distribution: Active Army: USASA (2) COE (1) TSG (1) USAARENBD (1) DARCOM (1) TRADOC (2) OS Maj Comd (4) TECOM (2) USACC (4) MDW (1) Armies (2) Corps (2) Sve Colleges (1) USASIGS (5) MAAG (1) USARMIS (1) USAERDAA (1) USAERDAW (1) USAADS (2) USAFAS (2) USAARMS (2) USAIS (2) USAES (2) USAICS (8) Ft Monmouth (HISA) (33) BERNARD W. ROGERS General, United States Army Chief of Staff Fort Gillem (10) Fort Gordon (10) Fort Huachuca (10) Fort Carson (5) Ft Richardson (ECOM: (2) Army Dep (1) except LBAD (14) SAAD (30) TOAD (14) SHAD (3) USA Dep (2) Sig Sec USA Dep (2) Sig Dep (2) Sig FLDMS (1) Units org under fol TOE (1 cy each) 11-35 11-205 11-215 11-237 29-15 29-55 29-85 29-134 44-235 44-535

NG: None USAR: None

For explanation of abbreviations, used see AR 310-50.

# CHAPTER \|

# INTRODUCTION

### 1-1. Scope

This manual describes the Tropospheric Scatter Tactical Radio Relay System and its relationship to other systems that comprise the Army Tactical Area Communications System (ATACS). Chapter 2 describes the fundamental principles of time division multiplexing (tdm) and \_ pulse-code modulation (pcm) employed in the system. This manual also provides a brief description of each type of component used in the system, the basic technical characteristics of each component, and their interrelationship and applications for various types of site configurations. A description of each assemblage that is an integral part of the Tropospheric Scatter Tactical Radio Relay System is provided. The individual capabilities of each assemblage are provided as well as their application and employment principles as interrelated to the system. Chapter 7 describes the maintenance concept employed in the system.

### 1—2. Indexes of Publications

- a\. Refer to the latest issue of DA Pam 310-4 to determine whether there are new editions, changes, or additional publications pertaining to the Tropospheric Scatter Tactical Radio Relay Sys-
- tem. b. Refer to the latest issue of DA Pam 310-7 to determine whether there are modification work orders (MWO's) pertaining to the system.

### 1—3. Forms and Records

a\. Reports of Maintenance and Unsatisfactory Equipment. Maintenance forms, records, and reports which are to be used by maintenance personnel at all maintenance levels are listed in and prescribed by TM 38-750.

- b\. Report of Packaging and Handling Deficiencies. Fill out and forward DD Form 6 (Packaging Improvement Report as prescribed in AR 700-58/NAVSUPINST 4030.29/AFR 71-13/ MCO P4030.29A, and DSAR 4145.8.
- c\. Discrepancy in Shipment Report (DISREP ) (SF 361). Fill out and forward Discrepancy in Shipment Report (DISREP) (SF 361) as prescribed in AR 55-38/NAVSUPINST 4610.33A/ AFR 75-18/MCO P4610.19B, and DSAR 4500.15.

### 1—4. Reporting of Errors

Report of errors, omissions, and recommendations for improving this publication is authorized and encouraged. Reports should be submitted on DA Form 2028 (Recommended Changes to Publications and Blank Forms) direct to Commander, US Army Electronics Command, ATTN: DRSEL-MA-Q, Fort Monmouth, NJ 07703.

### 1-5. Administrative Storage

For procedures, forms and records, and inspections required during administrative storage of this equipment, refer to TM 740-90-1.

### 1-6. Destruction of Army Materiel

Demolition and destruction of electronic equipment will be under the direction of the commander and in accordance with TM 750-244-2.

# CHAPTER 2 — BASIC PULSE-CODE MODULATION PRINCIPLE

## Section \|. INTRODUCTION

### 2—1. General

- a\. The TD-204/U or TD-754/G, TD-206/G, and TD-352/U are pulse-code modulation components used as part of multichannel communication systems. These systems use radio or cable, or combinations of both as transmission mediums. The pcm components provide 12 or 24 audio channels in a single transmission channel.
- 6\. In a 12-channel system, separate telephone signals are converted to time-division-multiplex, pulse-code-modulation (tdm-pcm) pulse trains. These pulse trains are reshaped and retimed at repeater points in the system, and reconverted to telephone signals at a distant terminal. In a 24 channel system, the 24 telephone channels are converted into two tdm-pcm pulse trains. For radio transmission or cable transmission, the two pulse trains are interleaved and transmitted over a single radio channel or single cable.
- c\. The 24-channel system provides capability for intermediate terminals along the transmission path. One pulse tram is repeated from the local terminal to the distant terminal, while the second pulse train terminates at the intermediate point, and a new pulse train is inserted in its place. The intermediate point (drop and insert repeater) can therefore communicate in both directions, and with both terminals. The drop and insert repeater points contain both repeater and terminal equipment.

### 2—2. Principles of Multiplexing

- a\. General. Multiplexing is a technique used to transmit simultaneously several channels of voice or data over a radio or cable link. Frequency -division-multiplexer (fdm) equipment utilizes a subcarrier frequency for each voice or data channel. In time-division-multiplexer equipment, each voice or data channel shares the transmission time and is intermittently transmitted.
  - b\. Time Division Multiplexing.
- \(1\) In time division multiplexing, each voice channel is assigned a time interval in sequence

with all other channels being multiplexed. These intervals are short and repeated at a high frequency. The samples taken from each channel are then converted to a form suitable for transmission in the selected medium. At the receiving terminal, the samples are demodulated and separated into their proper channels by a timing signal from the transmitting terminal.

- \(2\) The simplified telephone circuit in figure 2-1 illustrates the time division principle. Switches S1 and S2 are synchronized, so that both are in position A at the same time, and in position B at the same time. A telephone call made on line A is completed only when the switches are in position A. The telephone calls made on line B are completed only when the switches are in position B. When both lines are in use, the switches alternate between position A and position B. If the switching rate is low, both conversations will be garbled and unintelligible. If the rate is increased, the signals will be more intelligible. When the switching rate is higher than voice frequencies, the switching is not detectable.
- \(3\) The circuit shown in figure 2-2 is a simplified 12-channel tdm system. The two switches are rotated in synchronism. Each channel is sampled once during each revolution. Very little distortion occurs, because the 12 conversations are intelligible when the rotation speed is rapid enough. Electronic switching is used in the pcm components described in this manual. Twelve samples are taken in each time frame.

[Figure, page 10]

Figure 2-1. Simplified telephone system showing simple tam.

## Section li. PRINCIPLES OF PULSE-CODE MODULATION

### 2—3. General

Pulse-code modulation is a communication tech nique in which voice, data, or facsimile signals are converted into a series of digital pulse codes. Each

[Figure, page 11]

Figure 2-2. Simplified 12-channel tdm system.

pulse code represents signal amplitude at a particular instant. A series of pulse codes represents a complete waveform. Since the transmitted signal is in digital form, it is less susceptible to noise and distortion buildup over long distance lines, and may be regenerated at repeaters along the route without introducing additional distortion.

### 2—4. Voice Transmission by Pulse-Code Modulation

(fig. 7-1)

In the pcm process, standard amplitude levels are assigned and represented by digital codes. The incoming voice waveform is sampled at a high rate, and each sample is converted to a pulse at the closest standard amplitude, producing a pulse-amplitude-modulated (pam) waveform. The standard amplitude pulses developed are then measured and converted to a binary pulse code for transmission. The pulse codes are decoded at the receiving station and reconverted to a pam waveform, which is then demodulated to produce approximately the original waveform. As \_ the sampling frequency is increased, the waveform generated at the receiver more accurately resembles the original waveform.

### 2—5. Type of Pulse-Code Modulation Used

a\. In the TD-352/U, the amplitude range of the incoming voice signals is divided into 64 levels which are then converted to 6-digit binary pulse codes. Companding (compression-expansion) cir- cuits are used at the voice inputs to improve the ( fidelity of very high-level or very low-level signals. These circuits provide nonlinear amplification which compresses high-level signals to the amplitude range required for conversion to the 64 level range of the encoder and decoder, and expands very low-level signals to provide more accurate coding. The low-level signals must be expanded because they would cover only a few pulse-code levels, and would be more distorted than the higher-level signals. A complimentary companding circuit is incorporated in the receiver circuits to restore the signals to their original levels after decoding and demodulating.

6\. Each channel in the TD-352/U is pulsecode-sampled once each 125 microseconds (8,000 times each second), and each pulse code occupies an interval of 10.4 microseconds. In afunctional 12-channel tdm-pcm system, each modulation output is sampled in sequence to produce one pulse code in a frame consisting of twelve pulse codes. A frame sync pulse is added in place of the final digit in the last pulse code of each frame to synchronize the receiving equipment with the transmitting equipment. The frame sync pulse is identical with the other pulses in the train, and is distinguished by the received repetition pattern. FO-1 illustrates the operation of a 12-channe tdm-pcm system.

# CHAPTER 3 — COMPONENT DESCRIPTION AND DATA

### 3—1. Multiplexer TD—204/U

a\. Use. Multiplexer TD-204/U (fig. 3-1) is <sup>a</sup> 12/24/48-channel pcm cable transmission interface unit. Its transmit section accepts tdm-pcm output signals from one or two TD-352/U's, from another TD-204/U or TD-754/G and processes these signals for cable transmission. The receive section accepts a pcm signal from the transmission cable, processes and retimes it. In addition, the TD-204/U provides for up to <sup>39</sup> TD-206/G's in the transmission cable, and contains an order wire facility.

b\. Technical Characteristics.

Channel capacity......... 12, 24, or <sup>48</sup>

Input voltage............ 109 to 121 volts, 47 to <sup>63</sup>

Hz

Power consumption ...... 62 watts maximum

Pcm input or output signal:

Impedance............ 91 ohms

Amplitude ............ Pulses go positive to ap proximately 0 volts from a baseline of approxi mately --2 volts. Pulse type ............ Binary (full width)

Pulse rate and interval:

12-channel operation... . 24-channel operation... . 48-channel operation... . 576 kHz; 1, 7386 "sec 1,152 kHz; 868 nsec 2,304 kHz; 434 nsec

Timing input or output sig-

Impedance............ <sup>91</sup> ohms

Amplitude ............ Positive-going pulses, <sup>2</sup> volts amplitude

Pulse type ............ Sharp spike Pulse width ........... 150 nsec Repetition rate......... 576 kHz

Repetition rate:

12- or 24-channel opera tion ................0, 576 kHz 48-channel operation.... 2,304 kHz Pulse width ........... 150 nsec (max.)

Cable mput or output sig nals:

Impedance....... eae 62 ohms

Amplitude:

To-cable signal ...... Leading edge of pulses swing 2 volts from zero to peak.

From cable signal .... 30 mV pp nominal Pulse type ............ Binary dipulse Bitrate............... 2,304 kHz

Pulsewidth ........... 180 to 230 nsec Compatible cable......... CX-4245/G or CX-11230/G

Order wire:

Facility ............... Baseband channel independent of pcm trafÏc

Frequency response .... 300 to 1,700 Hz Signaling frequency .... 1,600 Hz

Transmit level ......... 9 volts rms min. at 880 ohms (at cable transmit amplifier output)

Receive level .......... Adjustable 150 mV rms to 16 volts rms across 880 ohms (at cable receive amplifier input)

### 3—2. Multiplexer TD—754/G

a\. Use. The TD-754/G (fig. 3-2) provides the capability for transmission of pulse-code-modulation (pcm) pulses through cable transmission systems. Pcm pulses from Multiplexer TD-352/U, or similar equipment, are applied to the TD-754/G. In the TD-754/G, the pcm pulses are encoded into another pcm format and transmitted at <sup>a</sup> 2,304-kHz rate through a cable link to another TD-754/G or TD-204/U. The TD-754/G or TD-204/U at the opposite end of the cable link decodes the pcm pulses into their original pcm format and applies them to a TD-352/U or similar equipment. The TD-754/G also provides cable current to power Restorers, Pulse Form TD-206/G installed in the cable link. Order wire facilities that operate over the cable link are also contained in the TD-754/G to provide a phone link between terminals.

b\. System Information. Two TD-754/G's can be operated on a cable link that extends to <sup>40</sup> miles. The pcm pulses from a TD-754/G are transmitted through Cable Assembly, Special Purpose, Electrical CX-11280/G or CX-4245/G that connects between each TD-206/G spaced between each mile of cable.

c\. Technical Characteristics.

Number of audio channels . 6, 12, 24, or <sup>48</sup> Compatible cable......... CX-11230/G or CX-4245/

G

Cable input /output data:

Type of modulation ..... PCM (Dipulse) Type of multiplexing ... Time-division-multiplex

Cable input/output im pendance ............ 91 ohms Pulse width ........... 200 +30 nsec Pulse frequency........ 2304-kHz bit rate Bandwidth............ 1-MHz bandpass

External equipment in put/output data:

Pulse amplitude........ <sup>2</sup> volts—rising to apeak amplitude of 0 volt from <sup>a</sup> base voltage of -2 volts

[Figure, page 13]

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Pulse bit rate and pulse in<br />
terval:</th>
<th></th>
</tr>
<tr>
<th>6-channel operation 288 kHz, 3.472 ysec</th>
<th></th>
</tr>
<tr>
<th>12-channel operation 576 kHz, 1.736 psec</th>
<th></th>
</tr>
<tr>
<th></th>
<th>Power requirement 109 to 121 volts ac, single</th>
</tr>
<tr>
<th></th>
<th>phase, 47 to 420 Hz</th>
</tr>
<tr>
<th>Power consumption 35 watts</th>
<th></th>
</tr>
<tr>
<th>Power output 24 watts (maximum)</th>
<th></th>
</tr>
<tr>
<th>Output regulated current to</th>
<th></th>
</tr>
<tr>
<th>cable 38 +1.1 ma</th>
<th></th>
</tr>
&#10;</tbody>
</table>

### 3-3. Restorer, Pulse Form TD—206/G

a\. Use. Restorer, Pulse Form TD-206/G (fig. 3-3) is a two-way unattended repeater for pcm cable systems. It is installed at 1-mile intervals in the transmission cable to restore pcm pulse form and timing.

b\. Technical Characteristics.

    Input or output signal:
     Impedance............ 62 ohms
     Amplitude:
       Input signal......... 30 mV pp max., 10 mV pp
      Output signal........ Leading edges of pulses
                               swing 2 volts from zero
                               to peak.
     Pulse type ............ Binary dipulse

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Pulse rate 2,304 kHz</th>
<th></th>
</tr>
&#10;<tr>
<td>Pulsewidth 205 nsec</td>
<td></td>
</tr>
<tr>
<td>Power requirements 38-mA</td>
<td>constant<br />
current<br />
supply (from TD-204/U<br />
or TD-754/G at either<br />
end)</td>
</tr>
<tr>
<td>Operating temperature +125°F to -60°F</td>
<td></td>
</tr>
</tbody>
</table>

### 3—4. Multiplexer TD-—352/U

a\. Use. Multiplexer TD-352/U (fig. 3-4) converts 12 four-wire voice-frequency channels to a tdm-pcm signal in its transmit section and vice versa in its receive section. Two TD-352/U's are used with a TD-204/U or TD-754/G to provide a 24-channel capacity. For secure operation, Adapter Connector UG-1923/G (fig. 3-5) shall be used with the TD-352/U.

b\. Technical Characteristics.

|                                   |       |
|-----------------------------------|-------|
| Vf channels:                      |       |
| Type 4-wire                       |       |
| Number 12                         |       |
| Channel sampling rate             | 8 kHz |
| Type of multiplexingTime division |       |
| Type of modulation Pulse code     |       |
| No. of pem digits per chan        |       |
| nelsample 6                       |       |

[Figure, page 14]

ELS895-459-—14—TM—50

Figure 3-2. Multiplexer TD-754/G.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Channelinterval 10.4 usec (96 kHz)<br />
Frame interval 125.ysec</th>
<th>Signal-to-noise<br />
ratio<br />
plus<br />
crosstalk ratio More than 53 dB</th>
</tr>
&#10;<tr>
<td>Addressing 2- or 4-kHz binary pattern<br />
(uses the last digit posi</td>
<td>Signal-to-noise ratio(F1A)<br />
More than 55 dB<br />
Signal-to-noise<br />
distortion</td>
</tr>
<tr>
<td>tion of the last channel in<br />
each frame)</td>
<td>ratio More than 30 dB (24 on last<br />
channel)</td>
</tr>
<tr>
<td>Input voltage 109 to 121 volts, 47 to 63<br />
kHz</td>
<td>Operating temperature<br />
+125°F to -20° F<br />
Pcm input or output signal:</td>
</tr>
<tr>
<td>Power consumption 136 watts</td>
<td>Impedance 91 ohms</td>
</tr>
<tr>
<td>Channel<br />
characteristics:</td>
<td>Amplitude Pulses go positive to ap</td>
</tr>
<tr>
<td>Modulating bandwidth 300 to 3,500 Hz</td>
<td>proximately 0 volt from a</td>
</tr>
<tr>
<td>Input for full modulation -4-dBm test tone</td>
<td>baseline of -2 volts.</td>
</tr>
<tr>
<td>Output for full modula<br />
tion4-dBm (4-wire)</td>
<td>Pulse type Binary</td>
</tr>
<tr>
<td>+1 dBm<br />
(2-wire)<br />
(output is ad</td>
<td>Pulse rate and interval:</td>
</tr>
<tr>
<td>justable from -6 to +4</td>
<td>12-channel 576 kHz; 1.736 wsec</td>
</tr>
<tr>
<td>dBm)</td>
<td>24-channel<br />
(inter<br />
leaved) 1,152 kHz; 868 Meec</td>
</tr>
<tr>
<td>Input<br />
output<br />
and<br />
im</td>
<td>Timing input or output sig</td>
</tr>
</tbody>
</table>

pedance............... 600 ohms (balanced)

nal:

[Figure, page 15]

Figure 3-3. Restorer, Pulse Form TD-206/G.

wire):

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>ampli<br />
and<br />
Impedance<br />
tude Same</th>
<th>input<br />
or<br />
as<br />
pcm<br />
output signal</th>
</tr>
<tr>
<th>Pulse type Sharp spike</th>
<th></th>
</tr>
<tr>
<th>Repetition rate and in<br />
terval 576 kHz; 1,736 usec</th>
<th></th>
</tr>
&#10;<tr>
<td>Pulse width 150 usec (max.)<br />
3-5.<br />
Converter,</td>
<td>Signal<br />
CVv-—<br />
Telephone</td>
</tr>
</tbody>
</table>

### 3-5. Converter, Telephone Signal CVv-— 1548/G

a\. Use. Converter, Telephone Signal CV-1548/G (fig. 3-6) provides telephone signal conversion and hybrid facilities for 12 multiplex channels. Each channel contains one-way plug supervision and ringdown signaling conversion facilities, a hybrid for converting between 2-wire and 4-wire circuits, 4-wire straight-through patching, and switching for selecting combinations of these functions.

b\. Technical Characteristics.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>No. of channels 12<br />
Operating modes (selected<br />
independently<br />
in<br />
each</th>
<th></th>
</tr>
&#10;<tr>
<td>channel) 20</td>
<td>Hz<br />
signaling,<br />
2-wire,<br />
Plug supervision sig<br />
naling, 2-wire (one-way<br />
from originator to ter<br />
minator)<br />
signaling,<br />
2-wire<br />
No<br />
(hybrid only in use)<br />
No signaling, 4-wire (chan<br />
patched<br />
straight<br />
nel<br />
through)</td>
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
<th>Hz signaling, 2-wire:<br />
20</th>
<th>From subscriber 20 Hz ringing voltage at 21<br />
volts (18A3A panel) or 16<br />
volts (18A3B panel) rms<br />
minimum</th>
</tr>
&#10;<tr>
<td></td>
<td>Tosubscriber 20 Hz ringing voltage at 75<br />
volts<br />
minimum<br />
rms<br />
(across four lines simul<br />
taneously)</td>
</tr>
<tr>
<td>Plug supervision signaling,</td>
<td></td>
</tr>
<tr>
<td>(2-wire) modes:</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Originate (OR) Switchboard trunk opens or<br />
closes T (tip) and R (ring)<br />
lead circuit in 18A3A or<br />
18A3B panel.</td>
</tr>
<tr>
<td>Terminate (TE) 18A3A</td>
<td>or<br />
panel<br />
18A3B_<br />
opens or closes T (tip)<br />
and R (ring) lead circuit<br />
trunk.<br />
switchboard<br />
in</td>
</tr>
<tr>
<td>Plug supervision:</td>
<td></td>
</tr>
<tr>
<td>One way 18A3A and 18A3B<br />
Two way 18A4</td>
<td></td>
</tr>
<tr>
<td>Multiplex terminal inputs<br />
and outputs, 4-wire (all<br />
signaling modes):</td>
<td></td>
</tr>
<tr>
<td>From multiplex terminal</td>
<td>No tone or 1,600 Hz in<br />
band tone between -25<br />
and 0 dBm</td>
</tr>
<tr>
<td></td>
<td>To multiplex terminal No tone or 1,600 Hz in<br />
band tone at -15 dBm<br />
(adjustable +5 dB</td>
</tr>
<tr>
<td>Channel characteristics (2-</td>
<td>}</td>
</tr>
</tbody>
</table>

3,500 Hz)

Insertion loss.......... 4.6 dB maximum (250 to

[Figure, page 16]

Figure 3-4. Multiplexer TD-352/U.

### 3-6. Converter, Telegraph-Telephone Sig- Telegraph signaling fre-

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<th>naling frequencies +10 Hz</th>
</tr>
&#10;<tr>
<td>Telegraph<br />
and _<br />
telephone</td>
</tr>
<tr>
<td>output power signaling</td>
</tr>
<tr>
<td>level 0 dBm (+2 dB)</td>
</tr>
<tr>
<td>Low frequency signal input 20 Hz</td>
</tr>
<tr>
<td>20-Hz loop circuit types<br />
Two wire and four wire</td>
</tr>
<tr>
<td>20-Hz ringing voltage 180 volts peak-to-peak</td>
</tr>
<tr>
<td>20-Hz<br />
circuit<br />
input<br />
im</td>
</tr>
<tr>
<td>1,500 ohms<br />
pedance</td>
</tr>
<tr>
<td>20-Hz ringer circuit mini</td>
</tr>
<tr>
<td>mum voltage input re-<br />
|<br />
quirement</td>
</tr>
<tr>
<td>50 volts peak-to-peak, at 20<br />
Hz with two-wire or four<br />
wire operation</td>
</tr>
<tr>
<td>Receiver sensitivity on line</td>
</tr>
<tr>
<td>side Low, -30 dBm; High -48<br />
dBm</td>
</tr>
<tr>
<td>Sensitivity on loop side 25 volts peak</td>
</tr>
<tr>
<td>Frequency limits Telegraph signaling, 1,195<br />
to 1,260 Hz</td>
</tr>
<tr>
<td>Telephone signaling, 1,570<br />
to 1,630 Hz</td>
</tr>
<tr>
<td>Maximum distortion 1%</td>
</tr>
<tr>
<td>Output line impedance 600<br />
ohms<br />
+10%<br />
when<br />
transmitting</td>
</tr>
<tr>
<td>Input line impedance 8,000 ohms<br />
+10% when<br />
receiving</td>
</tr>
<tr>
<td>Prevention<br />
of<br />
equipment<br />
operation<br />
spurious<br />
on</td>
</tr>
<tr>
<td>frequencies Time-delay<br />
guard<br />
circuit</td>
</tr>
</tbody>
</table>

### 3—7. Radio Set AN/GRC_143

a\. Use. Radio Set AN/GRC-148 (fig. 3-8) is <sup>a</sup> general purpose, frequency-modulated tactical radio set which provides duplex operation in the 4,400 to 5,000 megahertz range with continuous wave (cw) power output capability of one kilowatt minimum. The radio set can be used for tropospheric scatter propagation modes: at ranges to 100 miles (160.90 kilometers) when matched with <sup>a</sup> suitable antenna, such as Antenna Group AN/TRA-37. Radio Set AN/GRC-143 is compatible with multiplexing units such as the TD-204/U and the TD-852/U for 12- and 24voice channel pcm operation. Provisions are made for an order wire circuit which includes facilities that connect stations of a system on aparty line basis. The basic radio set consists of three equipment cabinets: Transmitter, Radio T-961/ GRC-148, Receiver, Radio R-1287/GRC-143, and Amplifier, Radio Frequency AM-6090/ GRC-148.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>(1) Radio Set AN/GRC-143.</th>
<th></th>
</tr>
<tr>
<th></th>
<th>Type Modular, solid state (ex<br />
cept klystron)</th>
</tr>
&#10;<tr>
<td>Modes (1) 12</td>
<td>channel<br />
pem<br />
and<br />
order wire</td>
</tr>
<tr>
<td></td>
<td>channel<br />
(2) 24<br />
and<br />
pcm<br />
order wire</td>
</tr>
<tr>
<td></td>
<td>Output power Adjustable from 100 watts</td>
</tr>
</tbody>
</table>

to 1.0 kilowatt

[Figure, page 17]

Figure 3-5. Adapter Connector UG-1923/G.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<td>Frequency range 4400 to 5000 MHz<br />
RF channels 6001</td>
<td></td>
</tr>
<tr>
<td>RF channel separation 100 kHz</td>
<td></td>
</tr>
<tr>
<td>Transmit/receive<br />
_separa</td>
<td></td>
</tr>
<tr>
<td>tion.<br />
0 en</td>
<td>. 90 MHz, minimum</td>
</tr>
<tr>
<td>Type of modulation Frequency</td>
<td>Modulation<br />
(FM)</td>
</tr>
<tr>
<td>FM deviation:</td>
<td></td>
</tr>
<tr>
<td>12-channel pcm</td>
<td></td>
</tr>
<tr>
<td>oper</td>
<td></td>
</tr>
<tr>
<td>ation 250 kHz</td>
<td></td>
</tr>
<tr>
<td>24-channel<br />
pcm_<br />
opera</td>
<td></td>
</tr>
<tr>
<td>tion 500 kHz</td>
<td></td>
</tr>
<tr>
<td>Antenna requirement Antenna</td>
<td>Group<br />
AN/.<br />
TRA- 37</td>
</tr>
<tr>
<td>Transmission lines</td>
<td>WR-187 flexible waveguide<br />
or equivalent</td>
</tr>
<tr>
<td>Distance range Up to 100 miles dependent</td>
<td></td>
</tr>
<tr>
<td></td>
<td>upon terrain and atmos<br />
pheric conditions</td>
</tr>
<tr>
<td>Power requirement</td>
<td>115/230 Vac, 47 to 63 Hz,</td>
</tr>
<tr>
<td></td>
<td>power factor 0.84, 5.37<br />
kW</td>
</tr>
<tr>
<td>Temperature limits O°F to</td>
<td>+120°F</td>
</tr>
<tr>
<td>Weight 719 pounds</td>
<td></td>
</tr>
<tr>
<td>(2)<br />
Transmitter,<br />
Radio</td>
<td>T-961/GRC-143.</td>
</tr>
<tr>
<td>Frequency range 4,400 to 5,000 MHz</td>
<td></td>
</tr>
</tbody>
</table>

[Figure, page 18]

Figure 3-6. Converter, Telephone Signal CV-1548/G.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<td>Power output</td>
<td>150 mW nominal</td>
<td>Remote telephone set 0 dBm into 600 ohms</td>
<td></td>
</tr>
<tr>
<td>Outputimpedance</td>
<td>50 ohms</td>
<td>Through path order wire<br />
</td>
<td>-4 dBm into 600 ohms</td>
</tr>
<tr>
<td>Output connector</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Local oscillator:</td>
<td></td>
<td>Order wire output signals:</td>
<td></td>
</tr>
<tr>
<td>Type</td>
<td>Synthesizer source, crystal<br />
controlled</td>
<td>Local handset<br />
beeen eee<br />
Remote telephone set<br />
</td>
<td>-18 +3 dBm at 150 ohms<br />
-14 +3 dBm into 600 ohms</td>
</tr>
<tr>
<td>Synthesizer<br />
frequency</td>
<td></td>
<td></td>
<td>Transmitter order wire 0 +3 dBm at 600 ohms</td>
</tr>
<tr>
<td>range</td>
<td>284.375 to 303.125<br />
MHz</td>
<td>Through path orderwire</td>
<td>-4<br />
+3 dBm at 600 ohms</td>
</tr>
<tr>
<td>Frequency multiplication</td>
<td>16</td>
<td>Metering<br />
beeen ee</td>
<td>Integral metering provided</td>
</tr>
<tr>
<td>Local oscillator frequency</td>
<td></td>
<td></td>
<td>for monitoring and ad</td>
</tr>
<tr>
<td>range</td>
<td>4,550 to 4,840 MHz</td>
<td></td>
<td>justment</td>
</tr>
<tr>
<td>Frequency selection steps .</td>
<td>100 kHz</td>
<td>Alarm indicators<br />
patereee Seven</td>
<td>visual<br />
alarms<br />
are</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>provided on the trans</td>
</tr>
<tr>
<td>PCM video input:</td>
<td></td>
<td></td>
<td>mitter<br />
meter<br />
panel<br />
to</td>
</tr>
<tr>
<td>Waveform</td>
<td>Composite 12 or 24 channel</td>
<td></td>
<td>monitor the operation of</td>
</tr>
<tr>
<td></td>
<td>pem</td>
<td></td>
<td>the transmitter circuits.</td>
</tr>
<tr>
<td></td>
<td>1.0 to 4.0 volts peak-to</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>peak</td>
<td></td>
<td>A CNTRL ALARM is</td>
</tr>
<tr>
<td>Impedance</td>
<td>50 ohms</td>
<td></td>
<td>also<br />
provided<br />
the<br />
on</td>
</tr>
<tr>
<td>Order wire circuits:</td>
<td></td>
<td></td>
<td>transmitter meter panel</td>
</tr>
<tr>
<td>Frequency response</td>
<td>300 to 1,700 Hz</td>
<td></td>
<td>indicate<br />
to<br />
the<br />
opera</td>
</tr>
<tr>
<td>Distortion</td>
<td></td>
<td></td>
<td>tional status of the radio</td>
</tr>
<tr>
<td>Peak limiting compression:</td>
<td>5 percent, maximum</td>
<td></td>
<td>set.</td>
</tr>
<tr>
<td>at 0 dBm input level</td>
<td></td>
<td>Status indicators</td>
<td>rn Two status indicators are</td>
</tr>
<tr>
<td></td>
<td>- 0.4 dB maximum</td>
<td></td>
<td>provided on the trans</td>
</tr>
<tr>
<td>at +15 dBm input level .</td>
<td>10 dB +3 dB</td>
<td></td>
<td>mitter<br />
meter<br />
panel<br />
to</td>
</tr>
<tr>
<td>Order wire input signals:</td>
<td></td>
<td></td>
<td>indicate presence or ab</td>
</tr>
<tr>
<td>Recovered order wire</td>
<td>-4 dBm into 600 ohms</td>
<td></td>
<td>sence of test and order</td>
</tr>
<tr>
<td>Localhandset<br />
-</td>
<td>0 dBm into 50 ohms</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Receiver (emergency order</td>
<td></td>
<td></td>
<td>wire ring signal in radio</td>
</tr>
<tr>
<td>wire)</td>
<td>-11 dBm into 50 ohms</td>
<td></td>
<td>set</td>
</tr>
</tbody>
</table>

[Figure, page 19]

'pound Jo maja sus '7./9Eh-AD 10UTIS 8. (9L-Ydos8ye\] '48348NU0) \*2-¢ 8snFiy

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Power requirement 115Vac,</th>
<th>+5, 3<br />
amperes,</th>
<th>Input level<br />
50<br />
mW<br />
minimum<br />
(zero<br />
attenuation)</th>
</tr>
&#10;<tr>
<td></td>
<td>275 watts, power factor<br />
0.85, single phase, 47 to</td>
<td>Input level adjustment<br />
Internal variable attenua<br />
tor</td>
</tr>
<tr>
<td>Temperature limits 0O°F to +120 F</td>
<td>63 Hz</td>
<td>Inputvewr<br />
Not greater than 2:1</td>
</tr>
<tr>
<td>Receiver, Radio R-1287/GRC-143.<br />
(3)</td>
<td></td>
<td>Input impedance<br />
50 ohms<br />
Input connector<br />
Type N</td>
</tr>
<tr>
<td></td>
<td>Type06- Dual diversity, single con<br />
version superheterodyne</td>
<td>Frequency range<br />
4,400 to 5,000 MHz<br />
Power output</td>
</tr>
<tr>
<td>Diversity mode Space diversity</td>
<td></td>
<td>Adjustable<br />
to<br />
from<br />
100<br />
1,000 watts</td>
</tr>
<tr>
<td>Type ofcombining IF —predetection with</td>
<td>IF<br />
squelch<br />
and<br />
combined</td>
<td>2:1 maximum<br />
Output vawr Ta<br />
Waveguide flange<br />
Output connector</td>
</tr>
<tr>
<td></td>
<td>signal agc</td>
<td>. 7,500 volts (adjustable)<br />
Nominal beam voltage</td>
</tr>
<tr>
<td>Noise figure (4,400 to 5,000</td>
<td></td>
<td>0.5 ampere (nominal)<br />
Beam current</td>
</tr>
<tr>
<td>MHz) 5.5 dB maximum</td>
<td></td>
<td>Four meters are provided<br />
Metered functions</td>
</tr>
<tr>
<td>RF input connection Waveguide flange<br />
Sensitivity threshold</td>
<td></td>
<td>on power amplifier meter<br />
panel<br />
to<br />
monitor<br />
the</td>
</tr>
<tr>
<td>Operated as single</td>
<td>re- 12 channels<br />
24 channels</td>
<td>power amplifier klystron</td>
</tr>
<tr>
<td>ceiver100 dBm</td>
<td>-~97 dBm</td>
<td>voltages,<br />
current,<br />
and</td>
</tr>
<tr>
<td>Operated as dual receiver</td>
<td>-100 dBm</td>
<td>running time. One meter</td>
</tr>
<tr>
<td>with equal rfinputs103 dBm<br />
Frequency range 4,400 to 5,000 MHz</td>
<td></td>
<td>is provided on the power</td>
</tr>
<tr>
<td>Response to spurious sig</td>
<td></td>
<td>amplifier meter panel to<br />
monitor the power ampli</td>
</tr>
<tr>
<td></td>
<td>nals 80 dB below rf channel re</td>
<td>fiers input and output</td>
</tr>
<tr>
<td></td>
<td>sponse</td>
<td>signal levels.</td>
</tr>
<tr>
<td>Local oscillator:</td>
<td>Type Synthesizer source, crystal</td>
<td>Alarm indicators<br />
Eight visual<br />
alarms<br />
are</td>
</tr>
<tr>
<td></td>
<td>controlled</td>
<td>provided on the power<br />
amplifier meter panel to</td>
</tr>
<tr>
<td>Synthesizer<br />
frequency</td>
<td>range 284.375 to 303.125 MHz</td>
<td>monitor the operation of</td>
</tr>
<tr>
<td>Frequency multiplication 16 (220 MHz added or sub</td>
<td></td>
<td>power amplifier circuits.<br />
115/230 Vac +10 %, power<br />
Power requirements</td>
</tr>
<tr>
<td></td>
<td>tracted)</td>
<td>kW<br />
factor<br />
0.82,<br />
4.75</td>
</tr>
<tr>
<td>Local oscillator frequency</td>
<td></td>
<td>(total), line A to neutral</td>
</tr>
<tr>
<td>range 4,330 to 5,070 MHz</td>
<td></td>
<td>24.5 amperes, line B to</td>
</tr>
<tr>
<td>Adjustment steps 100 kHz<br />
Intermediate frequency 70 MHz</td>
<td></td>
<td>neutral 24.0 amperes<br />
Temperature limits</td>
</tr>
<tr>
<td>Intermediate<br />
frequency</td>
<td></td>
<td>O°F to + 120°F</td>
</tr>
<tr>
<td>bandwidth:</td>
<td></td>
<td>(6) Synthesizer, Electrical<br />
Frequency.</td>
</tr>
<tr>
<td></td>
<td>12-channel operation 750 kHz +10 percent at 3</td>
<td>T-961/GRC-143<br />
Radio<br />
and<br />
Transmitter,</td>
</tr>
<tr>
<td></td>
<td>dB points</td>
<td>Receiver, Radio R-1287/GRC-143 use identical</td>
</tr>
<tr>
<td></td>
<td>24-channel operation 1.6 MHz +10 percent at 3</td>
<td>electrical frequency synthesizers. Detailed perfor</td>
</tr>
<tr>
<td>Output level 1 volt peak-to-peak</td>
<td>dB points</td>
<td>mance characteristics are listed below:</td>
</tr>
<tr>
<td>Output waveform 12- or 24-channel pcm and</td>
<td></td>
<td>Modular, solid state, crys</td>
</tr>
<tr>
<td></td>
<td>order wire</td>
<td>tal controlled,<br />
phase</td>
</tr>
<tr>
<td>Output impedance 50 ohms +10 percent</td>
<td></td>
<td>locked<br />
Frequency range</td>
</tr>
<tr>
<td></td>
<td>Metering Integral metering provided<br />
for monitoring and ad</td>
<td>284.375 to 303.125 MHz, in<br />
6.250 kHz steps</td>
</tr>
<tr>
<td></td>
<td>justment</td>
<td>Number of frequencies<br />
3001</td>
</tr>
<tr>
<td></td>
<td>Alarm indicators Five visual alarms are pro</td>
<td>Frequency stability<br />
1 x 10' per day, or 1 x 10°<br />
per 30 days</td>
</tr>
<tr>
<td></td>
<td>vided<br />
the<br />
receiver<br />
on</td>
<td>Power input<br />
50 watts at 110 volts, 50 to</td>
</tr>
<tr>
<td></td>
<td>meter panel to monitor</td>
<td>400 Hz (60 Hz typical),</td>
</tr>
<tr>
<td></td>
<td>the operation of receiver<br />
circuits.</td>
<td>single phase, two wire</td>
</tr>
<tr>
<td></td>
<td>Power requirement 115 Vac, +5, 2.75 amperes,</td>
<td>Warmuptime<br />
30 minutes for frequency</td>
</tr>
<tr>
<td></td>
<td>295 watts, power factor</td>
<td>accuracy of 5 parts in</td>
</tr>
<tr>
<td></td>
<td>0.91, 47 to 63 Hz, single</td>
<td>10°.</td>
</tr>
<tr>
<td></td>
<td>phase</td>
<td>Output power<br />
20 mW 1f1 dB into 50 ohm</td>
</tr>
<tr>
<td>Temperature limits O°F to +120°F</td>
<td></td>
<td>resistive load<br />
Output impedance<br />
59 ohms</td>
</tr>
<tr>
<td></td>
<td>(4) Amplifier, Radio Frequency AM-6090/</td>
<td>Output protection<br />
No damage from open or</td>
</tr>
<tr>
<td>GRC-143.</td>
<td></td>
<td>short circuit</td>
</tr>
<tr>
<td></td>
<td>Type005. 4 cavity, tunable klystron</td>
<td>Spurious am sideband out</td>
</tr>
<tr>
<td>Klystron VA 888D</td>
<td></td>
<td>80 dB below desired output</td>
</tr>
<tr>
<td>Beam focusing Permanent magnet</td>
<td></td>
<td>(minimum)<br />
Harmonic levels:</td>
</tr>
<tr>
<td>Klystron cooling Forced air</td>
<td></td>
<td>Second harmonic<br />
20 dB below desired output</td>
</tr>
</tbody>
</table>

High temperature interlock Opens at 260°C :

(minimum)

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<th>Third harmonic 30 dB below desired output</th>
</tr>
<tr>
<th>(minimum)<br />
All others 40 dB below desired output</th>
</tr>
<tr>
<th>(minimum)<br />
Lamp indications Power supply and modules</th>
</tr>
<tr>
<th>Remote indications Phase lock, oven, and out<br />
put level</th>
</tr>
&#10;</tbody>
</table>

### 3-8. Radio Set AN/GRC—106A

a\. Use. Radio Set AN/GRC-106A (fig. 3-9) is a high frequency (hf), single-sideband (ssb) receiving-transmitting unit. It is used for receiving and transmitting upper-sideband (usb) voice and usb compatible amplitude-modulated (compatible am) signals in a simplex operation over a 50 mile range. Conventional double-sideband amplitude-modulated signals can be received, but not transmitted. The AN/GRC-106A is employed toalign Radio Set AN/GRC-143, and provides communications while the radio facilities are in transit.

### b. Technical Characteristics.

\(1\) Receiver-Transmitter, Radio RT-834/ GRC. ,

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>Number of electron tubes 2</th>
<th></th>
</tr>
<tr>
<th>Number of transistors 151</th>
<th></th>
</tr>
<tr>
<th>Frequency range 2.0 to 29.999 MHz</th>
<th></th>
</tr>
<tr>
<th>Selectively tuned operating</th>
<th></th>
</tr>
<tr>
<th>channels 280,000</th>
<th></th>
</tr>
<tr>
<th>Channel frequency separa</th>
<th></th>
</tr>
<tr>
<th>tion 1 kHz</th>
<th></th>
</tr>
<tr>
<th>Types of transmission</th>
<th>Upper sideband and usb</th>
</tr>
<tr>
<th></th>
<th>AM,<br />
CW,<br />
compatible</th>
</tr>
<tr>
<th></th>
<th>FSK, and narrow FSK</th>
</tr>
<tr>
<th></th>
<th>Types of reception Usb, compatible and con-</th>
</tr>
<tr>
<th>,</th>
<th>ventional,<br />
double-side</th>
</tr>
<tr>
<th></th>
<th>AM,<br />
CW,<br />
band,<br />
and</th>
</tr>
<tr>
<th></th>
<th>FSK, and narrow FSK</th>
</tr>
<tr>
<th>Typeofcontrol Crystal-controlled</th>
<th>synthe</th>
</tr>
<tr>
<th></th>
<th>sizers<br />
referenced<br />
to<br />
a</th>
</tr>
<tr>
<th></th>
<th>MHz<br />
highly<br />
stable<br />
5</th>
</tr>
<tr>
<th></th>
<th>internal standard</th>
</tr>
<tr>
<th></th>
<th>Primary voltage 27 +3 volts direct current</th>
</tr>
<tr>
<th>Power requirements:</th>
<th></th>
</tr>
<tr>
<th>OVENON 16.2</th>
<th>watts<br />
ini<br />
nominal</th>
</tr>
<tr>
<th></th>
<th>tially; 2.7 watts stabi</th>
</tr>
<tr>
<th></th>
<th>lized</th>
</tr>
<tr>
<th>STANDBY 14 watts nominal</th>
<th></th>
</tr>
<tr>
<th>CW, AM, SSB, NSK, or</th>
<th></th>
</tr>
<tr>
<th></th>
<th>FSK 36 watts nominal receive:</th>
</tr>
<tr>
<th></th>
<th>45 watts nominal trans</th>
</tr>
<tr>
<th></th>
<th>mit</th>
</tr>
<tr>
<th>Rf power output 0.1 watt (pep) nominal</th>
<th></th>
</tr>
<tr>
<th>Type of receiver Superheterodyne with tri</th>
<th></th>
</tr>
<tr>
<th></th>
<th>ple conversion</th>
</tr>
<tr>
<th>Receiver intermediate fre</th>
<th></th>
</tr>
<tr>
<th>quency First, 20 or 30 MHz</th>
<th></th>
</tr>
&#10;</tbody>
</table>

\(2\) Amplifier, Radio Frequency AM-3349/ GRC-106. AM-3849/GRC-106 is a linear radio-

Bandwidth.............. 3.2 kHz as established by

Second, 2.85 MHz Third, 1.75 MHz crystal filter frequency power amplifier. Its final stage matches a 15-foot whip antenna.

Number of electron tubes... 3 Number of transistors .... 10

Frequency range ......... 2.0 to 29.999 MHz

Input impedance......... 50 ohms

Output impedance (when antenna coupler assembly 2A3 is properly tuned):

Output No.1 .......... 50 ohms

Output No.2.......... To match 15-foot whip an tenna

Rf power input........... Nominal 0.1 watt (pep); maximum 0.125 watt (pep)

Primary voltage ......... 27 +3 volts direct current

Power requirements:

Standby .............. 250 watts (maximum) Operate............... 250 watts (maximum)

Transmit:

Two-tone ........... 1,000 watts (nominal)

Voice ............... 800 watts (average) Power output:

Ssb ................5. 400 watts (pep) +2, -1 decibel

Compatibleam ........ 400 watts (pep) +2, -1 decibel (carrier is at nominal 70 watts) CW orFSK ........... 200 watts (average) nom inal 2, -1 decibel

Antenna ................ 15-foot whip (nominal 50 ohms)

Effective range .......... 50 miles (80.45 kilometers)

nominal (groundwave); 100 to 1,500 miles (skywave), depending on terrain, frequency, antenna, time and atmospheric conditions

### 3—9. Power Supply PP—4763A/GRC

a\. Use. Power Supply PP-47638A/GRC (fig. 3-10) converts either 115 or 230 volts alternating current (ac) to direct current (dc) to provide a power source for any type of load within its voltage and current rating.

b\. Technical Characteristics.

Power input:

Voltage............... 115 volts +10 % at 47 to 63

Hz, or 230 volts +10% at 47 to 63 Hz

Phase ................ Single

Current (full load) ...... 23 amperes at 115 volt input; 11.5 amperes at

230 volt input

Power output:

Voltage............... Variable from 27 to 29 volts dc (28-volt operation)

Current (full load) ...... 50 amperes, continuous

Ripple voltage ......... 10% (root-mean-square)

Voltage regulation ..... +0.5 % Surrounding operating temperature........... -49% (-20%) to 131° (55 TC)

[Figure, page 22]

[Figure, page 23]

RT-834/GRC

[Figure, page 23]

AM—3349/GRC-106

[Figure, page 23]

3-12 Figure 3-9. Radio Set AN/GRC-106A.

Meters: Output current meter, type MRS6WOS0DCAAR .. 0 to 80 amperes Output voltage meter, type MRS6WOSODCVVR .. 0 to 50 volts Solid-state Devices: Semiconductor device, diode................. 24 each Transistor ............ 4 each Semiconductor device, controlled rectifier.... 3 each

### 3—10. Regulator, Voltage CN—514/GRC

a\. Use. Regulator, Voltage CN-514/GRC (fig. 3-11) provides regulated ac power from either a central power source or an engine generator set.

6\. Technical Characteristics.

Input: Voltage ............... 95 to 135 volts Frequency ............ 47.5 to 63 Hz Output Automatic regulation ... 115 volts +1% Current............... 0 to 43 amperes Capacity ................ 5 kilovolts EfÏciency ............... Better than 98 %

### 3—11. Antenna Group AN/TRA-37

a\. Use. Antenna Group AN/TRA-37 (fig. 3-12) is intended for use as the transmitting and receiving elements in a tactical tropospheric communication system. It includes two 10-foot diameter, horn fed parabolic reflectors. One is used for transmitting and receiving. The other is used only for receiving.

b\. Technical Characteristics.

Type ................00. Horn-fed, 10 foot parabolic reflector Feed system............. Single horn, orthogonally polarized Horn-polarization isolation 40 dB Frequency range ......... 4.4 to 5.0 GHz Beamwidth.............. 1.5° nominal Gainat5.0GHz ......... 40 dB Gain at 4.4GHz ......... 39 dB Power handling capacity .. 2 kW cw at maximum vswr Vewr ..............0000. 1.5 maximum First sidelobe response.... At least 19 dB down Transmission line: Type ................. WR-187 flexible waveguide Attenuation between 4.4 and5.0GHz........... 1 dB per 25 ft Elevation adjustment range................. -5°to +15° Azimuth adjustment range 130° Positioning controls ...... Manually operated Isolation between channels 40 dB minimum Operational environment: Wind velocity ......... 50 mph Ice loading............ 1/2-inch thick coating

[Figure, page 24]

ELS895-—14-TM—I0

Figure 3-10. Power Supply PP-4768A/GRC.

[Figure, page 25]

Figure 3-11. Regulator, Voltage CN-514/GRC.

Temperature range ..... -65 °F (-50°C) to +155°F (+70° C) Survival environment: Wind velocity ......... 75 mph Ice loading ............ 1/2-inch thick coating Antenna height.......... 15 feet (to vertex of an tenna)

### 3—12. TA—312/PT and LS—147C/FI

Each assemblage contains local communication facilities. These facilities may be interconnected with field wire between assemblages to establish a means of direct communications within an area communication system.

- a\. Telephone Set TA-312/PT. The TA-312/PT (less carrying case) is mounted as shown in A, figure 3-13. The telephone cord shown connected to the binding posts is not part of the TA-312/PT, but is supplied with each assemblage. The TA-312/PT is used to provide two-way radio communications between assemblages or locations containing other TA-312/PT's.
- 6\. Intercommunication Station LS-147C/FI. The LS-147C/FI shown in B, figure 3-13 is a two-

way voice communication facility. It may be used between assemblages (connected by field wire) or locations containing other LS-147/FI's.

### 3-13. Transmission Cable and Test Set, Telephone AN/PTM-7

- a\. Cable Assembly, Special Purpose, Electrical CX-4245/G or CX-11230/G (transmission cable) is required for pcm cable transmission between assemblages containing TD-204/U's or TD-754/G's. The transmission cable can be installed on the ground (including submerging in up to 3 feet of water), or installed on poles or trees. When the transmission cable is used, a Restorer, Pulse Form TD-206/G (para 3-3) must be used at every l1-mile interval, and a Multiplexer TD-204/U (para 3-1) or TD-754/G (para 3-2) must be used at every 40-mile interval.
- b\. Test Set, Telephone AN/PTM-7 (fig. 3-14) is required by a lineman to maintain the pcm transmission cable. The AN/PTM-7 is used in conjunction with the TD-204/U or TD-754/G to localize troubles in a pcm transmission cable.

[Figure, page 26]

Figure 3-12. Antenna Group AN/TRA-37.

[Figure: Figure 3-19. Telephone Set TA-312/PT and Intercommunication Station LS-147C/FI.]

[Figure, page 28]

Figure 3-14. Test Set, Telephone AN/PTM-7.

# CHAPTER 4 — ASSEMBLAGE DESCRIPTION AND DATA

### 4—1. General Characteristics

- a\. The assemblages of the Tropospheric Scatter Tactical Radio Relay System are air or vehicular transportable. These assemblages utilize fully insulated and weatherproof modified lightweight field and mobile shelters of aluminum stressed skin foam-core construction. Chart 4-1 indicates the shelter type number, and the shelter facility type number (modified shelter) for each assemblage and the type of vehicle required for transportation.
- b\. The dimensions of the shelter facilities are the same as the shelter and are provided in chart
- c\. All components of the assemblages are mounted in equipment racks that are secured to the floor and walls of the shelter facilities. Mounting and storage facilities are provided in each assemblage for storing signal and power cable reels and spare parts. Fluorescent light fixtures are mounted on the ceilings of the assemblages to provide primary lighting. Incandescent lights provide lighting when the temperature is too low for the fluorescent lights to operate. The lighting in each assemblage may be controlled by a door interlock for blackout operations, or bypassed if blackout conditions are not required. All signal and power connections are made through entrance boxes and routed through ductwork on the walls of the assemblages. Each assemblage has facilities for local telephone and intercommunication facilities. The interior temperature of the assemblages may be maintained relatively constant by the heaters and exhaust blowers, and by the use of trailer-mounted air conditioners. Exterior views of each assemblage are provided in figures 4-1 through 4-7.
- d\. Power (115 +11.5 volts, 50 to 60 Hz, single phase) for any of the assemblages may be supplied from a central power source or from an appropriate trailer-mounted power source. The trailer-mounted power source associated with each assemblage is indicated in chart 4-3.

Chart 4-1. Shelter Characteristics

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
<th>Shelter<br />
type No.</th>
<th>Shelter facility<br />
type No.</th>
<th>Assemblage<br />
type No.</th>
<th colspan="3">Vehicle<br />
(ton)</th>
</tr>
&#10;<tr>
<td></td>
<td>S-318/G | S-800/TCC-60</td>
<td>AN/TCC-60</td>
<td>3/4</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>S-280/G | S-801/TCC-61</td>
<td>AN/TCC-61</td>
<td>2-1/2</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>S-250/G | S-381/TCC-69</td>
<td>AN/TCC-69</td>
<td>1-1/4</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>S-250/G | S-336/TRC-112 | AN/TRC-112</td>
<td></td>
<td>1-1/4</td>
<td></td>
<td></td>
</tr>
<tr>
<td></td>
<td>S-280/G | S-338/TRC-121 | AN/TRC-121</td>
<td></td>
<td>2-1/2</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

Chart 4-2. Shelter Dimensions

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
<th>Shelter</th>
<th>[</th>
<th>Maximum outside dimensions (in.)</th>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<th>type No.<br />
|</th>
<th></th>
<th>wi</th>
<th colspan="2">Depth</th>
<th></th>
</tr>
&#10;<tr>
<td>S-250/G</td>
<td></td>
<td></td>
<td>710</td>
<td></td>
<td></td>
</tr>
<tr>
<td>S-280/G</td>
<td></td>
<td></td>
<td colspan="3">83</td>
</tr>
<tr>
<td>§-318/G</td>
<td></td>
<td></td>
<td>68</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

Chart 4-3. Power Sources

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
<th>Nomenclature</th>
<th></th>
<th>Assemblage</th>
</tr>
<tr>
<th>Generator</th>
<th>Set,</th>
<th>Gasoline</th>
<th>AN/TCC-60 or</th>
</tr>
&#10;<tr>
<td>Engine,<br />
PU-628/G</td>
<td>Trailer</td>
<td>Mounted</td>
<td>AN/TCC-69</td>
</tr>
<tr>
<td>Generator<br />
Engine,<br />
PU-629/G</td>
<td>Set,<br />
Trailer</td>
<td>Gasoline<br />
Mounted</td>
<td>AN/TCC-61</td>
</tr>
<tr>
<td>Generator<br />
Engine,<br />
PU-3382A/G</td>
<td>Set,<br />
Trailer</td>
<td>Gasoline<br />
Mounted</td>
<td>AN/TRC-112</td>
</tr>
<tr>
<td>Generator<br />
Engine,<br />
PU-405/G</td>
<td>Set,<br />
Trailer</td>
<td>Gasoline<br />
Mounted</td>
<td>AN/TRC-121</td>
</tr>
</tbody>
</table>

### 4—2. Terminal Sets, Telephone AN/TCC— 60 and AN/TCC-69

a\. Use. Terminal Set, Telephone AN/TCC-60 or AN/TCC-69, in combination with Radio Terminal Sets AN/TRC-112, AN/TRC-121, and Terminal Telephone AN/TCC-61, will supplement a 24-channel tropospheric scatter system. Typical applications of the AN/TCC-60 or AN/TCC-69 are shown in B, figure 6-2. Interiors of the AN/TCC-60 are shown in figures 4-8 through 4-10. Interiors of the AN/TCC-69 are shown in figures 4-11 through 4-15.

### b. Major Characteristics.

|                               |
|-------------------------------|
| Possible system applications: |
| 12-channel cable terminal 2   |
| 24-channel cable terminal \|  |
| Power consumption (maximum):  |
| AN/TCC-60 Lee 2,630 watts     |
| AN/TCC-690005. 2,910 watts    |
| Weight:                       |
| AN/TCC-600005. 2,100 lbs      |
| AN/TCC-6905. 2,300 Ibs        |

### 43. Terminal Set, Telephone AN/TCC-61

a\. Use. Terminal Set, Telephone AN/TCC-61 (fig. 4-2), in configuration with Telephone Terminals AN/TCC-60/69 and Radio Terminal Sets AN/TRC-112/121, can be part of a complete tropospheric scatter terminal. Tactical tropospheric transmissions with a 24-channel trafÏc capacity can be provided for Army Command Systems. Figure 6-2 shows the

AN/TCC-61 in application with cable and radio communications. Interiors of the AN/TCC-61 are shown in figures 4-16 through 4-18.

b\. Major Characteristics.

|                               |           |
|-------------------------------|-----------|
| Possible system applications  |           |
| 12-channel cable terminal 8   |           |
| 24-channel cable terminal 4   |           |
| Power consumption 6,086 watts |           |
| Weight0 002                   | 2,875 lbs |

### 4-4. Radio Terminal Set AN/TRC—112

a\. Use. Radio Terminal Set AN/TRC-112 (figs. 4-4 and 4-5) can be part of a complete tropospheric scatter terminal when employed with Radio Terminal Set AN/TRC-121 and Telephone Terminals AN/TCC-60/69, or AN/TCC-61. A typical, tropospheric scatter terminal configuration with a 24-channel capacity is shown in figure 6-2. Interiors of the AN/TRC-112 are shown in figures 4-19 through 4-24.

|                                         |
|-----------------------------------------|
| b\. Major Characteristics.              |
| Power consumption (maximum) 6,045 watts |
| Weight 000200 1,580 Ibs                 |

### 4-5. Radio Terminal Set AN/TRC—121

a\. Use. Radio Terminal Set AN/TRC-121 (figs. 4-6 and 4-7) provides split-terminal facilities in an Army and Corps Command System. When configured with Telephone Terminals AN/TCC-60/69 or AN/TCC-61, 24-channel tactical tropospheric scatter communications can be established. A typical scatter-terminal configuration is shown in figure 6-2. Interiors of the AN/TRC-121 are shown in figures 4-25 through 4-29.

6\. Major Characteristics.

|                                          |                        |
|------------------------------------------|------------------------|
| Power consumption (maximum) 14,180 watts |                        |
| Weight                                   | 2.0.20 e eee 5,150 Ibs |

[Figure, page 32]

Figure 4-1. Terminal Set, Telephone AN/TCC-60, exterior views.

[Figure, page 33]

Figure 4-2. Terminal Set, Telephone AN/TCC-61, exterior views.

[Figure, page 34]

[Figure, page 34]

» Figure 4-3. Terminal Set, Telephone AN/TCC-69 exterior views.

ELS89S— 959-10-TM—17

[Figure, page 35]

Figure 4-4, Redio Terminal Set AN/TRC-112, front roadside view.

[Figure, page 36]

Figure 4-5. Radio Terminal Set AN/TRC-112, rear curbside view.

[Figure, page 37]

Figure 4-6. Radio Terminal Set AN/TRC-121, front curbside view.

[Figure, page 38]

EL5895-459-14-TM—2)

Figure 4-7. Radio Terminal Set AN/TRC-121, rear curbside view.

[Figure, page 39]

Figure 4-8. Terminal Set, Telephone AN/TCC-60, interior front view.

[Figure, page 40]

[Figure, page 41]

[Figure, page 41]

[Figure, page 42]

Figure 4-11. Terminal Set, Telephone AN/TCC-69, interior front view.

[Figure, page 43]

Figure 4-12. Terminal Set, Telephone AN/TCC-9, interior front roadside view.

[Figure, page 44]

[Figure, page 45]

Figure 4-14. Terminal Set, Telephone AN/TCC-€8, interior front curbside view.

[Figure, page 46]

[Figure, page 47]

Figure 4-16. Terminal Set, Telephone AN/TCC-61, interior front view, less TSEC/KG-97's.

[Figure, page 48]

[Figure, page 48]

[Figure, page 48]

[Figure, page 49]

[Figure, page 50]

ELSe95—459-—14—TM-3S

Figure 4-19. Radio Terminal Set AN/TRC-112, interior front view.

[Figure, page 51]

Figure 4-20. Upper interior roadside front view, AN/TRC-112.

[Figure, page 52]

Figure 4-21. Radio Terminal Set AN/TRC-112, interior front curbside view.

[Figure, page 53]

Figure 4-22. Interior curbside front wall, AN/TRC-112.

[Figure, page 54]

Figure 4-23. Radio Terminal Set AN/TRC-112, interior upper rear curbside view.

[Figure, page 55]

Figure 4-34. Radio Terminal Set AN/TRC-118, interior lawer rear curbside view.

[Figure, page 56]

Figure 4-25. Radio Terminal Set AN/TRC-121, interior front view, packaged for shipment.

[Figure, page 57]

Figure 4-98. Radio Terminal Set AN/TRC-121, interior front roadside view.

[Figure, page 58]

Figure 4-27. Radio Terminal Set AN/TRC-121, interior rear roadside view.

## TM 11-5895—459_14

[Figure, page 59]

Figure 4-28. Redio Terminal Set AN/TRC-121, front curbside view.

[Figure, page 60]

Figure 4-29. Radio Terminal Set AN/TRC-121, interior rear curbside view.

# CHAPTER 5 — ASSEMBLAGE CAPABILITIES

### 5—1. General

The components of the Tropospheric Scatter Tactical Radio Relay System can be configured to meet Army and-Command Corps communication requirements. A block diagram of a typical two station, tropospheric scatter communications link is shown in figure 5-1. Each assemblage in the system contains specified quantities of components (table 6-1) to allow maximum versatility and satisfy definite requirements for any practicable 24-channel tropospheric system. The capabilities of each assemblage are indicated in paragraph 5-2 through 5-5.

### 5—2. Terminal Sets, Telephone AN/TCC— 60 and AN/TCC-69

The two equipment sets of the AN /TCC-60/69 can be arranged to provide one 24-channel cable terminal facility supplementing radio terminal facilities in a tropospheric system as shown in figure 5-2.

5S—3. Terminal Set, Telephone AN/TCC-61 Tha eight equipment sets of the AN/TCC-61 can be arranged to provide four 24-channel cable terminal facilities supplementing radio terminal facilities in a tropospheric system as shown in figure 5-2.

### 5§—4. Radio Terminal Set AN/TRC—112

Radio Terminal Set AN/TRC-112, basically consisting of Radio Sets AN/GRC-143 and AN/GRC-106A, can provide tactical tropospheric communications over distances up to 100 miles, with teletypewriter communications up to 200 miles. It can transmit up to 24 voice channels, data, or teletypewriter signals in conjunction with standard military multiplex equipment.

5—5. Radio Terminal Set AN/TRC—121 Radio Terminal Set AN/TRC-121 employs two equipment sets which can provide split terminal facilities in a tropospheric scatter system. Basically consisting of Radio Set AN/GRC-143 and AN/GRC-106A, it has a trafÏc capacity of 24 channels in configuration with standard military multiplex equipment.

[Figure, page 63]

'YM}\] SuOsOOPUNWUCS 'sEEIB0e GsoYPoodols "BoTsEES OM pooh 'J-9 sunDy

[Figure, page 64]

Figure 5-2. Component arrangements for 12- and 24-channel cable terminal facilities, block diagram.

# CHAPTER 6 — SYSTEM DESCRIPTION AND ENGINEERING

## Section \|. DESCRIPTION AND DATA

### 6—1. Purpose and Use

- a\. Purpose. The Tropospheric Scatter Tactical Radio Relay System provides compatible circuitry for the 24-channel transmission of voice, data, or telegraph signals. The signal range can be up to 200 miles, depending upon type of transmission.
- 6\. Use. The Tropospheric Scatter Tactical Radio Relay System is primarily used to connect adjacent Corps and Commands. It may also be used between Corps and TASCOM (fig. 6-1).

### 6—2. System Assemblages

Table 6-1 lists the assemblages, major components and their primary employment, within the

Army Tactical Communications System (ATACS). The quantities of the listed major components are to allow for, and satisfy, the requirements of a 24-channel tropospheric system.

### 6-3. Capabilities and Limitations

Transmission medium ..... Single two-way radio and cable Cable transmission:

Maximum length ....... 240 miles

Unattended repeater (TD-206/G).......... 1-, 1/4-, 1/2-, or 3/4 mile intervals

Radio transmission

Frequency............ 4,400 to 6,000 MHz Range................ Up to 200 miles with teletypewriter communications

## Section fl. SYSTEMS ENGINEERING \|

### 6—4. General

- a\. Scope. The information in this section covers communications planning and antenna siting procedures for the purpose of planning and siting atropospheric scatter radio system. The tropospheric scatter system permits communication between sites when a direct line-of-sight path between antennas is obstructed by hilly or mountainous terrain or by the curvature of the earth.
- b\. Basic Principles of Tropospheric Scatter Propagation. The radio site transmitting antenna radiates a narrow beam of microwave energy directed toward the horizon, through the troposphere. The troposphere is that portion of the earth to heights of about 11 kilometers (approximately 6.8 miles). The narrow viewing angle, antenna beamwidth, of the receiving antenna is also directed toward the horizon. Communication is effected by means of the common scatter volume in the troposphere as seen by both antennas. This volume is formed by the intersecting transmit and receive antenna beam paths. The transmit antenna transmits energy into this common volume and the receiving antenna derives energy from it.

### 6-5. Requirements for Communications Planning and Antenna Siting Procedures

Complete planning and antenna siting procedures include coverage of the following subjects in the order listed.

- a\. Site considerations (para 6-6).
- 6\. Performance prediction (para 6-7).
- c\. Antenna placement, assembly, and orientation (para 6-11).

### 6—6. Site Considerations

- a\. Distance Between Sites. A typical distance between sites is 100 miles. The accuracy of performance predictions for distances over 100 miles decreases with increased distances.
- b\. Accessibility. The proposed site must be accessible from the air or road so that the equipment can be moved in and out with minimum difficulty. Accessibility of fuel, water, and food must be considered and coordinated with support organizations. Topographical maps and field surveys will aid in determining if the area is accessible.
  - c\. Terrain.
- \(1\) Avoid locations near powerlines or electrical noise sources.
- \(2\) Antenna elevation angles (para 6-9f) depend on the height of obstructions that must be cleared by the antenna beam path and will be less than 2 degrees. The smaller the antenna elevation angle, the more preferable the condition.
- \(8\) Avoid a location that will result in vegetation in the beam path of the antenna.
- \(4\) Locate the antenna on hardpacked or rocky ground. The ground must be suitable for accepting the emplacement of ground anchors.

[Figure, page 67]

———— MEDIUM GAP SYSTEM

EL 6696-—460-14-TH-46

Figure 6-1. Typical employment of tropospheric scatter tactical radio relay system in tactical field Army.

[Figure, page 68]

"2)/PSL-GL UNM Qaqsedavyqorsequs ,, jsuondo,

[Figure, page 70]

Figure 6-3. Propagation of tropospheric scatter radio signals.

### 6—7. Performance Prediction

Prior to movement and placement of the equipment, a performance prediction of the proposed siting should be made. To predict performance of a circuit between two sites, the systems planner must know what the expected received signal level will be. The signal level at the receiver input terminals is the difference between the effective transmitted power and the propagation losses. These factors are discussed in the following paragraph. A detailed procedure for determining circuit reliability and hence the feasibility of a proposed system is described in paragraph 6-9.

### 6—8. Propagation Losses

The following factors must be considered when calculating circuit reliability:

a\. Basic Propagation Loss (BPL ). This is the signal degradation inherent in tropospheric radio transmission. The expression for BPL is:

BPO = free space loss & scatter loss

= 20 log F + 20 log D + 37 + scatter loss

<sup>D</sup> = path length in miles

F = frequency in MHz.

In other words, BPL is directly related to the operating frequency, the distance between terminals and the scatter loss—the additional deterioration of signal strength incurred as the signal scatters from the common volume (fig. 6-3). The scatter loss can vary as follows:

\(1\) The angle at which the antenna must be aimed to clear the horizon is called the horizon angle. If the surface of the earth is smooth, the antenna is aimed along the tangent to earth's surface, and the horizon angle is zero. This is the condition assumed when figuring basic propagation loss. When there is an obstruction in front of the antenna, such as a hill or mountain, the antenna must be aimed at a higher angle to clear the horizon. This increases the scatter angle and raises the height of the scatter volume, as shown in figure 6-4. An increase in either of these circuit features increases the scatter loss for the circuit. This increase in loss must be added to the basic propagation loss.

\(2\) If the antenna is located on a site higher than the terram in the foreground, it can be aimed

[Figure, page 70]

¥, = HORIZON ANGLE AT TRANSMIT SITE

¥, = HORIZON ANGLE AT RECEIVE SITE

@, = SCATTER ANGLE WITH SMOOTH EARTH

6, = SCATTER ANGLE WITH RAISED HORIZON h, = HEIGHT OF SCATTER VOLUME WITH SMOOTH EARTH he = HEIGHT OF SCATTER VOLUME WITH RAISED HORIZON

EL 5895-459-14-Tm-53

Figure 6-4. Effect of obstacles on horizon angle.

down from a zero horizon angle. This negative horizon effect is shown in figure 6-5. When the horizon angle is negative, the scatter angle and the height of the scatter volume are decreased. This results in a circuit loss that is less than the basic propagation loss.

\(8\) If the antenna at one site is aimed at a certain angle to clear the horizon, the scatter angle and height of the scatter volume are increased a corresponding amount from zero angle conditions. An increase in horizon angle at the other site will also cause a corresponding increase in scatter angle and height. The total effect of horizon angles on circuit loss depends on the sum of the horizon angles. The effect of horizon angles decreases with circuit length because the fractional increase in scatter angle for a given change in horizon angle is much greater at the shorter distances.

[Figure, page 71]

¥, = ELEVATION ANGLE AT TRANSMIT SITE (NOTE)

V, » ELEVATION ANGLE AT RECEIVE SITE (NOTE)

@, = SCATTER ANGLE WITH SMOOTH EARTH

8, = SCATTER ANGLE WITH RAISED SITE ELEVATIONS h, = HEIGHT OF SCATTER VOLUME WITH SMOOTH EARTH he \* HEIGHT OF SCATTER VOLUME WITH NEGATIVE ELEVATION ANGLES

NOTE:

NEGATIVE ELEVATION ANGLES RELATIVE TO SITE EARTH TANGENT. EL 5095-459-14-TM-54

Figure 6-5. Negative horizon angles.

- b\. Fading. Variations in signal strength occur constantly due to rapid changes in the scatter volume. Signal strength also varies seasonally because of changes in the general conditions of the troposphere.
- c\. Aperture-to-Medium Coupling Loss. To offeet the large losses discussed above, large highgain parabolic antennas are employed. However, as the size of the antennas increases, a phenomena, known as aperture-to-medium coupling loss, occurs. This loss is due to the reduction of scatter volume as shown in figure 6-6.

### 6-9. Tropospheric Scatter Systems Engineering

The following procedures will aid in the calculation of system reliability. In most cases the mathematical values of the applicable formulas have been plotted on graphs and nomograms. The end result is merely an estimate and should not be construed as an absolute figure. Complete table 6-2 according to the procedures in a through o as follows.

- a\. Circuit Path Length. Record the distance (in miles) between the proposed terminals in the space provided in item 1.
- 6b. Operating Frequency. In item 2 of table 6-2, enter the proposed frequency (in GHz) to be used.
- c\. Sum of Horizon Angles. The horizon angle can be determined by using a transit at each site and sighting along the circuit path. Another method, which eliminates the need of visiting the proposed site is described below:
- \(1\) Consulting a topographical map of the proposed circuit prepare a path profile chart showing the location and elevation of each antenna and all high and low points between the two sites.
  - \(2\) Draw a line from the center of site A's

[Figure, page 71]

NOTE: AS ANTENNA SIZE (ANO GAIN) INCREASES, THE BEAM BECOMES NARROWER, AS THE BEAM BECOMES NARROWER, THE SIZE OF THE SCATTER VOLUME DECREASES GIVING US A LOSS KNOWN AS APERATURE -TO- MEDIUM COUPLING LOSS.

Et 5695 ~- 459-14-Tm-55

Figure 6-6. Aperture-to-medium coupling loss.

PATH CHARACTERISTICS "LCireuit Path Length .........cccccccc cece eee eee eee eee ee eee eee ee eee esses tees eee e eee e eee e nets Miles 2 Operating Frequency .......... ccc ccc cece cece eee ee eee cece eee renee ee tent ee eee sence ences eeeeenes GHz 3 Sum of Horizon Angles .......... ccc cece ec cee cece eee ee eee eee eee eee nee e eee teen etna eee e seer eenes degrees EFFECTIVE TRANSMITTER POWER 4 Transmitter Power ............ cece e ccc ee cere te cee cece eee e ee te eee cate ee eee eee e eee eee esas ee eeeeeees \_\_ 60 dBm 5. Antenna Gain (Gain over Jsotropio Antenna) ........... cece eee e cee cee cece reece eee renee ren eeeneeees dB 6 Antenna Beamwidth 2.0... 0. ccc ccc ccc ccc ccc ccc ccc creme tee eee eect eee eee tee eee eee sees teen eenes degrees 7. Transmission Line Los ........ 0. ccc ct cc cece eee ee eee eee eee eee eee tees eee teen seen eee eeeeeees 10 dB 8 Total Effective Transmitted Power ........... ccc ccc ccc cee cece cece eee a eee eee eee e ee ee seen sees seees dBm PROPAGATION LOSS 9. Basic Propagation LOSS ......... cece cece ccc cee cee cee eee eee eee eee eee eee e eee renee neste sete ee eeeeeaes dB 10. Horizon Angle Loss........ ccc ccc ccc cc cece eect ce ee en eee ee eee ee ee tee eee eee eee eee eee ee ees eneees dB 1L Aperture-to-Medium Coupling Loss ........... ccc cece crete cere cence erect etter enter eet ee ee eee erences dB 12. Total Propagation Loss ......... ccc ccc ccc cece ee tenet e eee eee ee ee eee ee ee eee eee ee ee tense eee eees dB 13 Predicted Median Signal\] Level ....... 0... ccc ccc ce cc ccc ce ce cece ence eee ence ee eee ee eee e eee eeeees dBm SIGNAL LEVEL REQUIRED FOR THRESHOLD 14. Required Signal\] Level For Threshold ............ ccc ccc cree cc eer e nce e eee teen ence reer esses eeees eens dBm

For 12 channel, single Rec. insert -100 in 14 above.

For 12 channel, combiner operation w/equal signals, insert -103 in 14 above.

For 24 channel, single Rec. insert -97 in 14 above.

For 24 channel, combiner operation w/equal signals, insert -100 in 14 above.

## FADE MARGIN

15\. Difference Between Level Required for Threshold and Predicted Median Level ........... ccc cc ccc ccc cc ccc cece ence eect neces eee see eeneeeeaee dB CIRCUIT RELIABILITY

16\. Percentage of Time Reception can be Expected 0.0.0... ccc ccc cect cect erence eee ee ences eesceeeees % which the beam must pass without intersecting miles. Find the corresponding horizon angle.

- \(3\) Determine the distance from site A to the sum in the space provided in item 3.
- at the tangent point and the elevation of the an- \_\_ been converted to 60 dBm and entered in item 4. tenna. (Always subtract antenna height from ter- e. Antenna Gain and Beamwiadth. Referring to rain height, observing whether the result is a posi- figure 6-8, find the directive gain of the antenna tive or negative number.) Depending on the dis- (expressed in dBs) corresponding to the reflector vance computed in (3) above, use either Aor Bof diameter (10 feet) and the operating frequency figure 6-7; use A when the distance is lessthan 14.5 (item 2) and record this value in item 5. Find the

antenna tangent to the highest obstacle over miles; use B when the distance is greater than 14.5

- any other obstacle depicted on the path profile (5) Repeat steps (2) through (4) for site B. Add chart. the two horizon angles together and record the
- tangent point described in (2) above. d. Transmitter Power. The nominal power output (4) Find the difference between the elevation for the T-96 /GRC-143 is 1,000 watts. This value has
  - 

[Figure, page 72]

Figure 6-7@. Horizon angle determination curves (part 1 of 2)

[Figure, page 73]

Figure 6-7 @. Horizon angle determination curves (part 2 of 2)

beamwidth directly opposite the gain and record this value in item 6. \|

- f\. Transmission Line Loss. The attenuation of the signal by the transmission line (WR-187 flexible waveguide) is 1 dB/25 feet. This value has already been recorded in item 7.
- g\. Total Effective Transmitter Power. The effective power is equal to the transmitter power (item 4) plus the antenna gain (item 5) minus the transmission line losses (item 7). Record this total in the space provided in item 8.
- h\. Basic Propagation Loss. First calculate the loss at 1,000 MHz. Apply the circuit length (item 1) to either the large graph or the inset shown in figure 6-9. Read the loss along the left margin. To correct for the difference between the operating frequency (item 2) and 1,000 MHz, use the grap <sup>h</sup> shown in figure 6-10. Add these two losses and put the sum in the blank provided in item 9.
- i\. Horizon Angle Loss. Apply the sum of the horizon angles (item 3) to the graph in figure 6-11 and use the plotted line corresponding to the proposed circuit path length (item 1) to determine horizon angle loss. If this value is negative, consider it as a gain. Record the result in item 10.
- j\. Aperture-to-Medium Coupling Loss. Referring to figure 6-12, find the scatter angle (for a smooth earth surface) corresponding to the proposed circuit path length (item 1). To this value add the sum of the horizon angles (item 3). Using a straight edge, draw a line from the sum of these angles to the position on the righthand scale

<!-- -->

- representing the antenna beamwidth (item 6). Find the point at which this line intersects the center scale and record that value in the space provided in item 11.
- k\. Total Propagation Loss. Add the losses incurred in items 9 through 11 and record the sum in item 12. Remember that a negative horizon angle will give an effective gain. Such a gain should be subtracted from the losses.
- l\. Predicted Median Signal Level. Subtract the total propagation loss (item 12) from the total effective transmitted power (item 8) giving the predicted strength of the signal at the input to the distant receiver. This figure will have a negative value in dBm, thus representing a small fraction of a milliwatt. Record this value in item 13.
- m\. Required Signal Level for Threshold. The minimum signal strength which can be detected by the R-1287/GRC-143, allowing for internally generated noise is -224.5 dBm. This figure has already been entered in item 14.
- n\. Fade Margin. The fade margin is the difference (in dBs) between the predicted median signal level (item 13) and the signal strength required for threshold (item 14). This figure, to be entered in item 15, represents the safety margin that allows reception of the signal if it should dip below the predicted level.
- o\. Circuit Reliability. This value represents the percentage of time that signal reception can be expected. To calculate circuit reliability, apply the fade margin (item 15) to the graph in figure

tr U.S. GOVERNMENT PRINTING OFFICE: 1977-765010/292

[Figure, page 74]

Figure 6-8. Antenna gain and beamwidth.

- 6-13. Record the result in item 16 and compare it to the reliability standards cited in 6-9p.
- p\. Standards of Reliability. The required reliability for a tropospheric scatter system depends on the type of service desired. These are:

\(1\) Multichannel voice only: 98 .00 % (2) Teletypewriter: 99.90 % (3) Data: 99.99 %

If the proposed circuit meets these reliability standards, install and align the system as described in paragraphs 6-10 and 6-11. If the circuit fails to achieve the above standards, the systems planner should consider the relocation of the proposed sites.

### 6-10. System installation, Assembly, and Line-Up

After the performance prediction has been calculated and approved, system components may be installed. Consult the appropriate technical manuals for installation, assembly, and line-up procedures. Refer to the site considerations described in para 6-6.

### 6—11. Antenna Assembly and Orientation

The antenna must be situated and assembled according to the procedures covered in TM 11-5985-324-15 and in conformance with the site considerations described above. Prior to orientation, it is required that all antenna associated equipment be installed and ready for operation.

a\. Coarse Orientation. Using the procedures in TM 11-5985-324-15, each antenna must be adjusted to the elevation angles calculated in 6-9c. Each antenna must be oriented to the proper

[Figure, page 74]

Figure 6-9. Free space attenuation at 1,000 MHz.

[Figure, page 75]

Figure 6-10. Correction table for free space attenuation at frequencies between 4.4 and 5.0 GHe.

bearing as determined through the use of topographical maps. Make certain that the topographical map declination diagram as concerns true north, grid north, and magnetic north is taken into account when the antennas are adjusted for azimuth setting.

6b. Fine Orientation. After coarse antenna adjustments have been inade, order-wire communications may be established between sites. Refer to procedures described in TM 11-5820-595-12 and adjust antenna orientation for maximum indications on the antenna alignment meters.

[Figure, page 75]

Figure 6-11. Horizon angle loss.

[Figure, page 76]

Figure 6-12. Calculation of aperture-to-medium coupling loss.

[Figure, page 77]

Figure 6-13. Circuit reliability.

# CHAPTER 7 — MAINTENANCE CONCEPT

### 7-1. General

- a\. The maintenance concept for the Tropospheric Scatter Tactical Radio Relay System provides maximum utilization of the system with minimum downtime. An assemblage technical manual is provided with each assemblage to provide complete installation and operation. Troubleshooting and repair procedures are provided in the assemblage technical manual in accordance with the maintenance allocation chart. Defective items are forwarded to higher category maintenance where component technical manuals are available. The component technical manuals provide troubleshooting and repair procedures for direct support, general support, and depot maintenance personnel. No maintenance float is provided for the shelter facilities or the assemblages, but maintenance float items are stocked at direct support as required to support the authorized organizational quantities of assemblages.
- 6\. Each assemblage technical manual contains a basic issue items appendix which lists the items supplied for initial operation and for running spares. The list includes special tools, parts, and material issued as part of the major end item. The list includes all items authorized for basic operator maintenance of the equipment. End items of equipment are issued on the basis of allowance prescribed in equipment authorization tables and other documents that are a basis for' requisitioning parts.
- c\. Each assemblage technical manual also contains a maintenance allocation appendix that defines the type of maintenance authorized to be performed by the various mamtenance categories. It authorizes specific maintenance functions on repairable items and components and the tools and test equipment required to perform each function. This appendix can be used as an aid in planning maintenance operations. A \_ brief description of the authorized maintenance functions for each category of maintenance is provided in paragraphs 7-2 through 7-5.
- d\. Each assemblage is supplied with a copy of TB SIG 354 which covers the authorized maintenance and repair procedures for the shelters.

### 7—2. Organizational Maintenance

a\. Operator. An assemblage operator is authorized to perform preventive maintenance as indicated in (1) below and troubleshooting and repair as indicated in (2) below.

- \(1\) Preventive maintenance. Daily preventive maintenance is performed to insure that each assemblage will have a minimum downtime. The daily preventive maintenance procedures are outlined in the assemblage technical manual and consist of the following:
  - \(a\) Complete check for normal operation.
- \(6\) Making operational adjustments and alignments that do not require the use of test equipment and tools.
  - \(c\) External cleaning of the components.
- (dq) Visual inspection for damage, deterioration and potential trouble areas.
  - \(2\) Troubleshooting and repair.
- \(a\) Built-in test facilities in the pcm components, and operational tests of the radio, voltage regulator, telephone, intercom, and security components are used to isolate troubles to defective plug-in panels and subassemblies and parts in the components. The operator is authorized to replace parts that are designated as running spares in the basic items appendix of the assemblage technical manual.
- \(6\) The assemblage operator is authorized to replace lamps, starters, and cable assemblies in the shelter facility.
- b\. Organizational Maintenance. The organizational maintenance personnel are authorized to perform preventive maintenance as indicated in (1) below and troubleshooting and repair as indicated in (2) below.
- \(1\) Preventive maintenance. Monthly and quarterly preventive maintenance is performed to insure that each assemblage will have a minimum downtime. The monthly and quarterly preventive maintenance procedures are outlined in the assemblage technical manual and consist of the following:
- \(a\) Making operational adjustments and alignment beyond the scope of the operator.
  - \(6\) Internal cleaning of the components.
- \(c\) Complete inventory and requisitioning of all authorized items.
  - \(2\) Troubleshooting and repair.
- (a2) Authorized tools and test equipment are used to isolate troubles to defective plug-in panels (that cannot be isolated with the built-in test facilities in the components). Organizational maintenance personnel are authorized to replace

all plug-in panels or plug-in parts in a pcm component, tubes or tuning head in a radio component, tubes in the voltage regulator or mtercom components, a complete component, and replace any defective signal or power cable.

\(6\) Organizational maintenance personnel are authorized to repair skin punctures (with Fiberglass patches) of the shelter facility to render the facility weathertight, and make repairs. on the alternating-current (ac) power distribution system. Replacement of parts not in the power distribution system is limited to easily removed parts such as gaskets, door filter, etc.

### 7—3. Direct Support Maintenance

- a\. Direct support maintenance personnel use authorized tools and test equipment to make adjustments and alignments beyond the scope of organizational personnel.
- 6\. Direct support maintenance personnel are authorized to isolate troubles to and replace chassis and panel-mounted parts such as switches, fuseholders, etc., in the pcm components, but are not authorized to isolate defective parts on primted-wiring board plug-in panels. Direct support maintenance personnel are authorized to isolate troubles to and replace subassemblies or chassis mounted parts in the radio components.

## NOTE

Direct support maintenance personnel are not authorized to replace 31-pin connectors or parts mounted on printedwiring board plug-in panels of the pcm components or parts in the subassemblies of the radio components.

c\. Direct support maintenance personnel are authorized to repair all skin punctures of the shelter facility (including repair of unsound Fiberglass patches). Replacement of all parts secured with removable fasteners, such as steps, hinges, etc., is authorized.

### 7—4. General Support Maintenance

- a\. General support maintenance personnel use authorized tools and test equipment to make adjustments and alignments beyond the scope of direct support maintenance personnel.
- 6\. General support maintenance personnel are authorized to isolate trouble to defective parts (resistors, capacitors, etc.), except those which are part of throwaway type modules that are replaced as units.
- c\. General support maintenance personnel are authorized to replace all defective parts or throwaway type of modules and test the components to be sure that they meet the minimum user requirements for return to the using organization.
- d\. General support maintenance personnel are authorized to complete repair of shelter facilities within their maintenance capability, providing the repairs are sufÏciently sound and will not impair safe operating practices by using organizations.

### 7—5. Depot Maintenance

- a\. Depot maintenance personnel are authorized to overhaul or rebuild severely damaged equipment which requires shop facilities more elaborate than general support maintenance facilities.
- 6\. Depot maintenance personnel test overhauled or rebuilt equipment to insure that it functions in accordance with the Depot Maintenance Work Requirements.

[Figure, page 80]

[Figure, page 80]

21n8}7 '\[-2 <sup>39304</sup> uojssjwsuns) Aq esyndspoo 'uORBNpaw

# APPENDIX — REFERENCES

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>DA Pam 310-4</th>
<th>Index of Technical Manuals, Technical Bulletins, Supply Manuals<br />
(types 7, 8, and 9), Supply Bulletins, and Lubrication Orders</th>
</tr>
&#10;<tr>
<td>DA Pam 310-7</td>
<td>Modification Work Orders</td>
</tr>
<tr>
<td>TB 750-240</td>
<td>S-141/G,<br />
S-144/G,<br />
Repair<br />
Maintenance<br />
and<br />
Procedures<br />
for<br />
S-250/G, S-280/G, and S-318/G Type Shelters</td>
</tr>
<tr>
<td>11-5410-214-15P<br />
TM</td>
<td>Operator's, Organizational, Direct Support, General Support, and<br />
Depot Maintenance Repair Parts and Special Tools Lists: Shelter,<br />
Electrical Equipment S-250/G</td>
</tr>
<tr>
<td>11-5410-212-15P<br />
TM</td>
<td>Organizational, DS, GS, and Depot Maintenance Repair Parts and<br />
Special Tool Lists: Shelter, Electrical Equipment S-318/G</td>
</tr>
<tr>
<td>11-5410-213-14P<br />
TM</td>
<td>Operator's, Organizational, Direct Support and General Support<br />
Maintenance Repair Parts and Special Tools Lists (Including Depot<br />
Maintenance Repair Parts and Special Tools): Shelters Electrical<br />
Equipment S-280A/G (NSN 5410-00-999-6022) and S-280B/G<br />
(NSN 5410-00-117-2868)</td>
</tr>
<tr>
<td>TM<br />
11-6805-201-12</td>
<td>Operator's and Organizational Maintenance Manual Including Repair<br />
Parts and Special Tools Lists: Telephone Set TA-312/PT (TO<br />
31W 1-2PT-291)</td>
</tr>
<tr>
<td>TM<br />
11-5805-201-35</td>
<td>Direct Support, General Support and Depot Maintenance Manual<br />
Including Repair Parts and Special Tools Lists: Telephone Set<br />
TA-312/PT (TO 31W1-2PT-292)</td>
</tr>
<tr>
<td>11-5805-356-12<br />
TM</td>
<td>Operator, and Organizational Maintenance Manual Including Repair<br />
Tools List:<br />
Parts and<br />
Special<br />
Terminal,<br />
Telegraph-telephone<br />
AN/TCC-29 (including Terminal, Telegraph TH-22/TG and Con<br />
verter Telegraph-telephone Signal CV-425/U)</td>
</tr>
<tr>
<td>11-5805-356-35<br />
TM</td>
<td>Direct Support, General Support, and Depot Maintenance Manual<br />
(Including Repair Parts and Special Tools List): Terminal Tele<br />
AN/TCC-29<br />
(including<br />
Terminal,<br />
Telegraph<br />
graph-telephone<br />
TH-22/TC and Converter Telegraph-telephone Signal CV-425/U)</td>
</tr>
<tr>
<td>TM<br />
11-5805-357-15</td>
<td>Operator's, Organizational, Direct Support, General Support, and<br />
Depot Maintenance Manual Including Repair Parts and Special<br />
Tools Lists: Terminal Set Telephone AN/TCC-61.</td>
</tr>
<tr>
<td>11-5805-358-15<br />
TM</td>
<td>Operator's, Organizational, Direct Support, General Support, and<br />
Depot Maintenance Manual Including Repair Parts and Special<br />
Tools Lists: Terminal Sets, Telephone AN/TCC-60 and AN/<br />
TCC-69.</td>
</tr>
<tr>
<td>11-5805-367-12<br />
TM</td>
<td>Operator's and Organizational Maintenance Manual: Multiplexers<br />
TD-202/U, TD-203/U, TD-204/U, TD-352/U, and TD-353/U,<br />
Restorer, Pulse Form TD-206/G, and Converter, Telephone Signal<br />
CV-1548/G and CV-1548A/G</td>
</tr>
<tr>
<td>11-5805-367-25P/1-1<br />
TM</td>
<td>Organizational, Direct Support, General Support and Depot Mainte<br />
Lists:<br />
Parts<br />
Tools<br />
Multiplexer<br />
Repair<br />
Special<br />
nance<br />
and<br />
TD-202/U.</td>
</tr>
<tr>
<td>11-5805-367-25P/1-2<br />
TM</td>
<td>Organizational, Direct Support, General Support and Depot Mainte<br />
ener Repair Parts and Special Tools Lists: Multiplexer TD<br />
203/U.</td>
</tr>
<tr>
<td>TM<br />
11-5805-367-25P/2</td>
<td>Organizational, Direct Support, General Support, and Depot Mainte<br />
nance Repair Parts and Special Tools Lists: Multiplexer TD<br />
204/U.</td>
</tr>
<tr>
<td>11-5805-367-25P/3-1<br />
TM</td>
<td>Organizational, Direct Support, General Support, and Depot Mainte-</td>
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
<th></th>
<th>nance Repair Parts and Special Tools Lists: Multiplexer TD-</th>
</tr>
&#10;<tr>
<td>TM 11-5805-367-25P/3-2</td>
<td>$52/U.<br />
Organizational, Direct Support, General Support, and Depot Mainte<br />
nance Repair Parts and Special Tools Lists: Multiplexer TD<br />
353/U.</td>
</tr>
<tr>
<td>TM 11-5805-367-24P/4</td>
<td>Organizational, DS, GS, Maintenance Repair Parts and Special Tool<br />
Lists: Restorer, Pulse Form TD-206/G.</td>
</tr>
<tr>
<td>TM 11-5806-367-25P/5</td>
<td>Organizational, DS, GS, and Depot Maintenance Repair Parts and<br />
Special Tool Lists: Converter, Telephone Signal CV-1548/G.</td>
</tr>
<tr>
<td>TM 11-5805-367-35/1</td>
<td>Direct Support, General Support, and Depot Maintenance Manual:<br />
Multiplexers TD-202/U and TD-203/U.</td>
</tr>
<tr>
<td>TM 11-5805-367-385/2</td>
<td>Direct Support, General Support, and Depot Maintenance Manual:<br />
Multiplexer TD-204/U.</td>
</tr>
<tr>
<td>TM 11-5805-367-35/3</td>
<td>Direct Support, General Support, and Depot Maintenance Manual:<br />
Multiplexers TD-352/U and 353/U.</td>
</tr>
<tr>
<td>TM 11-5805-367-35/4</td>
<td>Direct Support, General Support, and Depot Malntenance Manual:<br />
Restorer, Pulse Form TD-206/G.</td>
</tr>
<tr>
<td>TM 11-5806-367-34-5</td>
<td>Direct<br />
Support<br />
and<br />
General<br />
Support<br />
Maintenance<br />
Manual:<br />
Converters, Telephone Signal CV-1548/G and CV-1548A/G.</td>
</tr>
<tr>
<td>TM 11-5805-383-12</td>
<td>Including<br />
Operator's<br />
Organizational<br />
Maintenance<br />
Manual:<br />
and<br />
Repair Parts and Special Tools List: Multiplexer TD-754/G.</td>
</tr>
<tr>
<td>TM 11-5806-383-35</td>
<td>Direct Support, General Support, and Depot Maintenance Manual<br />
Tool Lists:<br />
Including<br />
Parts<br />
Multiplexer<br />
Repair<br />
and<br />
Special<br />
TD-754/G.</td>
</tr>
<tr>
<td>TM 11-5820-520-12</td>
<td>Including<br />
Operator's<br />
and<br />
Organizational<br />
Maintenance<br />
Manual,<br />
Repair Parts and Special Tools Lists: Radio Sets AN/GRC-106 and<br />
AN/GRC-106A.</td>
</tr>
<tr>
<td>TM 11-5820-520-25P</td>
<td>Organizational, DS, GS, and Depot Maintenance Repair Parts and<br />
Special Tools List: Radio Set AN/GRC-106.</td>
</tr>
<tr>
<td>TM 11-5820-520-84</td>
<td>Direct Support and General Support Maintenance Manual: Radio Set<br />
AN/GRC-106(NSN 5820-00-167-8003) and Radio Set AN/GRC<br />
106A(NSN 6820-00-147-8005).</td>
</tr>
<tr>
<td>TM 11-5820-556-15</td>
<td>Operator's, Organizational, Direct Support, General Support, and<br />
Depot Maintenance Manual, Including Repair Parts and Special<br />
Tools Lists: Radio Terminal Set AN/TRC-112.</td>
</tr>
<tr>
<td>TM 11-5820-595-12</td>
<td>Operator and Organizational Maintenance Manual Including Repair<br />
Parts, and Special Tools Lists: Radio Set AN/GRC-143.</td>
</tr>
<tr>
<td>TM 11-5820-595-35</td>
<td>DS, GS, and Depot Maintenance Manual: Radio Set AN/GRC-148.</td>
</tr>
<tr>
<td>TM 11-5820-602-15</td>
<td>Operator's, Organizational, Direct Support and General Support<br />
Maintenance Manual Including Repair Parts and Special Tools<br />
Lists: Radio Terminal Set AN/TRC-121.</td>
</tr>
<tr>
<td>TM 11-5820-765-12</td>
<td>Operator's and Organizational Maintenance Manual: Power Supplies<br />
PP-4763/GRC and PP-4768A/GRC.</td>
</tr>
<tr>
<td>TM 11-5820-765-S5</td>
<td>Direct Support, General Support, and Depot Maintenance Manual<br />
Including Repair Parts and Special Tools Lists: Power Supply<br />
PP-4763/GRC and Power Supply PP-4763A/GRC.</td>
</tr>
<tr>
<td>TM 11-5830-221-12</td>
<td>Operator's<br />
Organizational<br />
Maintenance<br />
Manual:<br />
Intercom<br />
and<br />
munication Stations LS-147A/FI, LS-147B/FI, LS-147C/FI, and<br />
LS-147D/FI</td>
</tr>
<tr>
<td>TM 11-5830-221-24P</td>
<td>Organizational, Direct Support, and General Support Maintenance<br />
Repair Parts and Special Tools Lists, Including Depot Maintenance<br />
Tools:<br />
Repair Parts and<br />
Special<br />
Station<br />
Intercommunication<br />
LS-147C/FI (FSN 5830-752-5357)</td>
</tr>
<tr>
<td>TM 11-5830-221-85</td>
<td>Field and Depot Maintenance Manual: Intercommunication Stations<br />
LS-147A/FI, LS-147B/FI, LS-147C/FI, and LS-147D/FI</td>
</tr>
<tr>
<td>TM 11-5985-324-15</td>
<td>Operator, Organizational, DS, GS, and Depot Maintenance Manual</td>
</tr>
</tbody>
</table>

Including Repair Parts and Special Tools List: Antenna Group AN/TRA-37 and Transit Frames, Antenna MT-3894/TRC and MT-3895/TRC Operator, Organizational, DS, GS, and Depot Maintenance Manual: Voltage Regulator CN-514/GRC Operator and Organizational Maintenance Manual: Test Set, Tele phone AN/PTM-7

TM 11-6110-245-15

TM 11-6625-648-12

TM 38-750 The Army Maintenance Management System (TAMMS)

# GLOSSARY

Assemblage— Complete end item equipment including shelter facility, all operating components, and interconnecting cables.

Shelter— Shelter, Electrical Equipment S-250/G, S-280/G, or S-318/G.

Shelter facility— A shelter, modified to contain (but not include) components and interconnecting cables. The shelter facility contains a completely installed ac power distribution system, equipment racks secured to the floor and walls, and signal wiring, but does not include the communications equipment.

[Figure, page 88]

[Figure, page 88]

FRED C. WEYAND General, United States Army OfÏcial: Chief of Staff

PAUL T. SMITH Major General, United States Army The Adjutant General

## DISTRIBUTION::

NG: None USAR: None

For explanation of abbreviations used see AR 310-50.

    Active Army:
    USASA (2) Fort Huachuca (10)
    Dir of Trans (1) WSMR (1)
    COE (1) Fort Carson (5)
    TSG (1) Ft Richardson (ECOM Ofc) (2)
    USAARENBD (1) Army Dep (1) except
    AMC (1) LBAD (14)
    TRADOC (2) SAAD (380)
    ARADCOM (2) TOAD (14)
    ARADCOM Regn (2) SHAD (3)
    OS Maj Comd (4) Fort Gillem (10)
    LOGCOMDS (3) USA Dep (2)
    MICOM (2) Sig Sec USA Dep (2)
    TECOM (2) Sig Dep (2)
    USACC (4) SigFLDMS (1)
    MDW (1) USAERDAA (1)
    Armies (2) USAERDAW (1)
    Corps (2) MAAG (1)
    HISA (Ft Monmouth) (43)
    Sve Colleges (1)
                         USARMIS (1)
                         Units org under fol TOE:
    USASESS (10) (1 copy each unit)
    USAADS (2) 11-35
    USAFAS (2) (11-2065
    USAARMS (2) 11-215
    USAIS (2) 11-237
    USAES (2) 29-16
    USAINTCS (3) 29-55
    WRAMC (1) 29-85
    ATS (1) 29-134
    Fort Gordon (10) 44-235
                         44-535

U.S. GOVERNMENT PRINTING OFFICE : 1990 - 262-912 (30389)

[Figure, page 92]

[Figure, page 92]

DEPARTMENT OF THE ARMY US ARMY AG PUBLICATIONS CENTER 1655 WOODSON ROAD ST. LOUIS, MISSOURI 63114

OFFICIAL BUSINESS

# About this edition

TM 11-5895 — TM 11-5895 — Operator's, Organizational, Direct Support, and General Support Maintenance Manual: Tropospheric Scatter Tactical Radio Relay System

Public domain (U.S. Government work)

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/Tm11-5895-459-14
