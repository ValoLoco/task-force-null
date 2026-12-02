---
id: "top_1-2-624_2015-07"
designation: "TOP 1-2-624"
title: "High Power Microwave (HPM) Testing"
edition_date: "2015-07-06"
status: "active"
branch: "army"
pub_type: "TOP"
proponent: "U.S. Army Test and Evaluation Command (ATEC/TECOM)"
collection: "current"
family: "Standards, Tests & Policy"
group: "Test Operations Procedures (TOP)"
category: "other"
distribution_statement: "Approved for public release (cover)"
source_url: "https://apps.dtic.mil/sti/citations/ADA623217"
pdf: "https://files.trex-arms.com/pdf/army/top/top_1-2-624_2015-07.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=top_1-2-624_2015-07"
---

> Text-only Markdown of *TOP 1-2-624 High Power Microwave (HPM) Testing*, from a conversion of the scanned original; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=top_1-2-624_2015-07

REPORT DOCUMENTATION PAGE 
Form Approved 
OMB No. 0704-0188 
The public reporting burden for this collection of information is estimated to average 1 hour per response, including the time for reviewing instructions, searching existing data sources, 
gathering and maintaining the data needed, and completing and reviewing the collection of information. Send comments regarding this burden estimate or any other aspect of this collection 
of information, including suggestions for reducing this burden, to Department of Defense, Washington Headquarters Services, Directorate for information on Operations and Reports (0704-
0188), 1215 Jefferson Davis Highway, Suite 1204, Arlington, VA 22202-4302.  Respondents should be aware that notwithstanding any other provision of law, no person shall be subject to 
any penalty for failing to comply with a collection of information if it does not display a currently valid OMB control number.   
PLEASE DO NOT RETURN YOUR FORM TO THE ABOVE ADDRESS. 
1.  REPORT DATE  (DD-MM-YYYY) 
06-07-2015 
2.  REPORT TYPE 
Final 
3.  DATES COVERED (From - To) 
 
4.  TITLE AND SUBTITLE 
Test Operations Procedure (TOP) 
01-2-624 High Power Microwave (HPM) Testing 
5a.  CONTRACT NUMBER 
 
5b.  GRANT NUMBER 
 
5c.  PROGRAM ELEMENT NUMBER 
 
6.  AUTHORS 
 
5d.  PROJECT NUMBER 
 
5e.  TASK NUMBER 
 
5f.  WORK UNIT NUMBER 
 
7.  PERFORMING ORGANIZATION NAME(S) AND ADDRESS(ES) 
Survivability, Vulnerability & Assessment Directorate (TEDT-WSV-ED) 
U.S. Army White Sands Missile Range 
White Sands Missile Range, NM 88002-5178 
8.  PERFORMING ORGANIZATION 
     REPORT NUMBER 
TOP 01-2-624 
9.  SPONSORING/MONITORING AGENCY NAME(S) AND ADDRESS(ES) 
Range Infrastructure Division (CSTE-TM) 
U.S. Army Test and Evaluation Command 
2202 Aberdeen Boulevard 
Aberdeen Proving Ground, MD 21005-5001 
10.  SPONSOR/MONITOR’S 
ACRONYM(S) 
 
11.  SPONSOR/MONITOR’S REPORT 
       NUMBER(S) 
Same as item 8 
12.  DISTRIBUTION/AVAILABILITY STATEMENT 
 
Distribution Statement A.  Approved for public release; distribution is unlimited. 
 
13.  SUPPLEMENTARY NOTES 
Defense Technical Information Center (DTIC), AD No.: 
 
14.  ABSTRACT  
This Test Operations Procedure (TOP) provides guidance in preparing and conducting High Power Microwave (HPM) 
testing and verification of Army and/or Department of Defense systems both new and modified.  This document adheres 
to requirements stated in Military Standard (MIL-STD)-464C “Electromagnetic Environmental Effects Requirement for 
Systems”. 
 
15.  SUBJECT TERMS 
 
 
 
High Power Microwave  
Electromagnetic 
Radio Frequency 
 
16.  SECURITY CLASSIFICATION OF: 
17.  LIMITATION OF 
      ABSTRACT 
 
         SAR 
18. NUMBER  
      OF      
      PAGES 
53 
19a.  NAME OF RESPONSIBLE PERSON 
 
a.  REPORT 
B.  ABSTRACT 
C.  THIS PAGE 
Unclassified 
Unclassified 
Unclassified 
19b.  TELEPHONE NUMBER (include area code) 
 
Standard Form 298 (Rev. 8-98) 
Prescribed by ANSI Std. Z39-18 
 

 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
(This page is intentionally blank.) 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
U.S. ARMY TEST AND EVALUATION COMMAND 
TEST OPERATIONS PROCEDURE 
 
*Test Operations Procedure 01-2-624 
6 July 2015 
DTIC AD No.  
 
HIGH POWER MICROWAVE TESTING 
 
 
Page 
Paragraph 
1. 
SCOPE .................................................................................................... 
2 
 
2. 
FACILITY AND INSTRUMENTATION ............................................. 
2 
 
2.1 Facility .................................................................................................... 
2 
 
2.2 Instrumentation ....................................................................................... 
3 
 
2.3 Data Acquisition ..................................................................................... 
4 
 
3. 
REQUIRED TEST CONDITIONS ........................................................ 
5 
 
3.1 Test Preparation ...................................................................................... 
5 
 
3.2 Test Execution ........................................................................................ 
8 
 
4. 
TEST PROCEDURES............................................................................ 
9 
 
4.1 Test Setup ............................................................................................... 
9 
 
4.2 Test Requirements .................................................................................. 
10 
 
4.3 Test Procedure ........................................................................................ 
10 
 
5. 
DATA REQUIRED ................................................................................ 
12 
 
6. 
PRESENTATION OF DATA ................................................................ 
12 
 
6.1 Data Analysis .......................................................................................... 
12 
 
6.2 Data Presentation .................................................................................... 
12 
 
APPENDIX 
A. DATA PROCESSING ALGORITHMS ................................................ 
A-1 
 
B. HPM TEST PLAN ................................................................................. 
B-1 
 
C. CALIBRATION PROCEDURES .......................................................... 
C-1 
 
D. GLOSSARY ........................................................................................... 
D-1 
 
E. ABBREVIATIONS ................................................................................ 
E-1 
 
F. 
REFERENCES ....................................................................................... 
F-1 
 
G. APPROVAL AUTHORITY ................................................................... 
G-1 
 
                                                          
Distribution Statement A.  Approved for public release; distribution is unlimited. 

TOP 01-2-624 
6 July 2015 
 
2 
1. 
SCOPE. 
 
 
a. 
High Power Microwave (HPM) testing uses a microwave simulator to create a radio 
frequency (RF) environment emitting high power or high energy.  The simulator may produce a 
single pulse, repetitive pulses, or continuous waves to generate the desired test environment.  
The purpose of HPM testing is to examine the response of platforms to known HPM 
environments and identify any vulnerability.  HPM testing will ensure that operationally 
effective, suitable, and survivable systems are delivered to the end user.  Realistic test 
configurations and scenarios are tested and analyzed to achieve an accurate and complete 
survivability test and assessment. 
 
 
b. 
This Test Operations Procedure (TOP) provides test analysis and verification 
methodologies for HPM testing as conducted at the White Sands Missile Range (WSMR) HPM 
Test Site.  This document will give a general outline of test procedures used to examine the 
response of platforms when introduced to known HPM environments.  A description of the test 
data analysis will be given and will include calculations used to process data obtained. 
 
 
c. 
This TOP adheres to Military Standard (MIL-STD) 464C1** guidelines for HPM 
testing.  This document applies to test and verification of both narrowband and wideband HPM 
testing environments.  HPM testing is applicable for Army and/or Department of Defense (DOD) 
equipment testing of a complete system and platform, both new and modified, and can be 
adapted to suit subsystem and piece part testing requirements.  HPM testing will result in timely, 
reliable, and consistent data to aid in determining if the system or subsystem’s operational 
performance requirements are met. 
 
 
d. 
The overall goal of this TOP is to provide a procedure for effective, timely, and 
conclusive HPM testing.  This document is to be used by facility operators and test officers 
(TOs) for test planning, test conducting, data acquisition, and data analysis guidelines.  The test 
procedures discussed in this document are a general outline and may be altered to accommodate 
each unique test. 
 
2. 
FACILITY AND INSTRUMENTATION. 
 
2.1 Facility. 
 
 
a. 
HPM testing will aid in analysis of the response and/or susceptibility of a test article to 
a simulated RF environment produced by microwave simulators.  HPM testing is intended to 
disrupt and/or damage electronic systems and may be conducted in an open field or anechoic 
chamber. 
 
 
b. 
The test facility should offer an open field test area or anechoic chamber large enough 
to accommodate the test asset in all of its configurations.  The test facility should have a 
dedicated staff of highly competent simulator operators, data acquisition personnel, and a 
photographer onsite to support customer testing. 
 
** Superscript numbers correspond to Appendix F, References. 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
3 
 
c. 
The HPM Test Facility should be capable of providing support for narrowband and 
wideband threat simulator testing.  The test site should provide testing services with high peak 
powers, variable pulse widths and variable pulse repetition rates. 
 
 
d. 
The HPM Test Site should provide a safe testing environment for all personnel present 
during testing.  HPM testing requirements as stated in MIL-STD-464C for both narrowband and 
wideband simulations are displayed on Tables 1 and 2, respectively. 
 
 
TABLE 1.  NARROWBAND HPM INTENSITY 
 
FREQUENCY 
RANGE (MHz) 
ELECTRIC FIELD 
REQUIREMENT 
(kV/m @ 1km) 
2000-2700 
18.0 
3600-4000 
22.0 
4000-5400 
35.0 
8500-11000 
69.0 
14000-18000 
12.0 
28000-40000 
7.5 
 
 
TABLE 2.  WIDEBAND HPM INTENSITY 
 
FREQUENCY 
RANGE (MHz) 
BROAD-BAND ELECTRIC 
FIELD DISTRIBUTION 
REQUIREMENT 
(mV/m/MHz @100m) 
30-150 
33000 
150-225 
7000 
225-400 
7000 
400-700 
1330 
700-790 
1140 
790-1000 
1050 
1000-2000 
840 
2000-2700 
240 
2700-3000 
80 
 
 
2.2 Instrumentation. 
 
 
a. 
The data acquisition system used at the HPM Test Facility should be capable of 
reading, recording and processing narrowband and wideband data.  Measurements of each pulse 
simulation should be monitored by a B-dot probe (measures the time rate of change in the 
magnetic field (H-Field)), D-dot probe (measures the time rate of change in the electric field (E-

TOP 01-2-624 
6 July 2015 
 
4 
Field)), open-ended waveguide, standard gain horn, and/or current probe.  The magnitude of the 
measured pulse shape, H-Field and/or E-Field, should be recorded, analyzed and saved.  All data 
obtained during field characterization and testing should be stored into a database on the data 
acquisition server.  Instrumentation used during testing should be listed in the data files provided 
and includes equipment serial number and calibration dates.  Figures 1 and 2 illustrate 
configurations for fiber optic links and coaxial cable, respectively. 
 
 
 
Figure 1.  Fiber optic field monitoring configuration. 
 
 
Figure 2.  Coaxial cable field monitoring configuration. 
 
 
b. 
All probes used should be characterized to insure the equipment is within specified 
performance tolerances.  Characterization must be performed to ensure correct metrics (e.g., E-
Field levels, voltage, current, etc.) are being accurately measured and the variance between 
pulses can be established for post test analysis.  All test equipment used to monitor 
measurements should be calibrated annually by a calibration lab using procedures traceable to 
the National Institute of Standards and Technology (NIST). 
 
 
c. 
Facility personnel will perform calibration on all instrumentation utilized for the 
test to ensure accurate data acquisition is accomplished.  The data acquisition system corrects for 
loss on the instrumentation chain using the recorded calibration files. 
 
2.3 Data Acquisition. 
 
 
a. 
Data processing algorithms used include pulse extraction, unfolding of instrumentation 
effects, integration, diode detection, and down-conversion.  Pulse extraction, pulse detection, and 
clipping algorithms are used in all measurements.  Integration is used in cases when differential 
electromagnetic (EM) field probes measure the field.  Generalized unfolding of instrumentation 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
5 
effects is used in all cases for the parts of the instrumentation chain where the signal spectrum of 
the transmitted signal is known.  For diode detection and down-conversion, a fixed frequency for 
the signal before the diode detector or the mixer must be set in order to calculate the signal 
measured at the antenna and transmitted to the diode detector or mixer. 
 
 
b. 
Data processing starts at the oscilloscope and removes the effects of the signal 
conditioners in the instrumentation chain working towards the measurement probe or antenna.  A 
single pulse or pulsed continuous wave signal is detected as significantly above the noise floor, 
extracted, and tightly clipped to exclude times when only noise is present.  Next, the effects of 
signal conditioners back to the probe, diode detector, or mixer are removed from the 
measurements using the full scattering matrix parameterization of each signal conditioner.  Then, 
the measurements are corrected for any diode detector or mixer effects and the signal present at 
the antenna or probe is determined using a single fixed frequency to represent the signal.  
Finally, the measurements are integrated if a differential probe collected the EM field data.  The 
final conversion from transmitted voltages to measured EM field at the probe or antenna is done 
using the calibrated antenna factor of the antenna or probe.  All collected data are processed 
using the algorithms discussed in the “Directed Energy Test and Evaluation Capability Sensor 
Suite Software Algorithm Manual”2.  Algorithms used in data processing may be found in 
Appendix A. 
 
3. 
REQUIRED TEST CONDITIONS. 
 
3.1 Test Preparation. 
 
3.1.1  Scope of Testing. 
 
The TO conducting HPM testing must be thoroughly familiar with MIL-STD-464C.  Prior to 
testing, the TO must establish objectives that must be accomplished throughout the mission and 
meet MIL-STD-464C requirements.  The TO must thoroughly understand test criteria, facility 
limitations, operational procedures, instrumentation, system integration and safety considerations 
to develop a realistic test schedule.  The TO must reserve facility test time and provide a test plan 
before the test.  The TO must also verify the facility is capable of accommodating the test article 
and any classified information.  In addition, any special safety procedures to be followed for the 
duration of the test should be established beforehand.  
 
3.1.2  Test Plan. 
 
An example test plan for the WSMR HPM Test Facility may be found in Appendix B.  When 
scheduling facility time, a test plan must be submitted.  It is critical that the test plan is filled out 
in its entirety to provide the facility personnel with the necessary information and time to prepare 
for the upcoming mission.  The test plan must be developed by the TO and provided to the 
facility operators approximately two weeks prior to test execution.  Failure to provide a test plan 
may delay testing.  Test plans should contain the following information: 
 
 
a. 
Project Information. 
 

TOP 01-2-624 
6 July 2015 
 
6 
 
b. 
Visitor Information. 
 
 
c. 
Test Article Information. 
 
 
d. 
Media Requirements. 
 
 
e. 
Test Equipment Setup. 
 
 
f. 
Test Specifications. 
 
3.1.2.1  Project Information. 
 
The TO must provide the project name, the U.S. Army Test and Evaluation Command Decision 
Support System (ADSS) number, and the Work-Breakdown Structure (WBS) number.  These 
items will be used for facility usage reports.  The project name will also be used to create a 
database for the test, unless requested otherwise.  Start date, end date, and estimated overtime 
hours will help management arrange for after hour personnel support.  The TO will include 
his/her contact information, test platform, and project security classification.  Arrangements for 
classified article storage will be addressed before the scheduled test date.  If any questions or 
concerns arise prior to the scheduled test date the facility operators will contact the TO. 
 
3.1.2.2  Visitor Information. 
 
The TO is asked to provide information for all visitors who will be present at the facility during 
testing.  It will be the TO’s responsibility to schedule radiation training and obtain appropriate 
dosimetry for all visitors that will be present at the HPM Test Facility before testing commences. 
 
3.1.2.3  Test Article Information. 
 
The TO shall provide the facility operators with the dimensions and weight of the test article.  
This information will be taken into consideration when the facility is prepared for the upcoming 
test.  The TO must also inform the operators of the desired field intensity above ground distance 
and if any power requirements are needed.  If additional support is needed (i.e., forklift, overhead 
crane, etc.) it should be included in this area as well.  Informing the facility operators of 
additional support before a test will allow the operators to make the necessary arrangements to 
obtain the support needed for the scheduled test dates.  The TO may also make his/her own 
arrangements for any additional support needed. 
 
 
3.1.2.4  Media Requirements. 
 
The TO must request media requirements such as pictures or video.  Therefore properly licensed 
personnel may be scheduled to be present during testing.  Failure to notify the facility operators 
of media requirements may result in the facility not being able to provide support. 
 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
7 
3.1.2.5  Test Equipment Setup. 
 
To help the facility operators prepare instrumentation needed for the upcoming test the number 
of field probes and current probes must be specified.  If specific locations are requested the TO 
must include this in the test plan.  If there are no instructions as to where the test article must be 
located, the test article will be placed at bore sight of the simulator at the distance needed to meet 
the field intensity requirements. 
 
3.1.2.6  Test Specifications. 
 
The TO will provide the facility with specific frequencies, field intensity levels, and 
polarizations needed for testing.  This information will specify which systems will be used for 
the test and any required maintenance and/or polarization changes to the system may be 
completed before the scheduled test date.  If both polarizations will be needed for testing the 
facility operators will need at minimum three hours, or a maximum of one day, to perform 
polarization changes during testing.  This may take longer or shorter depending on the number of 
waveguides to be changed and if any issues arise during the polarization change. 
 
3.1.3  Pretest Setup. 
 
The facility operators will typically perform the following tasks prior to the test mission: 
 
 
a. 
Request and obtain RF authorization approval from WSMR Area Frequency 
Coordinator to operate during a specific timeframe. 
 
 
b. 
Perform any needed maintenance or polarization changes on source(s) to be used 
during testing.  
 
 
c. 
Configure the instrumentation requested on the test plan. 
 
 
d. 
Instrumentation calibration will be performed on all test equipment to be used during 
testing.  Calibration procedures may be found in Appendix C. 
 
 
e. 
Compute the range between the test article and source at which the expected incident 
field will be replicated. 
 
 
f. 
Perform a pre-mission field characterization, along the centerline perpendicular to the 
output antenna, for each simulator to be used during testing.  The facility operators will measure 
the incident electromagnetic field at the calculated distance and adjust the range between the test 
point and simulator, if needed, to replicate the desired environment. 
 
g. 
Verify instrumentation hardware is working properly and make any necessary 
changes. 
 
 
h. 
Any software development, fabrication, and purchases needed to perform and/or 
support testing will be completed at this time. 
 

TOP 01-2-624 
6 July 2015 
 
8 
3.1.4  Personnel Exposure Policy and Guidance. 
 
 
a. 
The DOD policy for the protection of personnel from electromagnetic fields, 0 Hz to 
300 GHz, is found in the latest Department of Defense Instruction (DODI) 6055.113.  Prior to the 
start of test, the TO should provide RF safety awareness training/briefings to all personnel 
present during testing in compliance with DODI 6055.11.  During all phases of testing, ensure 
that compliance with applicable exposure limits are strictly enforced and that appropriate RF 
safety program elements are in place such as blocking off access to restricted areas.  The specific 
exposure limits used to protect personnel from hazardous RF electromagnetic fields are defined 
in the most current Institute of Electrical and Electronics Engineers (IEEE) standards C95.1-
20054 and C95.1-23455.  Compliance should be verified by test and/or analysis. 
 
 
b. 
The Permissible Exposure Limits (PEL) of DODI 6055.11 will be strictly adhered to 
during the test.  Prior to the start of the test, the operators shall verify that all personnel are aware 
of the safety aspects associated with radiated fields and that all personnel have been briefed on 
this subject. 
 
3.2 Test Execution. 
 
3.2.1  Pretest Analysis. 
 
 
a. 
The TO will perform the following tasks: 
 
 
 
(1) Thoroughly examine the test article and verify it is not damaged and is operating 
properly.  The test article must be fully operational before exposure to the HPM environment. 
 
 
 
(2) Note test article orientation, configuration, and position. 
 
 
 
(3) Note and determine if instrumentation setup is acceptable and meets 
requirements. 
 
 
 
(4) Note and determine if test location and field intensities are acceptable and meet 
requirements. 
 
 
 
(5) Note and determine if test article setup is appropriate and meets requirements. 
 
 
b. 
If any system configurations are not acceptable, the facility operators will make the 
necessary changes. 
 
3.2.2  Test Organization. 
 
 
a. 
A minimum of two facility operators must be present at all times during testing.  The 
facility manager will arrange facility operator support using the work schedule provided by the 
TO.  All visitors to the facility must be accounted for and must obey and abide by all safety 
protocol and mechanisms.  The TO will make arrangements with Health Physics to get all 
visitors issued dosimetry badge and obtain the radiation briefing.  All personnel present at the 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
9 
HPM Test Facility will sign in on the Radiation Work Permit sheet at the beginning of each test 
day and sign out before they depart from the facility. 
 
 
b. 
Due to ionizing and non-ionizing radiation produced by the sources at the facility, all 
personnel present during testing must comply with the instructions given to them by the facility 
operators.  All visitors will be informed of approved areas when they first arrive to the facility. 
 
 
c. 
If pictures and/or video have been requested, the TO must communicate to the media 
personnel what should be photographed and/or recorded.  Any special requests, instructions, or 
test plan changes must be communicated to the facility operators immediately. 
 
 
d. 
Engineering judgment becomes critical when schedule impacts occur such as facility 
downtime, inclement weather, failures, and/or re-prioritization.  Under such conditions, the TO 
must determine the problem and contact the Army evaluator to seek guidance and approval to 
deviate from the original test plan, and devise an alternate plan or set of procedures. 
 
4. 
TEST PROCEDURES. 
 
4.1 Test Setup. 
 
The facility operators will use the information obtained from the test plan and field 
characterization to place the test article in the field.  The facility operators will have a measured 
map of the field intensity to insure that desired output characteristics can be reproduced prior to 
the test.  The output characteristics of the facility should not vary more than 10% from what is 
requested.  The test setup for each mission may vary depending on the test article and the 
requirements.  Figures 3 and 4 each illustrate a test setup. 
 
 
 
 
Figure 3.  Narrowband test setup. 
 

TOP 01-2-624 
6 July 2015 
 
10 
 
 
 
Figure 4.  Wideband test setup. 
 
 
4.2 Test Requirements. 
 
 
a. 
To assess the operational survivability and identify susceptibilities to the system when 
exposed to a HPM environment, as specified in MIL-STD 464C and current requirement 
documents as developed. 
 
 
b. 
The test article must meet its operational performance requirements after being 
exposed to the HPM environment. 
 
 
c. 
The test article shall remain operational without component replacement. 
 
4.3 Test Procedure. 
 
An overview of test procedures is given below.  Take note that each test is unique and may 
require specific procedures unique to the mission. 
 
 
a. 
The procedures in this TOP will be conducted in compliance with all relevant site 
Standing Operation Procedures for the specific simulator used during testing.  In addition, any 
special safety procedures to be followed for the duration of the mission should be established 
before any testing takes place. 
 
 
b. 
Facility operators will inspect, analyze, and ready the simulator(s) and related 
equipment before the first scheduled mission.  Tasks also include: 
 
 
 
(1) Verify the communication network is operational and working properly. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
11 
 
 
(2) Check all subsystems for any indications of damage and/or unsafe conditions. 
 
 
 
(3) Verify test instrumentation is properly connected. 
 
 
c. 
Place field probe(s) in designated locations. 
 
 
d. 
Properly block off access to restricted areas and close perimeter gates. 
 
 
e. 
Perform head count to determine if all personnel are accounted for and verify area is 
clear, using safety cameras or by performing a walk through, before turning on the siren and 
flashing lights. 
 
 
f. 
Source operator will receive a “go-ahead” from safety personnel and data acquisition 
operator before the simulator is armed and fired.  After a series of pulses have occurred the 
operator will safe the system and record all required transmitter data in the source Operations 
Log Book. 
 
 
g. 
Complete a field characterization for every simulator at every level using a test probe 
before placing the test article in the field.  The test article will be placed in the field once the 
field map has been completed. 
 
 
h. 
Expose test article to the characterized environment.  The performance of the 
simulator will be monitored by internal source diagnostics, if applicable.  Test setup will be 
photographed for each test orientation and configuration, if applicable. 
 
 
i. 
The data acquisition personnel will review information obtained, save, process, and 
make any necessary configuration changes. 
 
 
j. 
The TO will analyze the impact of the HPM environment on the test article. 
 
 
k. 
Repeatedly expose and analyze the test article for each specified environment, 
orientation, and polarization.  The environment will be adjusted to generate the intended field 
intensity and the test article will be positioned in the proper location for exposure.  This 
procedure will be repeated until the amount of requested data is obtained for all functional modes 
and system configurations. 
 
 
l. 
If an anomaly or effect is observed testing shall not continue until the problem is 
understood and its effects on the test article are analyzed.  In the event of an upset, the effected 
system(s) or sub-system(s) will be identified and power cycled in an attempt to re-establish 
normal operation and record the recovery time.  Testing must be repeated at the same level and 
orientation to determine whether the upset is attributable to the current HPM environment. 
 
 
 
 
 

TOP 01-2-624 
6 July 2015 
 
12 
5. 
DATA REQUIRED. 
 
The following data will be supplied to the TO: 
 
 
a. 
A document containing test article configuration, frequency level(s), simulator 
identification, source configuration, and data measurements acquired. 
 
 
b. 
Complete set of pretest field characterization data. 
 
 
c. 
Complete set of data obtained during testing. 
 
 
d. 
Calibration files for instrumentation used during testing, if requested. 
 
 
e. 
Instrumentation characterization chains, if requested. 
 
6. 
PRESENTATION OF DATA. 
 
6.1 Data Analysis. 
 
Test data acquired will be compared and analyzed against the criteria set forth in MIL-STD-
464C and the test plan to determine if the test article met the criteria.  If the test article fails to 
meet standards, the TO will document the test configuration and the field intensity it failed at.  
The criteria will be met if the test article operates and survives the simulated HPM environment 
it was exposed to. 
 
6.2 Data Presentation. 
 
 
a. 
The facility operators will provide the TO with the following:  
 
 
 
(1) Data spreadsheet summaries, obtained during field characterization and testing. 
 
 
 
(2) Processed (corrected) time and frequency data, for all field probes and simulator 
diagnostics. 
 
 
 
(3) Simulator information (i.e., source frequency, polarization, and shot number). 
 
 
 
(4) All jpeg files for data analyzed. 
 
 
b. 
Figures 5 and 6 illustrate data obtained from a narrowband and wideband reference 
signal, respectively. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
13 
 
 
Figure 5.  Narrowband signal reference probe data. 

TOP 01-2-624 
6 July 2015 
 
14 
 
 
Figure 6.  Wideband signal reference probe data. 
 
 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-1 
Raw 
Data
Extract 
Pulse
Deconvolve 
Calibrations
Device-Specific 
Corrections
Corrected 
Data
Feature 
Calculations
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
A.1 OVERVIEW OF DATA PROCESSING ALGORITHMS. 
 
Figure A-1 illustrates a block diagram displaying the processes used to process HPM data.  The 
sections below will provide a detailed description of each block. 
 
 
 
 
 
 
 
 
 
 
 
 
Figure A-1.  Block diagram for data processing. 
 
A.2 RAW DATA. 
 
Figure A-2 illustrates the raw voltage trace from the digitizer used to capture the data.  It is the 
voltage as seen by the digitizer without any correction or calibration factors applied. 
 
 
 
Figure A-2.  Raw data. 

TOP 01-2-624 
6 July 2015 
 
A-2 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
A.3 EXTRACT PULSE. 
 
The raw data typically consists of a set of bursts which must be processed individually in order 
to calculate the corrected data for the measurement.  This is done by separating the entire record 
displayed in Figure A-2 into individual pulses as shown in Figure A-3. 
 
 
 
 
 
 
Figure A-3.  Pulse extracted from raw data. 
 
 
Additionally, the extracted pulse can be clipped to reduce the noise in the measurement or to 
remove any biasing from the signal.  Figure A-4 illustrates a clipped pulse. 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-3 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
 
Figure A-4.  Clipped pulse. 
 
 
A.4 DECONVOLVE CALIBRATIONS. 
 
In order to remove the effects of the instrumentation from a signal the calibration data for the 
instrumentation must be deconvolved from the signal.  A signal represented as 
is affected by 
a system 
to produce an output 
 by the relationship: 
 
(A.4.1) 
 
which is the equation for convolution.  Calculating the convolution integral in the time domain is 
a very inefficient process therefore the same result can be obtained using the 
Convolution/Multiplication property of the Fourier Transform: 
 
(A.4.2) 
 
For a continuous time domain signal
 the Continuous Fourier Transform (CFT) can be 
determined to be: 
 
(A.4.3) 
 
 
 
x(t)
h(t)
y(t)
x(t)
y(t) x(t)*h(t) 
x()h(t )d

t
y(t) x(t)*h(t) Y( f ) X( f )H( f )
X( f ) 
x(t)ej2ft dt



TOP 01-2-624 
6 July 2015 
 
A-4 
Extracted 
Pulse
p[n]
Convert To 
Frequency
P[ f ] FFT p[n]

t
Deconvolve
S[ f ] P[ f ]/ H[ f ]
Convert To Time
s[n] IFFT S[ f ]


Method
Wideband
S Parameter
Narrowband
Transfer 
Function
H[ f ]
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
A digitized signal 
with a sampling period of 
containing
samples can be approximated 
as:  
ܺሺ݂ሻൌ෍ݔሾ݊ሿ݁ି௝ଶగ௙௡∆௧∆ݐ
ே
௡ୀ଴
 
 
Using the Fast Fourier Transform (FFT) algorithm 
can be found to be:  
 
 
ܺሺ݂ሻൌܨܨܶሼݔሾ݊ሿሽ∙∆ݐ 
 
Using an extracted pulse as shown in Figure A-3 
the deconvolution process can be 
described by the diagram in Figure A-5. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure A-5.  Block diagram for deconvolution. 
 
The extracted pulse 
 can be processed by one of three methods (Wideband, Narrowband, or 
S Parameter). 
 
A.4.1  Narrowband Method. 
 
The Narrowband method is used if the instrumentation has a calibration file which is piecewise.  
In other words, if the file is separated into discrete frequency bands with abrupt changes from 
one band to another such as for devices which can be switched to separate inputs.  The algorithm 
used is shown below. 
x[n]
t
N
X( f )
p[n]
p[n]
(A.4.4) 
(A.4.5) 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-5 
Interpolate S21to match the 
frequencies in P[ f ]
Apply Gain G  for 
Programmable 
Devices
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
 
 
Figure A-6.  Block diagram for narrowband method. 
 
 
The center frequency is found from the spectrum 
 by determining the frequency at which 
is maximized.  For each calibration file within the instrument chain the magnitude of the 
 parameter is interpolated to the frequency 
 using the following equation: 
 
 
(A.4.1.1) 
 
where 
 is the nearest frequency greater than 
 in the calibration file and 
 is the nearest 
frequency less than 
 in the calibration file. 
 
Next, the gain for devices which have programmable gain is applied to the signal by the 
equation: 
(A.4.1.2) 
 
for a gain 
 in dB. 
 
Finally, the 
parameter is used as a transfer function 
 in order to obtain the 
corrected signal 
 from 
.  
 
A.4.2  Wideband Method. 
 
The Wideband method is used if the calibration files in the data contain only magnitude and 
phase data for the transmission parameter 
 of the instrumentation.  This method is shown 
below: 
 
 
 
 
 
 
 
Figure A-7.  Block diagram for wideband method. 
Determine Center 
Frequency 
f0 argmax(P[ f ])
Interpolate S21
Magnitude at f0
Apply Gain G  for 
Programmable 
Devices
P[ f ]
P[ f ]
S21
f0
f2
f0
f1
f0
G
S21 f0


H f
S f
P f
S21
S21( f0) S21( f1) S21( f2) S21( f1)

f0 f1
f2 f1
P( f ) P( f )10
GdB
20

TOP 01-2-624 
6 July 2015 
 
A-6 
Interpolate S Parameters to 
match the frequencies in P f
Convert to 
T Matrix
Multiply 
T Matrix
Apply Gain G for 
Programmable 
Devices
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
For all of the instrumentation in the instrument chain of a measurement the 
 parameter is 
interpolated to match the frequency spacing of the pulse spectrum 
 which is
, where 
 is the sampling rate of the digitized signal and 
 is the number of points in 
. 
 
The magnitude of the calibration data can be interpolated by: 
 
 
(A.4.2.1) 
 
 
The phase of the calibration data can be interpolated by: 
 
 
(A.4.2.2) 
 
Additionally, the gain for any devices which have programmable gain is applied to the signal by 
using the equation (A.4.1.2).   
 
Finally, the interpolated 
 parameter is used as the transfer function 
 for obtaining 
the corrected signal 
 from 
. 
 
A.4.3  S Parameter Method. 
 
The S Parameter method is used to correct for instrumentation which has a full S Parameter 
calibration file.  The method is shown below. 
 
 
 
 
 
 
Figure A-8.  Block diagram for S Parameter method. 
 
For all instruments in the instrumentation chain of a measurement the full S matrix is 
interpolated to match the frequency spacing as was the case for the Wideband method.  The 
interpolation algorithm is identical for both magnitude and phase as in the Wideband case except 
it will be for the entire S matrix.  Again, the gain for programmable devices is taken into account 
using the relation (A.4.1.2). 
 
For an interpolated S Parameter matrix shown below,  
S21
P[ f ]
f Fs / 2

/ N
Fs 1/ t
N
P[ f ]
S21 f
H f
S f
P f
S21 fS21 f1
S21 f2

S21 f1


f f1
f2 f1
S21( f ) S21( f1) S21( f2) S21( f1)

f f1
f2 f1

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-7 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
 
(A.4.3.1) 
 
 
 
a T matrix can be determined by: 
 
 
(A.4.3.2) 
 
 
 
 
 
The T matrix has the property that it can be cascaded by multiplying the T matrix for each 
calibration file that is in the instrumentation chain.  The final T matrix can be described by: 
 
 
(A.4.3.3) 
 
The transfer function 
can be obtained from (A.4.3.3) by taking the term 
from 
to 
determine the corrected signal 
 from 
. 
 
Regardless of which method is chosen the corrected signal 
 can be calculated from the 
transfer function by dividing the transfer function from the uncorrected pulse: 
 
0 
(A.4.3.4) 
 
 
From the frequency domain representation of the corrected signal 
 the time domain signal 
can be found by taking the inverse Fourier transform which in the continuous domain is: 
 
 
(A.4.3.5) 
 
The discrete time signal can be approximated as: 
 
 
(A.4.3.6) 
 
 
H f
1/T22
T
S f
P f
S f
S f
T T1T2...TN
S
S11
S12
S21
S22








T
S21S12 S11S22
S11
S22
1
S21














S fP f
H f
s(t) 
S( f )e j2ft df


s[n] 
S[ f ]e j2f tf
n0
N


TOP 01-2-624 
6 July 2015 
 
A-8 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
Using the Inverse Fast Fourier Transform (IFFT) algorithm s[n] can be found to be: 
 
 
(A.4.3.7) 
 
 
where 
 represents the complex conjugate of 
. 
 
A.5 DEVICE-SPECIFIC CORRECTIONS. 
 
This block from Figure A-1 is used to correct for various types of devices which differ from the 
deconvolve procedure described in Section A.4.  These devices are RF diodes and power 
measuring devices such as directional couplers.  
 
A.5.1  RF Diodes. 
 
An RF diode, or PIN diode, is a device which converts a pulse into the envelope of the pulse.  
The calibration data for the diode can be represented by a quadratic curve which is a function of 
output voltage to input voltage for each frequency that it is calibrated for.  A set of three 
coefficients is used to represent these data.  The voltage is corrected for all instrumentation from 
the digitizer to the diode as described in Section A.4.  The output signal from the deconvolution 
procedure 
 is used as the input to the curve fit expression: 
 
 
 
(A.5.1.1) 
 
 
 
where the parameters A, B, and C are the coefficients of the diode for the frequency 
.  The 
frequency 
 must be known by other means since the frequency content of the signal is lost due 
to the envelope detection of the diode. 
 
For the instrumentation from the diode to the sensing device the Narrowband algorithm 
described in paragraph A.4.1 is used to deconvolve the instrumentation at the frequency, 
. 
 
A.5.2  Directional Couplers. 
 
A directional coupler is used to measure power flow through a transmission line whether it’s a 
waveguide or coaxial line.  The directional coupler can be represented as a multi-port device 
which has separate calibration data for a pair of ports.  A standard coupler is shown below. 
 
S* f
S f
s n
f0
f0
f0
s[n] IFFT
S fn1...N
2 1  S* fnN/2...N










si ns n
Asi
2 nBsi nC so n
s ns0 n

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-9 
In
Out
FWD
REV
Main Line
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
 
 
 
 
 
 
 
Figure A-9.  Schematic of a directional coupler. 
 
In order to calculate the power through a directional coupler, the signal must be deconvolved as 
described in Section A.4.  The output voltage is then converted to power by the equation: 
 
 
 
(A.5.2.1) 
 
 
 
A.6 CORRECTED DATA. 
 
The block labeled Corrected Data in Figure A-1 takes the signals from the previous block 
 
and, if the signals are part of a burst, reconstructs the original pulse train with corrected pulses as 
shown below. 
 
Figure A-10.  Corrected pulse train. 
s n
si ns n
so ns2 n
50
s nso n

TOP 01-2-624 
6 July 2015 
 
A-10 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
A.7 FEATURE CALCULATION. 
 
In this section the metrics calculated for each pulse are summarized. 
 
A.7.1  Power Density. 
 
For an electromagnetic wave the power density of the wave can be expressed by the Poynting 
vector: 
 
(A.7.1.1) 
 
where 
 is the power density in 
, 
 is the electric field intensity in 
, and 
 is the 
magnetic field intensity in 
.  For a plane wave in the far field in free space, the power 
density can be calculated from either the magnetic field intensity or the electric field intensity 
due to their relation: 
 
(A.7.1.2) 
 
where 
is the impedance of free space which is equal to 
. 
 
For a measured electric field intensity:  
 
(A.7.1.3) 
 
For a measured magnetic field intensity: 
 
(A.7.1.4) 
 
The normalized maximum power density is recorded for each pulse in the burst by taking the 
average of all points greater than 90% of the maximum power density thereby reducing the effect 
of a small set of samples skewing the power density calculation.  The maximum normalized 
power density, then minimum normalized power density, and the mean normalized power 
density over a specified threshold (typically -3 dB of the maximum) is calculated for the entire 
set of pulses in the burst and is recorded in a spreadsheet and a database. 
 
A.7.2  Risetime (10-90%). 
 
The rise time of a signal is the time it takes for a signal to increase from 10% of the maximum 
value to 90% of the maximum value.  For a narrowband signal this is performed on either the 
power or power density of the signal, and in the wideband case this is performed on voltage, 
current, or field intensity signal.  In some cases, an average of the magnitude of all points greater 
than 90% of the absolute maximum is used in place of the maximum for determination of the 
10% and 90% threshold in accordance with a Military Handbook (MIL-HDBK) for Electronic 
Warfare according to the requirements of the test plan. 
S
W / m2 E
V / m
H
A / m

120377 
S E H *
E H
S E
2

S H
2

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
A-11 
rect 
Pi nt
it10i
t10 f

Pmax / 2
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
A.7.3  Pulse Width (Full Width Half Max). 
 
The pulse width of a signal is the time that the magnitude of the signal is of the maximum value.  
For a narrowband signal this is performed on either the power or power density of the signal, and 
in the wideband case this is performed on voltage, current, or field intensity signal.  In some 
cases, an average of the magnitude of all points greater than 90% of the absolute maximum is 
used in place of the maximum for determination of the 10% and 90% threshold in accordance 
with a MIL-HDBK for Electronic Warfare according to the requirements of the test plan. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure A-11.  Graphical representation of pulse width and rise time calculations. 
 
 
A.7.4  Pulse Length (Rectangular). 
 
A measure of pulse length which is often used in regards to radar transmitters and receivers is the 
length of a pulse with a rectangular wave shape.  This calculation is performed by calculating the 
energy in a pulse over the interval in which the pulse initially rises above 10% to the time in 
which the pulse falls below 10% as shown below. 
 
The pulse length shown in Figure A-12 the dashed red line is calculated using the formula: 
 
 
 
(A.7.4.1) 
FWHM 
Rise Time 

TOP 01-2-624 
6 July 2015 
 
A-12 
APPENDIX A.  DATA PROCESSING ALGORITHMS. 
 
 
where rect  is the length of the a rectangular pulse with an amplitude Pmax where Pmax is 
calculated by averaging the samples in the pulse whose magnitude is greater than 90% of the 
absolute peak of the signal.  The term Pi n is the i
th sample of the pulse P n which is either 
the power or power density of the signal s n from Section A.6. 
 
 
Figure A-12.  Pulse length calculation. 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX B.  HPM TEST PLAN. 
 
B-1 
The WSMR HPM test plan that must be filled out and submitted for approval two weeks prior to 
testing may be found below.  Please contact the facility specialist if any questions arise while 
filling out this form. 
 
Project Information 
Project Name 
_____ 
ADSS Number 
_____ 
WBS 
_____ 
Classification 
Please select one 
Start Date 
_____ 
End Date 
_____ 
Phone Number 
_____ 
Test Officer 
_____ 
Estimated Overtime Hours 
_____ 
 
Test Platform 
 ARMY    
 NAVY    
 AIR FORCE    
 COMMERCIAL 
Visitor Information 
Name 
Area Briefing 
Phone 
_____ 
 
_____ 
_____ 
 
_____ 
_____ 
 
_____ 
_____ 
 
_____ 
 
Test Article Information 
Dimensions, L*W*H (m) 
_____ 
Weight 
_____ 
Power Requirements 
_____ 
Additional 
_____ 
 
Media Requirements 
 Photos 
 Video 
 
Test Equipment Setup 
Number of Field Probes 
_____ 
Number of Current Probes (if applicable) 
_____ 
Other Specifications: 
_____ 

TOP 01-2-624 
6 July 2015 
 
APPENDIX B.  HPM TEST PLAN. 
 
B-2 
Test Specifications 
 Narrowband 
Frequencies Available (MHz) 
 C: 387-485  _____ 
 A: 1000-1660  _____ 
A Prime: 1700-2680  _____ 
 Reltron: 500-960  _____ 
1140-1450  _____ 
1800-3000  _____ 
 B: 8300, 8700, 9300, 9500, 
10700, 11300, 11700    _____ 
E-Field 
Level(s) 
Required 
_____ 
_____ 
_____ 
 
_____ 
_____ 
_____ 
_____ 
Polarization(V/H) 
 
Please select one 
Please select one 
Please select one 
 
Please select one 
Please select one 
Please select one 
Please select one 
Pulse 
Width 
_____ 
_____ 
_____ 
 
_____ 
_____ 
_____ 
_____ 
Rep. Rate 
 
_____ 
_____ 
_____ 
 
_____ 
_____ 
_____ 
_____ 
 Wideband 
Frequencies Available (MHz) 
 DIEHL: 125-311 
 RS105: 
UWBTS: 600-4200 
WBTS: 220-6000 
E-Field 
Level(s) 
Required 
_____ 
_____ 
_____ 
_____ 
Polarization(V/H) 
 
Please select one  
Pulse 
Width 
_____ 
 
Rep. Rate 
 
_____ 
 
_____ 
_____ 
 
Additional Requests 
_____ 
 
The proposed frequency list for the HPM facility is listed below. 
Source 
Primary Frequencies 
(MHz) 
Alternate Frequencies 
(MHz) 
NBTS C 
387, 435, 480 
390, 430, 485 
NBTS A 
1030, 1080, 1150, 1200, 
1330, 1400, 1500, 1600, 
1660 
1000, 1090, 1170, 
1180, 1310, 1440, 
1450, 1570, 1650 
NBTS A Prime 
1760, 1830, 1900, 1960, 
2150, 2200, 2240, 2450, 
2620 
1700, 1815, 1930, 
1940, 2080, 2220, 
2230, 2420, 2600 
NBTS B 
8300, 9300, 10700, 11700 
8700, 9500, 11300 
Reltron 
500, 540, 600, 720, 755, 
775, 850, 912, 950, 
1178,1341, 1395, 1890, 
2000, 2140, 2250,2375, 
2650, 2700, 2750, 2800 
520, 560, 580, 660, 
730, 800, 880, 960, 
1140, 1295, 1400, 
1800, 1980, 2150, 
2200, 2400,2550, 2720, 
2755, 2780 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX B.  HPM TEST PLAN. 
 
B-3 
A generic example of an HPM test plan follows.  
 
Project Information 
Project Name 
Example 
ADSS Number 
D1234 
WBS 
A.0003581.02 
 
Classification 
Confidential 
Start Date 
11/07/2011 
End Date 
11/18/2011 
Phone Number 
555-555-5557 
Test Officer 
John Doe 
Estimated Overtime Hours 
10 
 
Test Platform 
 ARMY    
 NAVY    
 AIR FORCE    
 COMMERCIAL 
 
Visitor Information 
Name 
Area Briefing 
Phone 
Brian McIntyre 
 
555-555-5556 
_____ 
 
_____ 
_____ 
 
_____ 
_____ 
 
_____ 
 
Test Article Information 
Dimensions, LxWxH (m) 
1x1x2 
Weight 
10 lbs 
Power Requirements 
N/A 
Additional 
_____ 
 
Media Requirements 
 Photos 
 Video 
 
Test Equipment Setup 
Number of Field Probes 
2 
Number of Current Probes (if applicable) 
N/A 
Other Specifications: 
_____ 
 

TOP 01-2-624 
6 July 2015 
 
APPENDIX B.  HPM TEST PLAN. 
 
B-4 
Test Specifications 
 Narrowband 
Frequencies Available 
(MHz) 
 C: 387-485  _____ 
 A: 1000-1660  _____ 
 A Prime: 1700-2680  
1830,1960 
 Reltron: 500-960  _____ 
1140-1450  _____ 
1800-3000  _____ 
 B: 8300, 8700, 9300, 
9500, 10700, 11300, 11700    
_____ 
E-Field Level(s) 
Required 
_____ 
_____ 
15 kV/m 
 
_____ 
_____ 
_____ 
_____ 
Polarization(V/H) 
 
Please select one 
Please select one 
Both 
 
Please select one 
Please select one 
Please select one 
Please select one 
Pulse 
Width 
_____ 
_____ 
_____ 
 
_____ 
_____ 
_____ 
_____ 
Rep. Rate 
 
_____ 
_____ 
_____ 
 
_____ 
_____ 
_____ 
_____ 
 Wideband 
Frequencies Available 
(MHz) 
 DIEHL: 125-311 
 RS105: 
UWBTS: 600-4200 
WBTS: 220-6000 
E-Field Level(s) 
Required 
_____ 
_____ 
_____ 
_____ 
Polarization(V/H) 
 
Please select one  
Pulse 
Width 
_____ 
 
Rep. Rate 
 
_____ 
 
_____ 
_____ 
 
Additional Requests 
Stand to support device under test during testing. 
 
The proposed frequency list for the HPM facility is listed below. 
Source 
Primary Frequencies 
(MHz) 
Alternate Frequencies 
(MHz) 
NBTS C 
387, 435, 480 
390, 430, 485 
NBTS A 
1030, 1080, 1150, 1200, 1330, 
1400, 1500, 1600, 1660 
1000, 1090, 1170, 1180, 1310, 
1440, 1450, 1570, 1650 
NBTS A Prime 
1760, 1830, 1900, 1960, 2150, 
2200, 2240, 2450, 2620 
1700, 1815, 1930, 1940, 2080, 
2220, 2230, 2420, 2600 
NBTS B 
8300, 9300, 10700, 11700 
8700, 9500, 11300 
Reltron 
500, 540, 600, 720, 755, 775, 
850, 912, 950, 1178, 1341, 
1395, 1890, 2000, 2140, 2250, 
2375, 2650, 2700, 2750, 2800 
520, 560, 580, 660, 730, 800, 
880, 960, 1140, 1295, 1400, 
1800, 1980, 2150, 2200, 2400, 
2550, 2720, 2755, 2780 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-1 
C.1 All test and measurement instrumentation are characterized and calibrated to ensure 
accurate data are recorded during testing.  The following test equipment is calibrated annually by 
a calibration lab using NIST traceable procedures:  Network Analyzer, Electronic Calibration  
(E-Cal) Module, Spectrum Analyzer, Oscilloscopes, and Pulse generator. 
 
C.2 The rest of the test equipment is calibrated at the HPM Test Facility.  The items calibrated 
at the Test Site are classified into different classes.  Class types and items included in each class 
are as follows: 
 
 
a. 
Node: Cables, Baluns, Attenuators, Diodes, Digital Filters, and Feed-thru Filters 
 
 
b. 
Sensor: DDot, BDot, Standard Gain Horns, Open Ended Waveguides, Current Probes, 
Directional Couplers 
 
 
c. 
ODT: Fiber Optic transmitter to receiver pairs  
 
 
d. 
Digitizer: Oscilloscopes 
 
 
e. 
HPA: High Power Attenuator  
 
 
f. 
Video: Video files 
 
C.3 The following calibration procedures are performed at the Test Site. 
 
C.3.1  Fiber Optics Calibration Procedure. 
 
Fiber optic cables are calibrated as pairs, transmitter to receiver.  The procedure used to calibrate 
the ODS-1500 fiber optic links is as follows:  
 
 
a. 
Startup the server workstation. 
 
 
b. 
Power on the Network Analyzer and allow it to warm up for 30 minutes. 
 
 
c. 
Setup the Network Analyzer parameters as follows: 
 
 
 
Number of points: 4096 
 
 
Start Frequency: 
300 kHz 
 
 
Stop Frequency: 
3.0 GHz 
 
 
Power Level: 
0 dBm 
 
 
Resolution BW: 
1000 Hz 
 
 
d. 
Perform an eCal calibration to calibrate the network analyzer and the cables used to 
connect the network analyzer to the item to be calibrated.  Figure C-1 illustrates this 
configuration. 

TOP 01-2-624 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-2 
 
 
Figure C-1.  Network analyzer calibration configuration. 
 
 
e. 
Remove the E-Cal module. 
 
 
f. 
Connect and configure the transmitters as follows: 
 
 
 
(1)  Verify the fiber ends are clean and then connect to the transmitter to be calibrated. 
 
 
 
(2)  Attach the other end of the fibers to the appropriate receiver input. 
 
 
 
(3)  Auto Detect the transmitters using the Optical Status interface. 
 
 
g. 
Connect the calibrated cables to the transmitter and receiver. The cable from Port 1 of 
the network analyzer should be connected to channel 1 of the transmitter. The cable from Port 2 
of the network analyzer should be connected to the receiver.  Refer to Figure C-2 for 
configuration setup. 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-3 
  
 
Figure C-2.  Fiber optic calibration characterization. 
 
 
 
h. 
Start the Calibration Application and select the New tab.  Figure C-3 illustrates the 
New Cal File window that should open. 
 
 
i. 
In the New Calibration File window enter the following information in each field and 
press Accept when finished: 
 
 
 
Name:  Receiver-Transmitter Serial Number 
 
 
Class select ODT 
 
 
Type:  ODT-15 
 
 
j. 
Select the Open Config tab. 
 
 
k. 
Enter the IP address for the Network Analyzer to be used and Analyzer Model 
information and press Connect. 
 
 

TOP 01-2-624 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-4 
 
 
Figure C-3.  New calibration file screen. 
 
 
 
l. 
In the Configuration window enter the following sweep setup calibration parameters: 
 
 
 
Start Frequency  
3 e+5 
 
 
End Frequency  
3 e+9 
 
 
Power  
 
0 
 
 
Number of Points 4096 
 
 
URL 
 
Receiver IP Address 
 
 
m. Press the “Run Cal Cycle” button.  The analyzer will perform the calibration sweep. 
 
 
n. 
After the calibration sweep is complete close the Configuration window to view the 
calibration.  Figure C-4 illustrates a fiber optic calibration curve. 
 
 
o. 
After the calibration sweep is complete disconnect the cable from the receiver to the 
network analyzer and connect to an oscilloscope. 
 
 
p. 
On the Configuration tab press the Manual Entry button. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-5 
 
q. 
Enter the Scope IP address and Scope Channel number in the window that opens. 
 
 
r.  Press the Cal Pulse button then the Close button. 
 
 
s. 
In the Configuration tab and press Save Calibration. 
 
 
 
 
Figure C-4.  Fiber optic calibration configuration. 
 
 
C.3.2  Cable Calibration Procedure. 
 
The following procedure is used to calibrate coaxial and sucoflex cables. 
 
 
a. 
Startup the server workstation. 
 
 
b. 
Power on the Network Analyzer and allow it to warm up for 30 minutes. 

TOP 01-2-624 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-6 
 
c. 
Setup the Network Analyzer parameters as follows: 
 
 
 
Number of points: 4096 
 
 
Start Frequency: 
300 kHz 
 
 
Stop Frequency: 
13.5 GHz 
 
 
Power Level: 
0 dBm 
 
 
Resolution BW: 
1000 Hz 
 
 
d. 
Perform an eCal calibration to calibrate the network analyzer and the cables used to 
connect the network analyzer to the coaxial/sucoflex cable.  Figure C-1 illustrates this 
configuration. 
 
 
e. 
Remove the E-Cal module and replace with the coaxial/sucoflex cable to be calibrated. 
 
 
f. 
Start the Calibration Application and select the New tab.  Figure C-3 illustrates the 
New Cal File window that should open. 
 
 
g. 
In the New Calibration File window enter the following information in each field and 
press Accept when finished: 
 
 
 
Name:  Cable type and Serial Number 
 
 
Class select Node 
 
 
Type:  Cables 
 
 
h. 
Select the Open Config tab.  
 
 
i. 
Enter the IP address for the Network Analyzer to be used and Analyzer Model 
information and press Connect. 
 
 
j. 
In the Configuration window enter the following sweep setup calibration parameters: 
 
 
 
Start Frequency  
3e+5 
 
 
End Frequency  
1.35 e+10 
 
 
Power  
 
0 
 
 
Number of Points 4096 
 
 
k. 
Press the “Run Cal Cycle” button.  The analyzer will perform the calibration sweep. 
 
 
l. 
After the calibration sweep is complete close the Configuration window to view the 
calibration.  Figure C-5 illustrates a sucoflex calibration curve. 
 
 
m. Open the Configuration tab and press Save Calibration. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-7 
 
 
Figure C-5.  Sucoflex cable calibration. 
 
 
C.3.3  Balun Calibration Procedure. 
 
Baluns are calibrated using an analytic approach.  Since baluns have two inputs and one output, 
the calibration is performed on both sides independently.  
 
 
a. 
Startup the server workstation. 
 
 
b. 
Power on the Network Analyzer and allow it to warm up for 30 minutes. 
 
 
c. 
Setup the Network Analyzer parameters as follows: 
 
 
 
Number of points: 4096 
 
 
Start Frequency: 
1 kHz 
 
 
Stop Frequency: 
13.5 GHz 
 
 
Power Level: 
0 dBm 
 
 
Resolution BW: 
1000 Hz 
 
 
d. 
Perform an eCal calibration to calibrate the network analyzer and the cables used to 
connect the network analyzer to the balun.  Figure C-1 illustrates this configuration. 
 
 
e. 
Remove the E-Cal module and replace with the balun to be calibrated. 

TOP 01-2-624 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-8 
 
f. 
Start the Calibration Application and select the New tab.  Figure C-3 illustrates the 
New Cal File window that should open. 
 
 
g. 
In the New Calibration File window enter the following information in each field and 
press Accept when finished: 
 
 
 
Name:  Balun Type and Serial Number 
 
 
Class select Node 
 
 
Type:  Balun 
 
 
h. 
Configure the balun and cabling as shown in Figure C-6. 
 
 
 
 
Figure C-6.  Balun calibration configuration. 
 
 
 
i. 
 Select the Open Config tab.  
 
 
j. 
Enter the IP address for the Network Analyzer to be used and Analyzer Model 
information and press Connect. 
 
 
k. 
In the Calibration Application window enter the following Sweep Setup calibration 
parameters: 
 
 
 
Start Frequency  
1e+3 
 
 
End Frequency 
13.5e+9 
 
 
Power  
 
0 
 
 
Number of Points 4096 
 
 
l. 
Press the “Run Cal Cycle” button.  The analyzer will perform the calibration sweep. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-9 
 
m. After the calibration sweep is complete close the Configuration window to view the 
calibration.  Figure C-7 illustrates a balun calibration curve. 
 
 
n. 
Open the Configuration tab and press Save Calibration. 
 
 
 
 
Figure C-7.  Balun calibration for DMB-6C. 
 
 
C.3.4  Programmable Attenuators Calibration Procedure. 
 
Each programmable attenuator chassis contains four independently-controlled programmable 
attenuators.  The calibration files should be created with the unit set to 0 dB. 
 
 
a. 
Startup the server workstation. 
 
 
b. 
Power on the Network Analyzer and allow it to warm up for 30 minutes. 
 
 
c. 
Setup the Network Analyzer parameters as follows: 
 
 
 
Number of points: 4096 
 
 
Start Frequency: 
300 kHz 
 
 
Stop Frequency: 
13.5 GHz 
 
 
Power Level: 
0 dBm 
 
 
Resolution BW: 
1000 Hz 

TOP 01-2-624 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-10 
 
d. 
Perform an eCal calibration to calibrate the network analyzer and the cables used to 
connect the network analyzer to the attenuator.  Figure C-1 illustrates this configuration. 
 
e. 
Remove the E-Cal module and replace with the attenuator, connect Port 1 of the 
analyzer to the input of the attenuator channel 1 and Port 2 to the output.  
 
 
f. 
Start the Calibration Application and select the New tab.  Figure C-3 illustrates the 
New Cal File window that should open. 
 
 
g. 
In the New Calibration File window enter the following information in each field and 
press Accept when finished: 
 
 
 
Name:  HPA Serial Number 
 
 
Class select HPA 
 
 
Type:  HPA 
 
 
h. 
Select the Open Config tab.  
 
 
i. 
Enter the IP address for the Network Analyzer to be used and Analyzer Model 
information and press Connect. 
 
 
j. 
In the Calibration Application window enter the following Sweep Setup calibration 
parameters: 
 
 
 
Start Frequency  
300 e+3 
 
 
End Frequency 
13.5 e+9 
 
 
Power  
 
0 
 
 
Number of Points 4096 
 
 
k. 
Press the “Run Cal Cycle” button.  The analyzer will perform the calibration sweep. 
 
 
l. 
After the calibration sweep is complete close the Configuration window to view the 
calibration.  Figure C-8 illustrates a programmable attenuator calibration curve. 
 
 
m. Open the Configuration tab and press Save Calibration. 
 

 
 
TOP 01-2-624 
 
 
6 July 2015 
 
APPENDIX C.  CALIBRATION PROCEDURES. 
 
C-11 
 
 
Figure C-8.  Programmable attenuator calibration. 
 
 
 
 
 
 
 

TOP 01-2-624 
6 July 2015 
 
C-12 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
(This page is intentionally blank.) 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
6 July 2015 
 
APPENDIX D.  GLOSSARY. 
 
D-1 
 
 
1. 
Electric Field – A fundamental component of RF electromagnetic waves, which exists 
when there is a voltage potential difference between two points in space. 
 
2. 
Field Strength – The magnitude of the electric field, in V/m, or magnetic field, in 
amps/meter (A/m). 
 
3. 
Magnetic Field – A field of force produced by a changing electric field. 
 
4. 
Microwave or RF Sources – Any source of radiation in this region of the electromagnetic 
spectrum: radars, microwave ovens, diathermy units or communication facilities. 
 
 
 

TOP 01-2-624 
6 July 2015 
 
D-2 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
(This page is intentionally blank.) 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
6 July 2015 
 
E-1 
APPENDIX E.  ABBREVIATIONS. 
 
 
ADSS 
U.S. Army Test and Evaluation Command Decision Support System 
AR 
Army Regulation 
 
 
CFT 
Continuous Fourier Transform 
 
 
DA Pam 
Department of the Army Pamphlet 
dB 
decibel 
DOD 
Department of Defense 
DODI 
Department of Defense Instruction 
 
 
E-Cal 
electronic calibration 
E-Field 
electric field 
EM 
electromagnetic  
 
 
FFT 
Fast Fourier Transform 
 
 
GHz 
Gigahertz 
 
 
H-Field 
magnetic field 
HPM 
High Power Microwave 
Hz 
Hertz 
 
 
IEEE 
Institute of Electrical and Electronics Engineers 
IFFT 
Inverse Fast Fourier Transform 
IP 
internet protocol 
 
 
km 
kilometer 
kV/m 
kilovolts per meter 
 
 
MHz 
Megahertz 
MIL HDBK 
Military Handbook 
MIL-STD 
Military Standard 
 
 
NIST 
National Institute of Standards and Technology 
 

TOP 01-2-624 
6 July 2015 
 
E-2 
 
APPENDIX E.  ABBREVIATIONS. 
 
 
 
PEL 
Permissible Exposure Limits 
RF 
radio frequency 
 
 
TO 
Test Officer 
TOP 
Test Operations Procedure 
 
 
WBS 
work-breakdown structure 
WSMR 
White Sands Missile Range 
 
 
 
 
 

 
 
TOP 01-2-624 
6 July 2015 
 
F-1 
APPENDIX F.  REFERENCES. 
 
 
1. MIL-STD-464C, Electromagnetic Environmental Effects Requirements For Systems,  
1 December 2010. 
 
2. Directed Energy Test & Evaluation Capability Sensor Suite Software Algorithm Manual, 
8 December 2006. 
 
3. DODI 6055.11, Protecting Personnel from Electromagnetic Fields, 19 August 2009. 
 
4. IEEE C95.1-2005, Standard for Safety Levels with Respect to Human Exposure to RF 
Electromagnetic  Fields, 3kHz to 300GHz, 19 April 2006. 
 
5. IEEE C95.1-2345, Standard for Military Workplaces-Force Health Protection Regarding 
Personnel Exposure to Electric, Magnetic, and Electromagnetic Fields, 0 Hz to 300GHz, 
16 May 2014. 
 
 
 
REFERENCES FOR INFORMATION ONLY 
 
a. Directed Energy Test & Evaluation Capability Sensor Suite Maintenance Manual,  
14 June 2008. 
 
b. MIL-STD-882E, Department of Defense Standard Practice for System Safety,  
11 May 2012. 
 
c. TOP 01-2-511A, Electromagnetic Environmental Effects System Testing,  
20 November 2013.  
 
d. Army Regulation (AR) 70-75, Survivability of Army Personnel and Materiel,  
2 May 2005. 
 
e. AR 73-1, Test and Evaluation Policy, 1 August 2006. 
 
f. DA Pam 73-1, Test and Evaluation in Support of Systems Acquisition, 30 May 2003. 
 
 
 
 
 

TOP 01-2-624 
6 July 2015 
 
F-2 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
(This page is intentionally blank.) 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
6 July 2015 
 
APPENDIX G.  APPROVAL AUTHORITY. 
 
G-1 
 
 
 
 
CSTE-TM 
MEMORANDUM FOR 
Commanders, All Test Centers 
Technical Directors, All Test Centers 
Directors, U.S. Army Evaluation Center 
Commander, U.S. Army Operational Test Command 
6 July 2015 
SUBJECT: Test Operations Procedure (TOP) 01-2-624, High Power Microwave (HPM) 
Testing, Approved for Publication 
1. TOP 01 -2-624, High Power Microwave (HPM) Testing, has been reviewed by the 
U.S. Army Test and Evaluation Command (ATEC) Test Centers, the U.S. Army 
Operational Test Command, and the U.S. Army Evaluation Center. All comments 
received during the formal coordination period have been adjudicated by the preparing 
agency. The scope of the document is as follows: 
This TOP provides guidance in preparing and conducting HPM testing and 
verification of Army and/or Department of Defense systems both new and modified. 
This document adheres to requirements stated in Military Standard-464C 
"Electromagnetic Environmental Effects Requirement for Systems". 
2. This document is approved for publication and has been posted to the Reference 
Library of the ATEC Vision Digital Library System (VDLS). The VDLS website can be 
accessed at https://vdls.atc.army.mill. 
3. Comments, suggestions, or questions on this document should be addressed to U.S. 
Army Test and Evaluation Command (CSTE-TM), 2202 Aberdeen Boulevard-Third Floor, 
Aberdeen Proving Ground, MD 21005-5001 ; ore-mailed to usarmy.apg.atec.mbx.atec-
standards@mail.mil. 
--.. 
ZWIEBEL.MICHA :-=~-=...., 
EL.J.1229197289 :::::!~.,,.,.,_ 
MICHAEL J. ZWIEBEL 
Director, Test Management Directorate (G9) 

TOP 01-2-624 
6 July 2015 
 
G-2 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
(This page is intentionally blank.) 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
TOP 01-2-624 
6 July 2015 
 
 
 
Forward comments, recommended changes, or any pertinent data which may be of use in 
improving this publication to the following address:  Range Infrastructure Division (CSTE-TM), 
U.S. Army Test and Evaluation Command, 2202 Aberdeen Boulevard, Aberdeen Proving 
Ground, Maryland 21005-5001.  Technical information may be obtained from the preparing 
activity:  Survivability, Vulnerability, & Assessment Directorate (TEDT-WSV-E), U.S. Army 
White Sands Missile Range, NM 88002-5178.  Additional copies are available from the Defense 
Technical Information Center, 8725 John J. Kingman Road, STE 0944, Fort Belvoir, VA  22060-
6218.  This document is identified by the accession number (AD No.) printed on the first page.
