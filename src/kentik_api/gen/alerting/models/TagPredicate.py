# AUTO-GENERATED: openapi-python-generator, model generation
# Rebuilt on every `uv run poe generate`. Do not edit by hand.

from typing import Optional

from pydantic import BaseModel, Field

from .StringPredicate import StringPredicate


class TagPredicate(BaseModel):
    """
    Matches map<string, string> entries such as device.tags.

    key and value are evaluated against the same entry: the predicate matches when
    some entry satisfies both. Unset key or value is unconstrained.
    not = true matches when no entry satisfies the predicate.
    """

    model_config = {"populate_by_name": True, "validate_assignment": True}

    not_: Optional[bool] = Field(
        validation_alias="not", serialization_alias="not", default=None
    )

    key: Optional[StringPredicate] = Field(validation_alias="key", default=None)

    value: Optional[StringPredicate] = Field(validation_alias="value", default=None)
