# 4.4 Design option A: extend today's set-up

Option A adds e-Birth to the exchange exactly as it works today. It is the smallest change, but it only works if two other teams deliver on time: MLHA must build a full, always-available way for BDRS to receive notifications, and IPMS must be changed so it can start an exchange.

**Sending a notification:**

1. The midwife signs the notification in BMRS or IPMS. If there is no network, the device keeps it and sends it later with the original time.
2. The gateway checks the sender and passes the notification to the shared health record, which saves it immediately. The 24-hour clock is measured from the midwife's signature.
3. In the background, the system adds standard codes and the facility code, checks the notification is complete, and links mother and baby in the client registry. Incomplete notifications go back to the midwife with a reason.
4. The notification is sent to BDRS. BDRS returns a notification number. Failed attempts are retried and raise an alert.
5. BDRS texts the mother and places the notification in the registration officer's queue.

**Returning the registration number:** after approval, BDRS sends the registration and ID numbers back through the gateway. They are added to the child's record in the client registry, BMRS and IPMS.

**Checking identity:** the system searches the client registry first. If there is no match, it checks the national ID, immigration and civil registration databases, and saves the result.
