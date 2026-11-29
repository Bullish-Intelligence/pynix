---
title: "Runtime API"
description: "Find the public types exported by pynix runtime packages."
weight: 1
---

## `nixdantic`

The `nixdantic` package exports the base model, reference types, and fragment helpers.

| Name | Purpose |
| --- | --- |
| `Model` | Base class for typed configuration models. |
| `Unset` | Value for an omitted field. |
| `Package`, `PackageBuild`, `PkgsRef` | References to nixpkgs values. |
| `ConfigRef`, `ConfigFilter`, `ConfigIf` | References to configuration values. |
| `Native`, `PathRef`, `Text` | References to workspace files, paths, and strings. |
| `NixValue` | Free-form JSON data with references at any depth. |
| `Force`, `Default`, `Before`, `After`, `Order` | Merge priority and order values. |
| `Expect` | Annotation for an expected value in NixOS manual terms. |
| `fragment` | Encodes one model as a version 1 fragment. |

## `pynix_native`

`pynix_native` exports input discovery, lock reading, generated package access, and pair checks. Its `Input`, `NixpkgsPin`, and `OWN` types describe flake inputs and the selected nixpkgs source.

## `pynix_engine`

`pynix_engine` exports the shared apply and undo engine. Basix and minix provide the layer-specific commands and plans.
