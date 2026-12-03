# SPDX-FileCopyrightText: 2023 aas-core-codegen AUTHORS
#
# SPDX-License-Identifier: MIT

"""Generate code for basic XMLization helper and malformed-input tests."""

import io
from typing import List

from icontract import ensure

from aas_core_codegen.common import Stripped
from aas_core_codegen.typescript import common as typescript_common
from aas_core_codegen.typescript.common import (
    INDENT as I,
    INDENT2 as II,
    INDENT3 as III,
)


# fmt: off
@ensure(
    lambda result: result.endswith('\n'),
    "Trailing newline mandatory for valid end-of-files"
)
# fmt: on
def generate() -> str:
    """Generate code for basic XMLization helper and malformed-input tests."""
    blocks: List[Stripped] = [
        Stripped(
            """\
/**
 * Test basic XMLization helper classes and malformed XML inputs.
 */"""
        ),
        typescript_common.WARNING,
        Stripped(
            """\
import * as OurXmlCommon from "../src/xmlcommon";
import * as OurXmlization from "../src/xmlization";"""
        ),
        Stripped(
            f"""\
test("xmlization path renders as a relative XPath", () => {{
{I}const path = new OurXmlization.Path();

{I}path.prepend(new OurXmlization.IndexSegment(3));
{I}path.prepend(new OurXmlization.ElementSegment("something"));

{I}expect(path.toString()).toStrictEqual("something/*[4]");
}});

test("xmlization key segment renders as a predicate on the name", () => {{
{I}const path = new OurXmlization.Path();

{I}path.prepend(new OurXmlization.ElementSegment("value"));
{I}path.prepend(new OurXmlization.KeySegment("a \\"tricky\\" <key>"));
{I}path.prepend(new OurXmlization.ElementSegment("struct"));

{I}expect(path.toString()).toStrictEqual(
{II}"struct/member[name=\\"a &quot;tricky&quot; &lt;key&gt;\\"]/value"
{I});
}});"""
        ),
        Stripped(
            f"""\
test("xmlization errors default to empty path", () => {{
{I}const deserializationError = new OurXmlization.DeserializationError("broken XML");
{I}expect(deserializationError.message).toStrictEqual("broken XML");
{I}expect(deserializationError.path.toString()).toStrictEqual("");

{I}const serializationError = new OurXmlization.SerializationError("broken object graph");
{I}expect(serializationError.message).toStrictEqual("broken object graph");
{I}expect(serializationError.path).toStrictEqual("");
}});

test("xmlization serialization path renders as an access expression", () => {{
{I}const error = new OurXmlization.SerializationError("broken object graph");

{I}error.prependKey("a b");
{I}error.prependIndex(3);
{I}error.prependProperty("something");

{I}expect(error.path).toStrictEqual('.something[3]["a b"]');
}});"""
        ),
        Stripped(
            f"""\
test("xmlization fails on malformed XML", () => {{
{I}const malformedXml = "<something><notClosed>";
{I}const instanceOrError = OurXmlization.fromXmlString(malformedXml);
{I}expect(instanceOrError.error).not.toBeNull();
}});"""
        ),
        Stripped(
            f"""\
test("xmlization fails on empty XML", () => {{
{I}const instanceOrError = OurXmlization.fromXmlString("");
{I}expect(instanceOrError.error).not.toBeNull();
}});"""
        ),
        Stripped(
            f"""\
test("xmlization fails on non-XML text", () => {{
{I}const instanceOrError = OurXmlization.fromXmlString("Definitely not XML");
{I}expect(instanceOrError.error).not.toBeNull();
}});"""
        ),
        Stripped(
            f"""\
test.each([
{I}["XML whitespace and a comment", " \\t\\r\\n<!-- comment -->\\n", null],
{I}["unexpected text", "extra", "text"],
{I}["a non-breaking space", "&#xA0;", "text"],
{I}["XML whitespace in CDATA", "<![CDATA[ ]]>", null],
{I}["unexpected text in CDATA", "<![CDATA[extra]]>", "cdata"],
])("xmlization handles %s before a closing tag", (_description, content, kind) => {{
{I}const xml = `<root xmlns="${{OurXmlCommon.NAMESPACE}}">${{content}}</root>`;
{I}const tokens = OurXmlCommon.tokenizeXml(xml).mustValue();
{I}const cursor = new OurXmlCommon.XmlCursor(tokens);
{I}OurXmlCommon.readRequiredRootOpenTag(cursor).mustValue();

{I}const error = OurXmlCommon.consumeCloseTag(cursor, "root");
{I}expect(error?.message ?? null).toBe(
{II}kind === null
{III}? null
{III}: `Expected a closing element 'root', but got token kind: ${{kind}}`
{I});
}});"""
        ),
    ]

    blocks.append(typescript_common.WARNING)

    writer = io.StringIO()
    for i, block in enumerate(blocks):
        if i > 0:
            writer.write("\n\n")

        writer.write(block)

    writer.write("\n")

    return writer.getvalue()


assert generate.__doc__ is not None
assert generate.__doc__.strip().startswith(__doc__.strip())
