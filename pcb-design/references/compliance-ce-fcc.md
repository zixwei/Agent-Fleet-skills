# CE, UKCA, FCC and ISED compliance for electronic products

Use this file to work out which EU, UK, US and Canadian rules apply to an electronic product with or without a radio, which harmonised standards and test reports it needs, what goes in the technical file, the declaration of conformity and the labels, what a pre-certified radio module does and does not cover, and to write a compliance plan with a rough budget. All dates and citations are as of October 2026, read on EUR-Lex, eCFR, the European Commission and gov.uk unless marked. Elsewhere: designing to pass EMC, the FCC and CISPR 32 limit tables and pre-compliance testing in `pcb-design/references/emc-design-and-precompliance.md`; mains insulation, clearance and creepage in `pcb-design/references/protection-and-mains-safety.md`; module antennas and RF integration in `peripherals/references/communication-modules.md` sections 15–16; module certificates by MCU family in `microcontrollers/references/esp-family.md` and `microcontrollers/references/nrf52-nrf54.md`; OTA in `embedded-firmware/references/webui-and-ota.md`; secure boot, flash encryption and production locking in `embedded-firmware/references/flashing-and-debugging.md`.

Markers: **(common practice)** is how labs and manufacturers usually work, without a legal text behind it. **(unverified: reason)** could not be checked against the regulation, the Official Journal or the regulator in October 2026, for the reason given. **(rough estimate)** is an order of magnitude for planning, not a quote.

This file is a planning aid. It is not legal advice and does not replace the regulations, the standards or a test lab. Tell the user so whenever the product is going to market.

## Quick rules

1. Decide first: radio or not, mains or not, battery or not, consumer or professional, internet-connected or not, which markets. Those six answers choose the rules (section 1).
2. A product with any radio is CE marked under the Radio Equipment Directive (RED) 2014/53/EU, which covers its safety and EMC as well; list the RED, not the EMC Directive or the LVD, on its declaration (section 2.1).
3. An internet-connected radio product placed on the EU market from 1 August 2025 must meet RED Article 3(3)(d), and (e) and (f) where they apply (Delegated Regulation (EU) 2022/30 as amended by (EU) 2023/2444).
4. EN 18031-1/-2/-3:2024 give presumption of conformity only with restrictions: if the user may skip setting a password, they give none (Implementing Decision (EU) 2025/138). Then a notified body is needed.
5. The Cyber Resilience Act (EU) 2024/2847 already applies in part: vulnerability and incident reporting since 11 September 2026, also for products placed on the market earlier. Its main obligations apply from 11 December 2027, when Delegated Regulation 2022/30 is repealed (Delegated Regulation (EU) 2026/339).
6. A pre-certified radio module saves the radio spectrum tests only if used exactly as certified (antenna, power, firmware settings). The host still needs EMC, safety, RF exposure, cybersecurity, RoHS and its own declaration, and in the US a Part 15 Subpart B authorisation (section 7).
7. For a typical 2.4 GHz Wi-Fi / BLE product the EU standard set is EN 300 328, EN 301 489-17 (with EN 301 489-1), EN 62368-1, EN 62311 or EN 62479, EN 18031-1 (and -2 when it handles personal data) and EN IEC 63000. Check the version cited in the Official Journal on the day you sign the declaration (section 5).
8. The General Product Safety Regulation (EU) 2023/988 applies from 13 December 2024 to consumer products for every risk the sector law does not cover, and adds identification duties: type, batch or serial number, the manufacturer's postal and electronic address, an EU economic operator (section 2.6).
9. Keep the technical file and the declaration for 10 years after the last unit is placed on the market (RED Article 10(3); GPSR Article 9(3)).
10. In the US most digital devices may use the Supplier's Declaration of Conformity (SDoC) under Part 15 Subpart B; a transmitter needs FCC certification through a TCB, or a modular grant that the host follows (section 9).
11. FCC electronic labels must be reachable in no more than three steps from the settings menu, and the device or its package still needs a physical label (47 CFR 2.935).
12. Great Britain still recognises the CE marking under the Product Safety and Metrology (Amendment) Regulations 2024 with no end date stated (gov.uk, updated 21 August 2026). Consumer connectable products also need the PSTI security requirements and a statement of compliance (section 11).
13. Write a compliance plan before the layout is frozen; EMC and radio fixes after the board is built cost a revision (section 13).

## 1. Decide what applies

| Question | If yes | Rules |
|---|---|---|
| Does it contain a radio transmitter or receiver (Wi-Fi, BLE, LoRa, cellular, NFC, GNSS)? | Radio product | EU: RED. US: Part 15 Subpart C (or other parts) plus Subpart B. Canada: RSS-Gen, RSS-247 or other RSS, plus ICES-003 |
| No radio, electronic? | Non-radio product | EU: EMC Directive 2014/30/EU. US: Part 15 Subpart B. Canada: ICES-003 |
| Does it run on or contain 50–1000 V AC or 75–1500 V DC (non-radio)? | LVD product | EU: Low Voltage Directive 2014/35/EU (LVD Article 1). A radio product follows RED 3(1)(a) with no voltage limit |
| Electrical or electronic equipment at all? | — | RoHS 2011/65/EU, WEEE 2012/19/EU, REACH Article 33 |
| Contains or ships with a battery? | — | Batteries Regulation (EU) 2023/1542 |
| Sold to or likely to be used by consumers? | Consumer product | GPSR (EU) 2023/988; UK PSTI if connectable; ecodesign standby (EU) 2023/826 for household equipment |
| Connects to the internet, directly or through a hub or phone? | Connected | EU: RED 3(3)(d) now, CRA from 11 Dec 2027 (reporting already). UK: PSTI |
| Processes personal, traffic or location data, or is a toy, childcare product or wearable? | — | RED 3(3)(e) |
| Lets the user transfer money, monetary value or virtual currency? | — | RED 3(3)(f) |
| Markets | — | EU (CE), Great Britain (UKCA or CE), Northern Ireland (CE, or CE + UKNI), US (FCC), Canada (ISED), others (section 12) |

Write the answers into the compliance plan (section 13) and the project README.

## 2. EU legislation as of October 2026

| Act | Applies to | Key dates | What you do |
|---|---|---|---|
| RED 2014/53/EU | Radio equipment | In application | Essential requirements 3(1)(a) safety, 3(1)(b) EMC, 3(2) spectrum, 3(3) where activated; DoC; CE |
| Delegated Regulation (EU) 2022/30 | Internet-connected radio equipment and some others (section 3) | Applies from 1 August 2025 ((EU) 2023/2444); repealed with effect from 11 December 2027 ((EU) 2026/339) | Meet RED 3(3)(d)(e)(f); EN 18031 with its restrictions |
| EMC Directive 2014/30/EU | Non-radio apparatus | In application | EN 55032 / EN 55035 or other harmonised standards; DoC; CE |
| LVD 2014/35/EU | Non-radio equipment at 50–1000 V AC / 75–1500 V DC | In application | Safety standard (EN 62368-1 for ICT and AV equipment); DoC; CE |
| RoHS 2011/65/EU with (EU) 2015/863 | EEE | 10 restricted substances | Material declarations; EN IEC 63000:2018 technical documentation; CE covers RoHS |
| REACH (EC) 1907/2006 | Articles containing Candidate List substances | Candidate List updated twice a year | Article 33 information; ECHA notification; SCIP |
| WEEE 2012/19/EU | EEE | In application | Crossed-out wheeled bin; producer registration in each Member State where you sell (common practice for the details) |
| Batteries Regulation (EU) 2023/1542 | Batteries, and products that contain them | Staged (section 2.5) | Labels, removability, documentation, EPR |
| GPSR (EU) 2023/988 | Consumer products | Applies from 13 December 2024 | Risk analysis, identification, EU economic operator, instructions |
| Cyber Resilience Act (EU) 2024/2847 | Products with digital elements | Reporting from 11 Sep 2026; main obligations from 11 Dec 2027 | Section 4 |
| Ecodesign standby (EU) 2023/826 | Household equipment in its Annex II | Applies from 9 May 2025 | Off, standby and networked standby power limits (section 2.7) |

### 2.1 RED replaces the EMC Directive and the LVD for radio products

- RED Article 3(1)(a) covers "the protection of health and safety of persons and of domestic animals and the protection of property", with the LVD's safety objectives and no voltage limit; 3(1)(b) covers "an adequate level of electromagnetic compatibility as set out in Directive 2014/30/EU" (RED text).
- The EMC Directive excludes equipment covered by the R&TTE Directive 1999/5/EC (EMC Directive Article 2(2)(a)); RED replaced that directive, so radio products are out of the EMC Directive's scope.
- So a Wi-Fi product's declaration names RED (plus RoHS and any other non-RED act), and its safety and EMC standards are listed against RED Article 3(1).

### 2.2 RoHS

Restricted substances and maximum concentrations by weight in homogeneous materials (Annex II as amended by (EU) 2015/863): lead, mercury, hexavalent chromium, PBB, PBDE, DEHP, BBP, DBP and DIBP at 0.1%; cadmium at 0.01%. The four phthalates apply to most EEE from 22 July 2019 and to medical devices and monitoring and control instruments from 22 July 2021.

- Use EN IEC 63000:2018 for the technical documentation (cited by Implementing Decision (EU) 2020/659; EN 50581:2012 withdrawn on 18 November 2021).
- Collect a RoHS declaration or test data from each supplier; LCSC part pages usually link a RoHS statement. Keep them in the technical file (common practice).
- Check exemptions in Annex III and IV if a part relies on one (lead in high-melting-temperature solder, lead in glass of some resistors) (common practice).

### 2.3 REACH

From ECHA's candidate-list obligations page:
- A supplier of an article with a Candidate List substance above 0.1% w/w gives customers enough information for safe use, and gives consumers the same information within 45 days of a request (Article 33).
- EU producers and importers notify ECHA when the total exceeds 1 tonne per year, within 6 months of the substance's listing (Article 7(2)).
- EU suppliers submit the article information to the SCIP database.

Ask suppliers for REACH statements against the current Candidate List and re-check when it is updated (common practice).

### 2.4 WEEE

Mark the product with the crossed-out wheeled bin (EN 50419 shows the format) and register as a producer, or appoint an authorised representative, in each Member State where you sell (common practice; check each country's register).

### 2.5 Batteries Regulation (EU) 2023/1542

Dates from CMS's legal update of 25 November 2025 (law-firm summary; the EUR-Lex text is too long to read through the tools used here):

| Date | Obligation |
|---|---|
| 18 Feb 2024 | Regulation applies |
| 18 Aug 2025 | Batteries Directive 2006/66/EC replaced |
| 18 Aug 2026 | Harmonised labelling (or 18 months after the implementing acts, if later) |
| 18 Feb 2027 | QR code on all batteries; portable batteries in appliances readily removable and replaceable by the end user (Article 11, with derogations in Article 11(2)); battery passport for EV, LMT and industrial batteries over 2 kWh |
| 18 Aug 2027 | Due diligence obligations (postponed in July 2025) |

For a product with a coin cell or a Li-ion pack: plan user-replaceable batteries for anything placed on the market from 18 February 2027 unless a derogation in Article 11(2) applies, and plan the labels now (common practice).

### 2.6 General Product Safety Regulation (EU) 2023/988

- Applies from 13 December 2024 (European Commission, Access2Markets). Where Union law sets specific safety requirements, GPSR covers only "those aspects and risks or categories of risks which are not covered by those requirements" (Article 2(1)).
- Manufacturers keep technical documentation for 10 years (Article 9(3)); mark products with a type, batch or serial number (Article 9(5)); give their name, registered trade name or trade mark and postal and electronic address on the product, or on the packaging or an accompanying document if that is not possible (Article 9(6)); supply clear instructions and safety information in a language the consumers understand (Article 9(7)).
- A product may be placed on the market only if there is an economic operator established in the Union responsible for the Regulation (EU) 2019/1020 tasks, and its name and contact details are on the product, packaging, parcel or an accompanying document (Article 16).

A Georgian, US or Chinese manufacturer selling direct to EU consumers therefore needs an EU importer, authorised representative or fulfilment service provider named on the product (analysis).

### 2.7 Ecodesign: standby power

Regulation (EU) 2023/826 applies from 9 May 2025 to household products listed in its Annex II (kitchen appliances, domestic IT equipment, consumer electronics, toys and leisure products, motorised furniture and building elements). Initial limits (Annex III, as read through EUR-Lex; verify the exact values and the 2027 step before relying on them): off mode 0.50 W, falling to 0.30 W two years after application; standby with reactivation only 0.50 W; standby with a display 0.80 W; networked standby 2.00 W for most networked equipment and 8.00 W, falling to 7.00 W, for high-network-availability equipment. A Wi-Fi gadget that stays connected in standby must meet the networked standby limit and offer power management (analysis).

## 3. RED cybersecurity: Delegated Regulation (EU) 2022/30

### 3.1 Scope and dates

- Article 3(3)(d), network protection: radio equipment that can communicate over the internet, directly or via other equipment.
- Article 3(3)(e), personal data and privacy: internet-connected radio equipment, radio equipment designed exclusively for childcare, toys under Directive 2009/48/EC, and wearables, when they can process personal, traffic or location data.
- Article 3(3)(f), fraud: internet-connected radio equipment that lets the holder or user transfer money, monetary value or virtual currency.
- Exclusions: medical devices (all three points); vehicles, aviation and electronic road toll equipment (points (e) and (f)).
- Dates: the Regulation entered into force on 1 February 2022; its application date of 1 August 2024 was moved to 1 August 2025 by Delegated Regulation (EU) 2023/2444. Delegated Regulation (EU) 2026/339 of 16 February 2026 repeals it "with effect from 11 December 2027", the day the CRA applies in full. Radio equipment placed on the market from 1 August 2025 to 10 December 2027 stays subject to it for market surveillance (2026/339 recital 5).

### 3.2 EN 18031 and its restrictions

Implementing Decision (EU) 2025/138 of 28 January 2025 (in force 30 January 2025) cited EN 18031-1:2024 (for 3(3)(d)), EN 18031-2:2024 (3(3)(e)) and EN 18031-3:2024 (3(3)(f)) with these notices:

- All three: the "rationale" and "guidance" sections do not give presumption of conformity.
- All three: no presumption if, applying clauses 6.2.5.1 and 6.2.5.2, "the user is allowed not to set and use any password".
- EN 18031-2: for the equipment classes in clauses 6.1.3 to 6.1.6, no presumption if, applying clauses 6.1.3.4.2, 6.1.4.4.2, 6.1.5.4.2 and 6.1.6.4.2, "parental or guardian access control is not ensured" (toys and childcare equipment).
- EN 18031-3: no presumption "as regards the assessment criteria set out in clause 6.3.2.4" (the recital explains the methods are not sufficient alone for financial assets).

Consequence: where a restriction bites, the standard has not been applied in full, so RED Article 17(3) no longer allows internal production control for 3(3); use EU-type examination by a notified body (Annex III) or full quality assurance (Annex IV) (RED Article 17(4)).

### 3.3 What a connected ESP32-class product needs in practice

(common practice, from the EN 18031 structure; confirm against the standard)

- No default password shared by all units: either unique per-device credentials or a forced password set at first use, and no way to skip it.
- Authentication on every network interface and on local web pages; rate limiting of login attempts.
- Signed firmware updates with rollback protection; secure boot and flash encryption enabled in production (`embedded-firmware/references/flashing-and-debugging.md`, `embedded-firmware/references/webui-and-ota.md`).
- No open debug or test access in production units: UART console without a shell, JTAG disabled by eFuse where possible.
- Encrypted network traffic (TLS with certificate validation).
- A record of the risk assessment against each EN 18031 requirement, and a way to report and fix vulnerabilities.

## 4. Cyber Resilience Act (EU) 2024/2847

Dates (European Commission CRA summary page; Article 69 text as reproduced by SpringLex from OJ L 2024/2847):

| Date | What applies |
|---|---|
| 10 Dec 2024 | Entry into force |
| 11 Jun 2026 | Chapter IV: notification of conformity assessment bodies |
| 11 Sep 2026 | Article 14 reporting obligations, for all products with digital elements in scope, including those placed on the market before 11 December 2027 (Article 69(3)) |
| 11 Dec 2027 | Main obligations. Products placed on the market before this date are subject only if substantially modified afterwards (Article 69(2)) |

Reporting (Article 14, via ENISA's single reporting platform to the CSIRT of the manufacturer's main establishment): an early warning within 24 hours of becoming aware of an actively exploited vulnerability or a severe incident; a notification within 72 hours; a final report no later than 14 days after a corrective measure is available (vulnerabilities) or within one month of the 72-hour notification (incidents).

Conformity assessment from 11 December 2027 (Commission summary): products not listed in Annex III or IV may use self-assessment; important products class I (Annex III) may self-assess only with harmonised standards, common specifications or a certification scheme; class II and critical products (Annex IV) need third-party assessment or a certification scheme. The recitals name smart door locks, baby monitors, connected toys and personal wearable health technology among important products. The support period should normally be at least five years (recital 60).

What to do now (common practice):
1. Set up a vulnerability intake (a security contact address and a disclosure policy) and the internal process to report within 24 hours. This is required already.
2. Keep a software bill of materials for each firmware release (ESP-IDF version, components, libraries).
3. Plan the security update support period and how updates reach the field.
4. Design new products to the CRA Annex I requirements now; a product that meets EN 18031 is a good start but is not automatically CRA-compliant. No CRA harmonised standard had been cited in the Official Journal as of October 2026: the Commission's harmonised-standards pages have no CRA entry, and its CRA standardisation page (updated 31 July 2026) names standardisation request M/606, C(2025)618, for 41 standards.

## 5. Harmonised standards for a 2.4 GHz Wi-Fi / BLE product

Citation status read in the Commission's RED summary list of 13 October 2025 and in the consolidated Implementing Decision (EU) 2022/2191 as of 11 December 2025; later amendments (EU) 2025/2499 and (EU) 2026/2003 were checked for these standards ((EU) 2026/2003 changes none of them except EN 50566, whose new row 4b adds A2:2025; the old row with EN 50566:2017 and A1:2023 is deleted from 7 March 2028).

| Requirement | Standard | Status in the OJ (October 2026) | Notes |
|---|---|---|---|
| RED 3(2) spectrum, 2.4 GHz | ETSI EN 300 328 V2.2.2 | Cited, OJ L 34 of 6 Feb 2020, Decision (EU) 2020/167; no notes | V2.1.1 ceased 6 Aug 2021 |
| RED 3(2) spectrum, 5 GHz Wi-Fi | ETSI EN 301 893 V2.2.1 | Added by Decision (EU) 2025/893 | V2.1.1 withdrawal deferred |
| RED 3(1)(b) EMC | ETSI EN 301 489-17 V3.3.1 | Cited by Decision (EU) 2025/893 (15 May 2025) with notices | No presumption for emissions below 9 kHz; no presumption for 3(1)(b) "if its clause 6 is applied". Clause 6 sets the performance criteria; discuss with the lab |
| RED 3(1)(b) EMC, common part | ETSI EN 301 489-1 V2.2.3 | Not cited itself; called up normatively by EN 301 489-17 V3.3.1 | Element (test lab, April 2023): V2.2.3 was rejected for citation for its generic scope |
| RED 3(1)(b) immunity of multimedia equipment | EN 55035:2017 | Cited in the RED list (row 5) | Usually applied through EN 301 489-1 |
| RED 3(1)(a) safety | EN 62368-1 | Not in Decision (EU) 2022/2191, whose only CENELEC rows are EN 50360, EN 50385, EN 50401, EN 50566 and EN 55035; a RED citation, if any, would be an older OJ C one shown in the summary list (unverified: the summary list PDF text received ended at ETSI EN 303 203) | Check the summary list for the cited version; a 230 V product also needs the mains rules in `protection-and-mains-safety.md` |
| RED 3(1)(a) RF exposure | EN 62479 (low-power equipment) or EN 62311 (general) | Not in Decision (EU) 2022/2191 either; versions as for EN 62368-1 (unverified: summary list cut off) | Low-power devices usually use EN 62479; a body-worn device may need EN 50566 (cited with A1:2023 since (EU) 2023/2669; A2:2025 added by (EU) 2026/2003) |
| RED 3(3)(d) | EN 18031-1:2024 | Cited by (EU) 2025/138 with restrictions | Section 3.2 |
| RED 3(3)(e) | EN 18031-2:2024 | Cited by (EU) 2025/138 with restrictions | Personal data, toys, childcare, wearables |
| RED 3(3)(f) | EN 18031-3:2024 | Cited by (EU) 2025/138 with restrictions | Payments |
| RoHS | EN IEC 63000:2018 | Cited by (EU) 2020/659 | Technical documentation |

For a non-radio product under the EMC Directive: EN 55032:2015 with A11:2020 (emissions) and EN 55035:2017 with A11:2020 (immunity) are cited (consolidated Decision (EU) 2019/1326 as of 13 April 2022); mains-powered products add the harmonic current and flicker standards, cited as EN 61000-3-2:2014 and EN 61000-3-3:2013 (OJ C 173 of 13 May 2016). Industrial products may use the generic standards instead, cited as EN 61000-6-2:2005 (with AC:2005) for immunity and EN 61000-6-4:2007 with A1:2011 for emissions (same OJ C 173). These are the versions in the Commission's EMC summary list generated 19 September 2022; its EMC page, read in October 2026, lists no amending decision after 9 June 2022, and the list holds no EN IEC edition of these four standards, so a test report to a newer EN IEC edition does not by itself give presumption of conformity; list the cited version on the declaration or justify the newer one in the technical file (analysis).

How to check before signing:
1. Open the Commission's harmonised standards page for the directive and download the latest summary list.
2. Search for each standard; read the "notes" column and any cessation date.
3. Read the latest amending decisions on EUR-Lex for changes after the summary list date.
4. Write the exact references, with version and amendment, into the declaration.

## 6. Conformity assessment and the technical file

### 6.1 Route (RED Article 17)

- RED 3(1)(a) and (b): internal production control (Annex II), EU-type examination plus conformity to type (Annex III), or full quality assurance (Annex IV).
- RED 3(2) and 3(3): Annex II only "where … the manufacturer has applied harmonised standards" in full; otherwise Annex III or IV, which involve a notified body.
- EMC Directive and LVD: internal production control by the manufacturer is the normal route (common practice).

### 6.2 Technical file contents

RED Annex V, at least:
- (a) general description: photos or illustrations of external features, markings and internal layout; software or firmware versions that affect compliance; user information and installation instructions
- (b) design and manufacturing drawings, schematics of components, sub-assemblies and circuits
- (c) explanations needed to understand the drawings and the operation
- (d) the harmonised standards applied in full or in part, and the solutions adopted where they were not
- (e) a copy of the EU declaration of conformity
- (f) the EU-type examination certificate and annexes, where Annex III was used
- (g) results of design calculations and examinations

Add (common practice):
- Test reports (radio, EMC, safety, RF exposure, cybersecurity) with the sample identification and firmware version tested.
- The risk assessment (safety, and cybersecurity against EN 18031 / CRA).
- The BOM with part numbers and the RoHS / REACH declarations per EN IEC 63000.
- The module's certificates and test reports, and how the host meets the module's conditions (section 7).
- Labels, packaging artwork and the user manual in each language.
- Production control: how each unit is tested and how firmware is loaded and identified.

Keep it for 10 years after the product is placed on the market (RED Article 10(3); GPSR Article 9(3)).

## 7. Using a pre-certified radio module

What the module's certificates give you:
- EU: the module maker's RED test reports, mainly for 3(2) spectrum, which you may reuse when the module is used as tested: same antenna type and gain, same RF power settings, supply within its range, no change to the RF part (`peripherals/references/communication-modules.md` section 16; ETSI EG 203 367 covers combining radio and other equipment).
- US: a modular grant under 47 CFR 15.212 lets you use the module's FCC ID, if you follow the grant: approved antennas, the integration instructions, the RF exposure conditions, and the label "Contains FCC ID: …" on the host when the module's label is not visible (§15.212(a)(1)(vi)). FCC guidance for host manufacturers is KDB 996369 D04 "Module Integration Guide" v02 (title and version verified on the FCC KDB page; content not reviewed here).

What they do not give you:
- The host's EMC: the whole product is tested to EN 301 489-1 / -17 in the EU, and the host's digital circuits to Part 15 Subpart B in the US (SDoC or certification, 47 CFR 15.101).
- Safety of the product (RED 3(1)(a)), including RF exposure in your enclosure and use position.
- Cybersecurity: EN 18031 / RED 3(3) and the CRA concern your firmware, passwords and update process, not the module's hardware.
- RoHS, REACH, WEEE, batteries, GPSR and the declaration: always the product manufacturer's.
- Any change outside the grant: a different antenna type or higher gain, a second transmitter operating at the same time, or a limited modular approval that does not name your host needs a permissive change by the grantee or your own certification (`peripherals/references/communication-modules.md` section 16).

Pre-compliance with the module in place still matters: a switching regulator or a clock harmonic can raise the noise floor at 2.4 GHz and fail the receiver-related tests or the radiated spurious limits (common practice).

## 8. Declaration of conformity and labels (EU)

### 8.1 EU declaration of conformity

RED Annex VI gives the model. Items (summarised from the Directive's model; the Annex itself could not be re-read through the tools used here, so check the wording against the Directive):

```text
EU DECLARATION OF CONFORMITY  (No. DIN-IO-P1.1-DoC-01)

1. Radio equipment: <product name>, model <model>, hardware revision <rev>, firmware <version>; serial numbers from <first serial>
2. Manufacturer: <name, postal address> (or authorised representative)
3. This declaration of conformity is issued under the sole responsibility of the manufacturer.
4. Object of the declaration: <identification allowing traceability; a photo where useful>
5. The object of the declaration described above is in conformity with the relevant Union harmonisation legislation:
   Directive 2014/53/EU; Directive 2011/65/EU as amended by (EU) 2015/863; <others that require a DoC>
6. References to the relevant harmonised standards used, or other technical specifications, with versions:
   EN 300 328 V2.2.2; EN 301 489-1 V2.2.3; EN 301 489-17 V3.3.1; EN 62368-1:<version>; EN 62479:<version>;
   EN 18031-1:2024; EN IEC 63000:2018
7. Where applicable: notified body <name, number> performed <description> and issued <certificate>
8. Where applicable: accessories and components, including software, that let the radio equipment operate as intended
9. Additional information: signed for and on behalf of <company>, <place, date>, <name, function>, <signature>
```

The product or its documentation also carries a simplified declaration with the internet address of the full text (RED Article 10(9)).

### 8.2 Labels and documents

- CE marking: visible, legible and indelible. The general minimum height is 5 mm; RED Article 19(2) allows smaller on radio equipment "provided that it remains visible and legible".
- Type, batch or serial number (GPSR Article 9(5)); manufacturer's name, trade name or mark, postal and electronic address (Article 9(6)); the EU economic operator's details (Article 16(3)); the importer's details when imported (common practice).
- Crossed-out wheeled bin (WEEE).
- Instructions: for a radio, the frequency bands and the maximum radio-frequency power transmitted in them (RED Article 10(8)); safety information in the user's language (GPSR Article 9(7)).
- Battery labels on the 2026–2027 schedule (section 2.5).
- Keep artwork and photos of the labels in the technical file.

## 9. United States: FCC

### 9.1 Unintentional radiators (Part 15 Subpart B)

- Class A: digital devices marketed for commercial, industrial or business use. Class B: for use in a residential environment. Limits: `emc-design-and-precompliance.md` section 11.1.
- Authorisation (47 CFR 15.101, Table 1): almost every device type may use either SDoC or certification; scanning receivers, radar detectors and Access BPL need certification. Receivers tuning outside 30–960 MHz (other than CB receivers and radar detectors) are exempt from the technical provisions (§15.101(b)).
- Exempt devices (§15.103), still subject to §15.5 and §15.29: digital devices used only in transportation vehicles; only as control or power systems of a utility or industrial plant; only as industrial, commercial or medical test equipment; only in appliances (microwave ovens, dishwashers, dryers, air conditioners); specialised medical devices; devices consuming no more than 6 nW; passive add-ons; devices whose highest generated and used frequencies are below 1.705 MHz and that do not run from the AC lines. Equipment with several devices is exempt only if every device is (§15.103(i)).
- SDoC: the responsible party must be in the United States; a compliance information statement goes with the product: product identification, the compliance statement, the responsible party's name, address and phone or internet contact (47 CFR 2.1077(a)). Products assembled from authorised modular components add the components' identification and statements (§2.1077(b)).
- Label statement (§15.19(a)(3)): "This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation." If the device is too small for a 4-point font and has no display, the statement goes in the manual and on the packaging or a removable label (§15.19(a)(5)).
- Class B devices print the "This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 …" statement prominently in the manual (§15.105(b)).

### 9.2 Intentional radiators

- 2400–2483.5 MHz digital modulation (Wi-Fi, BLE) under §15.247: 6 dB bandwidth at least 500 kHz; maximum conducted output power 1 W; power reduced by the amount antenna gain exceeds 6 dBi; out-of-band emissions at least 20 dB below the in-band level in 100 kHz (30 dB with RMS power measurement); power spectral density at most 8 dBm in any 3 kHz (read on the Cornell LII reproduction of the CFR; eCFR did not load).
- Low-power devices under §15.249 in 2400–2483.5 MHz: fundamental 50 mV/m and harmonics 500 µV/m at 3 m.
- 13.56 MHz RFID / NFC readers are intentional radiators too (FCC §15.225 in the US, ETSI EN 300 330 in the EU): field-strength limits and the reader design rules are in `peripherals/references/rfid-and-nfc.md`.
- Certification: through a Telecommunication Certification Body (TCB) with test reports from an FCC-recognised lab; the grant lists the FCC ID (common practice).
- Modular transmitters: §15.212 (section 7).

### 9.3 Electronic labels (47 CFR 2.935)

Devices with an integrated display, or that work only with one, may show the FCC ID and required statements on screen if: the user finds them in no more than three steps from the settings menu without special codes or accessories; instructions for finding them come with the product; the information is legible without magnification and cannot be modified by third parties; and the device or its package carries a physical label identifying it for importation and sale.

## 10. Canada: ISED

- Digital apparatus: ICES-003 Issue 7 (15 October 2020; transition ended 15 October 2021), measured to CAN/CSA-CISPR 32:17 or ANSI C63.4. Its limit table is its own combination (for example, Class B at 10 m: 30.0 dBµV/m at 30–88 MHz, 33.1 at 88–216 MHz, 37.0 at 230–960 MHz) (ISED ICES-003 page).
- Licence-exempt radios: RSS-Gen (general requirements) and RSS-247 (digital transmission systems and frequency hoppers, including 2.4 GHz Wi-Fi and BLE). RSS-Gen is Issue 6 of 30 July 2026; during a one-year transition from publication applications may still use Issue 5, after which only Issue 6 is accepted (RSS-Gen section 3.1, read October 2026). RSS-247 Issue 3 (August 2023, six-month transition from Issue 2) was read on ISED; a test lab reports an Issue 4 of 24 July 2025 (unverified: ISED's RSS-247 page could not be fetched).
- Labels: a radio carries "IC:" followed by its certification number, which is the company number (CN), a hyphen and the unique product number (UPN, up to 11 capital letters or digits), for example "IC: 20001-WILAN3"; the label also shows the HVIN (RSS-Gen 9.4.4.1). Very small devices may put the label in the manual or on the packaging (9.4.3), and e-labels follow Annex B: no more than three steps from the main menu, no special codes, and a physical label on the packaging at sale. The ICES-003 label follows ICES-Gen; ICES-003 section 4.2 gives "CAN ICES-003(*)/NMB-003(*)" as an example, with A or B for the class used to show compliance.
- Modules: a host that incorporates certified modules usually needs no certification of its own; RSP-100 decides the exceptions (RSS-Gen 3.4.2). The modules must be integrated according to the certificate holder's instructions (4.5, 9.2), and the host shows each module's number, either visible through the host or as "Contains IC: …" ("contient" or "contains/contient" also allowed) (9.4.4.2).

## 11. United Kingdom

- Great Britain recognises the CE marking under the Product Safety and Metrology (Amendment) Regulations 2024 "where the aims and requirements of product regulations meet the needs of the UK"; gov.uk states no end date (guidance "Placing UKCA or CE marked products on the market in Great Britain", last updated 21 August 2026).
- UKCA remains available. Until 11 pm on 31 December 2027 the UKCA marking may go on a label or accompanying document instead of the product (gov.uk, "Using the UKCA marking").
- The relevant GB regulations are the Radio Equipment Regulations 2017, the Electromagnetic Compatibility Regulations 2016, the Electrical Equipment (Safety) Regulations 2016 and the RoHS Regulations 2012.
- Northern Ireland follows EU rules: CE, or CE and UKNI. Qualifying Northern Ireland goods may enter Great Britain on that basis.
- Product security (PSTI): since 29 April 2024 consumer connectable products need passwords that are unique per product or set by the user and not guessable, published information on how to report security issues and the response timescales, and a published minimum security update period with an end date; the product must be accompanied by a statement of compliance (gov.uk PSTI regime page, updated 2 May 2024).
- The EU's RED Delegated Regulation 2022/30 and the CRA are EU law. The GB version of the Radio Equipment Regulations 2017 has no cybersecurity essential requirement: its regulation 6 holds only the safety, EMC and spectrum requirements (legislation.gov.uk, up to date to 28 September 2026), so PSTI is the GB security law for consumer connectable products. A CE-marked radio product placed on the GB market under CE recognition must still meet the RED requirements, including those added by 2022/30, as well as PSTI. In Northern Ireland 2022/30 applies from 1 August 2025, and RED-scope products supplied there are excepted from PSTI (gov.uk Regulation (EU) 2022/30 factsheet, last updated 16 December 2025).

## 12. Other markets

Names only: each regime was checked on the regulator's own site where that site could be read in October 2026; the detailed requirements were not reviewed for this file. Start from the module's certificate list (Espressif, Nordic and module vendors publish them) and confirm with a local lab or agent.

| Market | Regime | Notes |
|---|---|---|
| Japan | Radio Act technical regulations conformity certification for specified radio equipment (MIC): certification by a registered certification body, type certification of a design, or self-confirmation by the maker or importer for special specified radio equipment; the certified unit carries MIC's conformity mark. VCCI for EMC of IT equipment | MIC Technical Regulations Conformity Certification System page; VCCI calls its scheme voluntary control (VCCI Council site) |
| Australia and New Zealand | RCM mark, ACMA and RSM arrangements | (unverified: ACMA's site disallows automated reading and RSM's page did not load) |
| South Korea | KC (RRA) | (unverified: RRA's site disallows automated reading) |
| China | SRRC for radio type approval; CCC (China Compulsory Certification) for products in the CCC catalogue | CCC and its catalogue on the CNCA site; SRRC (unverified: srrc.org.cn disallows automated reading) |
| Georgia and other non-EU European countries | Often accept CE documentation; check national rules | (unverified: the GNCC standards pages state no conformity rules) |

## 13. Compliance plan template

Write this into `docs/compliance-plan.md` of the project before the layout is frozen and update it at each revision.

```markdown
# Compliance plan: <product>, hardware <rev>, firmware <version>   (date, author)

## Product
- Function, users (consumer / professional), environment (indoor, outdoor, wet, industrial)
- Supply: <adapter model / battery / 12-24 V DC / 230 VAC>; highest internal frequency: <MHz>
- Radio: <module, FCC ID, IC, RED reports, antenna and gain> or none
- Ports and cables: <list with lengths, shielded or not>
- Connected to the internet: yes/no; personal data: yes/no; payments: yes/no; children: yes/no

## Markets and rules
| Market | Rules | Route | Responsible person |
| EU | RED (or EMC + LVD), RoHS, REACH, WEEE, GPSR, Batteries, 2022/30 / CRA | Annex II / notified body | <EU operator> |
| GB | CE recognised / UKCA, PSTI | self-declaration | <UK importer> |
| US | Part 15 B (SDoC), module grant <FCC ID> | SDoC | <US responsible party> |
| CA | ICES-003, RSS-Gen / RSS-247 via module | — | — |

## Standards (versions checked in the OJ summary list on <date>)
| Standard | Version | Clause / class | Lab | Status |

## Tests
| Test | Where (pre-scan / lab) | Sample | Firmware | Date | Result | Margin |

## Design decisions made for compliance
- Filters, shielding, spacing, password scheme, update scheme, support period

## Open risks and actions
| Risk | Action | Owner | Due |

## Documents
- Technical file location, DoC number, label artwork, manual, SBOM, vulnerability contact
```

## 14. Cost and time (rough estimates)

All figures are rough estimates for planning in 2026, in euros or US dollars per product, for a small product tested at an independent lab. They vary by a factor of two or more between labs and countries; get at least two quotes. None of these numbers comes from a published price list.

| Item | Cost (rough estimate) | Time (rough estimate) |
|---|---|---|
| Pre-compliance day at a lab (chamber hire, engineer) | €800–2,000 | 1 day, booking 1–3 weeks ahead |
| Own pre-compliance kit (near-field probes, current probe, LISN, entry-level analyser) | €1,500–6,000 once | — |
| EU EMC, radio product (EN 301 489-1/-17) | €2,000–5,000 | 1–2 weeks of lab time |
| EU EMC, non-radio product (EN 55032 / EN 55035) | €2,000–5,000 | 1–2 weeks |
| EU radio spectrum (EN 300 328), only if the module reports cannot be reused | €3,000–8,000 | 1–2 weeks |
| Safety, EN 62368-1, low-voltage product | €2,000–6,000 | 2–4 weeks |
| Safety, mains-powered product | €5,000–15,000 | 4–8 weeks |
| RF exposure assessment (EN 62479 / EN 62311) | €500–2,000 | days |
| EN 18031-1/-2 assessment and documentation | €3,000–15,000; much more with a notified body | 2–8 weeks |
| FCC Part 15 B test for SDoC | $1,500–4,000 | 1 week |
| FCC certification of a new radio (TCB grant) | $5,000–15,000 | 4–8 weeks |
| ISED, ICES-003 with module reuse | $500–2,000 extra | 1–2 weeks |
| Fixes and retest after a failure | 30–100% of the original test | 2–6 weeks including a board revision |

Allow 3–6 months from first prototype to signed declaration for a first product, and keep one board revision in the schedule for EMC fixes (rough estimate).

## Corrections to common advice

- **"The RED cybersecurity rules apply from 1 August 2024."** The date was moved to 1 August 2025 by Delegated Regulation (EU) 2023/2444 (read on EUR-Lex); `peripherals/references/communication-modules.md` section 16 gives the same date.
- **"EN 18031 gives presumption of conformity."** Only with the restrictions of Implementing Decision (EU) 2025/138; a product that lets the user skip setting a password gets none, and needs a notified body.
- **"Delegated Regulation 2022/30 stays and the CRA comes on top."** 2022/30 is repealed with effect from 11 December 2027 by Delegated Regulation (EU) 2026/339; the CRA's Annex I takes over.
- **"Nothing in the CRA applies before December 2027."** Article 14 reporting has applied since 11 September 2026, including to products placed on the market earlier (Article 69(3)).
- **"Test to EN 301 489-1 and EN 301 489-17 V3.2.4."** The cited part 17 is V3.3.1 (Decision (EU) 2025/893), with two notices; EN 301 489-1 V2.2.3 is not cited itself and applies through part 17.
- **"A certified module makes the product certified."** It covers the radio's spectrum tests only, and only if used as certified; EMC, safety, RF exposure, cybersecurity, environmental rules, the declaration and the FCC Subpart B authorisation remain the host manufacturer's.
- **"Radio products also need the EMC Directive and the LVD."** RED Article 3(1) covers safety (without a voltage limit) and EMC; the EMC Directive excludes radio equipment.
- **"The CE mark must be at least 5 mm high."** RED Article 19(2) allows a smaller mark on radio equipment if it stays visible and legible.
- **"UKCA is mandatory in Great Britain from 2025."** CE marking is still recognised with no end date stated on gov.uk as of August 2026.
- **"GPSR does not apply to CE-marked products."** It applies to consumer products for every aspect and risk the sector legislation does not cover, and its identification and EU-operator duties matter for direct sales.
- **"An FCC e-label must be within four menu steps."** The rule says no more than three steps from the settings menu, and a physical label on the device or package is still required (47 CFR 2.935).
- **"All FCC Part 15 B devices can use SDoC."** Scanning receivers, radar detectors and Access BPL need certification (47 CFR 15.101).

## Sources

- EUR-Lex, Directive 2014/53/EU (RED), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32014L0053 (Articles 3(1), 10(8), 10(9), 17, 19(2), Annex V)
- EUR-Lex, Delegated Regulation (EU) 2022/30, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R0030 (scope, exclusions, original application date)
- EUR-Lex, Delegated Regulation (EU) 2023/2444, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2444 (application from 1 August 2025)
- EUR-Lex, Delegated Regulation (EU) 2026/339, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R0339 (repeal of 2022/30 from 11 December 2027, recitals on the CRA)
- EUR-Lex, Implementing Decision (EU) 2025/138, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025D0138 (EN 18031-1/-2/-3 citations and restrictions)
- EUR-Lex, consolidated Implementing Decision (EU) 2022/2191 as of 11 December 2025, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02022D2191-20251211 (RED harmonised standards, EN 301 489-17 V3.3.1 notices, amending acts, CENELEC rows 1–5; re-read October 2026)
- EUR-Lex, Implementing Decision (EU) 2026/2003, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026D2003 (latest RED list amendment, September 2026; EN 50566 row 4b with A2:2025, row 4a deleted from 7 March 2028)
- European Commission, RED harmonised standards page and summary list of 13 October 2025, https://single-market-economy.ec.europa.eu/single-market/european-standards/harmonised-standards/radio-equipment_en (amendment list, EN 300 328 V2.2.2 citation, EN 301 489-1 status)
- European Commission, RED summary list of 13 October 2025 (PDF), https://single-market-economy.ec.europa.eu/document/download/b07ec281-8869-434d-ba85-49ae0e206d0f_en?filename=SummaryListForLegislation_generated%2013.10.2025.pdf (ETSI rows only: the text received ended at EN 303 203 and held no CENELEC row; read October 2026)
- European Commission, EMC harmonised standards page, https://single-market-economy.ec.europa.eu/single-market/european-standards/harmonised-standards/electromagnetic-compatibility-emc_en (amending decisions up to 9 June 2022; read October 2026)
- European Commission, EMC summary list generated 19 September 2022 (PDF), https://single-market-economy.ec.europa.eu/document/download/f23cb8f0-9145-49f2-8279-db54040f80cc_en?filename=2014_30_EU_EMC_Summary%20list%20of%20harmonised%20standards_Generated%20on%2019.9.2022.pdf (EN 61000-3-2:2014, EN 61000-3-3:2013, EN 61000-6-2:2005, EN 61000-6-4:2007/A1:2011, OJ C 173 of 13 May 2016)
- European Commission, harmonised standards overview, https://single-market-economy.ec.europa.eu/single-market/european-standards/harmonised-standards_en (no CRA entry, October 2026)
- European Commission, CRA standardisation page, https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation (standardisation request M/606, C(2025)618, 41 standards; updated 31 July 2026)
- Certifico, Implementing Decision (EU) 2025/893, https://www.certifico.com/normazione/norme-armonizzate/norme-armonizzate-direttiva-red/decisione-di-esecuzione-ue-2025-893 (standards added with limitations, dates; secondary)
- ETSI EN 301 489-17 V3.3.1, https://www.etsi.org/deliver/etsi_en/301400_301499/30148917/03.03.01_60/en_30148917v030301p.pdf (dependence on EN 301 489-1 V2.2.3, clause 6 performance criteria)
- Element, EN 301 489-1 V1.9.2 to be withdrawn from the OJEU (April 2023), https://www.element.com/nucleus/2023/en-301-489-1-v1-9-2-to-be-withdrawn-from-the-ojeu (V2.2.3 not cited; test-lab source)
- EUR-Lex, consolidated Implementing Decision (EU) 2019/1326, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02019D1326-20220413 (EN 55032:2015/A11:2020, EN 55035:2017/A11:2020)
- EUR-Lex, Directive 2014/30/EU (EMC), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32014L0030 (Article 2(2)(a) exclusion)
- EUR-Lex, Implementing Decision (EU) 2020/659, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32020D0659 (EN IEC 63000:2018, EN 50581 withdrawal)
- EUR-Lex, Delegated Directive (EU) 2015/863, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32015L0863 (RoHS substances and dates)
- ECHA, Candidate List obligations, https://echa.europa.eu/candidate-list-obligations (REACH Article 33, Article 7(2), SCIP)
- CMS, EU Sustainable Batteries Regulation: where are we now? (25 November 2025), https://cms.law/en/gbr/legal-updates/eu-sustainable-batteries-regulation-where-are-we-now (Batteries Regulation dates; law-firm summary)
- European Commission, batteries page, https://environment.ec.europa.eu/topics/waste-and-recycling/batteries_en (application date, Article 11 derogations)
- EUR-Lex, Regulation (EU) 2023/988 (GPSR), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R0988 (Articles 2(1), 9(3), 9(5)–9(7), 16)
- European Commission Access2Markets, GPSR news, https://trade.ec.europa.eu/access-to-markets/en/news/eus-general-product-safety-regulation-gpsr-new-era-consumer-protection (application from 13 December 2024)
- European Commission, Cyber Resilience Act summary, https://digital-strategy.ec.europa.eu/en/policies/cra-summary (CRA dates, reporting deadlines, conformity routes)
- SpringLex, CRA Article 69 (OJ L 2024/2847), https://www.springlex.eu/en/packages/cra/cra-regulation/article-69/ (transitional provisions; reproduction of the OJ text)
- EUR-Lex, Regulation (EU) 2024/2847 (CRA), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R2847 (recitals on support period and important products)
- EUR-Lex, Regulation (EU) 2023/826, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R0826 (standby scope, dates, limits)
- eCFR, 47 CFR 15.101, 15.103, 15.105, 15.19, 15.212, 15.249, 2.1077, 2.935, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15 (authorisation table, exemptions, statements, modular transmitters, low-power limits, SDoC statement, e-labels)
- Cornell LII, 47 CFR 15.247, https://www.law.cornell.edu/cfr/text/47/15.247 (2.4 GHz digital modulation limits; reproduction of the CFR)
- FCC KDB 996369, https://apps.fcc.gov/oetcf/kdb/forms/FTSSearchResultPage.cfm?switch=P&id=44637 (attachment titles and versions)
- ISED, ICES-003 Issue 7, https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/devices-and-equipment/interference-causing-equipment-standards-ices/ices-003-information-technology-equipment-including-digital-apparatus (issue, date, test standards, limits; section 4.2 label example, read October 2026)
- ISED, RSS-Gen Issue 6 (30 July 2026), https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/devices-and-equipment/radio-equipment-standards/radio-standards-specifications-rss/rss-gen-general-requirements-compliance-radio-apparatus (transition 3.1, host certification 3.4.2, modules 4.5 and 9.2, labels 9.4, e-labels Annex B; read October 2026)
- ISED, RSS-247 Issue 3 (August 2023), https://ised-isde.canada.ca/site/spectrum-management-telecommunications/sites/default/files/attachments/2023/RSS-247%20Issue%203%20-%20DTS%20FHS%20and%20LE-LAN.pdf (bands, transition from Issue 2)
- IB-Lenhardt, ISED published RSS-247 Issue 4, https://ib-lenhardt.com/news/ised-published-rss-247-issue-4 (Issue 4 date and transition; test-lab lead only, not confirmed on ISED)
- gov.uk, Placing UKCA or CE marked products on the market in Great Britain, https://www.gov.uk/guidance/placing-ukca-or-ce-marked-products-on-the-market-in-great-britain (CE recognition, regulations, updated 21 August 2026)
- gov.uk, Using the UKCA marking, https://www.gov.uk/guidance/using-the-ukca-marking (label option until 31 December 2027, Northern Ireland)
- gov.uk, The UK Product Security and Telecommunications Infrastructure (Product Security) regime, https://www.gov.uk/government/publications/the-uk-product-security-and-telecommunications-infrastructure-product-security-regime (PSTI requirements and date)
- gov.uk, Regulation (EU) 2022/30: factsheet, https://www.gov.uk/government/publications/radio-equipment-regulations-2017/regulation-eu-202230-factsheet (CE-marked radio products in GB, Northern Ireland from 1 August 2025, PSTI exception; last updated 16 December 2025)
- legislation.gov.uk, Radio Equipment Regulations 2017 regulation 6, https://www.legislation.gov.uk/uksi/2017/1206/regulation/6 (GB essential requirements; up to date to 28 September 2026)
- MIC Japan, Technical Regulations Conformity Certification System, https://www.tele.soumu.go.jp/e/sys/equ/tech/index.htm (specified radio equipment, certification routes, conformity mark)
- MIC Japan, FAQ on the technical conformity mark, https://www.tele.soumu.go.jp/e/adm/monitoring/illegal/monitoring_qa/index.htm (meaning of the mark)
- VCCI Council, https://www.vcci.jp/vcci_e/index.html (voluntary control scheme for IT equipment)
- CNCA, https://www.cnca.gov.cn/ (China Compulsory Certification and its product catalogue)
- Georgian National Communications Commission, standardisation and certification, https://comcom.ge/en/regulation/standardization-and-certification (no conformity rules stated)
