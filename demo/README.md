# Troubleshooting: changed configuration receipt

**Scenario:** an installer is asked to overwrite a receipt that has changed since the previous recorded operation. A blind overwrite may discard user modifications.

**Approach:** inventory the destination, verify the receipt hash, refuse the operation on mismatch, review and obtain approval before any retry. The historical isolated check `test_refuse_overwrite_a_changed_receipt` passed; the same test scope includes unsafe archive paths and unapproved changes.

[Recorded safety tests](recorded-tests.csv) and [source identities](../evidence/workstation-checks.json) document the existing results. This is not a fresh rerun of the original installer or proof of a live rollback. Three real archive integration tests were skipped.

For actual endpoint troubleshooting, commands like `rpm -qa`, `systemctl list-unit-files`, and `journalctl -b -p warning` can inventory installed components and inspect errors. They are optional read-only examples, not captured output. Avoid modifying a system until authorization, backups and a recovery plan are in place.
