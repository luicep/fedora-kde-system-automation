# Test and qualification method

1. Inventory system versions and relevant dependencies privately. Use minimum disclosure in the published receipt (counts, test names, selected software role).
2. Prepare a neutral temporary-home fixture, known archive and deterministic expected files. Hash inputs and record approved scope.
3. Test missing/unsafe archive cases, traversal, symlink targets, changed receipts, and absence of unauthorized user writes. Verify clean preview has no side effects.
4. Test install/reinstall/rollback within fixture only. Compare file hashes and metadata and classify skipped cases explicitly.
5. For a real workstation, back up before approved activation, verify postconditions, and document deviations. Keep raw service/package inventory and personal paths private.

[Existing demo/test evidence](../demo/README.md) · [Fedora documentation](https://docs.fedoraproject.org/) · [Flatpak documentation](https://docs.flatpak.org/). A test in a temporary home is not a live desktop recovery result.
