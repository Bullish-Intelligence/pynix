Nix options are hard to write correctly by hand, and a typo shows up only when Nix evaluates the code. pynix turns typed Python values into Nix definitions. Python checks the values first, so mistakes surface before the build. It is the typed-Python base under basix and minix.

## Highlights

- Models are strict and closed, so a field that does not exist fails at once instead of passing silently into your Nix configuration.
- Generated Python classes cover the options of NixOS, Home Manager, and flake-parts, so you write options as typed fields that match the pinned inputs.
- `pynix_pkgs` exposes the package names of the pinned nixpkgs, and `Package("restic")` refers to a package that the Nix decoder resolves later.
- References such as `Native`, `ConfigRef`, `ConfigIf`, and `PackageBuild` connect Python values to Nix files, other options, and package builds.
- An input can ship Python code through `Input(..., python="src")`, and the compile stops with a one-line error when two inputs give the same name.

## Who it is for

People who build a typed Python layer on top of Nix, as basix and minix do. It needs devenv and Python 3.13 or newer. It is a library, not a ready-made system tool.
