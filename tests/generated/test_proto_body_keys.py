# HAND-WRITTEN: not modified by `uv run poe generate`. Edit directly.
"""Pins the upstream workaround that sends a body key under its proto name.

The REST layer of some services drops a camelCase body key when the URL sets a
field inside it (AGENTS.md, "Upstream workarounds"). The generator renames those
keys. This module finds every such operation the way the generator does, from
the protos, and checks the generated REST function sends the proto name. A
schema change that adds, renames or removes such an operation needs no edit here.
"""

from __future__ import annotations

import importlib
import json

import pytest
import respx
from _discovery import build_all_kwargs, generated_root

from kentik_api.core.api_config import APIConfig
from scripts.generation._shared import iter_service_dirs, parse_generated_rest_module
from scripts.generation.wrapper_generation import (
    _discover_grpc_methods,
    _normalize_path,
    _proto_body_keys,
    _rest_modules,
)

_BASE = "https://grpc.api.kentik.com"


def _renamed_operations() -> list[tuple[str, str, str, dict[str, str]]]:
    """Lists (service, REST module, function, camelCase key to proto name) for each rename."""
    found = []
    for service_dir in iter_service_dirs(generated_root()):
        _, grpc_methods = _discover_grpc_methods(service_dir)
        for rest_py in _rest_modules(service_dir):
            for op in parse_generated_rest_module(rest_py):
                method = grpc_methods.get(
                    (rest_py.stem, op.http_method, _normalize_path(op.path))
                )
                if keys := _proto_body_keys(method) if method else {}:
                    found.append((service_dir.name, rest_py.stem, op.name, keys))
    return found


CASES = _renamed_operations()


def test_the_workaround_still_applies_somewhere():
    assert CASES, "no operation needs the proto body key: remove the workaround"


@respx.mock
@pytest.mark.parametrize(
    ("service", "module", "function", "keys"),
    CASES,
    ids=[f"{c[0]}.{c[2]}" for c in CASES],
)
def test_rest_update_sends_the_key_the_server_reads(service, module, function, keys):
    route = respx.route(url__startswith=_BASE).respond(200, json={})
    rest_function = getattr(
        importlib.import_module(f"kentik_api.gen.{service}.services.{module}"),
        function,
    )

    kwargs = build_all_kwargs(rest_function)
    kwargs["api_config_override"] = APIConfig(
        auth_email="dev@example.com", auth_token="token"
    )

    rest_function(**kwargs)

    sent = json.loads(route.calls.last.request.content)
    assert not set(keys) & set(sent), "a camelCase key the server drops was sent"
    assert set(keys.values()) <= set(sent)
