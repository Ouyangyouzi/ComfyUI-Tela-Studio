# Upstream sync

## Remotes

```powershell
git remote add upstream https://github.com/dsAI-Q/comfyui-h3-Tela.git
git remote add mie https://github.com/MieMieeeee/ComfyUI-Mie-Tela.git
```

`upstream` is the MIT code base this project derives from. `mie` is a
read-only reference remote used to study behavior and release notes.

## Merge rules

1. Never copy code from `mie` unless its repository gains a license that
   permits redistribution. Functional ideas may be reimplemented independently.
2. Keep our changes in focused commits so `git merge upstream/main` stays
   reviewable.
3. Preserve the MIT copyright notice in `LICENSE` and `NOTICE.md`.
4. After every upstream merge, run:

```powershell
python -m py_compile *.py
python -m pytest tests -q
```

5. Record user-visible changes in `CHANGELOG.md`.

## Sync procedure

```powershell
git fetch upstream
git switch -c sync/upstream-YYYYMMDD
git merge upstream/main
# resolve conflicts, run tests
git switch main
git merge --ff-only sync/upstream-YYYYMMDD
git push origin main
```

## Tela runtime upgrades

Runtime binaries are never committed. Each release pins:

- official version (for example `v0.5.19`)
- platform archive name
- SHA-256
- ABI version

Upgrade steps:

1. Download the official archive.
2. Verify SHA-256 against the official release.
3. Run `tela --version` and confirm the ABI.
4. Run the 9-image + 3-video smoke test.
5. Keep the previous runtime directory for rollback.
