# Fedora Workstation Configuration & Recovery

Designed a repeatable configuration and recovery workflow for a Fedora KDE workstation to make application setup, troubleshooting and system changes more predictable. Instead of relying on manual reinstallations or undocumented adjustments, the project inventories the system, separates configuration into modules and records approved changes.

The engineering focused on Linux endpoint administration, application provisioning, configuration verification, safe asset handling and rollback design. The workflow is intended to make maintenance easier to audit and reproduce while preserving existing user configuration.

## System at a glance

![Inventory, plan, validate, apply and verify with rollback design; inventory counts and eleven passed, three skipped tests](assets/engineering-overview.png)

The guarded workflow is designed to preserve existing settings and avoid unintended changes on repeat application. Isolated safety tests are distinct from full live provisioning or rollback.

The 169 association checks are historical reported results. Isolated tests verified safety behavior in a temporary home directory, not a full live workstation rebuild; real-archive cases were skipped and live rollback remains unverified.

<details>
<summary>Recorded measurements and benchmark scope</summary>

| Recorded result | Meaning |
|---|---|
| **3,867 RPM package entries** | Recorded workstation software inventory |
| **781 systemd unit-file entries** | Recorded system-service inventory |
| **169 reported association checks** | Historical application file-association verification |
| **11 passed / 3 skipped** | Isolated configuration safety tests |
| **2/2 matched** | Reviewed source/test file identities |

</details>

## Project presentation

<p align="center">
  <a href="presentation/linux-configuration-management-case-study.pdf"><img src="assets/previews/01-cover.png" width="62%" alt="Open the project case study (PDF)"></a>
</p>

<p align="center"><a href="presentation/linux-configuration-management-case-study.pdf"><strong>Read the full case study (PDF)</strong></a></p>

## Engineering contributions

| Engineering area | Contribution |
|---|---|
| **Linux administration** | Package and service inventory, Fedora KDE configuration and application troubleshooting. |
| **Endpoint provisioning** | Repeatable VS Code setup, file associations and modular system/application settings. |
| **Configuration management** | Plan, stage, apply and verify approved changes using tracked source and state. |
| **Safety and recovery** | Check archive identities and paths, avoid unapproved changes and design rollback. |
| **Quality assurance** | Isolated safety testing, source/test identity verification and documented limitations. |

## Technical resources

| Purpose | Resources |
|---|---|
| **Reproduce and tune** | [Hardware-adaptive guide](optimization/README.md) · [Benchmarks](optimization/BENCHMARKS.md) · [Test methodology](optimization/METHODOLOGY.md) |
| **Configure and operate** | [Practical configuration](docs/CONFIGURATION.md) · [Configuration reference](optimization/CONFIGURATIONS.md) · [Engineering workflow and QA](docs/WORKFLOW.md) |
| **Inspect evidence** | [Technical results](findings/PROJECT_RESULTS.md) · [Evidence index](evidence/EVIDENCE_INDEX.md) · [Demonstration and verification](demo/README.md) |

I maintain planning, engineering standards and accepted decisions in GitHub. Each change is scoped against current requirements, validated and documented for reuse.

<details>
<summary>Detailed investigation, source references and supporting records</summary>

- [Detailed investigation (PDF)](presentation/technical-investigation.pdf)
- [Clickable sources and evidence links](references/SOURCES.md)
- [Community references and engineering decisions](references/COMMUNITY-REFERENCES.md)
- [Workstation checks](evidence/workstation-checks.json)
- [Portable design](evidence/portable-design.json)

Run the packaged evidence check with Python 3:

```sh
python3 verify_evidence.py
```

This checks exported evidence, not an independent rerun of the historical production workload. The demonstrations identify what they actually execute. Private project content and exact proprietary instructions are withheld.

</details>
