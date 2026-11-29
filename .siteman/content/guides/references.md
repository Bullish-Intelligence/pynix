---
title: "Use references"
description: "Choose a reference for values from packages, options, inputs, or files."
weight: 1
---

## Select a reference

References store typed instructions in Python values. The Nix decoder resolves them after Python emits a fragment.

| Reference | Use |
| --- | --- |
| `Package` | A package attribute from the pinned nixpkgs. |
| `PackageBuild` | A function under nixpkgs that returns a derivation. |
| `PkgsRef` | Any value under `pkgs`, including non-package data. |
| `ConfigRef` | A value at a path in the final merged configuration. |
| `ConfigFilter` | Keys with a prefix from another configuration path. |
| `ConfigIf` | A value when a key exists at a configuration path. |
| `Native` | A value from a Nix file in the workspace. |
| `PathRef` | A file path from the workspace. |
| `Text` | A string with embedded reference values. |

## Refer to a package

Pass the nixpkgs attribute to `Package`:

```python
from nixdantic import Package

editor = Package("neovim")
```

Use `PkgsRef` for data below `pkgs` that is not a package. For example, `PkgsRef(["linuxPackages_testing", "kernel", "src"])` refers to a kernel source value.

## Refer to configuration

Pass a list of attribute names to `ConfigRef`:

```python
from nixdantic import ConfigRef

host_name = ConfigRef(["networking", "hostName"])
```

`ConfigIf` reads a value only when a key exists at the path. `ConfigFilter` selects child keys by prefix.

## Refer to workspace files

`Native(file, attr)` reads a Nix file relative to the workspace. Use an empty `attr` to take the full file value. Use `PathRef(file=...)` when Nix needs a path value.

`Text` combines literal strings and reference values. For example, `Text(Package("hello"), "/bin/hello")` emits a string that points to the package program.
