---
id: "call_dtic_ada389802"
designation: "CALL"
title: "Impact of the Implementation of Information Technology on the Center for Army Lessons Learned"
edition_date: "2001-03-01"
status: "active"
branch: "army"
pub_type: "CALL"
collection: "lessons-learned"
family: "Histories & Studies"
group: "CALL - Lessons Learned"
category: "leadership-training"
source_url: "https://archive.org/details/DTIC_ADA389802"
pdf: "https://files.trex-arms.com/pdf/army/lessons/call/call_dtic_ada389802.pdf"
library: "https://www.trex-arms.com/doctrine-library?pub=call_dtic_ada389802"
---

> Text-only Markdown of *CALL Impact of the Implementation of Information Technology on the Center for Army Lessons Learned*, from the T.REX ARMS Field Manual Vault EPUB edition; illustrations are omitted (captions kept). Original PDF: https://www.trex-arms.com/doctrine-library?pub=call_dtic_ada389802

# CALL — Impact of the Implementation of Information Technology on the Center for Army Lessons Learned

### NAVAL POSTGRADUATE SCHOOL Monterey, California

## THESIS

by

Anthony Wizner

Thesis Advisor: Erik Jansen

Second Reader: Shelley Gallup

Approved for public release; distribution is unlimited.

20010541 090

### REPORT DOCUMENTATION PAGE Form Approved OMB No. 0704-

Public reporting burden for this collection of information is estimated to average 1 hour per response, including the time for reviewing instruction, searching existing data sources, gathering and maintaining the data needed, and completing and reviewing the collection of information. Send comments regarding this burden estimate or any other aspect of this collection of information, including suggestions for reducing this burden, to Washington headquarters Services, Directorate for Information Operations and Reports, 1215 Jefferson Davis Highway, Suite 1204, Arlington, VA 22202-4302, and to the Office of Management and Budget, Paperwork Reduction Project (0704-0188) Washington DC 20503.

1\. AGENCY USE ONLY (Leave blank) \| 2. REPORT DATE 3. REPORT TYPE AND DATES COVERED March 2001 Master's Thesis

4\. TITLE AND SUBTITLE: Impact of the Implementation of Information \[\| 5. FUNDING NUMBERS Technology on the Center for Army Lessons Learned

6\. AUTHOR(S) Anthony Wizner

7\. PERFORMING ORGANIZATION NAME(S) AND ADDRESS(ES) . PERFORMING ORGANIZATION Naval Postgraduate School EPORT NUMBER

Monterey, CA 93943-5000 9. SPONSORING / MONITORING AGENCY NAME(S) AND ADDRESS(ES) \| 10. SPONSORING / MONITORING

N/A AGENCY REPORT NUMBER

11\. SUPPLEMENTARY NOTES The views expressed in this thesis are those of the author and do not reflect the official policy or position of the Department of Defense or the U.S. Government.

12a. DISTRIBUTION / AVAILABILITY STATEMENT 12b. DISTRIBUTION CODE Approved for public release; distribution is unlimited.

### 13. ABSTRACT (maximum 200 words)

As today's Army moves further into the Information Age and its mission evolves into <sup>a</sup> CONUS-based, Force Projection Army with diverse mission requirements, the ability to collect and disseminate lessons learned never has been more important. Units must be able to use the lessons of those soldiers who have preceded them in order to maximize force multipliers, execute missions right the first time, and save lives.

This research evaluates the impact that the implementation of an Information Technology infrastructure has had on the efficiency of Army's Lessons Learned Process and the overall effectiveness of the Center for Army Lesson Learned to conduct its primary mission. The objective is to determine how Information Technology has changed the organizational structure, culture, reward systems, processes, and personnel skill requirements within CALL.

Research includes an in-depth review of CALL as the Army's mechanism for creating organizational learning, a description of the Lessons Learned Process, an efficiency comparison between the current and previous collection, an analysis of dissemination processes using Extend Simulation Software, and an explanation of the organization's current IT architecture.

14\. SUBJECT TERMS Leaming Organization, Information Technology, Organizational Design, \| 15. NUMBER OF Center For Army Lessons Learned, IT Architecture, CALLCOMS PAGES 146

16\. PRICE CODE

17\. SECURITY 18. SECURITY 19. SECURITY 20. LIMITATION CLASSIFICATION OF CLASSIFICATION OF THIS CLASSIFICATION OF \]} OF ABSTRACT REPORT PAGE ABSTRACT

Unclassified Unclassified Unclassified UL

NSN 7540-01-280-5500 Standard Form 298 (Rev. 2-89) , Prescribed by ANSI Std. 239-18

IMPACT OF THE IMPLEMENTATION OF INFORMATION TECHNOLOGY ON THE CENTER FOR ARMY LESSONS LEARNED

Anthony M. Wizner Captain, U.S. Army B.S., United States Military Academy, 1991

Submitted in partial fulfillment of the requirements for the degree of

## MASTER OF SCIENCE IN INFORMATION TECHNOLOGY MANAGEMENT

from the

NAVAL POSTGRADUATE SCHOOL March 2001

7 ations M, i izner Approved by: Lads Love ansen, Thesis Advisor Mor Keatlegn\_ Shelley Gotlup;' Second Reader 220 Dan C. Boger, Cifairniar Be

Information Systems eae Group

## ABSTRACT

As today's Army moves further into the Information Age and its mission evolves into a CONUS-based, Force Projection Army with diverse mission requirements, the ability to collect and disseminate lessons learned never has been more important. Units must be able to use the lessons of those soldiers who have preceded them in order to maximize force multipliers, execute missions right the first time, and save lives.

This research evaluates the impact that the implementation of an Information Technology infrastructure has had on the efficiency of Amy's Lessons Learned Process and the overall effectiveness of the Center for Army Lesson Learned to conduct its primary mission. The objective is to determine how Information Technology has changed the organizational structure, culture, reward systems, processes, and personne <sup>l</sup> skill requirements within CALL.

Research includes an in-depth review of CALL as the Army's mechanism for creating organizational learning, a description of the Lessons Learned Process, an efficiency comparison between the current and previous collection, an analysis of dissemination processes using Extend Simulation Software, and an explanation of the organization's current IT architecture.

<sup>45</sup> Garvin, pg. 85.

information technology solutions, such as web based access to its current publications and electronic copies sent via the Internet, assists in expediting the information out to its users.

It is important to also track the efficiency of the spread of knowledge. This can be done by evaluating three overlapping stages of learning: cognitive, behavioral and performance improvements. Cognitive learning occurs when members are exposed to new ideas and begin to think differently. Behavioral learning is when members begin to internalize new ideas and alter their behavior. Performance improvement is when changes in behavior lead to measurable improvement in results.46 Because CALL does not have the authority to mandate implementation of its lessons, they are acted upon based on CALL's reputation and their quality alone.

The semi-regular products that result from CALL, such as the CTC Quarterly Bulletin, CTC Trends Bulletin, or Topic Newsletters generate cognitive learning. These products have near-term impact because they are focused on getting individual or unit level leaders to use these lessons prior to their incorporation into formal materials, for example field manuals. The Army uses its proponent schools and military education system to implement behavioral learning. The proponent schools use CALL's products to identify those lessons that will provide an added value to Army operations. These lessons then are incorporated into the long-term organizational memory through the modification of formal training programs and field manuals. As new ideas or TTPs are accepted, they are incorporated into the military education that all soldiers receive as they

<sup>46</sup> Thid. pg. 90 periodically advance in rank. This education then serves as the basis for how they lead their units or perform missions in a tactical environment. Finally, the Army can track the progress as units rotate through the CTCs every 18 months. While at the CTC, each unit is evaluated using the latest doctrine, TTPs, and trend analysis to provide feedback to CALL showing whether the same mistakes are being repeated or the new ideas are being used to maximize unit performance.

## C. WHAT ARE ARMY LESSONS LEARNED?

Before discussing the method that CALL uses 'to transform observations into lessons learned, it is important to understand the definition of a lesson learned. The Cs Army defines a lesson learned as "validated knowledge and experience derived from observations and the historical study of military training, exercises, and combat operations."47 It is CALL's responsibility to identify observations or data that will have a significant impact on/or require changes to one of the DTLOMS. Once this data is validated and bundled as new insight through use of the Lessons Learned System, it is codified as a lesson. These lessons are considered in term of focus, relevant, timely, and useful to affecting behavioral changes. CALL does not consider a lesson "learned" until it has resulted in behavioral change. Its ultimate purpose is not to build a knowledge base of data, but rather to actively engage in the process of changing a specified behavior that exists in the force.

<sup>47</sup> Center for Army Lessons Learned, CALL Handbook 97-13, United States Army Combined Arms Center, Fort Leavenworth, Kansas, pg. 2.

## D. CALL'S LESSONS LEARNED SYSTEM

The system employed by CALL to develop lessons learned is outlined in AR 11- 33, Army Lessons Learned Program. This system establishes a methodology for collecting and analyzing field data and distributing, integrating, and archiving lessons from Army combat operations and training events. CALL breaks its various methods of gathering data into three classifications: Active, Passive, and Active-Passive.

Active collection is done by the AO and CTC Branches when they send out CAAT Teams to observe and record data from ongoing training or operations. Passive collection is done via the website when members of the force either send observations or unit AARs into CALL for inclusion in the CALL DB. Active-Passive collection is done when CALL contacts a unit after the fact and conducts a formal interview or AAR with key members of the organization. It also will contact units that are redeploying from major training events and ask them to send a copy of all OPORDs, AARs, and ROEs to CALL for input into the database. No matter what the source of input of data, CALL will follow the same methodology to glean lessons learned from the data it is provided. This methodology consists of several basic components or stages: Mission Analysis and Planning, Deployment and Link-Up, Collection Operations, Analysis, Distribution and Archive. Only by the exercising of each of these components in asystematic process can CALL provide results in the form of lessons that assist soldiers and units to perform their missions right the first time.

### 1. Mission Analysis and Planning

As with most military operations, effective and detailed planning appears to be central to CALL's success in capturing lessons. When CALL receives a request for assistance or tasking to gather information and observations, mission analysis is initiated. Mission analysis is an attempt by key members of CALL and the requesting organization to determine what specific issues need to be address by the collection plan once it is formed. In the past, the data collection plans have taken a "vacuum cleaner approach." Observation teams were widely deployed and little attempt was made to define explicit learning objectives.48 The result, as earlier noted by General Sullivan, was the collection of a mass amount of data that overloaded the organization's capacity to turn it into useful information or lessons. Senior Army leaders at DA currently select what events have the highest potential for generating valuable lessons and outline the specific issues to be observed by the CAAT. This specific guidance to CALL and the CAATs has created a "telescope" of learning. This change, during mission analysis, in focusing the collection effort early has allowed the human analysts at CALL to no longer be the chokepoint of the Lessons Learned System.

Once mission analysis is completed it serves as the basis for the composition of the collection team and the development of a detailed collection plan. The Combined Arms Assessment Team (CAAT) is composed of 8-12 subject matter experts tasked from the TRADOC proponent school. The CAAT members' specialties are directly related to the issues that are identified during mission analysis. A team chief, external to CALL, also is designated by the Department of the Army and becomes responsible for the development of the actual collection plan and all CAAT collection activities. Team

<sup>48</sup> John C. Henderson, Stephanie Watts Sussman, and James B. Thomas, "Creating and Exploiting Knowledge For Fast Cycle Organizational Response: The Center for Army Lessons Learned", Advances In Applied Business Strategy, Volume 5, 1998, pg 106-107.

Chiefs are generally Lieutenant Colonels or higher depending on the size and difficulty of the collection effort. In addition, CALL assigns an Operations Officer and Operations NCO (OPSO/OPSNCO) to serve as advisors to the team chief on the collection process and as <sup>a</sup> subject matter experts on the use of CALL's collection software CALLCOMS and IT architecture. Furthermore, CALL appoints an analyst to support the CAAT via <sup>a</sup> communication link from Fort Leavenworth. A Combat Camera Crewman can be employed by CALL if needed.

Once the CAAT has been formed and there is sufficient time available, team members travel to CALL for a 3-5 day Collection Workshop. During this workshop the team members refine the collection plan, train team members on the lessons learned process and CALL's methodology. Assisting the CAATs is the software application CALLCOMS. CALLCOMS can be used to formulate the detailed collection plan, delineate collection responsibilities among CAAT members by Battlefield Operating System (BOS), and determine the collection methodology for each task. Once the CAAT is formed, the collection plan completed, and the CAAT members are trained, this phase of the process is complete.

### 2. Deployment and Linkup

This phase begins with the deployment of the CAAT to the collection site or aerial/seaport of embarkation. The CAAT attempts to link-up with the host unit as soon as possible to begin collecting data and, more importantly, to build rapport. During this <sup>p</sup> hase the OPSO/OPSNCO plays a significant role because they are responsible for arranging the counterpart link-up between the CAAT subject matter experts and observed unit personnel. This link-up can be at the staff, unit, or individual level based on the mission analysis conducted during Phase I.

Once the CAAT team has linked-up with the host unit, they begin their collection effort. Host units must supply a CAAT team access to communication links that allows transmittal of e-mail. This communication link allows the CAAT to promptly relay data to CALL analysts via CALCOMS. Since the CAAT personnel are observers and not evaluators, their mission is to support and assist the unit as much as possible, along with collecting data for CALL. Because of this relationship, CAAT should be seen as an asset by the unit leadership and become an integral part of the operation. This phase is complete once the CAAT members linked-up with their host unit counterparts and establish a communication link to CALL.

### 3. Collection Operations

Once on site, CAAT members begin to observe events and collect data in realtime. Collection team members join in on field missions to look for factual, observable events to document. They also perform in their area of expertise, for example carrying and operating communication equipment or even replacing a rifle infantryman.4? No retrospective accounts are taken and only data of a tactical or operational nature are collected. CAAT members are taught to look for systemic-induced problems rather than those due to soldier/leader error or anomalies.

<sup>49</sup> Tbid. pg. 109.

Once an issue is recognized, they examine the events that transpired, try to find the cause and look ahead to identify the potential consequences. This process is called "threading the needle", tracing the path of a problem back to its source in order to gain <sup>a</sup> better understanding of what happened and why.\*° As this process nears completion, team members document their observations and discussion of the events into CALLCOMS using its pre-formatted input form.

While the collection team members work with the unit to gather data, the CAAT team chief consolidates their observations on <sup>a</sup> recurring basis. This information can be transmitted using the File Transfer Protocol (FTP) by way of the Internet, if team members are at a remote location, or downloaded onto the team chief's computer via standard computer disk. The team chief, with the assistance of the OPSO/OPSNCO, then conducts a review of the subjective observations. The purpose of this review is to screen for content, edit grammar, ensure the observations are addressing the collection plan requirements, and identify problems that are potential warstoppers.5! Since the team chief is reviewing the actual file on CALLCOMS that the team member submitted, any cosmetic changes to the file can be completed without requiring further communication with the team member. If the team chief believes the team member has identified an area outside the scope of the collection plan or needs further clarification, he can discuss these issues with the observing team member and correct the CALLCOMS form as necessary.

Once the team chief has completed his review of the CALLCOMS observations, they are forwarded electronically by the CALL OPSO/OPNCO to the CALL analyst at

<sup>50</sup> Tbid. pg. 108.

<sup>51</sup> CALL Handbook 97-13, pg. 14.

Fort Leavenworth. During past operations, such as Operation Restore Hope, five to ten observations a day were transmitted to CALL. CALLCOMS also provides the team chief with the ability to track the current status of any observation and develop an ongoing issue tracking worksheet. A compilation of observations is provided to the supported unit commander during a briefing prior to the CAAT departing the theater.

Moreover, CALL is able to support the collection of passive observations from members of the force. At this time, soldiers throughout the Army can input observations directly to CALL using the CALLCOMS software located on the CALL web site. Once an observation is presented, an analyst is assigned to assist in processing the observation and maintains close contact with the submitter until the procedure is complete. As an observation is forwarded to CALL, it moves into the next phase of the lessons learned process.

### 4. Analysis

During the analysis phase, the raw data of observations gets processed into lessons through an expanded interpretation method that includes feedback from experts around the Army. Even while the CAAT is still deployed and gaining additional observations to support the collection plan, the analyst at CALL is working on taking the CALLCOMS observation previously forwarded to him electronically via FTP and converting it into a lesson. As these observations are received, the analyst transfers them into the CALLCOMS Database (CALLCOMS DB). Supporting documents, such as video, also are received via the Internet and converted so they can be added to the database.

Observations then are categorized in accordance with the BOS as outlined in TRADOC Pamphlet 11-9. Once the observations are indexed, they are scanned for formatting and grammatical errors, and checked to insure they maintain individual or unit anonymity. As the analyst works on observations, he or she relays questions back to the team, as necessary, to resolve conflicts and refine the collection effort. Observations then are posted on electronic bulletin boards on the Secret Internet Protocol Router Network (SIPRNet) and sent electronically to the appropriate specialists at TRADOC agencies to solicit feedback.5?

The analyst also validates the data coming in from the field. Validation occurs when the current observation is compared with past information contained in the CALL DB to. determine frequency and impact. Feedback from the TRADOC experts is used to determine if the current observation is new knowledge or an expansion of existing organizational knowledge. Correspondingly, it can render additional new questions or issues that TRADOC experts would like to see the CAAT team address. This three-way communication between TRADOC experts, the CALL analyst, and the CAAT Team Chief occurs almost daily.

Upon completion of the screening by the analyst, the observation can be released to commands that are rotating into the theater to support their training initiatives. The CALL Director, working in conjunction with the deployed units and the follow-on unit's chain of commands, seeks to gain release authority of lessons. 53 However, "nothing is

<sup>52</sup> Ibid.

<sup>53</sup> CALL Handbook 97-13, pg. 14.

released by CALL until the observed Task Force Commander allows it."54 It is at this point that the observations are codified as lessons.

### 5. Distribution and Archiving

When the CAAT returns from its deployment, the team members and the assigned CALL analyst are responsible for insuring that all lessons are categorized by BOS and compiled into an initial impressions product. A draft of the coordinating initial impressions report is produced by the CAAT, and it is staffed-out to all interested commands and agencies for comment. Normally, agencies receive an initial product within two to three weeks. Once the coordinating initial impressions report is sent out, the CAAT departs CALL, which officially ends their tasking. At this point the OPSO is responsible for finalizing the collection product. Any appropriate comments from the staffing process are added to the final product by the OPSO. Copies of the final impressions report are forwarded to the numerous Army Commands as a guide for future contingencies.

Simultaneously with this distribution, the product is placed in the CALL Database (CALL DB). The CALL DB is a 5-Petabyte storage site of both classified and unclassified data. It serves as the Army's electronic archives of all operations orders, situation reports, and key briefings on post-1973 Army contingency operations. It also contains CTC take home packages, all final exercise reports, all training lessons learned and user feedback on articles from previous CALL publications.55 This automation tool

<sup>54</sup> Interview with Lon Seglie, Senior Actual Operations Analyst-Lessons Learned Division, on 16 January 2001.

<sup>55</sup> Holder, L.D. and Edward Fitzgerald. "The Center for Army Lessons Learned: Winning in the Information Age", Military Review, July-August 1997, pg 55.

allows lessons that are stored to be accessed using various methods. CALL DB can be browsed using several methods: the Library of Congress subject coding system, attributes of the event (i.e. time, location, date, or operation), according to the task, conditions, and standards applied by the CAAT team, or <sup>a</sup> simple word search.°®

After the final impressions report is completed, the CALL Director, in coordination with the Lessons Learned Division, determines whether other CALL products should be developed to further disseminate the information. CALL uses Push and Pull strategies to distribute its lessons. Push distribution is accomplished when information is sent from CALL out to its client base. This can be done through customized or mass market products. CALL also can use pull distribution which is keeping information in acentral, accessible area for uses by its clients. Pull distribution is done through self-service from the CALL website and Internet access to the CALLDB.

The customized products are in the form of training vignettes, handbooks or exportable training packages. They are made in response to request from FORSCOM units to prepare for operating in aparticular environment. Examples are the handbooks that were created for elements of the 10 MD before deploying to Haiti and the training scenarios that were developed for units in Europe to utilize at the CMTC preceding deployment to Bosnia or Kosovo. Mass-market products are in the form of the CALL newsletters, the bi-monthly News From The Front bulletin, Training Quarterly publication, CTC Quarterly bulletins, and special editions. These products are aimed at reaching the widest possible audience and are published on paper, CD-ROM, or sent via e-mail.

<sup>56</sup> Henderson, pg. 111.

The last channel is self-service from the CALL web page. The goal of this service is to be a "one-stop shop where military users can find the information they need to improve training, prepare for a contingency operation, or gather research information."\>7 All of CALL's latest publications are available on the web page. A user can go to the web site and download or read the current products. If the customer desires to gain access to back issues of products or the CALL DB, they can fill out a registration form on the web site and submit it electronically. Once the CALL Executive Officer reviews the application, verifies the customer and their need for access, a password and user identification is sent to the customer through the postal system. Once a customer has access to the CALL DB they can use software tools to access 2.5 million pages of data related by subgroups. While the user enters key search words or terms, the software using artificial intelligence graphically displays information by themes of related subgroups that allows the user to rapidly sort and retrieve whatever information is needed.98

Whatever the method of dissemination, push or pull, that is deemed to be appropriate, the most important function of this last phase of the Lesson Learned Process it to make sure that they have the widest possible impact on the total Army. Because budget constraints do not permit CALL to print all of its products down to the Company/Team Level, they authorize and encourage local reproduction to get access to the lowest levels of the organization. CALL also sees the website as a means to search and download tailored information, lessons, and TTP as needed.

<sup>57</sup> CALL Handbook 97-13, pg. 21.

<sup>58</sup> Holder, pg. 56.

To meet the challenge of operating in an environment that has become increasingly complex and unstable, the Army has sought to become a leaming organization. As a learning organization, the force could rapidly collect and transfer knowledge to make the necessary modifications in its TTPs to increase effectiveness. CALL performs several key functions to enable the Army to operate as <sup>a</sup> learning organization. These functions are outlined in AR 11-33, Army Lessons Learned Program. This manual establishes the CALL methodology for collecting and analyzing field data and distributing, integrating, and archiving lessons from combat operations and training events. The use of information technology has augmented the methodology by providing standardized planning, collecting, and analyzing tools and an alternative dissemination platform.

## V. INFORMATION TECHNOLOGY AT CALL

"The power of the microprocessor \[is\] the fact that shared information can compress time and increase effectiveness, not by a little, but by a lot."59

## A. IT ARCHITECTURE

IT architecture can be defined as the underlying framework that determines and describes the IT resources required by an organization to meet its goals and achieve its vision. The fundamental components of any Information System architecture are its hardware, software, policies, and network.6° When CALL decided to adopt information technology solutions to aid in overcoming the deficiencies that its old "paper and pencil" system had encountered, they sought to find a unifying framework for all aspects of the lessons learned process. This framework would have to support not only the collection teams in the field, the analyst and archivist at Fort Leavenworth, but also units located throughout the world. It was with this in mind that CALL sought to develop an Information Technology architecture to meet all of the diverse demands on its resources. This required identifying the functions that the IT infrastructure must support. CALL determined that the key functions were: for collection teams to be able to input data and electronically send this data to an analyst for processing, the capacity to store data for future retrieval, the capability to search data by various methods, and the ability of CALL's clients to gain access to the data via the Internet. These key functions have

<sup>59</sup> Sullivan, pg. 16.

<sup>60</sup> Rex Buddenburg, "What's Wrong with DoD Information Architectures," http://web1 .nps.navy.mil/~budden, March 2000, pg. 3.

served as design parameters for the development of the information system that CALL has put into place.

## B. CALL'S 3-TIER ARCHITECTURE

To support the key functions CALL identified as being paramount to successfully transferring its lessons learned process to a fully integrated IT process, it developed a 3-Tier Architecture: Client, Application-Web Server, and Data Server. (Figure 5)

[Figure, page 72]

Figure 5. CALL's IT Architecture

The 3-Tier architecture was an attempt to overcome the limitations of older legacy systems. By separating presentation, processing, and data into distinct entities CALL's system permits the parallel development of future hardware, application, or database upgrades without requiring a complete overhaul of the existing system. This design not only decreases upgrade development time, but also has a significant cost savings since only one tier needs replacing at a time, not the entire system.®!

<sup>61</sup> Andrew Combs, "N-Tier Client Server Architectures," www.ilt.com/AEDIS/Ntier, pg. 2-3.

### 1. Tier One

Tier One of this architecture also is classified as the Client Tier. It is responsible for the presentation of the data, receiving user request in HTML, and controlling the user interface. The client can be any member of CALL, DoD government employees, or U.S. Military personnel who have been approved access to the CALL DB by the Operations Cell at Fort Leavenworth.§2

To request access to the CALL DB, aclient must complete the Access Request Form located on the CALL web site. This standardized request form is converted into an e-mail text message that is forwarded to the Operations Cell. The Operation Cell assesses the individual's need to use the database and determines whether to grant access to the FOUO or classified information database. Once approval is granted, the client is issued a USERID and password to gain access to the specified database.

If the client has been granted FOUO access, they can use a PC with an Internet connection and Web Browser to enter the database. Once connected to the CALL web page, clients can enter the assigned USERID and password to issue an HTML request to gain access to information within the CALL DB. When this request has been passed, they move into Tier Two of the architecture. If the client is attempting to access the classified database, they must gain access through computers that are attached to the SIPRNet. Members of CALL must gain access through the 4 PC linked to the SIPRNet located in the classified materiel room of CALL.

<sup>62</sup> CALL Handbook 97-13, pg. 22.

Once the chient's request returns from processing by Tier Two and Tier Three, it will be formatted as either a text or image file. For the client to view or read these files, they must have Adobe Acrobat and TIFF image viewer applications loaded onto their PCs. The CALL web site has both of these applications available for downloading by the client.

### 2. Tier Two

The second tier of the architecture is called the Application-Web Server Tier. This tier protects the data from direct access by the client. It uses middleware located on an application server to conduct interactions with the database translating client calls into database queries and then translating the data from the database into a formatted presentation for the client. This important function is performed by Excalibur's Retrieval Ware 6.7 software application.

Retrieval Ware 6.7 is a framework for information retrieval on an enterprise wide network. It combines two online search capabilities, adaptive pattern recognition and semantic network analysis, into a method for searching disparate databases for text, scanned images, video, and audio documents.63 Adaptive pattern recognition is a search technique that analyzes and matches binary patterns to locate errors such as misspellings or bitmaps which otherwise would not be presented to the client. This fuzzy logic technique allows for an expanded search of documents that would be excluded because of user-input error or optical scanning character recognition errors. The Semantic Network Analysis searches for words in context by recognizing word meanings and relationships.

<sup>63</sup> Geoffrey E. Brock, "Information Retrieval Tools for Knowledge Management," Patricia Seybold's Workgroup Computing Report, January 1998, pg. 4.

This allows the client to drill down into the database using very specific queries. Although RetrievalWare does not permit SQL searches, the quality of the results and document rankings are much higher based on the search techniques it does permit.

As soon as the client inputs his search parameters, RetrievalWare accesses the CALL DB searching from its various libraries. This is the transition point from Tier Two to Tier Three. When the search is complete it presents the client with a list of files that match the search parameters. The client can then select a file for viewing. RetrievalWare displays the information in a format that is supported by Adobe Acrobat or TIFF Image Viewer. This display of information is the transition from Tier Two back to Tier One and completes the client's service request.

The application server that supports RetrievalWare is run on one of the four ProLiant Compaq network servers administered by the ISD Branch. These servers have up to two processors operating at between 667 MHZ to 1 GHZ each, 125GB extemal disk arrays, and 90GB expandable storage capacity. Although the application server is <sup>p</sup> hysically located with servers that support the CALL DB, it is logically separated to allow for a three-tier architecture. Tape backups of the data contained in the CALL DB are located at the Fort Leavenworth DOIM and maintained by the Special Projects section of the ISD.

### 3. Tier Three

The last tier of the architecture is the Data-Server Tier. This tier is responsible for all data storage. CALL's data storage of all classified and unclassified TTPs, lessons learned, OPORDs, AARs, ROEs, and military relevant professional articles, is located in the CALL DB. The CALL DB is also linked to the Combat Arms Research Library

Database (CARL DB), TRADOC DB, and various other databases throughout the Army. The CALL DB is a relational database that currently has 5 Petabytes of storage and is expandable, as future storage needs increase. The database is run on the same supermini computers that support the application server and uses the Excalibur Electronic Filing System (EFS) as the Database Document Management System (DBMS).

EFS allows documents to be stored in accordance with international archival standards and displayed in a format following what the RD branch classifies as a "File Drawer." The "File Drawer" analogy is an attempt to structure the records in a method that is easily accessible and user friendly to members of the DoD. Since military records previously have been kept in large multi-drawer file cabinets, the RD Branch sought to use this common military storage arrangement within the CALL DB. When a user accesses the database, he is presented with a "Cabinet" that contains historical files from a particular storage library. Once a cabinet is selected, a list of "Drawers" is displayed. In each of these drawers are numerous "Folders" and each folder, in turn, contains numerous "documents".64 Documents can be text, slide presentations, audio, video, or imagery files.

Another important aspect of the Data Storage Tier is the method in which the RD processes records for input into the CALL DB. Processing of records is done in two basic ways based on whether it is in paper or electronic format. Records received in a paper format are converted to digitized form using PowerScan or StageWorks scanning software.

<sup>64</sup> Interview with Dr. Scott Lackey, RD Brief Chief, on 16 January 2001.

These software solutions allow for full page Optical Character Recognition while conducting batch oriented processing. This provides the RD branch with the capability to scan up to a thousand pages <sup>a</sup> day of older paper files into digitized text and images if required. RD Archivist organize and prepare the documents for input and then load them into the scanner. All documents are scanned as single page files although the software allows for multi-page scanning. Although this decision increases the amount of space required to store a document and increases the complexity of the File Management System, it is based on improving user access by decreasing the wait time to download <sup>a</sup> file via the Internet.® Once the scanning is complete, the digitized documents are then classified and uploaded into the appropriate CALL DB by the Special Projects section located at DOIM. Documents that are received in electronic format are classified and uploaded by the RD branch directly into to CALL DB.

## C. CALLCOMS SOFTWARE

Equally important to the current network architecture that CALL has established to assist in the storage and dissemination of lessons learned is the software application it developed to aid the collection process. 'AS CALL sought a way to increase the efficiency of the collection process, they conducted an in-house development of <sup>a</sup> software tool that would support all of the requirements of the CAAT. This software, CALLCOMS, assists the CAAT. in five key functions: Collection Plan Building, Issue Tracking, Observation Entry, Administration and Trend Analysis are the five modules of this CALLCOMS. Although it is currently not part of the three-tier architecture, CALL

<sup>65</sup> Tbid.

expects to migrate this application to Tier Two and the CALLCOMS DB to Tier Three during the next fiscal year.66

During the Mission Analysis phase of the collection operations, the Collection Plan Building module is used by the CAAT to identify the parent issues and sub-issues for which the data will be collected. It also permits the CAAT to delineate responsibilities to the identified questions among the CAAT members. The Issue Tracking module allows the CAAT Team Chief to keep abreast of the status of each issue. It depicts where in the collection process that issue is and when events are scheduled that will likely initiate data for an issue. Once a CAAT begins active collection, the Observation Entry module entitles team members to enter data directly into the pre-formatted form. This data is then automatically entered into the CALLCOMS DB. The Administration module equips the CAAT with the ability to transmit files and data from his deployed location to the analyst located at CALL Headquarters.

Once an analyst approves an observation, it is added to the CALLCOMS DB. Currently, there are approximately 15,000-18,000 observations located in this database.' The Trend Analysis permits users to conduct searches of the database for past observations. Limitations to CALLCOMS are that it can only conduct pre-defined queries and does not support SQL-style queries that are typical of a system like Microsoft Access.

<sup>66</sup> Interview conducted with James Walley, LLD Actual Operations Analyst, on 17 January 2001.

<sup>67</sup> Ibid.

## D. CALL GATEWAY WEBSITE AND LAN

The last key piece of technology that is designed to assist CALL in completing its mission is the CALL Gateway web site and internal CALL LAN. The CALL gateway is an Internet web site designed to assist CALL in the passive collection of lessons learned and as a mechanism for the dissemination of TTP and lessons learned to its customers. To goal of the Gateway is to be "a one-stop shop where military users can quickly find information to improve training, prepare for a contingency operation, or gather research information."68 To meet this challenge, the ISD develops and maintains a homepage that has links to current CALL products, the CALL DB, Training Resources, U.S and International News agencies, and the Army homepage.

The CALL LAN is in place to increase office productivity and communication within the organization and with its customers. The network uses Novell Netware 4.11 Operating System to link its 125 PC's to each other and the Internet. The LAN allows members of the organization to tap into the CALL DB, CALLCOM DB, and share files with a download speed of 1.54 MBS via a T-1 Ethernet connection. To run these services, ISD has established aserver farm of 30 servers of different makes and models. These servers run the Gateway as well as provide file storage and print services for the LAN, E-mail for members of CALL, and FTP services for deployed CAAT team members.

Although this robust IT infrastructure is currently in place, CALL, as part of the Defense Information Technology Testbed (DITT), is constantly looking for new

<sup>68</sup> CALL Handbook 97-13, pg. 21.

technologies to assist in fulfilling its core mission of collecting, analyzing, archiving, and disseminating of lessons learned to the total Army. The goal of these future technology enhancements is to enable CALL to furnish tactical commanders with the right information at the right time in the right format.6°

## E. SUMMARY

When CALL adopted an information technology solution to overcoming the deficiencies that its old "paper and pencil" system had encountered, they developed a 3- Tier Architecture to support all aspects of the lessons learned process. Users can now access and search CALL's vast data repositories via an Internet connection. By establishing Client, Application, and Data tiers, CALL has the ability to separate the presentation, processing, and database functions into distinct entities. This permits the parallel development of future hardware, application, or database upgrades without requiring a complete overhaul of the existing system. In addition to the architecture, the development ofthe CALLCOMS software application provides CAAT teams with a planning, collection, and analysis tool designed to improve their efficiency

<sup>69</sup> Holder, pg. 55.

## VI. ANALYSIS OF CALL'S ORGANIZATIONAL DESIGN

"The different parts of an organization can fit well together and function effectively, or fit poorly leading to problems."7°

## A. GALBRAITH'S STAR MODEL

Understanding the dynamics of organizational design, either explicitly or tacitly, is essential for leaders to effectively organize the work of their individuals toward achieving the organization's stated goal or mission. Jay Galbraith identified the policy domains or subsystems of an organization's design that could be altered to bring about the desired state of effectiveness. These policy variables are Task, Structure, Information and Decision Process, People, and Reward Systems.'! In addition to the five

[Figure, page 81]

Figure 6. Galbraith's Modified Star Model policy variables identified by Galbraith, a sixth domain of Culture should be added to the model. (Figure 6) Culture a powerful force of shaping the behavior of individuals and groups and can have profound impacts on all of the other domains.

<sup>70</sup> Nadler, pg. 94.

<sup>71</sup> Jay R. Galbraith, Organizational Design, Addison Wesley Publishing Company, 1976, pg. 12.

For an organization to operate effectively, all of its branches, components, or subparts must be consistently structured and managed by its leadership. For management to improve existing task performance, policy and system variables can be changed to bring about the new desired state. However, because the variables are interdependent, a change in one variable can result in a change in any of the others for better or worse. Therefore, organizational design changes must be comprehensive in nature and will require coordination, compensation, or reinforcement of all the variables. 72

## B. KEY ENVIRONMENTAL FACTORS

Every organization exists within the context of the other groups, organizations, governments and regulations that impact its ability to perform in its market.73 This interaction of elements is considered the organizational environment. For CALL, two key environmental factors have had a profound impact in its ability to perform its primary mission within the Army.

First, since the end of the Gulf War, the number and spectrum of Operations Other Than War (OOTW) missions conducted by the Army has increased exponentially. This has resulted in a transformation of the focus of FORSCOM units to prepare for an OOTW mission, as opposed to conventional warfare as in the past. Because OOTW missions are different in scope and task composition then conventional warfare units have found that current Field Manuals do not adequately address the best methods to perform

<sup>72</sup> Thid. pg. 27.

<sup>73</sup> Nadler, pg. 95.

and train to be successful in this environment. The deficiencies of the Army publication and training system have been offset by CALL's ability to provide relevant and timely TTPs for training units before they deploy.

Secondly, The Department of the Army maintains strict budgetary control over the activities of CALL. The operational budget that CALL receives each fiscal year as part of the Combined Arms Center is approximately \$67,000.74 These funds are used to continually run the day to day operations at CALL headquarters, upgrade its IT architecture, and publish and disseminate its current line of products to clients. In order to initiate new collection operations or create a CAAT, CALL must first get the approva <sup>l</sup> of DA. Once approval is granted, CALL can request that CAAT members be tasked from the various TRADOC Proponent Schools. Additional funds to support the collection operation will be appropriated to CALL for this mission. This strict control over what missions CALL can support, by use of its funding and tasking authority, gives DA the ability to dictate exactly what types of missions CALL should focus its collection and lessons learned process on.

## C. STRATEGY, TASKS, AND TECHNOLOGY

An organization's strategy is the set of concepts that relate its means to its ends. The strategy defines how an organization's task procedures and technology will be employed to produce the end product.'\> For CALL, the end product is defined as

<sup>74</sup> Interview with Dr. Lon Seglie, AO Branch Senior Analyst, 16 January 2001.

<sup>75</sup> Thid.

relevant lessons learned that are accessible for use by the total force. All of CALL's divisions, except the UAN, are focused on helping the organization reach its end product. As the Army has moved into a period of greater uncertainty, caused by the requirement to accomplish any of a diverse spectrum of missions, the speed at which validated TTPs and lessons are provided has become crucial. To achieve this end product, CALL has redesigned the means it must use to reach its desired endstate. The redesigned means is the automation of the key planning, collection, and dissemination tasks to decrease the time required to take an observation and transform it into a valid relevant lesson learned or TTP.

At the operating core level, the information system software CALLCOMS is designed to increase the efficiency of CAAT team members during the planning and collection tasks. The CALLCOMS Collection Plan Building module is used by the CAAT to identify the parent issues and sub-issues that the data are collected for. It also permits the CAAT to delineate responsibilities of collecting data for the identified questions among the CAAT members. This functionality prevents redundancy of effort, since no two CAAT members are assigned to collect data addressing the same parent issue. It also should prevent members from wasting valuable time collecting observation data for issues that are outside the scope of the CAAT mission.

For the middle line level, CALLCOMS Issue Tracking module allows the CAAT Team Chief to keep abreast of the status of each issue. It depicts where in the collection process that issue is and when events are scheduled that will initiate data for an issue. This information allows the CAAT Team Chief to ensure that no issue goes unobserved or to surge resources to more rapidly gather observation data for critical issues. Once observations are ready to be sent to the CALL analyst at Fort Leavenworth, the use of FTP or E-mail provides an Information Technology framework that permits the seamless transfer of information between the operating core and the strategic apex.

For the last task, dissemination, CALL has sought to leverage the use of an Internet Portal as a mechanism for providing TTPs and lessons learned to its customers. The Internet Portal is intended to increase the efficiency and effectiveness of the distribution process in several key ways.

First, it permits interested users 24-hour access to the latest CALL products in electronic form from any PC with an Internet connection. This should not only decrease the dissemination time, because the information does not have to be sent through the U.S. Postal system, but also increases the number of recipients of the information. The dissemination of CALL products is no longer limited to Brigade and larger size organizations, but now any interested soldier can gain access. Secondly, the CALL DB containing products, TTPs, and lessons learned are also available to users with approve <sup>d</sup> access via a Web Browser. This functionality, to access the CALL DB through the Internet, reduces the amount of time it takes for an interested user to search for specific information contained in CALL's vast repositories. Instead of requesting information for CALL, via the telephone as in the past, and waiting for an analyst to search, package, and send the information to the user, they now can search the DB themselves using the Retrieval Ware software.

As with any IT solution, if the fundamental process is good prior to implementing the IT then productivity and efficiency should result. However, if the process is flawed,

IT will not solve the problem, but rather further exacerbate it. CALL's strategy to improve the collection process tasks by incorporating the use of Information Technology has seen remarkable results. It was able to take a paperwork intensive task and simplify and speed up the procedure. With the use of CALLCOMS, the mechanism to transform an observation into a lesson learned has been reduced from a mean time of 4.21 days to 2.64 days. 76

BO

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>Oiie<br />
0<br />
&amp;<br />
0</th>
<th>Ole<br />
Q<br />
ai</th>
</tr>
&#10;<tr>
<td>MeanTime (Days)</td>
<td>2.64</td>
<td>4.21</td>
</tr>
<tr>
<td>Standard Deviation (Days)</td>
<td>1.35</td>
<td>1.77</td>
</tr>
</tbody>
</table>

Table 1. Extend Collection Process Model Data

This reduction of 1.57 days reflects an increase in efficiency of 38% over the previous process. This increased productiveness enables CALL to quickly pass knowledge from deployed troops and embed them in the training program for follow-on troops. This permits units to use others' lessons to change their behavior prior to entering an environment where the mistake could be fatal. The importance of this was evident during Operation Restore Hope when lessons from the 10 Mountain Division were used to create training scenarios for the 25" Infantry Division's rotation to JRTC. The ability to practice likely situations and test TTPs proved invaluable and gave the soldiers the "feeling that I have already been there before.""7"

<sup>76</sup> See Appendix A for an explanation of the Extend Model used to determine the collection process time.

<sup>77</sup> Baird, pg. 387.

CALL's use of the Internet Portal to assist in the dissemination of products and provide access to its information repositories also has shown an increase in efficiency of that task. It has reduced the mean time to search for information from CALL's data repositories from 6.54 days to .902 days.78

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>Do<br />
e</th>
<th>Do</th>
</tr>
&#10;<tr>
<td>Mean Time (Days)</td>
<td>902</td>
<td>6.54</td>
</tr>
<tr>
<td>Standard Deviation (Days)</td>
<td>2.03</td>
<td>1.49</td>
</tr>
</tbody>
</table>

Table 2. Extend User Access Model Data

This 86% reduction in time can be directly linked to replacing human procedure with an automated one consisting of a database containing Internet connectivity. This reduction, however, can be misleading because it is based on all users already having assigned userids. If the requester does not currently have an assigned userid and password from CALL, then the actual time savings is minimal at best. This is due to the primitive process for setting up an account to gain access to the CALL DB, which involves sending your userid and password through the U.S. Mail. Very few members of the Army are presently experiencing the actual benefit of this IT solution, because only 3000 accounts are currently established.

Information Technology's ability to provide solutions to key tasks within CALL is important. CALL's divisions use IT to facilitate the achievement of the organization's mission. It increases the efficiency of the collection and dissemination process and has <sup>a</sup> profound impact on the Structure and People variables of the Star Model.

<sup>78</sup> See Appendix A for an explanation of the Extend Model used to determine the data access process time.

## D. STRUCTURE

The organizational structure of CALL can best be described, using the Mintzberg Framework for Organizational Form, as a Machine Bureaucracy.'? Machine Bureaucracies generally have highly routine operating tasks, very formalized rules and procedures, and a distinct chain of command. Although military organizations traditionally have been seen as a prototypical machine bureaucracies, CALL has some important modifications to these traditional attributes. (Table 3)

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th>Attribute</th>
<th>Machine<br />
Bureaucracy</th>
<th>CALL</th>
</tr>
&#10;<tr>
<td>Coordination Mechanism | Standardized Work</td>
<td></td>
<td>Standardized Work</td>
</tr>
<tr>
<td>Key Part of Organization | Technostructure</td>
<td></td>
<td>Technostructure</td>
</tr>
<tr>
<td>Specialization of Jobs</td>
<td>Horizontal/Vertical</td>
<td>Horizontal/Vertical</td>
</tr>
<tr>
<td>Training</td>
<td>Little</td>
<td>Much</td>
</tr>
<tr>
<td>Indoctrination</td>
<td>Low</td>
<td>High</td>
</tr>
<tr>
<td>Departmentalization</td>
<td>Functional</td>
<td>Product</td>
</tr>
<tr>
<td>Unit Size</td>
<td>Wide bottom, Narrow Top</td>
<td>Wide bottom, Narrow Top</td>
</tr>
<tr>
<td>Control</td>
<td>High Level</td>
<td>Low Level</td>
</tr>
<tr>
<td>Liaison Devices</td>
<td>Few</td>
<td>Few</td>
</tr>
<tr>
<td>Decentralization</td>
<td>Limited</td>
<td>Horizontal Decentralization</td>
</tr>
<tr>
<td>Tech Systems</td>
<td>Routine</td>
<td>Routine</td>
</tr>
<tr>
<td>Environment</td>
<td>Simple and Stable</td>
<td>Complex and Changing</td>
</tr>
<tr>
<td>Power Resides</td>
<td>Technocratic</td>
<td>Technocratic</td>
</tr>
</tbody>
</table>

Table 3. CALL's Organizational Form

One of the key aspects of CALL's structure is the coordinating mechanism used throughout the organization. Coordinating Mechanisms are the methods used to synchronize activities within an organization.80 For CALL, the Lessons Learned Process is used to transfer knowledge and as coordinating mechanism within the Army. The "checklist" of Standard Operating Procedures outlined in AR 11-33 and the collection software CALLCOMS are used to enforce the rules and procedures of the collection

<sup>79</sup> Greenberg, Pg. 297.

<sup>80</sup> Richard Burton and Borge Obel, Strategic Organizational Diagnosis and Design, Kluwer Academic Publishers, 1998, pg. 4.

process. For CALL, standardization of work is important because the operating core composition is different for each CAAT. By maintaining a rigid collection framework and standardized observation format, CALL can achieve symmetry between the collection efforts of various CAATs. Because the standardization of work is paramoun <sup>t</sup> for its success, the actual power within CALL resides in what Mintzberg calls the "Technostructure". For CALL, the Technostructure consists of the Military and Civilian Analysts who developed the checklist style SOP that CAAT teams are required to follow.

Some of the significant attributes in which CALL departs from the traditional Machine Bureaucracy structure are Training, Control, and Departmentalization. Training is important to CALL because to be successful in its mission it must provide a vast amount of training to the OPSO/OPSNCO as well as the CAAT team members. Unlike most traditional organizations, CALL's operating core is drawn from other organizations within its environment (TRADOC proponent schools). Because the operating core is untrained prior to each collection effort, it is paramount that they receive adequate training in order for them to provide any relevant data to the organization.

CALL ensures that CAAT is trained to conduct its collection effort in two ways. First, they provide a seven day course on the Lessons Learned Process for each team prior to their deployment. This training teaches them the CALL Methodology and how to interact with the observed unit, writing skills, and collection planning. Secondly, an OPSO/OPSNCO from CALL is assigned to assist each CAAT while deployed. OPSO/OPSNCO are military officers and senior non-commissioned officers who have received detailed training on the collection methodology by members of the technostructure.

Control is another attribute in which CALL's structure is different from that of a traditional Machine Bureaucracy. Typically, in a Machine Bureaucracy, decisionmaking authority is centralized. Because the environment is stable, the chain of command dictates exactly what's expected to employees and anything other than that must receive special permission.®! In contrast, the environment CAAT members operate in is complex and changing. Because CAAT members are widely dispersed and may have only infrequent e-mail contact with the team chief, they are given wide latitude on their collection efforts. Although they have specific assigned collection requirements, which can be tasked in person or transmitted via an Internet connection, they also have the flexibility to capture observations outside the scope of their responsibility if the situation arises. This loose control allows for the rapid collection of "target of opportunity" type observations, without having to wait for approval from high echelons which may result in missing the collection opportunity altogether.

The last attribute that is a significant departure from a traditional Machine Bureaucracy structure is departmentalization. Departmentalization is the general principle for dividing work and coordinating activities. It is generally revealed by an organizational chart.82, CALL can be classified as departmentalized by Divisional or Product. An organization with a divisional structure aims to minimize the interdependencies between its units, especially when the Information Technology in use

<sup>81</sup> Greenberg, pg. 297.

<sup>82</sup> Burton, pg. 43.

is a database.83 It is common for organizations that are customer or product oriented to adopt this configuration.84¢ The reasons for this classification are two-fold. First, CALL is separated into four major divisions: Lessons Learned, Information Systems, Research, and University After Next. Each division maintains a certain independence in developing, testing, processing, and distributing materials in their respective area. This type of departmentalization creates self contained divisions, each of which are responsible for everything to do with a product.85 Lastly, the only interdependencies among CALL's four branches are linked to the development and implementation of the CALL DB, which serves as a repository of lessons learned and all the organization's work products.

' CALL's coupling of traditional attributes of a Machine Bureaucracy, with <sup>a</sup> substantial training program, product configuration, and low level of control have created an organization that maintains high efficiency while overcoming the dehumanizing and boring nature of standardized tasks. Information Technology has permitted CALL to standardize work within the operating core using CALLCOMS and to adopt a product configuration.

<sup>83</sup> Ibid, pg. 54.

<sup>84</sup> Ibid, pg. 55.

<sup>85</sup> Greenberg, pg. 287.

## E. PEOPLE

The People component deals with changes to the skills, training, and development required of individuals that are part of the workforce. As with most organizations that have such a wide range of missions and responsibilities, CALL requires a myriad of individual skill sets.

CALLs military personnel must have substantial tactical experience in both command and staff positions and a strong knowledge of current doctrine. The Lessons Learned Division's civilian analysts require not only an understanding of current doctrine and its historical context, but also strong analytical and writing skills. Members of the UAN Division must possess strong theoretical and analytical skills that will allow them to envision the emerging knowledge needs of the future force and design systems to meet those needs. The Research Division's archivists, historians, record managers, librarians, and security specialist all require an in-depth understanding of record management and storage processes.

With the introduction of Information Technology into CALL's architecture, the existing skill set was expanded to meet the challenges that these systems introduce. All members of the organization require basic computing skills. Members of the LLD are now required to learn to use the CALLCOMS software and basic TCP/IP skills to successfully accomplish their work. The biggest change in required skills occurs in the ISD and RD Branches. Because of the implementation of IT solutions to the collection process, the RD branch converts from standard file management system to one that is completely reliant on computer hardware and software. Since the ISD is responsible for maintaining the integrity of the data in CALL DB and the conversion of paper documents to electronic form, it has had to hire eleven people that have strong technical backgrounds and show a lot of computer savvy.86 These are different people than were required in the past.

The ISD branch was expanded to not only provide local technical support to the various divisions within CALL, but to maintain the IT architecture itself. This expanded responsibility included the installation and monitoring of the LAN, Internet Portal, Server Farm, and in house development of application software. As a result, ISD workers now require extensive knowledge about TCP/IP, Website management, PC repairs, software engineering, and coding.

Initially, CALL's automation was seen as a method to remove vertical layers of the organization hierarchy. Computer Information Systems, Databases, and E-mail increase the average user's information capacity and eliminate the need for a large middle management.8? Within CALL, the LLD was able to reduce the number of analysts from <sup>a</sup> high of 40, after Operation Desert Storm, to the 10-12 currently used. Even with the reduction of manning, the use of IT systems has diminished overall time to transform observations into lessons or TTPs. A by-product of the incorporation of IT, however, has been a significant increase in the number of personnel required to support the current architecture. In recent years, the LLD branch has seen a reduction in the number of analysts, while the ISD and RD Branches personnel requirements have increased by 25%.

<sup>86</sup> Interview with Dr. Scott Lackey, Chief ISD Branch, 16 January 2001.

<sup>87</sup> Burton, pg. 214.

The skill level and capacity of the People variable helps define the tasks and processes that an organization can adopt and the structure that will best facilitate an increase in efficiency.88 Even so, an organization's Reward System direct impacts its ability to attract and retain qualified personnel.

## F. \| REWARD SYSTEM

Closely tied to the People component is the organization's Reward System. This component includes organizational incentives to motivate and inspire the operating core to achieve its tasks. Rewards generally are classified as intrinsic (psychological rewards from membership) or extrinsic (rewards received from others).89 In the Army, a number of rather intangible concepts such as duty, honor, selfless service, esprit de corps, reputation, and inclusion in the tradition of the institution are important factors in the force's intrinsic non-task reward system. These values are important to motivating the civilian and military analysts who are responsible for the collection and dissemination portion of CALL missions.

In addition to the values that serve as the foundation of the Army, CALL has an additional factor that helps it to motivate its members. This important factor is task significance. Task significance is the impact the work is believed to have on others.%0 Because soldiers' lives may be at stake, members of CALL know the importance of not

<sup>88</sup> Ibid. pg. 212.

<sup>89</sup> Kenneth Thomas and Erik Jansen, "Intrinsic Motivation In The Military," Eight Quadrennial Review of Military Compensation, September 1996, pg. 6.

<sup>90</sup> Greenberg, pg. 71.

only doing a thorough job, but also ensuring it is completed in atimely manner. Failure to do so could result in the loss of lives, while success can assist units in achieving their mission. Task significance leads to members of CALL experiencing asense of meaningfulness in their work, internal work motivation, and a high level of job satisfaction.

However, these intangible factors only can be expected to do so much to improve efficiency within CALL. CALL must build a valuable extrinsic reward package on top of these core values to help sustain its work force. Because of the diverse interests of the members of CALL, the Branch chiefs tailor a reward package to meet their work forces particular needs. In most cases this package includes a very limited combination of education, promotion, monetary, and family incentives.

The first incentive is to increase the educational opportunities within the organization. As with any organization that has a high reliance on Information Technology to conduct its mission, CALL uses technology training and certification as <sup>a</sup> reward for superior job performance. This allows the individual to gain additional proficiency sets, which can then be used to achieve skill variety within their respective division. Skill variety adds to the meaningfulness of the work experience and generally increases job satisfaction. Increasing the workers IT skills, however, can have unintended results. As CALL has increased the training and certification opportunities of its members, it has raised. individuals' marketability to outside organizations and resulted in asignificant turnover in the ISD and RD Branches.

The financial incentives that CALL can implement are limited within the framework of existing Federal statues. Managers have the ability to grant their civilian employees with step increases aS a bonus for superior job performance. Military members are not authorized to pay bonuses for performance. Because of the lack of availability of financial incentives, CALL finds it difficult to compete with civilian organizations to retain some of its critical technological skill workers. Another incentive is to reward superior job performance with time off. This generally is very effective with the military members of the organization. Increasing the amount of time that a service member is home with their family reduces the traditional strains found in many military families. Thus promotion becomes the primary means of unnecessary compensation.

Promotion is another traditional incentive that has limited application within CALL. Because a significant amount of the organization are active duty military members, they are subject to centralized promotion boards. Although their performance while assigned to CALL is evaluated on an OER or NCOER, it does little to influence their actual promotion. This is due to the nature of centralized promotion boards putting increased weight on job performance in key leadership positions such as command and primary staff. Since the positions at CALL do not fall into this category, they are generally weighted less when the board convenes. However, the civilian members of CALL can be selected for promotion within the organization based on job performance.

The current Reward System used by CALL has some significant deficiencies. It currently is structured to rely heavily on the intrinsic motivating factors and not the extrinsic rewards. As CALL continues to exploit cutting edge technological solutions to solve its collection and dissemination missions, CALL struggles to maintain its technical support personnel. The more training and educational opportunities it provides the higher the likelihood workers with these new skill sets will seek a civilian job opportunity with greater pay. Without comparable promotion and financial incentives, CALL will not be able to compete with the civilian workforce and face qualified personnel shortages.

## G. CULTURE

<sup>A</sup> key to the success or failure of any organization to attain productivity is the influence that culture has on its operation. Culture comprises the "values, norms, and expectations shared by the organization's members."?! The culture provides members with a sense of identity, enhances commitment to the organization's mission, and reinforces standards of behavior.°2 At the root of the organization's culture is a set of core characteristics that are valued by its members. For the Army, acore characteristic that has emerged is an openness of communication.

The openness of communication comes from the fact that "good ideas have a high currency when lives are at stake."93 Leaders and the led conduct an open dialogue to reflect on why actions occur and finding appropriate solutions. The idea is that "information is not a source of power but an objective commodity that belongs to the organization, not to individuals."°4 This leads to the rewarding of individuals who share information, as being team players, not necessarily those who come up with the idea. It

<sup>91</sup> Charles O'Reilly, "Managing Organizational Culture", California Management Review, 1989, pg. 289.

<sup>92</sup> Greenberg, pg. 258.

<sup>93</sup> Henderson, pg. 106.

<sup>94</sup> Thid.

is this openness that provides input to the lessons learned process and allows CALL to successfully conduct its mission.

To support the Army's culture, CALL sees itself as the fundamental mechanism for sharing information across its parent organization. Its focus on "what units are doing, not who is doing it"? also supports the values of teamwork and not seeking personal credit for ideas. By establishing a method that supports the unanimity of sources for lessons, CALL is reinforcing the idea that members of the Army can be creative in their use of TTPs. Leaders are allowed to be innovative and take reasonable risks. If they are successful, their new methods are spread through the entire force; if they fail, they are free to learn from their mistakes without reprisal.

Another important function of CALL's culture is its ability to stress the importance of the organization's mission to members of the CAAT team that are temporarily assigned to the organization. During their methodology training, members of the LLD Branch reinforce the idea that sharing of information in critical by reminding the CAAT members "everything boils down to making sure the soldier in harms way has the knowledge needed to prevail and survive."®6 By transmitting information through stories about how CALL products have successfully impacted units in the past, it is able to introduce its core value to these members.

Within CALL, as most large diverse organizations, multiple subcultures exist. Two distinct subcultures have emerged along functional lines. One supports the core

<sup>95</sup> Interview with DR. Lon Seglie, AO Branch Senior Analyst, 16 January 2001.

<sup>96</sup> Tbid.

characteristic of the Army to promote openness of communication through the sharing of information; the other values the promotion of innovation. Although both subcultures accept the role of CALL, conflict exists when the organization's budget is allocated.?"

The first subgroup is composed of the elements that were part of CALL when it was founded in 1985. It includes elements of the LLD, ISD, and RD. This group feels that the most important core value of the organization is the facilitation of sharing information within the Army. They have accepted the use of Information Technology as <sup>a</sup> means to achieving this value, but feel that the core function of CALL should remain providing support to soldier. If funds are to be allocated, this group feels that they should be used to support the production of more frequent products, assist collection operations, or on the IT architecture to augment the support to the user.?8

The other subculture is composed of former pieces of the Army Knowledge Network. It includes the elements of UAN and RD. This group feels the most important core value is the promotion of innovation. This group sees IT as a method for providing enterprise-wide knowledge and learning management for the Army After Next. They value the innovation above everything else. If funds are to be allocated, this subculture feels it should be used to find solutions to tomorrow's challenges even if they diminish CALL effectiveness today. They are exploring cutting edge technology solutions for knowledge tools, knowledge applications, and learning applications.

<sup>97</sup> Interview with Ken Vanderpool, Chief ISD Branch, 17 January 2001.

<sup>98</sup> Ibid.

CALL's use of IT has created two distinct subcultures within the organization. One sees the technology as a method to support the Task policy variable. The other sees CALL's primary role as serving as testbed for future innovations for the force. The close relationship between the Culture and People policy variables is evident by which individuals support each subculture. Those individuals who use IT to assist them complete their work, such as analysts, OPSO/OPNCOS, and historians feel it is a means to an end. The members of the organization with strong technical backgrounds and responsible for maintaining the IT architecture, want to see it continue to maintain a cutting edge level.

## H. INFORMATION AND DECISION PROCESSES

This component of the model includes the organization's decision mechanisms, the information the organization requires, and controls to make sure information is disseminated to its client base. As with most organizations that adopt IT solutions, CALL believed it could exploit the information processing power of the computer to improve service to its customers.2? IT provides CALL with a method for decisionmaking, formalized data, and data transmission. !00

CALL's mechanism for decision making is contained within the various modules of the CALLCOMS software. During the Mission Analysis phase of the collection operations, the Collection Plan Building module is used by the CAAT to identify the parent issues and sub-issues for which the data will be collected. This serves as the

<sup>99</sup> Galbraith, pg. 25.

<sup>100</sup> Thid. pg. 27.

blueprint for the entire collection operation. As issues are identified, the CAAT Team Chief can assign collection assets (team members) to each area to ensure comprehensive coverage of the problem areas.

Once the Collection Phase of the operation begins, the CALLCOMS Issue Tracking module allows the CAAT Team Chief to keep abreast of the collection effort. It depicts the current collection status of each issue, when the next event is scheduled that will likely initiate data, and what resources have been allocated to the issue. This provides the decision-maker with a greater understanding of the problem and real-time information to permit the surging of resources to an issue, if necessary.

Finally, during the Analysis Phase of the operation, the CALLCOMS Trend Analysis module allows CALL to use mathematical models to identify existing trends in the observation data that it receives from the CAAT. This data can be used to modify the CAAT's current collection plan. Modification may result in additional resources or time being given to an issue that has shown to be a troublesome trend during analysis or needs further development. The Trend Analysis also can identify issues that may need coverage in atopical CALL newsletter or other publication. This supports the rapid transmittal of information to the force to correct a deficiency or problem area.

IT supports the formalization of data by creating categories and storage schemes.!01 CALL uses two methods to formalize data. The first is the use of <sup>a</sup> standardized observation collection form. As part of the active collection process, the form is part of the CALLCOMS software and is used by CAAT members to annotate the

<sup>101</sup> Thid, pg. 25.

task, condition, and information of each observation. For passive collection, a shell form is located on the CALL Web Site and allows users to enter the required information, which is then transmitted, to an analyst for review. Presently, CALL's active collection process has provided a valuable means to formalize data, however since the passive input method has not experienced high user volume it has cause the adaptation of Active-Passive collection.

The second method of formalization is found in storage of data. Whether the observation is active or passive, once it has been entered into the CALLCOMS DB it is categorized for storage by the relevant BOS that it supports. Users can then search CALLCOMS by BOS to identify various observations. The Trend Analysis module's models scour the stored data for recurring trends also use the BOS tags. This allows the formalized data to be fed back into the decision process.!0?

The CALL DB contains operations orders, situation reports, CTC take home packages, all final exercise reports, all training lessons learned and user feedback on articles from previous CALL publications. These documents are tagged using several methods: the Library of Congress subject coding system, attributes of the event (i.e. time, location, date, or operation), according to the task, conditions, and standards applied by the CAAT team, or a simple word search. The RetrievalWare software that CALL utilizes to support user access into the DB supports searching for documents using any of the tagging methods or a simple word search.

<sup>102</sup> Tbid.

The last important aspect of this component is the methods that data are transmitted to the organization clients. For CALL, it has sought to augment, and later replace, its paper product mailing with an Internet web page that provides access to all of its products and services. CALL sees the use of the web page and IT as "the way to do <sup>a</sup> better job getting our products to the Army."!®3 = For CALL to be an effective organization, it must be able to facilitate the transfer of knowledge among its clients and change its behavior when required. Providing avalued service that is widely used by the Army can only do this.

Although 75% of the respondents believe that information and products from CALL were of great value to the Army, most felt that the products were underutilized.!%4 This is due to two prevalent problems. The first is that the current paper products are in limited distribution down to the Brigade level. This leaves most of the individuals who derive the greatest benefit from the TTPs that CALL produces without direct access to the paper copies. CALL has identified this as <sup>a</sup> large problem and has hoped the Internet would provide it with an easy solution. As a fix to this dissemination problem, the CALL Web Page provides access to all of it products and controlled access to' its databases. This has not occurred due to a lack of access to computer systems, alack of knowledge in the userbase about this service, and the bureaucratic method used to gain access to the databases.

<sup>103</sup> Interview with Dr. Lon Seglie, AO Senior Analyst, 17 January 2001.

<sup>104</sup> See Appendix B for information on survey questions, scope, and methodology.

Currently most soldiers in the Army do not have direct access to computer systems or Internet connection in there work place. In most units, automation tools and e-mail accounts are limited to commanders and primary staff officers. This prevents the average soldier or leader from logging on to CALL's webpage while on duty to download current CALL products. If they do have access to a computer at home, they must also use a much slower connection to download or search for data than would be available from a T-1 LAN connection at the workplace.

Another problem is CALL's new dissemination process. It faces a lack of user knowledge about its existence. 41.9% of company grade officers who had just come from serving in key leadership positions as company commanders or platoon leaders did not even know that CALL had a website or provided its products via the Internet. Of those who knew about the web site, only 33% even used the service.!95 If CALL wants to use the Internet as its primary dissemination method, it needs to increase users' awareness of its existence. As one respondent claimed "CALL is a misnomer, it should be called Center for Lessons Storage, because information does not make it to the actual user."

The last issue is access to CALL databases. Because of the sensitivity of some of the information it possesses, CALL maintains tight control over access to its data. However, the bureaucratic process for setting up an account to gain access to the CALL DB, which involves sending a userid and password through the U.S. Mail, takes too long to be of any service. Only 3000 registered users currently have access to the

<sup>105</sup> See Appendix B for survey results.

CALLDB.!% Ifa soldier tries to use CALL to find a quick answer to a training issue or <sup>a</sup> TTP and has to wait days for a response, they are not likely use the resource again in the future. To be a more effective resource and provide a mechanism to change behavior and impact training, access must be more widely disseminated.

## I. SUMMARY

Understanding the dynamics of CALL's design is essential to analyze the efficiency of its process and how effectively it achieves the organization's stated goal or mission. By looking at the organization through the six policy variables, one can see that many aspects of the organization are in congruence. The incorporation of IT has had an impact on all of the variables, however the Structure, Information and Decision Process, and Tasks variables need to be modified if CALL is to increase its process efficiency. One must remember, though, because the variables are interdependent, that a change in one variable can result in achange in any of the others for better or worse.

<sup>106</sup> January 2001 CALL DB Usage Statistics.

## VII. CONCLUSIONS AND RECOMMENDATIONS

## A. CONCLUSIONS

During the early 1990's an information technology architecture was introduced at CALL as means to improve the existing lessons learned process. Up until this time CALL had produced "little of enduring value because data overwhelmed our pencil-andpaper system."!07 The goal of senior Army leadership was to use the capabilities of the technology to increase the efficiency of both the collection and dissemination of lessons throughout the Army. CALL's improved rapid process would result in a significant increase to the effectiveness of all combat units.!}08 After six years, the information technology architecture and organizational design that CALL established has mixed results. Although it has shown a significant increase in its collection process efficiency, the dissemination of information has not provided either the efficiency or effectiveness that initially was sought.

The incorporation of information technology on the collection process has increased efficiency because of a congruence between the policy variables of the Star Model, especially the Task, Structure, Information and Decision Processes variables. The key technologies that have helped achieve this congruence is the CALLCOMS software application and the FTP functionality of the Internet. CALLCOMS has provided the planning tools to assist the CAAT develop and manage its collection effort

<sup>107</sup> Sullivan, pg. 208.

<sup>108</sup> Tid. pg. 204.

(Task Variable). It supports the standardization of the collection process tasks so that the quality of data remains relatively consistent between CAATs (Structure Variable). It also provides a means to formalize the data so that it can be categorized and stored for later use by CALL analysts or clients (Information and Decision Process Variable) . The use of FTP protocol facilitates the need to accomplish more with fewer personnel because it allows a flattening of the organizational hierarchy through a internetted information process (Structure and People Variables).

This congruence of variables has resulted in the reduction in time required to produce new and validated lessons to the force. In Somalia, CALL had an average 4-5 days turn around from observation to validated lesson;!9? this was reduced to 2-3 day during Operations in Bosnia and Kosovo.!!9 This analytical data is supported by the empirical data gather from the Extend models that found the reduction in time to be from 4.21 to 2.64, or a 38% improvement in efficiency of the collection process.

While the effect of information technology on the dissemination process has not produced the intended improvements its has had significant positive impact. CALL's dissemination process seems to be better suited to aid units that are preparing for large scale deployments. This is because they follow a product "push" dissemination strategy. This strategy identifies lessons or knowledge that would be useful to the force and sends it directly to the force. During preparations for operations in Haiti, CALL tapped into its existing database and developed tailored soldier handbooks to cover customs, TTPs, and

<sup>109</sup> Henderson, pg. 105

<sup>110</sup> Interview with CPT Leo Nascimento, 16 January 2001.

small unit procedures for conducting peacekeeping missions. These products were "pushed" to member of the 10" Mountain Division before they deployed as part of the train-up. They also were able to use the efficiency of the collection process to develop "push" scenario packages for units to rehearse operational tasks while at the CTCs before they deployed.!!!\| The success of these type "push" products is evident in the 25" Infantry Division's experience in Haiti where they faced 23 of 26 JRTC scenarios that CALL developed for their pre-deployment train-up.!!2

The incongruence of the dissemination process is due to a disconnect between the Task, Structure, and Information Variables associated with the "pull" distribution strategy. This incongruence has created a dissemination process that is not efficient and reduces the overall effectiveness of the organization. The intent of the CALL Webpage is to allow users to gain quick access to information when they need something (Task Variable) .113 However, the existing bureaucratic process for setting up an account to gain access to the CALL DB, which involves sending auserid and password through the U.S. Mail, takes too long to be of any service (Task Variable). If a soldier tries to use CALL to find a quick answer to a training issue or a TTP and has to wait days for <sup>a</sup> response, they will not likely use the resource again in the future. Using empirical data from the Extend model, if a user does not already possess access to the CALLDB then it takes 22% longer to get information then simply contacting CALL via the telephone and

<sup>111</sup> Henderson, pg. 105.

<sup>112</sup> Baird, pg. 387.

<sup>113</sup> Sullivan, pg. 209.

asking an analyst to find the information for them. Since, the incorporation of information technology has flattened the organizational hierarchy, few analysts are available to provide this service (Structure Variable).

The intended "pull" of information has not occurred on a wide scale due to a lack of access to computer systems, a lack of knowledge in the user-base about this service, and the bureaucratic method used to gain access to the databases (Information Variable). Because the degree to which CALL achieves it goals depends on the quality of the work it publishes and its usefulness, if its customer-base does not know of its services or use it products, then it is not effective.!14 My study found that 41.9% of company grade officers who had just come from serving in key leadership positions as company commanders or platoon leaders did not even know that CALL had a website or provided its products via the Internet. of those who knew about the web site, only 33% used the service.!15\_ One respondent to the survey stated, "CALL produces good observations, but they are not widely used because they are not widely disseminated."!!6 In fact the top organizations outside of CALL and DOIM to access the CALLDB are CAS3, DoD Contractors, CGSC, and Fort McClellan.!!7\_\_ This indicates that most of the requests came from members of the service not currently in key leadership positions but are currently obtaining military education. To be a more effective resource and provide a

<sup>114</sup> Henderson, pg. 112.

<sup>115</sup> See Appendix B for survey results.

<sup>116</sup> CALL User Survey Conducted on 1-5 Feb 01 at Fort Knox, Kentucky.

<sup>117</sup> January 2001 CALL DB Usage Statistics.

mechanism to change behavior and impact training, access must be more widely disseminated to members of FORSCOM.

## B. RECOMMENDATIONS

Although CALL has shown a significant increase in its collection process efficiency, the dissemination of information has not provided the efficiency or effectiveness that was initially sought. The following changes to the existing process would improve CALL's performance in these key areas:

- <sup>e</sup> Increase user-base knowledge by going to TRADOC proponent schools and informing soldiers of CALL's products and services.
- eUse push distribution strategy of products down to company/platoon level email accounts.
- <sup>e</sup> Assign userids and passwords to all key leader positions down to platoon leader and require unit S-3 to manage passwords. S-3 shops can contact CALL to update passwords as new platoon leaders assume the position.

The first change will increase potential clients' knowledge of the services that CALL can provide. By going to the TRADOC schools and conducting aone to two hour , briefing as part of the Officer Basic, Officer Advance, and CAS3 courses, they will teach young officers about CALL and its services and reinforce the importance of information sharing. Officers exposed to this information early in their careers, will be more likely to realize the benefit of CALL and seek out their products or assistance. This should greatly improve the number of users and increase CALL's impact as the Army's learning mechanism.

As more Army units become linked via post LANs or use of the Internet, CALL can exploit this medium to further increase it reach. They can use the no-cost electronic distribution of its products via E-mail to extend its dispersion from Brigade to company/platoon level. This will put CALL products in the hands of key leaders all the way down to the lowest levels of the organization. This type of deep penetration into the organization hierarchy will provide another substantial positive impact on CALL effectiveness to create shared learning across the organization. The challenge in this "push" distribution is to get and update E-mail addresses of all potential cents. This can be done by maintaining close contact with the MACOM Chief Information Officers or through a standardization of unit E-mail addresses that are linked to position not individual names.

The last recommendation is to assign userids and passwords to all key leader positions down to and including platoon leader positions. This will allow any officer serving in a leadership position to gain access to the restricted CALL database. Soldiers then will be able, through their first line leader, to get information, TTPs, and documents to assist training without incurring a substantial time lag. This will reinforce the use of CALL, its TTPs and lessons because of its responsiveness as an asset that is widely available. The difficulty in this method of creating widespread access to the CALL DB is in maintaining control of the userids and passwords. This function can be done at the Battalion level, by the S-3 Training Office. The S-3 can request the necessary userids and passwords and assign them to their current leaders. Once a leader transfers out of that position, the S-3 will contact CALL and request that a new password be issued for that position account. Again the key is not to link the userid to a person, but rather a position. Centralizing the management of the accounts at the Battalion Operations and Training Office level, ensures that the individual responsible for the overall training plan of the organization also is responsible for providing and encouraging access to CALL's products and services.

The impact of these changes within the Army would be significant. Not only would CALL show an increase in the efficiency of its dissemination of information, but, more importantly, it would provide a deeper penetration into organizations' client-base. This penetration would improve CALL's effectiveness because its products would be better known, easily accessed, and widely used.

# APPENDIX A. SIMULATION MODELS OF CALL'S COLLECTION PROCESS AND USER ACCESS TO THE CALL DB

## A. EXTEND SIMULATION SOFTWARE

The purpose of using the Extend model software is to develop a logical description of how a system performs a real world activity. This model can be used for carrying out experiments on the system over time to determine inefficiencies of design and identify chokepoints or problem areas before actual implementation.!!8

The Extend software creates a representation of the key tasks that CALL must perform in order to accomplish their mission. These results serve as a way to measure the impact that the incorporation of IT has had on the collection process and the ability of CALL's customers to rapidly gain access to the products and lessons that the organization produces and manages.

To determine the impact that IT has had on the efficiency of the process, four models were developed to replicate the previous and current CALL process for collecting and analyzing observations and user access to information contained m.CALL's data storage repositories. The data used as a basis for the input variables for the models are derived from interviews with members of CALL, historical data provided by the ISD and AO Branch, or from personnel observations of the execution of specific tasks by either members or clients of CALL.

<sup>118</sup> Extend User Manual, Imagine That Inc, 1997, pg. 4.

## GENERAL MODEL ASSUMPTIONS

The following assumptions were used in the development of the basic models:

### 1. Collection Process Models.

- e CAAT Team Members' general writing and processing of observations does not improve significantly over the 30-60 days that they are deployed.
- e Since CAAT SMEs have similar military experience, service time, and skills, they do not have significantly different observation processing success rates.
- e Work day is 18 hours, 7 days a week.
- e Each simulation represents 30 days of collection effort.
- e Communication link to CALL is established before collection operations begin.
- e All Internet connections are made using a 56K modem, while all faxes use a 14.4K modem.

### 2. Database Access Models.

- e Access to information is available 24 hours, 7 days a week.
- e Users requiring access are members of the United States Armed Forces only.
- e All requests via Internet will be made using a 56K modem.
- e All requests without IT will be vid telephone.
- e The Internet portal does not experience any significant down time that prevents user access.
- e Users know exactly what information they want to search for and the topics are located in CALL's database.

### C. CALL OBSERVATION COLLECTION PROCESS MODEL USING INFORMATION TECHNOLOGY

The purpose of this model is to depict the current CALL observation collection process that includes various types of Information Technology. (Figure 7) This process incorporates the use of the CALLCOMS software to assist CAAT members in the <sup>p</sup> lanning, collection, and processing of observations in the field. It also depicts the use

[Figure, page 117]

Figure 7. CAAT Observation Collection Process w/IT of FTP, to transmit CALLCOMS forms from forward deployed locations to CALL at Fort Leavenworth via established communication links.

The following tasks are pivotal in the accurate depiction of this process:

- Observation Collection.
- Draft CALLCOMS Form.
- Review Observations by CAAT Team Chief.
- Returned to CAAT SME for Refinement.
- Analyst Review.

e Analyst Input nto CALLCOM DB.

### 3. Explanation of Key Task Blocks and the Data Used for Each Task.

This block of the model simulates the CAAT SMEs' daily collection of observations throughout their deployment in the theater of actual operations. There are usually 3-5 observations a day that arrive to the system in a Poisson distribution with a mean value of 6 hours per observation.

### b. Draft CALLCOMS Form.

This block depicts the time that it takes a CAAT member to record their observations in the correct format using the CALLCOMS application software on their assigned PC. This value is calculated by a random number generator following a normal distribution with a mean of 2 hours and a standard deviation of 1.

This hierarchical block depicts the series of tasks that a CAAT Team Chief must complete to evaluate a CAAT member's CALLCOMS observation for relevance, completeness, accuracy, and grammatical errors. The team chief receives the file by either uploading the CAAT member's electronic file from a floppy disk onto his PC or receiving it via FTP. It begins with a review by the team chief that takes a timevalue based on a random number generator following a normal distribution with a mean of 1.5 hours and a standard deviation of 1. Once it has been reviewed, the CALLCOMS observation is passed to a decision block that simulates the success rate that observation will have in being approved on the first attempt. Since the observation is in electronic form, minor adjustments can be made by the team chief to speed the process up. The historical rate of success on first drafts is 30%. If the observation is approved, it is sent to the Analyst Review task via FTP. If the observation fails, it is sent to the Returned to CAAT SME for Refinement task.

This hierarchical block depicts the series of tasks that occur when a CAAT Team Member gets aCALLCOMS observation returned by the CAAT Team Chief for corrections. The team member makes the necessary adjustments and forwards the CALLCOMS observation back to the team chief for another review. The time that the rewrite requires is based on a random number generator following anormal distribution with a mean of 2 hours and a standard deviation of 1. The team chief review time is based on a random number generator following anormal distribution with a mean of 1.5 hours and a standard deviation of 1. Once it has been reviewed, the CALLCOMS observation is passed to a decision block which simulates the success rate that observation will have in being approved on the second attempt. The historical rate of success on second drafts is 70%. If the observation is approved, it is sent to the Analyst Review task via FTP. If the observation fails, it is passed to the Returned to CAAT SME for major rework.

### e. Analyst Review.

This block depicts the tasks that occur when CALLCOMS observation is FTPed to the civilian analyst at Fort Leavenworth. The analyst receives the observation and then reviews it for content relevance, and grammatical errors. This value is calculated by arandom number generator following anormal distribution with a mean of 2 hours and a standard deviation of 1. Once it has been evaluated, the observation is passed to a decision block that to determine if it is sent back to the CAAT for content refinement or validation. The historical rate of validation is 40%.

### f Analyst Input into CALLCOM DB.

This block depicts a CALLCOMS observation that has been validated by the CAAT Team Chief and FTPed to the civilian analyst at Fort Leavenworth for input into the CALLCOMS DB. This value is calculated by a random number generator following a normal distribution with a mean of 3 hours and a standard deviation of 1.5. The large standard deviation is based on the priority of the analyst's effort for reviewing observations and providing feedback to the deployed CAAT, not on immediate input to the database.

### D. CALL OBSERVATION COLLECTION PROCESS BEFORE USING INFORMATION TECHNOLOGY

The purpose of this model is to depict the previous CALL observation collection process that did not include the use of Information Technology solutions. (Figure8) This process incorporates the use of a "Paper and Pencil" system by the CAAT to aid in the collection and processing of observations in the field. It also depicts the use of fax machines or US Mail carriers to transmit CALLCOMS forms from forward deployed locations to CALL at Fort Leavenworth.

The following tasks are pivotal in the accurate depiction of this process:

e Observation Collection.

- <sup>e</sup> Draft Observation Manual Form.
- <sup>e</sup> Review Observations by CAAT Team Chief.
- <sup>e</sup> Returned to CAAT SME for Refinement.
- <sup>e</sup> Analyst Review Observations.
- <sup>e</sup> Observations Typed by CALL.

[Figure, page 121]

Figure 8. CAAT Observation Collection Process w/o IT

### a. Observation Collection.

This block of the model simulates the CAAT SMEs' daily collection of observations throughout their deployment in the theater of actual operations. There are usually 3-5 observations a day that arrive to the system in a Poisson distribution with <sup>a</sup> mean value of 6 hours per observation.

### b. Draft Observation Manual Form.

This block depicts the time that it takes a CAAT member to manually record their observation in the correct format using preprinted paper observation shells. This value is calculated by arandom number generator following anormal distribution with a mean of 2 hours and a standard deviation of 1.

### c. Review Observations by CAAT Team Chief.

This hierarchical block depicts the series of tasks that a CAAT Team Chief must complete to evaluate a CAAT member's observation for relevance, completeness, accuracy, and grammatical errors. The team chief receives the paper form when it is hand delivered by the CAAT SME. It begins with a review by the team chief that takes a time-value based on a random number generator following a normal distribution with a mean of 2 hours and a standard deviation of 1. Once it has been reviewed the observation is passed to a decision block that simulates the success rate that observation has of being approved on the first attempt. Since the observation is in paper form, corrections can be written on the page to assist the SME. The historical rate of success on first drafts is 30%. If the observation is approved, it is faxed to the Analyst Review task. If the observation fails, it is passed to the Returned to CAAT SME for Refinement task.

### d. Returned to CAAT SME for Refinement.

This hierarchical block depicts the series of tasks that occur when a CAAT Team Member gets an observation returned by the CAAT Team Chief for corrections. The team member rewrites the observation, making the necessary adjustments and delivers the corrected observation back to the team chief for another review. The time that the rewrite requires is based on a random number generator following a normal distribution with a mean of 3 hours and a standard deviation of 2. The team chief review time is based on a random number generator following a normal distribution with a mean of 1.5 hours and a standard deviation of 1. Once it has been reviewed, the observation is passed to a decision block which simulates the success rate that observation will have of being approved on the second attempt. The historical rate of success on second drafts is 70%. If the observation is approved it is faxed to the Analyst Review task. If the observation fails, it is passed to the Returned to CAAT SME for major rework.

### e. Analyst Review Observation.

This block depicts the tasks that occur when an observation is faxed to the civilian analyst at Fort Leavenworth. The analyst receives the observation and reviews it for content, relevance, and grammatical errors. This value is calculated by arandom number generator following anormal distribution with a mean of 2 hours and a standard deviation of 1. Once it has been evaluated, the observation is passed to a decision block that will determine if it is sent back to the CAAT for content refinement or validation. The historical rate of validation is 40%.

### f Observation Typed by CALL.

This block depicts an observation that is validated by the CAAT Team Chief and faxed to the civilian analyst at Fort Leavenworth for typing so it can be included in the final product report. This value is calculated by arandom number generator following anormal distribution with a mean of 6 hours and a standard deviation of 2. The large standard deviation is based on the typing being done by CALL secretaries as <sup>a</sup> secondary responsibility.

### E. USER ACCESS TO LESSONS IN CALL DB USING CURRENT INFORMATION TECHNOLOGY

The purpose of this model is to depict the current process that clients of CALL use to access information, products, and TTP from the CALL DB. (Figure 9) This process incorporates the use of an Internet Portal to gain access to the CALL DB from various installations around the US and the world. It also depicts the use of Excalibur Retrieval Ware to search and present files on the Client PC where they can be stored or printed for use.

[Figure, page 124]

Figure 9. User Access to CALL DB w/IT

The following tasks are pivotal in the accurate depiction of this process:

- e CALL Web Page Receives a Request.
- e User has Access.
- e Requests Password Be Issued.
- e Search Database.
- e Download Product.

### a. CALL Web Page Receives a Request.

This block of the model depicts when a client uses the Internet to gain access to the CALL Gateway and signs on to gain access to the CALL DB. There are usually 5-10 attempts a day to gain access to the CALL DB. These attempts arrive in <sup>a</sup> Poisson distribution with a mean value of 2 hours per observation.

### b. \| User has Access.

This block is a decision variable. It is used to route the user to the database if they previously have been assigned auserid and password. If they do not have a userid, they are routed to the Request Password Be Issued task. 75% of users who want to gain access will already possess <sup>a</sup> userid and password.

### c. Requests Password Be Issued.

This hierarchical block depicts the series of tasks that occur when a client needs to request a userid and password from CALL to gain access to the CALL DB. The user fills out a request form on the CALL web page and transmits it to the CALL headquarters section. The time to complete this task is calculated by arandom number generator following anormal distribution with a mean of .25 hours and a standard deviation of 1. Once the request has been submitted, CALL confirms the user's need for access by contacting their military chain-of-command. This task has a mean time of <sup>12</sup> hours with a standard deviation of 2. Once confirmation of the user's need for access is ascertained, the request is forwarded to the CALL Director for final approval. This task has a 75% probability of success. If approval is granted, auserid and password is issued and mailed to the requester via US Mail. This task is a uniform distribution with <sup>a</sup> maximum time of 6 days and a minimum of 2 days. If the request is denied, a letter informing the client of why the request was turned down is sent via US Mail as well.

### d. Search Database.

This activity depicts the user searching the CALL DB with Excalibur Retrieval Ware to find the information, TTPs, or products they require from CALL. The time of this task is determined by a random number generator using a normal distribution with a mean of 1 hour with a standard deviation of 1.

### e. Download Product.

This activity simulates the user downloading the required products from the CALL DB using a 56k-modem communication link. The time of this task is determined by a random number generator creating a file size between 1OKB and 50MB and then dividing the file size by the connection speed.

### F. USER ACCESS TO LESSONS PRIOR TO CURRENT INFORMATION TECHNOLOGY ARCHITECTURE

### 1. Purpose.

The purpose of this model is to depict the previous process that clients of CALL use to access information, products, and TTP from the CALL DB. (Figure 10) This process illustrates the use of a telephone to call in a request for assistance to CALL. Once CALL receives the request, it is assigned to one of the three civilian analysts. The analyst searches through CALL's information repositories and packages the information for the user. The information is then sent to the user via the US Mail.

### 2. Key Tasks Depicted in the Model.

The following tasks are pivotal in the accurate depiction of this process:

- e CALL Receives a Request from a Client.
- e Analyst Searches for Information.
- ° Information Sent to User via US Mail.

[Figure, page 127]

Figure 10. User Access to CALL Lessons Learned w/o IT

### 3. Explanation of Key Task Blocks and Data Used for Each Task.

### a. CALL Receives a Request from a Client.

This block of the model depicts when a client contacts CALL via telephone to request assistance on finding information, a particular CALL product, or copies of current TTPs. There are usually 2-3 attempts to gain information from CALL a day that arrive to the system in a Poisson distribution with a mean value of 12 hours per observation.

### b. Analyst Searches for Information.

This activity depicts the hierarchical process that the civilian analyst undergoes in searching the CALL repositories and products to find the requested information and then tailor the products to meet the client's specific needs. The time for the task of finding the required information is determined by a random number generator using a normal distribution with a mean of 12 hour with a standard deviation of 2. Once the information has been identified, the next task is tailoring and packaging the information so it can be mailed to the client. The time for this task is determined using a normal distribution with a mean of 12 hours and a standard deviation of 1.

### c. Information Sent to User via US Mail.

This task depicts the time it takes for the tailored package of information to be sent via US Mail to the client. This task is a uniform distribution with a maximum time of 6 days and a minimum of 2 days.

## G. SIMULATION RESULTS

To simulate the Observation Collection Process, each of the models was run for a duration of 30 days, which is about the standard amount of time that a CAAT does actual collection operations. Table 1 depicts the results of the simulations.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>()<br />
QO<br />
P</th>
<th>0<br />
QO<br />
P<br />
0</th>
</tr>
&#10;<tr>
<td># of 30 Day Simulations</td>
<td>5</td>
<td>5</td>
</tr>
<tr>
<td># Observations</td>
<td>602</td>
<td>587</td>
</tr>
<tr>
<td>Total Time (Days)</td>
<td>1589.28</td>
<td>2471.27</td>
</tr>
<tr>
<td>MeanTime (Days)</td>
<td>2.64</td>
<td>4.21</td>
</tr>
<tr>
<td>Standard Deviation (Days)</td>
<td>1.35</td>
<td>1.77</td>
</tr>
<tr>
<td>Confidence Level</td>
<td>18</td>
<td>24</td>
</tr>
</tbody>
</table>

Table 3. Extend Collection Process Model Data

To measure user accessibility to information from CALL, the two simulations for these process were run multiple times for a duration of 60 days each. The results are listed in Table 4.

<table style="width:99%;">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr>
<th></th>
<th>Databa</th>
<th>Data A<br />
Q</th>
</tr>
&#10;<tr>
<td># of 60 Day Simulations</td>
<td>3</td>
<td>3</td>
</tr>
<tr>
<td># Observations</td>
<td>492</td>
<td>135</td>
</tr>
<tr>
<td>Total Time (Days)</td>
<td>444.12</td>
<td>882.53</td>
</tr>
<tr>
<td>Mean Time (Days)</td>
<td>.902</td>
<td>6.54</td>
</tr>
<tr>
<td>Standard Deviation (Days)</td>
<td>2.03</td>
<td>1.49</td>
</tr>
</tbody>
</table>

Table 4. Extend User Access Model Data

# APPENDIX B. SURVEY OF CALL CLIENTS

## A. SURVEY DESIGN

The survey was designed to collect both objective and subjective data. The purpose of the objective survey items is to collect data on the specific level of users knowledge of the services that CALL provides for members of the Army. Subjective items were included to gather the perceptions and opinions of the users on the effectiveness of CALL in providing meaningful lessons, products, or TTPs.

## B. SELECTION OF RESPONDENTS

The focus of the selection of respondents was to identify the group within the Army to whom CALL products are primarily targeted. Since most of CALL's products are oriented on the tactical level of doctrine and focus on Brigade and lower level topics, its key target group is company grade officers.

The reason that company grade officers are a critical target group is two fold. First, they serve in many of the key company and platoon leadership positions throughout the Army. In these positions they are responsible for the planning and supervision of the individual and collective training within their units and deployment during combat. If CALL's products can effect the way training is planned or the method by which it is conducted, through its TTPs and lessons, it will be disseminated down to the individual level resulting in the widest possible impact on the force. Secondly, a key aspect of the Army's Officer Professional Development Program is based on commander's training their subordinates on the latest warfighting Tactics, Techniques, and Procedures. CALL can identify itself as an invaluable asset earlier in these officers' careers, it is likely that they will use the latest TTPs outlined in CALL products in the development of their subordinates and throughout the remainder of their careers.

Once the key target group was identified, they could be questioned to provide insights on CALL's products, dissemination channels, and overall impact on training. Thirty-Five respondents were identified to participate in the survey from the Combined Arms Officer Advance Course at Fort Knox, Kentucky. All of the respondents were required to have a general knowledge of CALL's mission within the Army. They included representatives from all the major combat arms branches to include Armor, Infantry, Field Artillery, and Aviation. Additionally, each respondent was required to have served as a Platoon Leader or Executive Officer and at least one-third of the respondents had to serve as a Company Commander or a Battalion Staff Officer.

## C. SURVEY INSTRUMENT

The survey instrument used a combination of yes/no questions reflecting user's knowledge of the services provided by CALL, as well as open ended questions designed to gain subjective perceptions about CALL effectiveness. Respondents were informed that research would be conducted on a non-attribution basis, and that they would remain anonymous. It was believed that anonymous input would result in a more candid disclosure of information. The survey contained three sections.

### 1. Section One.

Section one asked respondents to answer questions concerning aspects of their military career, to include: Current Rank, Duty Status, Branch, Duty Positions Served, Duty Stations, and Number of Years in Service. This information was used to ensure that <sup>a</sup> wide breadth of experiences throughout the Army would be sampled.

### 2. Section Two.

Section two contained questions to determine the respondents knowledge of CALL, the services that it provides, and the level of their interaction with the organization. Participants were asked to answer a series of objective yes/no questions on CALL, its products, and the Information Technology solutions they currently employ. The answers to these questions will provide data that is an adequate representation of the company grade officer's overall knowledge and usage of CALL products and services. The questions from section two of the survey are shown as Figure 11.

[Figure, page 133]

Figure 11. User Survey Section Two

### 3. Section Three.

Section three gathered respondent's subjective opinions of CALL's impact on the Amy, adaptation of Information Technology to disseminate lessons learned, and which clients get the greatest utility from its products. Respondents were given the opportunity to give a brief narrative to explain the factors that influenced their answer. The questions from section three of the survey are shown as Figure 12.

[Figure, page 134]

Figure 12. User Survey Section Three

## D. SURVEY RESPONSE STATISTICS

Of the 35 surveys that were sent out to prospective respondents, a total of 31 were returned for a response rate of 88.6%. Responses were received from members of all the combat arms branches. Additionally, 83.9% of the responses had served as both a Platoon Leader and Company Executive Officer, 41.9% had served as Company Commander, and 45.2% as a Battalion Staff Officer. The cumulative experience level of the response was sufficient in finding that the sample provides adequate data to reach general conclusions on the scope of company grade officer's knowledge of CALL and its products. The collected data is also sufficient to reach findings on the effectiveness of CALL in achieving its mission, at least within this key target group. A summary of survey section two response findings are depicted in Table 6 and Table 7 .

[Figure, page 135]

Table 6. Survey Section Two Results For Questions 1-6

Survey section three results identified 75% of the respondents feeling that information and products from CALL were of value to the Army and company grade officer in particular, however they felt that the products were under utilized. Their various reasons included: Paper copies not being disseminated by Battalion senior leadership to their units, CALL not "advertising" the usefulness of its products, or lack of access to computer systems that are linked to the Internet or with E-mail capability. Another important finding is the respondents answer to the question concerning which group within the Army gets the most utility from CALLs products. 40% of the subjective answers identified company grade officers serving in commander or battalion staff 0% of the responses identified small unit leaders at the company positions, an additional <sup>2</sup>

[Figure, page 136]

Table 7. Survey Section Two Results For Questions 7-9 group for CALL to or lower level. These indicate that CALL users agree that the key target to improve the use of its services is the company grade officer.

## LIST OF REFERENCES

1989 CAC Annual Command Histories, Center For Army Lesson Learned, pg. 191-192.

1990 CAC Annual Command Histories, Center For Army Lesson Learned, pg. 94.

Baird, Lloyd, John C. Henderson, and Stephanie Watts, "Learning From Action: An Analysis of the Center for Army Lessons Learned", Human Resource Management, Winter 1997, Volume 36, pg. 385-395.

Brock, Geoffrey E., "Information Retrieval Tools for Knowledge Management," Patricia Seybold's Workgroup Computing Report, January 1998.

Buddenburg, Rex, "What's Wrong with DoD Information Architectures," http://web\] .nps.navy.mil/~budden, March 2000.

Burton, Richard and Borge Obel, Strategic Organizational Diagnosis and Design, Kluwer Academic Publishers, 1998.

Chapman, Anne W., Carol J. Lilly,John L. Romjue and Susan Canedy, Prepare The Army For War: A Historical Overview of the Army Training and Doctrine Command 1973-1998, Military History Office, United States Army Training and Doctrine Command, Fort Monroe, Virginia 1998.

Center for Army Lessons Learned Web Site, http://www.call.army.mil.

Leavenworth, Kansas.

Center for Army Lessons Learned, CALL Handbook 97-13, United States Anny Combined Arms Center, Fort Leavenworth, Kansas. , CALL Handbook 96-02, United States Army Combined Arms Center, Fort Leavenworth, Kansas. , Memorandum for Record, 27 February 1995, Subject: ADCST Input to Annual Command History Report, United States Army Combined Arms Center, Fort

, Memorandum for Information, 11 September 1989, Subject: The Center for Army Lessons Learned Overview, United States Army Combined Arms Center, Fort Leavenworth, Kansas.

, "Learning Lessons in a Force Projection Army", CALL Newsletter 93-02, United States Army Combined Arms Center, Fort Leavenworth, Kansas, May 1993.

Combs, Andrew, "N-Tier Client Server Architectures," www.ilt.com/AEDIS/Ntier.

U.S. Army Combined Arms Center Web Site, http://www.army.mil.cac.

Galbraith, Jay R., Organizational Design, Addison Wesley Publishing Company, 1976

Garvin, David A. "Building A Learning Organization", Harvard Business Review, July-August 1993, pg. 78-91.

General Accounting Office Web Site, http://www.gao.gov.

Greenberg, Jerald. Managing Behavior In Organizations, Prentice Hall, 1999.

Extend User Manual, Imagine That Inc, 1997,

Heijst, Gertjan, "Organizing Corporate Memories", http://spuds.cpsc.ucalragy.ca/KAW, 1996.

Henderson, John C., Stephanie Watts Sussman, and James B. Thomas, "Creating and Exploiting Knowledge For Fast Cycle Organizational Response: The Center for Army Lessons Learned", Advances In Applied Business Strategy, Volume 5, 1998, pg 103- 128.

Holder, L.D. and Edward Fitzgerald. "The Center for Army Lessons Learned: Winning in the Information Age", Military Review, July-August 1997.

Inspector General Department of Defense, "Review of Department of Defense Lessons Learned Programs", September 1994.

Kim, Danie\] H, "The Link between Individual and Organizational Learning," Sloan Management Review, Fall 1993, pg. 36-49.

McCaskey, Michael. "Framework for Analyzing Work Groups", Harvard Business School, 1997.

Nadler, David A. and Michael Tushman. "Organization, Congruence, and Effectiveness", Organizational Dynamics, Autumn 1980.

O'Reilly, Charles. "Managing Organizational Culture", California Management Review, 1989.

Ricks, Thomas E. "Lessons Learned: Army Devises System To Decide What Does and Does Not Work", The Wall Street Journal, 23 May 1997, pg. Al.

Seglie, Lon, "The Army Transformation- Learning While Doing", Military Review, September-October 2000, pg. 44-47.

Starry, Michael Starry "It's Not The Same Old Army," Armed Forces Journal, October 1995. Sullivan, Gordon R. and Michael V. Harper, Hope is Not A Method, Random House, 1996. Thomas, Kenneth and Erik Jansen. "Intrinsic Motivation In The Military," Fight Quadrennial Review of Military Compensation, September 1996. United States General Accounting Office, "Army Training: National Training Center's Potential Has Not Been Realized", GAO/NSIAD 86-130, 23 July 1986. , "Army Training: Prioritizing and Follow up on Lessons Learned Should Minimize Recurring Weaknesses", GAO/NSIAD 93-231, 16 September 1993. , "Military Training: Potential to Use Lessons Learned to Avoid Past Mistakes Is Largely Untapped", GAO/NSIAD 95-152, 9 August 1995. , "Army Training: Full Training Benefits From Army's Combat Training Centers Are Not Being Realized", GAO/NSIAD 99-210, 16 September 1999.

University After Next Pamphlet, TRADOC Program Office for University After Next, U.S. Army TRADOC, 1999.

## INITIAL DISTRIBUTION LIST

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr>
<th>-</th>
<th>Defense Technical Information Center cccsssssscccccessessecceeeecncceeeeeeesssssnecerseaeeseseees</th>
</tr>
&#10;<tr>
<td></td>
<td>8725 John J. Kingman Road, Suite 0944</td>
</tr>
<tr>
<td></td>
<td>Ft. Belvoir, VA 22060-6218</td>
</tr>
<tr>
<td></td>
<td>Dudley Knox Library4<br />
i<br />
te<br />
errr errr errr rrr rrrrr rr rr rrr rr eretrer<br />
r</td>
</tr>
<tr>
<td></td>
<td>Naval Postgraduate School</td>
</tr>
<tr>
<td></td>
<td>411 Dyer Road</td>
</tr>
<tr>
<td></td>
<td>Monterey, CA 93943-5101</td>
</tr>
<tr>
<td></td>
<td>veccssccssssssssssecosssesscssessesuessesscesussessvenesasesecsstssseseesseese<br />
Code<br />
CC/EK<br />
Professor<br />
Erik<br />
Jansen<br />
,</td>
</tr>
<tr>
<td></td>
<td>Naval Postgraduate School</td>
</tr>
<tr>
<td></td>
<td>Monterey, CA 93943</td>
</tr>
<tr>
<td></td>
<td>Professor Shelley Gallup, Code JW/SGcecccccsccsseeseesseeseeneerseserenserserseneenereeeesenenens</td>
</tr>
<tr>
<td></td>
<td>Naval Postgraduate School</td>
</tr>
<tr>
<td></td>
<td>Monterey, CA 93943</td>
</tr>
<tr>
<td></td>
<td>CPT Anthony M. Wizner<br />
eer errr rT rer rrr rrr rrTererr rr rrr rere rit rite<br />
ere</td>
</tr>
<tr>
<td></td>
<td>1168 Hidden Creek Circle</td>
</tr>
<tr>
<td></td>
<td>Hickory, NC 28602</td>
</tr>
<tr>
<td></td>
<td>William Wiznerceeeeeccceeeee</td>
</tr>
<tr>
<td></td>
<td>8544 Stone Harbor Avenue</td>
</tr>
<tr>
<td></td>
<td>Las Vegas, NV 89145</td>
</tr>
<tr>
<td></td>
<td>For Army Lessons Learned<br />
Center</td>
</tr>
<tr>
<td></td>
<td>201 Augur Avenue</td>
</tr>
<tr>
<td></td>
<td>Fort Leavenworth, KS 66027-1314</td>
</tr>
</tbody>
</table>

# About this edition

CALL — CALL — Impact of the Implementation of Information Technology on the Center for Army Lessons Learned

Public domain (U.S. Government work). Mirrored by [T.REX ARMS](https://trex-arms.com).

Source: https://archive.org/details/DTIC_ADA389802
