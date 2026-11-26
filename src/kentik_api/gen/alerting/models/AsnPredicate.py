# AUTO-GENERATED: openapi-python-generator, model generation
# Rebuilt on every `uv run poe generate`. Do not edit by hand.

from typing import Optional

from pydantic import BaseModel, Field

from .AsnPredicateAsnList import AsnPredicateAsnList


class AsnPredicate(BaseModel):
    """
    Matches address.asn of the scoped entity.

    Future: as_path_contains could match bgp.as_path.asns on NetworkEntity scopes
    (source, destination, adjacent)
    """

    model_config = {"populate_by_name": True, "validate_assignment": True}

    not_: Optional[bool] = Field(
        validation_alias="not", serialization_alias="not", default=None
    )

    equals: Optional[int] = Field(validation_alias="equals", default=None)

    in_: Optional[AsnPredicateAsnList] = Field(
        validation_alias="in", serialization_alias="in", default=None
    )
