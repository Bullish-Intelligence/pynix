---
title: "Generated libraries"
description: "Use classes generated from the pinned option sets."
weight: 2
---

## Option classes

`pynix_os`, `pynix_hm`, and `pynix_flake_parts` contain generated classes for option sets. The project generates one class for each supported option shape.

The generated libraries match the inputs pinned by the repository's `flake.lock`. Regenerate them when those inputs change.

## Package access

`pynix_pkgs` exposes names from the pinned nixpkgs package set. It also has package-name data generated from that pin.

## Input libraries

An input can provide Python source through `Input(..., python="src")`. Pynix generates package access for that source. See the [input Python guide]({{< relref "../guides/input-python.md" >}}).
