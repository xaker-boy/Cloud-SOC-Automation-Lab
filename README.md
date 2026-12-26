# Cloud SOC Automation Lab

**English** / [O‘zbekcha](README_UZ.md)

[Investigation](incident-reports/ssh.md) · [Lab setup](docs/lab.md) · [Operations](docs/operations.md) · [Python demo](integrations/preview.py)

**Can a small team contain repeated SSH activity without locking out its own administrator?** I built a three-server security operations lab across Oracle Cloud and Google Cloud to test that question. The test client and my Windows workstation shared a public address, so I routed administration through a separate SSH tunnel before the test.

**Result.** Wazuh grouped eight attempts that spanned 22 seconds. The endpoint temporarily blocked the source, and my management session stayed connected. I reviewed the alert in TheHive and used Cortex to check the source.

![Wazuh timeline with rules 5710, 5712 and the 657 response record](screenshots/wazuh-ssh.png)

*Read the dashboard from the bottom up. Rule 5712 grouped the attempts. The row just above it records the response command. I checked the actual firewall state separately.*

## What I built

```mermaid
flowchart LR
    subgraph OCI["Oracle Cloud"]
        T["Linux target<br/>Wazuh agent + firewalld"]
        W["Wazuh Manager"]
        I["Filebeat → Indexer → Dashboard"]
        T -->|SSH logs| W
        W -->|Active Response| T
        W --> I
    end
    subgraph GCP["Google Cloud"]
        H["TheHive"]
        C["Cortex"]
        H -->|Analyst requests GeoIP| C
        C -->|Report| H
    end
    W -->|Filtered alerts via SSH tunnel| H
```

| Step | Evidence from the lab |
| --- | --- |
| Collect | I installed the [agent on the protected server](screenshots/wazuh-agent.png) and checked the source field against the original SSH log. |
| Contain | The [test client](screenshots/client-response.png) went from authentication refusal to connection timeout. After the 300-second policy expired, SSH responded again. |
| Investigate | The [alert in TheHive](screenshots/thehive-5712.png) carried rule 5712 and the ATT&CK T1110 mapping. I kept a second event on a different date separate. |
| Decide | I closed case 3 as a true positive for the authorized test. No unauthorized session or data loss was observed. |

## Try the alert mapping offline

The [public example](integrations/preview.py) shows how I filtered events and mapped them to TheHive fields. It uses a synthetic event and never contacts a server. Run these commands from the repository root with Python 3.10+ and the standard library.

```sh
python integrations/preview.py examples/ssh.json
python -m unittest discover -s tests -v
```

Compare the result with [expected.json](examples/expected.json). Change the agent in a **local copy** of the input to `999` and the filter will skip it. The preview deliberately omits source addresses, free text and raw logs. It does not install a firewall rule.

## Evidence and limits

- [Case 3 timeline](incident-reports/ssh.md) explains the timing, the shared address and the evidence behind the decision.
- [Setup and validation](docs/lab.md) covers the architecture, source parsing, a harmless test rule and the boundary between automated and manual work.
- [Operations and recovery](docs/operations.md) records two memory measurements, a container startup failure and three verified archives. A complete restore remains untested.

This is a single-endpoint university lab. Screenshots are sanitized. All examples are independent of the live infrastructure. No account credentials, raw event exports or backup archives are included.
