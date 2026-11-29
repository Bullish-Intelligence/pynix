---
title: "pynix"
description: "Build typed Python definitions for NixOS, Home Manager, and flake-parts."
---

pynix turns typed Python values into Nix definitions. It provides a runtime for typed values and references, generators for Nix option classes, and generated libraries for NixOS, Home Manager, flake-parts, and nixpkgs packages.

{{< cards >}}
{{< card title="Quickstart" href="getting-started/quickstart/" >}}
Set up the Python environment and build a first typed value.
{{< /card >}}
{{< card title="Core concepts" href="concepts/" >}}
Learn how models, references, and generated libraries work together.
{{< /card >}}
{{< card title="Use references" href="guides/references/" >}}
Connect Python values to packages, options, inputs, and native Nix files.
{{< /card >}}
{{< card title="Load input code" href="guides/input-python/" >}}
Import Python modules from a flake input into an entry file.
{{< /card >}}
{{< card title="API reference" href="reference/runtime/" >}}
Find the public runtime classes and their roles.
{{< /card >}}
{{< card title="Contribute" href="development/" >}}
Run the checks and regenerate the shipped libraries.
{{< /card >}}
{{< /cards >}}
