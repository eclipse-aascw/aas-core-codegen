..
    NOTE (mristin):
    Please keep this file at 72 line width so that we can copy-paste
    the release logs directly into commit messages.

0.0.27rc7 (2026-11-29)
======================
We pre-release with JSON object keys verified per key type in the
generated Python code, so that the constraints on differently keyed
JSON objects are all checked.

0.0.27rc6 (2026-11-29)
======================
We pre-release with public JSON values checked for safe integers and
Python semantics for negative indices at run time. The files carry
REUSE-compliant copyright and license headers. We fix numerous issues
in the generated C#, Java and Go code and their tests.

0.0.27rc5 (2026-10-31)
======================
We pre-release with JSON null in JSON-able values and negated None
checks rewritten as ``x is not None`` in Python.

0.0.27rc4 (2026-10-28)
======================
We pre-release for the Python SDK of V3.2 of the AAS meta-model, which
we can now generate and test, apart from the missing test data for the
Part 2 data structures. The generated code uses annotations instead of
type comments and pylint directives, lints with ruff, is compatible
with mypy 2.4, and finds the test data in ``dev/test_data/``.

0.0.27rc3 (2026-10-21)
======================
We pre-release with the operations on strings needed for
``date_time_utc_less`` in aas-core-meta, *i.e.*, the ordering of
strings, ``str.rstrip``, ``str.startswith``, ``str.endswith`` and
the string concatenation, which surfaced after 0.0.27rc2.

0.0.27rc2 (2026-10-01)
======================
We pre-release with the fixes needed for V3.2 of the AAS meta-model,
especially the API structures from Part 2, which surfaced after
0.0.27rc1.

0.0.27rc1 (2026-09-30)
======================
We pre-release so that we can test aas-core-codegen with V3.2 of the
AAS meta-model, especially the API structures from Part 2.

0.0.26 (2026-07-17)
===================
* Refactor enum checking to a function in Golang (#634)
* Unify tests for lists of classes (#635)
* Decompose XML de/serialization in Golang (#636)
* Add support for list of primitives in Golang (#637)
* Transpile length of bytearray in C# (#638)
* Test live in C# enums and lists of classes (#639)
* Remove support for Python 3.9 (#641)
* Add support for list of primitives in C# (#642)
* Add support for list of primitives in TypeScript (#646)
* Unify XML serialization of doubles (#647)
* Allow for missing value data type in XSD (#649)
* Add support for lists of primitives in C++ (#653)
* Introduce lists of constrained primitives (#656)

This version completes the support for lists of primitives across all
the SDK generators (Golang, C#, TypeScript and C++ -- Python already
had it), including lists of constrained primitives and lists of
enumeration literals (#637, #642, #646, #653, #656, #655).

We also fixed a discrepancy where the C++ SDK serialized doubles in
XML with trailing zeros, unlike the other generated SDKs (#647),
and fixed the length transpilation of byte arrays in C# (#638).

We fixed the XSD generator so that it can handle a constrained
primitive with a missing ``Value_data_type``, which allows us to
share the same meta-models across the tests without special-casing
XSD (#649).

We also discovered and fixed an omission where the verification test
generator was never ported to Python from aas-core3.0-python (#657).

Finally, we drop the support for Python 3.9, which is no longer
supported by mypy and other tools we depend on (#641).

0.0.25 (2026-05-19)
===================
* Increase TypeScript SDK Code Coverage (#632)

The previous release, 0.0.24, did not provide sufficient code coverage
for the TypeScript SDK, but that was revealed only once we already
released 0.0.24 and ran the continuous integration of the TypeScript
SDK.

0.0.24 (2026-05-15)
===================
* Improve coverage for TypeScript test data gen (#630)
* Add support for list of primitives in Python (#625)

In this version we greatly improves the coverage of Xmlization for 
TypeScript. This way we fixed a blocking issue for the TypeScript SDK 
generation due to too little coverage.

0.0.23 (2026-05-08)
===================
* Add generation of test code for Java (#599)
* Handle list of primitives in XSD (#602)
* Fix integer JSON serialization in C++ (#603)
* Add xmlization to TypeScript (#607)
* Discontinue RDF+SHACL and JSON-LD generators (#615)
* Discontinue OPC-UA generator (#616)
* Discontinue protobuf generator (#617)
* Infer schema constraints for values (#618)
* Support list of non-optionals in XSD (#620)

This version introduces XML de/serialization for the
TypeScript generator, bringing it to feature parity with the other
SDK generators.

The Java generator now also generates the unit tests.

We extend XSD support to handle lists of non-optionals such as
constrained primitives and lists of lists (#604, #620). Schema
constraint inference was generalized to operate at the value level
rather than only at the property level (#618), for broader list support.

We fix a bug in the C++ generator where JSON serialization of
integers was incorrect (#603). The issue was masked because the
official AAS meta-model does not use integer primitives directly.

Finally, we discontinue the RDF+SHACL, JSON-LD, OPC-UA, and
protobuf generators. These generators had few or no known active
users and would have required significant maintenance effort to
keep up with the new list-of-primitives support. Users relying
on protobuf, OPC-UA, RDF+SHACL, or JSON-LD output should pin
to version 0.0.22.

0.0.22 (2026-03-12)
===================
* Add generation of test code for C++ (#594)

In this version, we get the unit tests generator for C++ which uses
the test data generated by aas-core-testdatagen.

0.0.21 (2026-03-04)
===================
* Add generation of test code for Golang (#592)

In this version, following the updates in the previous versions, we
extend the Golang generator to generate the unit tests which use
the test data from aas-core-testdatagen.


0.0.20 (2026-03-01)
===================
* Add test code generation in TypeScript (#590)

In this version, we make the TypeScript generator generate
the unit tests which use the test data from aas-core-testdatagen. This
simplifies the development and future updates a lot.

0.0.19 (2026-02-27)
===================
* Add test code generation in C# (#586)
* Remove AAS 3.1 tails from Python generator (#588)

In this version, we change the C# generator so that the test data from
aas-core-testdatagen are used. This simplifies the development pipeline
in aas-core*-csharp significantly.

In addition, we remove unintended bits of logic from Python generator
which were hard-wired to AAS meta-model v3.1.

0.0.18.post2 (2026-02-06)
=========================
We forgot to check in changes in Python test code generation, so
the resulting code contained a couple of unused imports. This is
a minor fix, so we publish it as a post release.

0.0.18.post1 (2026-02-06)
=========================
We had a bug in our publishing pipeline where submodules under
``aas_core_codegen`` were not included. In this version, the submodules
should be now included as well.

0.0.18 (2026-02-06)
===================
* Cache meta-models optionally (#579)
* Generate unit tests for Python (#580)

This version improves the development speed of both aas-core-codegen
and its downstream clients by allowing caching of intermediate
symbol table in temporary directory on file system. This can bring
down cycles from some 20 seconds to 5 seconds.

This version is also a milestone for aas-core3.1-python. We move
the logic for generating unit tests back into the aas-core-codegen
from aas-core3.1-python development scripts, so that all code generation
lives in one place for maintainability.

0.0.17 (2026-02-03)
===================
* Extend ``must_find`` to constants (#564)
* Add ``is_literal_of`` method to symbol table (#565)
* Add literal value set to IR (#566)
* Expose mapping from and to primitive types (#567)
* Fix typescript unique ID-Short constraint (#569)
* Track descendants of constrained primitives (#573)
* Make symbol table pickle-able (#574)
* Fix cpp 11 compilation issue (#572)
* Fix XML serialization of float in Python (#575)

This version provides a set of ergonomic methods for
aas-core-testdatagen so that we can generate the test data using
reflection on symbol table more easily.

In addition, it contains a couple of minor fixes to C++ and Python
generators.

0.0.16 (2025-11-15)
===================
We had a long release freeze as we operated on revision hashes for
versioning. This is a first release after the freeze, as we wanted
to use pyproject.toml and had to go back to proper numerical versioning.

0.0.15 (2022-06-21)
===================
This version includes minor enhancements to make the work of
the aas-core-testgen a bit easier.

* Encapsulate retrieval of the primitive type (#201)
* Update to aas-core-meta 2022.6.20 (#200)
* Make ``TypeAnnotationExceptOptional`` public (#199)

0.0.14 (2022-06-19)
===================
This version comprises minor fixes so that we can publish
a pre-release of the C# SDK.

C#
--
* Fix C# for InspectCode (#197)
* Prefix all ``cref``'s with ``Aas.`` in C# (#196)
* Reduce interfaces if descendants in C# (#195)

0.0.13 (2022-06-19)
===================
* Adapt and re-record for aas-core-meta 2022.6.19 (#192)
* Infer non-nullness in the intermediate (#186)
* Fix duplicate inheritance of pattern constraints (#185)
* Exclude external classes stringify assertions (#181)

C#
--
* Make C# classes with children implement interfaces (#190)
* Allow classes without constructor arguments in C# (#189)
* Fix C# generation for CodeInspect and testgen (#187)
* Fix UTF-32 regexes for C# UTF-16-only engine (#183)
* Relax constraints on C# namespace identifiers (#182)

XSD
---
* Strip anchors in XSD patterns (#188)

0.0.12 (2022-06-03)
===================
* Fix a typo in RDF query message (#179)

0.0.11 (2022-05-26)
===================
* Fix XSD for abstract classes without implementers (#177)

0.0.10 (2022-05-24)
===================
* Move ``requirements-dev`` back to ``setup.py`` (#175)

0.0.9 (2022-05-24)
==================
* Verify the limitedness of type annotations (#156)
* Allow for subclass checks in intermediate (#164)
* Make stringify output multi-line string (#165)
* Fix stacking of inferred schema constraints (#166)
* Fix methods ignored in intermediate (#167)
* Allow contracts for impl.-specific methods (#168)
* Introduce ``specified_for`` for methods (#170)
* Re-visit inheritance of methods and signatures (#171)
* Add experimental support for ``any`` in invariants (#173)

C#
--
* Implement a practical set of visitors in C# (#151)
* Allow null enums in C# stringification (#152)
* Remove unused arguments in C# jsonization (#153)
* Specify more implementation keys in C# jsonization (#154)
* Fix documentation about classes in C# jsonization (#155)
* Write xmlization for C# (#157)
* Fix unspecified indention in C# (#161)
* Fix indention in snippets of C# jsonization (#162)
* Expect C# snippets for types in a directory (#169)

RDF+SHACL
---------
* Adapt RDF and SHACL to match aas-specs V3RC02 (#159)

0.0.8 (2022-04-09)
==================
JSON
----
* Sort definitions in JSON schema (#148)

XSD
---
* Sort schema elements by tag and name in XSD (#149)

0.0.7 (2022-04-09)
==================
* Render the descriptions with smoke at intermediate (#142)

C#
--
* Represent string constants as literals in C# (#136)
* Fix formatting of multi-line invariants in C# (#137)
* Break lines on invariants in C# (#139)
* Wrap the invariant descriptions in C# (#140)

JSON Schema
-----------
* Make ``modelType``'s strings in JSON schema (#143)

XSD
---
* Write XSD generator (#126)
* Fix interfaces in XSD (#128)
* Fix XSD to use correct environment type (#130)
* Undo escaping of ``\x??`` in XSD (#131)


0.0.6 (2022-03-28)
==================
* Script smoke-testing a meta-model (#119)
* Fix swallowed errors in ``infer_for_schema`` (#118)

0.0.5 (2022-03-28)
==================

* Infer schema constraints only for strings (#115)
* Return errors instead of raising in C# jsonization (#114)
* Exclude ``ast`` class names from errors (#112)
* Produce better errors on unexpected enum elements (#111)
* Check the order of properties and constructor args (#107)
* Extract structure information from docstrings (#106)
* Handle ``all`` in intermediate representation (#95)
* Introduce ``constraintref`` role in the docs (#71)
* Parse ``reference_in_the_book`` (#69)
* Remove ``ID`` from abbreviations in ``naming`` (#60)
* Fix naming for set of symbols used in properties (#57)

C#
--
* Refactor verification in ``IEnumerable`` in C# (#93)
* Refactor errors to ``Reporting`` in C# (#92)
* Generate JSON paths for C# jsonization errors (#91)
* Optimize path handling in C# JSON deserialization (#90)
* Re-write two-pass serialization based on NET6 (#89)

JSON Schema
-----------
* Enforce base64 encoding for bytearrays in JSON (#87)
* Fix ``ModelTypes`` enumeration in JSON (#82)
* Remove ``*_abstract`` definitions from JSON (#78)
* In-line constrained primitives in JSON Schema (#77)
* Nest constrained primitives in JSON (#67)
* Skip unused symbols in JSON schema (#58)
* Use ``oneOf`` instead of ``anyOf`` in JSON schema (#56)
* Add ``modelType`` in JSON schema (#55)
* Remove redundant ``type`` property in JSON schema (#54)

RDF+SHACL
---------
* Update RDF gen after review of V3RC01 (#62)

0.0.4 (2022-02-17)
==================

* Approximate RDF to aas-specs (#49)
* Fix RDF schema generation (#48)
* Generte RDF and SHACL schemas (#46)
* Introduce topologically sorted symbols in the table (#45)
* Upgrade docutils to 0.18.1 (#43)
* Remove ``RefTypeAnnotation`` from the IR (#39)
* Make jsonization in C# two-pass (#37)
* Fix double curly brackets in C# verification (#36)
* Infer type of enumeration literals in invariants (#32)
* Allow enumeration literals to be arbitrary strings (#31)

0.0.3 (2022-01-22)
==================

* Add support for Python 3.10 (#27)
* Add support for Python 3.9 (#26)
* Remove ``ExpressionWithDeclarations`` from our tree (#25)
* Revert lost `--version` command flag (#23)

0.0.2 (2022-01-15)
==================

* Provide generator for JSON schema (#13)
* Improve errors on unmatched verification functions (#21)
* Note the origin of the invariants (#20)
* Rename ``implemented_for`` to ``specified_for`` (#19)
* Reverse the invariants (#18)
* Ignore primitive types for origins in hierarchy (#17)
* Fix second pass to resolve descendants correctly (#16)
* Make ``indent_but_first_line`` ignore empty lines (#15)
* Fix encoding to ``utf-8`` on file I/O (#14)
* Add ``--version`` flag (#12)

0.0.1rc1.post1 (2021-12-27)
===========================

* A post release to test the publishing pipeline.

0.0.1rc1 (2021-12-27)
=====================

* The initial release candidate.
  This is actually an alpha release!
  Since the UAG Verwaltungsschale still needs to decide on fundamentals
  of the meta-model (such as basic primitive types) yet, this release
  is only meant for first experimental usage.
