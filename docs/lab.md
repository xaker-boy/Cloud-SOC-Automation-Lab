# How I connected the lab

[Home](../README.md) · [O‘zbekcha](lab.uz.md) · [Case 3](../incident-reports/ssh.md)

This walkthrough follows the order I used to verify the lab. The public repository includes a rule example and an offline mapping exercise. It leaves out deployment secrets, live forwarding and automatic firewall changes.

## 1. Assign each service a job

| Location | Lab resources | Role |
| --- | --- | --- |
| Oracle Cloud, monitored Linux VM | 1 GB RAM | SSH, journald, Wazuh agent and firewalld |
| Oracle Cloud, monitoring VM | 1 OCPU, 6 GB RAM | Wazuh Manager evaluates events. Filebeat forwards alerts to Wazuh Indexer for the dashboard. |
| Google Cloud, analysis VM | 4 vCPU, 16 GB RAM | TheHive manages cases. Cortex runs analyzers. Cassandra and Elasticsearch store application data and indexes. |

These were my test allocations. I measured [memory pressure on the small endpoint](operations.md). Wazuh Indexer and the Google VM’s Elasticsearch instance served different applications.

## 2. Check the original record

![One active endpoint with the address removed](../screenshots/wazuh-agent.png)

The agent ran **inside** the protected VM. After enrollment, I compared an SSH entry from its journal with the manager’s decoded record. On some authentication failures the line ended in `rhost`. My original parser missed the source in that position. I adjusted the local decoder and checked the resulting `data.srcip` against the source log.

The public fixture has no usable address. In the lab, an event without a verified source was unsuitable for address-based containment.

## 3. Separate detection from delivery

My Wazuh 4.x setup used a [custom rule](https://documentation.wazuh.com/4.14/user-manual/ruleset/rules/custom.html) and a separate [integration filter](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/integration.html). The [sample XML](../configurations/bmi-demo.xml) matches a harmless journal marker.

On an isolated, authorized lab that already collects journal entries, first check that rule ID `100998` is unused and that the local rule has been loaded. A single marker is enough.

```sh
logger -t bmilab BMI_SOC_OK
```

1. Look for the marker in the endpoint journal, then check for rule `100998` on the manager.
2. If the alert appears in Wazuh only, check the integration filter, tunnel and service account separately. A working SSH tunnel does not grant API permissions.
3. In the original lab the integration sent selected JSON records to TheHive. I checked the HTTP result and then located the corresponding alert. I used `sourceRef` to look for a prior submission before retrying.

The offline [preview](../integrations/preview.py) accepts the sample agent and rules `100998`, `100999`, `2502` and `5712`. It uses fixed titles and a synthetic event reference. The private integration could attach an IP observable. The public preview omits it and makes no API call. The extra filters discussed in [operations](operations.md) belonged to the wider lab.

## 4. Keep the analyst in control

The lab used [Wazuh Active Response](https://documentation.wazuh.com/4.14/user-manual/capabilities/active-response/how-to-configure.html) on the monitored host. Its level threshold was 10, and the timeout was 300 seconds. In a repeat exercise I would restrict the response to the tested rule and verify an independent management path first.

TheHive received the alert automatically. I selected the observable and [requested the analyzer](https://docs.strangebee.com/thehive/user-guides/analyst-corner/cases/observables/run-analyzers-on-an-observable/) myself.

![Successful Cortex control jobs for MaxMind and DNS](../screenshots/cortex-jobs.png)

These are control jobs. I checked the job status and report before using a result in a case.

![An independent GeoIP lookup returned Unknown IP address](../screenshots/geoip-miss.png)

A different source returned `Unknown IP address` twice. I preserved that result as inconclusive. It did not change the disposition of the [SSH exercise](../incident-reports/ssh.md).
