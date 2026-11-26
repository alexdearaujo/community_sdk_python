# AUTO-GENERATED: openapi-python-generator, model generation
# Rebuilt on every `uv run poe generate`. Do not edit by hand.

from typing import List, Optional

from pydantic import BaseModel, Field

from .ConnectivityType import ConnectivityType


class ConnectivityTypePredicateConnectivityTypeList(BaseModel):
    """
    ConnectivityTypePredicateConnectivityTypeList model
    """

    model_config = {"populate_by_name": True, "validate_assignment": True}

    values: Optional[List[Optional[ConnectivityType]]] = Field(
        validation_alias="values", default=None
    )
