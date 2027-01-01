# Fedora Workstation Configuration and Recovery

I maintain Fedora KDE as my primary workstation. I built a configuration inventory, repeatable application setup procedures and guarded installation and rollback tooling so changes can be reviewed and recovered instead of blindly reinstalling the system.

## What I implemented
- Inventory installed packages and systemd units.
- Separate desktop, application and system settings into modules.
- Automate VS Code setup and verify protective editor settings.
- Use a portable asset tool with plan, apply, verify and undo modes; pin archive hashes and reject unsafe archive paths or unapproved changes.

## Results

| Check | Result |
|---|---:|
| Installed RPMs (Dec 31) | 3,867 |
| systemd unit-file entries (Dec 31) | 781 |
| Exact reviewed source/test files matched | 2/2 |
| Isolated tests on my workstation | 11 passed, 3 skipped |

The tests exercised archive validation, inventory hashing, refusal of unapproved changes and unsafe symlinks, and refusal to overwrite a changed receipt. The real-archive integration cases were skipped because one of two exact assets was absent. No current live rollback was demonstrated. Earlier inventory and documented settings remain in [previous evidence](../evidence/previous).

[Current checks and test names](../evidence/workstation-checks.json)

## Check the evidence
Run `python3 verify_evidence.py` from this directory. It checks the exported evidence and recalculates measurements, not the original workload. [Actual verifier output](../evidence/verification.txt).

## Investigation progression

The expanded presentation and [evidence index](../evidence/EVIDENCE_INDEX.md) document the intermediate experiments, interpretation, and remaining validation actions. Selected new excerpts are derived from the original private archive and identified by original file hash.

## Workstation administration architecture

The revised case study maps Fedora, system services, applications and the user profile to a guarded change procedure: inventory, plan, stage, apply only with approval, verify and retain a receipt. Idempotency means repeated application should produce no unintended additional changes. The isolated replay verifies safety behavior, not current real-archive installation, repeat or undo. Practical applications include endpoint support, configuration inventory, troubleshooting and change management; enterprise fleet deployment is not claimed.
