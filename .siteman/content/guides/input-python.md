---
title: "Load Python code from an input"
description: "Make source files from a flake input importable in an entry file."
weight: 2
---

## Declare the input

Use `Input` in an entry file such as `system.py` or `home.py`:

```python
from pynix_native import Input

Input("tools", "github:example/tools", python="src")
```

Set `flake=False` when the input is not a flake. Use `python="."` to expose the input root.

## Allowed source entries

Pynix imports packages with an `__init__.py` file and modules with a `.py` file. It ignores other files and folders without `__init__.py`.

The source path must exist and contain a package or module. It cannot start with `/` or contain `..`.

## Names and imports

The input name becomes the Python module name. It must be a Python identifier. It cannot use a reserved name, a standard-library module name, or a name from another input.

The compiler links the selected source entries next to generated libraries. The project documents the full import rules in the [repository README](https://github.com/Bullish-Intelligence/pynix#python-code-of-an-input).
