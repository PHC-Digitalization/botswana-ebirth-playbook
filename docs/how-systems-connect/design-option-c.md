# 4.6 Design option C: OpenFn workflows behind the gateway

Option C keeps the gateway (OpenHIM) exactly as it is, but uses **OpenFn** — a free, open-source tool for automating data flows — to do the e-Birth processing instead of writing new custom programs. Each step becomes a short, visible workflow that runs when a message arrives, on a schedule, or when something appears in a queue. The existing laboratory workflow is not touched during the pilot.

<figure><img src="../.gitbook/assets/design-option-c.png" alt="Design option C · OpenFn workflows behind the gateway"><figcaption><p>Design option C · OpenFn workflows behind the gateway</p></figcaption></figure>

**What changes and what stays:**

| Part | During the pilot |
| --- | --- |
| Gateway (OpenHIM) | Unchanged; it passes e-Birth messages to OpenFn |
| Identity lookup | Becomes an OpenFn workflow calling the client registry and national registries |
| Laboratory workflow | Unchanged; may move to OpenFn later |
| e-Birth processing | Built as OpenFn workflows, not new custom code |
| Message translator for IPMS | Kept as it is and called by OpenFn, because OpenFn cannot handle the older IPMS message format itself |
| Shared health record | Kept as the record of each notification and its status |
| Kafka queue | Optional; can be added later as the transport between workflows |

**The six workflows:**

1. **Intake and checking.** Receives the notification from the gateway, saves it, adds standard codes and the facility code, and checks it is complete. Rejects incomplete ones with a reason.
2. **Identity.** Finds the mother in the client registry or the national registries; creates the baby and links mother and baby.
3. **Delivery to BDRS.** Sends the notification to BDRS and records the notification number. If BDRS cannot yet receive notifications, it can write to a temporary holding table instead.
4. **Text message.** Sends the mother her notification number.
5. **Results (scheduled).** Every few minutes, collects newly approved registrations from BDRS and writes the numbers back to the client registry, BMRS and IPMS.
6. **Watchdog and reports (scheduled).** Flags any birth not delivered to BDRS within 6 hours, and sends figures to DHIS2 if the MoH decides it needs them.

**How option C closes the gaps:**

| Gap | Option C answer | Still needed |
| --- | --- | --- |
| BDRS cannot receive notifications | OpenFn delivers to a small BDRS inbox, or to a temporary holding table | MLHA still provides one of the two |
| BDRS sending results back | OpenFn collects approved registrations on a schedule, so BDRS needs no new sending code | Confirm the BDRS data includes the notification number and approval time |
| IPMS cannot send on its own | The gateway receives IPMS messages, the translator converts them, and OpenFn processes them; if IPMS cannot send, OpenFn reads new births from an IPMS view on a schedule | IPMS supplier work, or a read-only view |
| Few people with interoperability skills | Workflows are short and visible, so more staff can maintain them | An expert is still needed to set it up; OpenFn is new to the team |
| Support and monitoring | Every run is logged with its input; failed runs can be re-run in one click; email alerts | Link to the monitoring dashboards; helpdesk instructions |

**Reliability rules:**

- Save every message before confirming receipt.
- Every step uses the notification number, so re-running a step never creates a duplicate.
- Failed runs stay visible with their input and can be re-run once the fault is fixed.
- OpenFn is hosted in the government data centre; only authorised staff can see message contents; retention is set in the data-sharing agreement.
- Workflows are stored and changed under version control, like any other code.

{% hint style="warning" %}
**Limits**

OpenFn automates workflows but is not a high-volume message queue; Kafka can be added if volumes or e-Death require it. It is also one more platform to run, and its exact features must be confirmed against the version installed and the BDRS and IPMS databases.
{% endhint %}
