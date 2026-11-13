# 4.5 Design option B: a message queue for every step

Option B uses Kafka, which the exchange already has, as a queue between every step. Each birth is saved in the queue before anyone is told it has arrived. Small programs then pick it up, do one job each, and pass it on. If a system is down, messages wait safely in the queue until it comes back. Kafka stays inside the MoH; outside systems still connect only through the gateway and the IPMS link.

<figure><img src="../.gitbook/assets/design-option-b.png" alt="Design option B · messages queued in Kafka"><figcaption><p>Design option B · messages queued in Kafka</p></figcaption></figure>

**The queues (topics):**

| Queue | Filled by | Read by |
| --- | --- | --- |
| IPMS raw messages | IPMS receiver | Translator to the standard format |
| Notifications received | BMRS intake; translated IPMS messages | Checking step |
| Notifications checked | Checking step (codes, facility, identity) | Delivery to BDRS |
| Notifications rejected | Checking step | Message back to the midwife |
| Delivered to BDRS | Delivery step | SMS step; status tracker |
| Registration results | Results intake from BDRS | Update of client registry, BMRS and IPMS |
| Retry and failed | Any step that fails | Automatic retries; helpdesk |

**Getting notifications into BDRS (in order of preference):**

1. **A small BDRS inbox (recommended).** The exchange delivers each notification to a simple MLHA web service that saves it as pending and returns the notification number. If the same notification arrives twice, it returns the same number rather than creating a duplicate. If BDRS is down, the exchange keeps retrying from the queue.
2. **BDRS collects (fallback).** If MLHA cannot open an inbound service in time, BDRS checks the exchange every few minutes for new notifications and confirms each one it takes.
3. **A staging table (temporary only).** The exchange writes directly into a holding table in the BDRS database. Quick, but it ties the two systems closely together. Use only for the pilot, with the Data Protection Commission's agreement.
4. **BDRS reads the queue directly (not recommended).** This would expose the MoH's internal queue to another ministry.

**Returning results:** after approval, BDRS calls a results service on the gateway, which adds the result to the queue. If BDRS cannot be changed in time, a tool can watch the BDRS approvals table and pick up new approvals automatically.

**IPMS sending births in:**

1. IPMS is set up (by its supplier) to send a standard birth message when a birth is recorded.
2. A new receiver in the exchange accepts the message.
3. It saves the message to the queue first, and only then confirms receipt to IPMS. If saving fails, IPMS keeps the message and tries again.
4. Repeat messages are recognised by their message number and ignored.
5. The message is converted to the standard format and joins the same path as BMRS notifications.

**Reliability rules:**

- Each birth has one notification number, created at the source. Every step checks it, so a repeated message never creates a second notification.
- The queue keeps messages for at least 14 days and runs on three servers, so a long outage can be recovered.
- Each birth has a status that moves from received to checked, delivered and registered. This gives the timings for reporting and a list of stuck births.
- Failed messages are retried after 1 minute, 15 minutes and 2 hours, then moved to a failed list. Alerts go out if the failed list grows or if any birth has not reached BDRS within 6 hours.
- All connections are encrypted, access is limited per program, and no personal data appears in logs or alerts.
