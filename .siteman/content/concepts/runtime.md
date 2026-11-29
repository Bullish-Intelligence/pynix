---
title: "Runtime model"
description: "Learn how models and fragments represent Nix configuration values."
weight: 1
---

## Models and fields

`nixdantic.Model` is the base class for generated option classes. Models are strict and closed. They reject unknown fields and emit only fields that the caller supplies.

`Unset` marks a field that the caller did not supply. It differs from Python `None`, which represents Nix `null`.

## Fragments

`fragment(value)` encodes one model value in the version 1 wire format. The Nix decoder reads that format and resolves reference values.

## Priority and order

`Force`, `Default`, `Before`, `After`, and `Order` describe merge priority and order. Generated models use these values when a configuration needs explicit merge behavior.
