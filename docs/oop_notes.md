# OOP Notes

## What is self?

`self` refers to the current object. It is similar to `$this` in PHP.

---

## Difference between a public attribute and _attribute

A public attribute can be accessed directly.

An attribute beginning with `_` is a convention indicating that it is intended for internal use.

---

## Relation with Laravel

`CsvDataset` inherits from `Dataset`, just as a Laravel model inherits from `Model`.

Inheritance allows code reuse and better organization.