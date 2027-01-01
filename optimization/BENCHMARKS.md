# Recorded checks

| Evidence | Outcome |
|---|---:|
| Package inventory | 3,867 RPM entries |
| systemd unit-file count | 781 |
| Offline safety checks | 11 passed, 3 skipped |
| Historical application association checks | 169/169 reported |
| Historical protective settings | 20 reported |

One expected archive hash matched in the latest exported check, another did not match/was unavailable; the real-archive integration cases were skipped. No complete live desktop migration or rollback verified. [Workstation checks](../evidence/workstation-checks.json) · [Portable design](../evidence/portable-design.json).

Run `python3 optimization/tools/summarize.py` to report status without changing system configuration.
