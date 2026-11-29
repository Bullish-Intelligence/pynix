---
title: "Development"
description: "Run the project checks and update generated release files."
weight: 5
---

## Set up the environment

Install devenv, then enter the project shell and sync the locked dependencies:

```sh
devenv shell
uv sync --locked
```

## Run checks

Run the quick profile during development. Run the full verify gate before release:

```sh
testee verify --profile quick
testee verify
```

The full task runs Python tests, checks generated files, and runs the gates for generated libraries.

## Regenerate the release tree

`scripts/regenerate.sh` writes generated outputs into `src/`. The `test:full` check compares the tracked generated files with the build outputs.

Run regeneration only when the pinned inputs or generator behavior require new output. Review the full generated change before committing it.

## Release records

Each release uses a `pynix-vX.Y.Z` tag and a matching `manifests/pynix-vX.Y.Z` record. `CHANGELOG.md` records the package counts and option changes for each release.
