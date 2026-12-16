"""Django field validators for mass-based perfumery formulation models and forms."""

from __future__ import annotations

import re
from django.core.exceptions import ValidationError

CAS_RE = re.compile(r"^\d{2,7}-\d{2}-\d$")


def validate_positive_mass(value: float) -> None:
    if value is None or value <= 0:
        raise ValidationError("Mass must be greater than zero.")


def validate_stock_strength(value: float) -> None:
    if value is None or value <= 0 or value > 100:
        raise ValidationError("Stock strength must be greater than 0% and at most 100%.")


def validate_transfer_loss(value: float) -> None:
    if value is None or value < 0 or value >= 100:
        raise ValidationError("Transfer loss must be at least 0% and strictly below 100%.")


def validate_cas_number(value: str) -> None:
    """Validate CAS Registry Number format and standard check digit."""
    if not isinstance(value, str) or not CAS_RE.match(value.strip()):
        raise ValidationError("Enter a valid CAS Registry Number (e.g. 78-70-6).")
    digits = value.strip().replace("-", "")
    check = int(digits[-1])
    body = digits[:-1]
    total = sum(int(ch) * (idx + 1) for idx, ch in enumerate(reversed(body)))
    if total % 10 != check:
        raise ValidationError("CAS Registry Number check digit is invalid.")
