# System and configuration identity

| Component | Recorded scope |
|---|---|
| Fedora KDE | Personal workstation; Fedora 45 historical lab identity, exact KDE build not recovered |
| Package management | DNF5 and RPM inventory; Flatpak for application deployment |
| Service inventory | systemd unit-file records, not proof every service is active |
| Shell and automation | Bash/Python tools; staged assets and validation before approved change |
| Application | VS Code Flatpak: 169/169 association checks reported, 20 protective settings |
| Safety | Hash-pinned inputs, safe archive-path validation, preview and approval, before/after receipt |
| Recovery | Refuse overwritten or changed installed state; preserve rollback plan |

[Portable configuration design](../evidence/portable-design.json) · [Workstation checks](../evidence/workstation-checks.json). The complete coordinator is design-only; no claim of a verified one-command live system restore. Exact asset bytes and skipped real archive tests require separate verification. Do not disclose complete installed package inventory or service topology.

For another system, detect supported distribution, KDE/runtime versions, architecture, storage and existing configuration. Use temporary-home tests first; apply only approved changes and refuse mismatched state rather than overwrite. Hardware-dependent settings should be opt-in, not copied wholesale.
