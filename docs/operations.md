# Operating the lab

[Home](../README.md) · [O‘zbekcha](operations.uz.md) · [Lab setup](lab.md) · [Case 3](../incident-reports/ssh.md)

## Reading the alert queue

![TheHive queue with 2,638 new and two imported alerts](../screenshots/alert-queue.png)

At the time of capture, TheHive listed 2,640 Wazuh alerts. Two were marked Imported and 2,638 were New. Several entries can describe the same activity. The queue also included test data and routine administration, so its total cannot tell us how many attacks occurred.

I checked three additional event types separately. The checks focused on delivery to TheHive.

| Rule | How I checked it | What the result supports |
| --- | --- | --- |
| 5402 · sudo | I ran `sudo id -u` during an authorized session. The command returned `0`. | TheHive received a low-severity alert with the `sudo-root` tag. Context was needed to decide whether the action was expected. |
| 550 · file integrity | I replayed an earlier record for `grub.cfg`. | The record listed an inode change. A hash recorded only after the event could not prove the contents had changed. |
| 5902 · account creation | I used a synthetic event labeled BMI SIMULATION. | The alert arrived with the `account-created` tag. No account was created during this check. |

![TheHive shows a low-severity 5402 event for the monitored server](../screenshots/sudo-check.png)

I kept these checks separate from the [SSH containment test](../incident-reports/ssh.md). Rule 5403 still needs its own validation.

## Investigating interruptions on the endpoint

The 1 GB endpoint sometimes stopped responding to SSH. The kernel recorded a system-wide out-of-memory event. I temporarily stopped the DNF metadata refresh while leaving its timer enabled. I compared available memory before and after the intervention.

| Date in 2026 | Before | Immediately after | Follow-up |
| --- | ---: | ---: | ---: |
| 16 December | 104 MiB | 322 MiB | 300 MiB |
| 17 December | 122 MiB | 307 MiB | 223 MiB |

Three SSH checks succeeded during the observation period. Available memory increased by 218 MiB and 185 MiB at the two initial checks, then fell again. These short checks cannot establish a single cause for every interruption. I would monitor memory during the next scheduled refresh before changing the VM size.

## Checking application readiness

During one restart, Elasticsearch failed a health check. Docker Compose waited on that dependency and left the applications stopped.

![Startup output showing the Elasticsearch dependency failure](../screenshots/startup-delay.png)

I checked the existing containers, started the stopped services and allowed time for the health checks. These commands apply to the private lab’s Compose directory on the analysis VM.

```sh
docker compose ps -a
docker compose start --wait --wait-timeout 600
docker compose ps -a
```

![Cassandra, Elasticsearch, Cortex and TheHive report healthy](../screenshots/containers-ready.png)

The subsequent check showed all four services healthy. I verified the two web applications separately through the SSH tunnel. A healthy container alone cannot confirm a browser’s forwarding path.

## Checking the backups

I kept an encrypted archive for each server. The analysis backup included a successful Elasticsearch snapshot with all ten shards, Cassandra data, application configuration and attachments. I checked the copied archives against their SHA-256 manifests and inspected their contents.

| Server | Archive entries |
| --- | ---: |
| Monitored endpoint | 119 |
| Wazuh server | 12,193 |
| Analysis server | 852 |

![Archive check on the analysis server, with private paths removed](../screenshots/archive-check.png)

**Recovery status.** The archives passed the file checks. A full restore in an isolated environment remains pending. I would verify that the services start, an existing case opens with its observables, and a fresh test marker reaches TheHive before declaring recovery complete.
