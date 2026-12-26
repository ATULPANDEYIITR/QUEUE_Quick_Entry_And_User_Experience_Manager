"""multi_counter_routing module for QUEUE_Quick_Entry_And_User_Experience_Manager.

Project purpose: Lets small public-facing facilities issue digital queue tokens, communicate waiting estimates and support visitors who cannot use smartphone-based check-in.

This module is an extension point for the domain capability represented by
its filename. Keep business rules here and expose stable functions to the
service layer. Validate inputs at module boundaries.
"""
from __future__ import annotations

def validate_payload(payload: dict) -> dict:
    """Return a defensive copy of a non-empty mapping."""
    if not isinstance(payload, dict) or not payload:
        raise ValueError("payload must be a non-empty dictionary")
    return dict(payload)

def health_check() -> dict:
    """Return a minimal status response."""
    return {"module": "multi_counter_routing", "status": "ok"}
