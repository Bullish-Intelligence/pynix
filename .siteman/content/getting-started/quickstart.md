---
title: "Quickstart"
description: "Set up the development environment and inspect the typed runtime."
weight: 1
---

## Install the project

Install [devenv](https://devenv.sh), then run these commands from the repository root:

```sh
devenv shell
uv sync --all-extras
```

The sync installs the application dependencies and the development tools. The project requires Python 3.13 or newer.

## Create a typed value

Import a model and a reference from `nixdantic`:

```python
from nixdantic import Model, Package


class Tool(Model):
    package: Package


tool = Tool(package=Package("restic"))
```

`Model` validates typed values. `Package` refers to an attribute in the pinned nixpkgs input. The Nix decoder resolves that reference later.

## Read the next pages

Read [core concepts]({{< relref "../concepts/_index.md" >}}) for the runtime model. See [references]({{< relref "../guides/references.md" >}}) for other reference types.
