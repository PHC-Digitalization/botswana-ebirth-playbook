# 4. How the systems connect

Botswana already has a working health information exchange. A central gateway (OpenHIM) controls who can send what. A client registry (OpenCR) keeps one record per person. A shared health record with a message engine (Kafka) handles multi-step tasks. A national registries service (OmangSVC) looks up people in the national ID, civil registration and immigration databases. e-Birth reuses all of these. What is new is the e-Birth processing itself, a way for the civil registration system to receive notifications, and a way for IPMS to send messages on its own.

## 4.1 The systems involved

| System | What it is | Role in e-Birth | Owner |
| --- | --- | --- | --- |
| BMRS | MoH electronic medical record (OpenMRS) | Admission, delivery form, notification, signature | MoH |
| IPMS | Hospital patient system (uses the older HL7 v2 message format) | Same as BMRS for hospitals that use it | MoH |
| PIMS | Patient information system already connected to the exchange | To confirm whether any pilot site uses it | MoH |
| OpenHIM | Gateway of the health information exchange | Checks who is sending, logs every message, routes it | MoH HIE Task Team |
| Shared health record and Kafka | Stores messages and runs multi-step tasks in the background | Holds and processes each notification | MoH HIE Task Team |
| OpenCR | Client registry: one record per person | Finds the mother, creates the baby, links them, stores all ID numbers | MoH |
| OmangSVC | Lookup service over the national ID, civil registration and immigration databases (read-only) | Identity checks for mothers and parents | MLHA; NIS |
| Translator (FHIR–HL7) and MLLP link | Converts between modern and older message formats and carries messages to IPMS | Every message to and from IPMS | MoH HIE Task Team |
| Terminology service (OCL) | Shared code lists | Codes for sex, outcome, delivery type and similar | MoH |
| Master Facility List | Official list of health facilities | One facility code on every notification | MoH |
| BDRS | Births and Deaths Registration System | Receives, checks, approves and numbers each birth; prints certificates | MLHA |
| National ID (NIS) | Omang database | Checks parents; issues the child's ID number | NIS |
| SMS service | Shared government text-message service | Sends the mother her notification number and reminders | MoH; MLHA |
| Monitoring (Grafana) | Dashboards and alerts | Shows message flow and failures; installed but not yet switched on | MoH; BITRI |

## 4.2 What the exchange already does

Two services already run through the exchange, and e-Birth copies their patterns:

1. **Patient registration.** A clinic system searches for a patient; the exchange checks the client registry and, if needed, the national ID database, then stores the result. This already covers looking up the mother from BMRS.
2. **Laboratory orders and results.** A clinic system sends an order; the exchange saves it, processes it in the background, converts it for IPMS and returns the result. e-Birth uses the same "save first, then process" approach.

Two limits matter for e-Birth. The civil registration lookup is read-only, so BDRS needs a new way to receive notifications. And today the exchange always starts conversations with IPMS, so IPMS cannot yet send a birth on its own.

## 4.3 The six data exchanges

| # | Exchange | Status | Built in |
| --- | --- | --- | --- |
| 1 | Look up the mother from BMRS | Works today | Reused in Sprint 1 |
| 2 | Check parents and issue ID numbers between BDRS and the national ID system | Works today | Reused in Sprint 2 |
| 3 | Look up the mother from IPMS | To build | Sprint 1 |
| 4 | Send the birth notification from BMRS and IPMS to BDRS | To build | Sprints 1–2 |
| 5 | Return the registration number to BMRS, IPMS and the client registry | To build | Sprint 4 |
| 6 | Text the mother her notification number | To build | Sprint 2 |

<figure><img src="../.gitbook/assets/ebirth-architecture.png" alt="How the systems connect · six e-Birth data exchanges"><figcaption><p>How the systems connect · six e-Birth data exchanges</p></figcaption></figure>

Solid lines already work; dashed lines are built during Sprints 1–4.
