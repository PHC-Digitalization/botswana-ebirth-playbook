# 4.7 Recommended design

{% hint style="success" %}
**Recommendation**

Build the pilot on **option C** (OpenFn workflows behind the existing gateway), leaving the laboratory workflow as it is. It lets BDRS return results without new code, gives IPMS a fallback, and needs the fewest scarce skills while the interoperability expert is not yet in post. Add the Kafka queue from option B later, when volumes or e-Death need it. Choose option B straight away only if the interoperability expert has strong Kafka skills and the queue runs on at least three servers. The choice is confirmed in the technical design (task S0-03) and recorded at gate G1 on 27 November.
{% endhint %}

|  | Option A: extend today's set-up | Option B: queue for every step | Option C: OpenFn workflows |
| --- | --- | --- | --- |
| How it works | Direct sending through the gateway | Every step reads from and writes to a queue | Gateway triggers short workflows |
| BDRS receiving notifications | Needs a full, always-on BDRS service | Small inbox, or BDRS collects | Small inbox, or temporary holding table |
| BDRS returning results | BDRS must send them | BDRS sends, or a tool watches BDRS | Collected on a schedule; no new BDRS code |
| IPMS sending births | Not solved | New receiver into the queue | Gateway receiver into OpenFn; or scheduled read |
| When a system is down | Everything must be up at once | Queue holds messages for 14 days | Saved runs and re-runs |
| Duplicates | Handled case by case | Prevented by design | Prevented by design |
| Support | Gateway logs only | Dashboards and alerts | Run history, one-click re-run, email alerts |
| Build effort | Lowest | Highest | Medium |
| Skills needed | Current team | Kafka and custom code | OpenFn (new to the team) |
| Main risk | Pilot blocked if BDRS or IPMS are late | Queue sizing and skills | A new platform on a tight timeline |

{% hint style="info" %}
**Facts needed to decide**

How many Kafka servers the exchange runs; which databases BDRS and IPMS use; whether BDRS records include the notification number and approval time; whether IPMS can send messages on its own; and the interoperability expert's skills.
{% endhint %}
