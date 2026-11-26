# AUTO-GENERATED: openapi-python-generator, model generation
# Rebuilt on every `uv run poe generate`. Do not edit by hand.

from typing import List, Optional

from pydantic import BaseModel, Field

from .NetworkBoundary import NetworkBoundary


class NetworkBoundaryPredicateNetworkBoundaryList(BaseModel):
    """
    NetworkBoundaryPredicateNetworkBoundaryList model
    """

    model_config = {"populate_by_name": True, "validate_assignment": True}

    values: Optional[List[Optional[NetworkBoundary]]] = Field(
        validation_alias="values", default=None
    )
