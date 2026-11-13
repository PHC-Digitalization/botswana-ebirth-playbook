# 3. The new birth notification process

The pilot covers births in public health facilities, including stillbirths. Home births, late registration, corrections and private facilities come later. Three roles stay separate throughout: the midwife **notifies** the birth, a parent **declares** it, and only the MLHA Registration Officer decides to **register** it.

## 3.1 Key decisions

| # | Question | Decision | Owner | Status |
| --- | --- | --- | --- | --- |
| D1 | Which system records births in the labour ward? | Both BMRS and IPMS; both must send notifications and receive the result | MoH | Agreed |
| D2 | Are electronic notification and signature legal? | Yes, under current law | MLHA | Agreed |
| D3 | Where do parents declare the birth? | At the health facility | MLHA | Agreed |
| D4 | How is paternity recorded for married couples? | Both parents must confirm; it is not assumed | MLHA | Agreed |
| D5 | How are foreign parents identified? | Still open. Options: residence-permit number, a health ID that keeps passport history, an immigration reference, or the policy's identifier format | NIS; MLHA | Decide by 23 Dec 2026 |
| D6 | How is the mother told her notification number? | By text message through the shared government SMS service | MoH; MLHA | Agreed |
| D7 | Where are certificates printed? | Hospital registration desks and district offices | MLHA | Agreed |
| — | Who starts the transfer to civil registration? | The exchange sends it automatically; the 24-hour clock starts when the midwife signs | HIE Task Team | Agreed |

## 3.2 Step by step

| Stage | Who | What happens | Problem it removes |
| --- | --- | --- | --- |
| Admission | Ward clerk | Finds the mother by national ID (Omang) or passport, checks her identity, and opens one admission record using her antenatal record | Identity checked weeks later; the same details entered in several systems |
| Delivery | Midwife | Records the delivery at the bedside on a short form that works without a network | Network failures; recording while caring for the mother |
| Notification | Midwife and parents | Creates the baby's record (stillbirths too), completes the required details, takes both parents' declaration, and signs electronically | Incomplete forms; assumed paternity |
| Sending | Hospital system and exchange | Sends the notification within 24 hours, or as soon as the network returns; creates a pending notification in BDRS | Paper forms carried to the registration office |
| Text message | BDRS | Sends the mother her notification number | Months waiting for parents to return the paper slip |
| Checking | Registration Officer | Checks the details and asks for anything missing, with reminders | Manual registration book; unnamed babies |
| Approval | Registration Officer | Approves the registration (the person who entered it cannot approve it), then issues the registration and ID numbers | Officers approving their own work |
| Certificate | Registration staff | Checks the content, prints on security paper, checks the print, and hands it over after checking the collector's ID | Errors found only after printing |
| Back to health | Exchange and hospital system | Adds the registration number to the child's health record | Registration number never reaching the clinic |

## 3.3 Special cases the system must handle

- **No network:** the record is saved on the device and sent automatically later, keeping the original time.
- **Stillbirth:** a notification is sent, but no live-birth registration number or lifelong ID is created.
- **Mother without a national ID:** her passport is used, plus the agreed identifier for foreign parents; a parent with no document at all is recorded as declared and flagged as unverified.
- **Baby not named at discharge:** the notification stays pending and the parents receive reminders.
- **Father absent or parents not married:** only the mother is recorded at first; the father is added later with both parents' agreement.
- **Rejected notification:** it goes back to the midwife with the reason.
- **Mother dies or baby is abandoned:** another person may declare the birth; a baby who dies after birth gets both a birth and a death notification.
- **Twins or more:** each baby has its own record, linked to the mother with birth order.

## 3.4 Rules and data

Nineteen of 21 business rules are agreed. They include sending the notification within 24 hours; three computers at reception and one at each delivery bed; approval before numbering; two quality checks on certificates; and a sworn statement from a parent when someone else collects the certificate. For each birth, 69 items are required and 6 are optional.

**Still to settle before sign-off:**

- How often to remind parents about an unnamed baby: every 3 days or every 7 days.
- Whether admission and delivery details are added to the antenatal record.
- Whether one rule on electronic submission stays or is removed.
- How to reword the one test that failed (completing the full delivery record before the end of the shift).
- Whether the data list matches the paper Notice of Birth form.
- Whether the baby's name is required at notification (the working groups said no; leadership to confirm).
