---
title: "Project layout"
description: "Find the runtime, generators, generated libraries, and development checks."
weight: 2
---

## Release tree

The `src/` folder is the release tree. It contains the runtime, generators, and generated libraries.

| Path | Role |
| --- | --- |
| `src/nixdantic/` | Typed models, references, and fragment serialization. |
| `src/decoder.nix` | Resolves serialized references in Nix. |
| `src/pynix/` | Generates option classes, package names, and release data. |
| `src/pynix_os/` | Generated NixOS option classes. |
| `src/pynix_hm/` | Generated Home Manager option classes. |
| `src/pynix_flake_parts/` | Generated flake-parts option classes. |
| `src/pynix_pkgs/` | Generated package names and package access. |
| `src/pynix_native/` | Reads native files, inputs, and lock data. |
| `src/pynix_engine/` | Shared engine for Basix and minix apply and undo. |

## Development files

The `nix/` folder holds the option walk and Nix build expressions. The `scripts/` folder holds release and generated-file checks. The `tests/` folder holds the Python tests.

Read [development]({{< relref "../development.md" >}}) before changing generated files.
