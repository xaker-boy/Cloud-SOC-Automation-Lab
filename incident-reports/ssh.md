# Case 3. Repeated SSH attempts on a Linux server

[Home](../README.md) · [O‘zbekcha](ssh.uz.md)

**True positive.** This was an authorized lab exercise. Connections from the test client timed out during the block. Administrative access stayed available. I found no successful unauthorized login or evidence of data loss in the records reviewed.

## Why the management path mattered

Kali Linux ran in VirtualBox on my Windows workstation. Both used the same public address. A rule dropping that address on the target would also affect new direct connections from Windows. I first verified a separate management session through the Wazuh host. The target saw the Wazuh host as the source of the final connection. The workstation kept its original address.

## Timeline

On 12 December 2026, the SSH log showed eight attempts for the same nonexistent user from one source. Times below are UTC. The dashboard displays local time, five hours ahead.

| Time | What the records show |
| --- | --- |
| 14:50:55 | The source-specific drop rule was absent. |
| 14:51:27, :30, :34, :37 | First four matching SSH entries. |
| 14:51:40, :43, :46, :49 | Four more entries. The last one completed the group. |
| 14:51:51.496 | Wazuh raised rule 5712 at level 10. |
| 14:51:51, second precision | The endpoint logged the Active Response `add` command. |
| 14:52:21 | A direct firewall check confirmed the drop rule was present. |
| After the configured five minutes | The endpoint logged `delete`. The rule was absent and SSH responded again. |

**How I counted.** I counted seven prior entries in `previous_output` and one current entry in `full_log`. The first-to-last span was 22 seconds. About two seconds separated the last entry and the alert. Neither interval measures the exact time it took to enforce the block. The command and the alert have different timestamp precision.

![Client responses change from Permission denied to Connection timed out](../screenshots/client-response.png)

The terminal shows a longer test sequence. The eight events above belong to one correlated alert. A timeout alone has several possible causes, so I checked both the firewall and the endpoint log. After removal, `Permission denied` meant the SSH service was reachable and authentication still failed.

## Matching the alert

![TheHive received rule 5712 on 12 December](../screenshots/thehive-5712.png)

The alert ID in TheHive’s Wazuh description and the ID in the response log had different suffixes. I retained the discrepancy in my private notes. The time, agent, rule, username and source matched. I could not establish why the IDs differed.

A [second alert on 16 December](../screenshots/separate-alert.png) matched the same rule but came from another source. I kept it out of case 3. [MITRE ATT&CK T1110](https://attack.mitre.org/techniques/T1110/) describes the behavior associated with the rule. It cannot establish the identity or intent of the person behind an address.

## Analyst decision

I manually requested MaxMind GeoIP from TheHive. Cortex returned Uzbekistan, Asia, with no city for the test source. I treated the result as geographic context. The controlled test and host logs established what happened.

I closed the case after comparing the SSH records, response commands, firewall state and client behavior. For future tests I would record the first successful firewall check at shorter intervals and trace the original alert ID through every component.

[Review the setup](../docs/lab.md) · [Operational checks](../docs/operations.md)
