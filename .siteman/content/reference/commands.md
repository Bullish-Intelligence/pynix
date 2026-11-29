---
title: "Commands"
description: "Run the project checks and inspect the release helper commands."
weight: 2
---

## Development checks

Run checks inside the devenv shell. `testee verify` runs lint, format, type, and full test checks. `testee verify --profile quick` runs lint, format, and quick tests.

```sh
devenv shell -- testee verify --profile quick
devenv shell -- testee verify
```

## Release helpers

`python -m pynix.changelog --help` shows the changelog command options. `scripts/compare_layers.py LOCK_A LOCK_B` compares the nixpkgs and pynix pins from two lock files or folders.

The comparison prints each item and warns when pins differ. Differences do not block the command. It exits with code 2 when it cannot read an input or when the arguments are invalid.
