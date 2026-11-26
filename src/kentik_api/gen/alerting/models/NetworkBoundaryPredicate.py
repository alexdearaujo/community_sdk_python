# AUTO-GENERATED: openapi-python-generator, model generation
# Rebuilt on every `uv run poe generate`. Do not edit by hand.

from typing import Optional

from pydantic import BaseModel, Field

from .NetworkBoundary import NetworkBoundary
from .NetworkBoundaryPredicateNetworkBoundaryList import (
    NetworkBoundaryPredicateNetworkBoundaryList,
)


class NetworkBoundaryPredicate(BaseModel):
    """
    Matches an interface network boundary (interface.network_boundary).
    NETWORK_BOUNDARY_UNSPECIFIED is not allowed in equals or in.
    """

    model_config = {"populate_by_name": True, "validate_assignment": True}

    not_: Optional[bool] = Field(
        validation_alias="not", serialization_alias="not", default=None
    )

    equals: Optional[NetworkBoundary] = Field(validation_alias="equals", default=None)

    in_: Optional[NetworkBoundaryPredicateNetworkBoundaryList] = Field(
        validation_alias="in", serialization_alias="in", default=None
    )
