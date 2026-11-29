from typing import List, Optional, Tuple

from icontract import DBC, invariant

from aas_core_meta.marker import JSONArray, JSONObject, JSONValue, non_mutating


@invariant(lambda self: len(self) > 0, "At least one character")
class Non_empty_key(str, DBC):
    pass


@invariant(lambda self: len(self) <= 3, "At most three characters")
class Short_key(str, DBC):
    pass


class Something(DBC):
    #: Test a list of bare, fully open JSON values
    values: List[JSONValue]

    #: Test a tuple mixing a primitive with a fully open JSON value,
    #: a fully open JSON array and a JSON object
    tuple_with_json: Tuple[str, JSONValue, JSONArray, JSONObject[str]]

    #: Test an optional list of JSON objects, iterated over by
    #: an ``over_X_or_empty`` method
    optional_objects: Optional[List[JSONObject[str]]]

    #: Test an optional JSON object, returned by an ``X_or_default`` method
    optional_object: Optional[JSONObject[str]]

    #: Test a list of JSON objects with constrained keys next to
    #: :attr:`short_key_objects`, whose keys are constrained differently
    non_empty_key_objects: Optional[List[JSONObject[Non_empty_key]]]

    #: Test a list of JSON objects with constrained keys next to
    #: :attr:`non_empty_key_objects`, whose keys are constrained differently
    short_key_objects: Optional[List[JSONObject[Short_key]]]

    @non_mutating
    def optional_object_or_default(self) -> JSONObject[str]:
        """Return :attr:`optional_object` if set, or the one from the tuple."""
        if self.optional_object is not None:
            return self.optional_object

        return self.tuple_with_json[3]

    def __init__(
        self,
        values: List[JSONValue],
        tuple_with_json: Tuple[str, JSONValue, JSONArray, JSONObject[str]],
        optional_objects: Optional[List[JSONObject[str]]] = None,
        optional_object: Optional[JSONObject[str]] = None,
        non_empty_key_objects: Optional[List[JSONObject[Non_empty_key]]] = None,
        short_key_objects: Optional[List[JSONObject[Short_key]]] = None,
    ) -> None:
        self.values = values
        self.tuple_with_json = tuple_with_json
        self.optional_objects = optional_objects
        self.optional_object = optional_object
        self.non_empty_key_objects = non_empty_key_objects
        self.short_key_objects = short_key_objects


__version__ = "dummy"
__xml_namespace__ = "https://dummy.com"
