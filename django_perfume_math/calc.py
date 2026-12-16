"""Pure deterministic mass-based perfumery formulation calculations for Django."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence

DISCLAIMER = (
    "Formulation arithmetic tool for educational and bench planning use only — "
    "verify safety, allergen, and regulatory compliance against official IFRA "
    "Standards and supplier SDS/IFRA certificates."
)


def _finite(val: float, label: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        raise ValueError(f"Enter a valid finite number for {label}.")
    return float(val)


def calculate_dilution(mass: float, source_percent: float, target_percent: float, mode: str = "final") -> Dict[str, Any]:
    if mode not in ("final", "source"):
        raise ValueError("Mode must be 'final' or 'source'.")
    m = _finite(mass, "mass")
    src = _finite(source_percent, "source_percent")
    tgt = _finite(target_percent, "target_percent")
    if m <= 0:
        raise ValueError("Mass must be greater than zero.")
    if src <= 0 or src > 100 or tgt <= 0 or tgt > 100:
        raise ValueError("Percentages must be greater than 0 and no more than 100%.")
    if tgt > src:
        raise ValueError("Target strength cannot exceed source strength by adding diluent.")
    source_mass = m * tgt / src if mode == "final" else m
    final_mass = m if mode == "final" else m * src / tgt
    return {
        "mode": mode,
        "source_percent": src,
        "target_percent": tgt,
        "source_mass": source_mass,
        "diluent_mass": final_mass - source_mass,
        "final_mass": final_mass,
        "active_mass": source_mass * src / 100.0,
        "disclaimer": DISCLAIMER,
    }


def calculate_batch(finished_mass: float, concentrate_percent: float, loss_percent: float, fill_mass: float) -> Dict[str, Any]:
    fin = _finite(finished_mass, "finished_mass")
    conc = _finite(concentrate_percent, "concentrate_percent")
    loss = _finite(loss_percent, "loss_percent")
    fill = _finite(fill_mass, "fill_mass")
    if fin <= 0 or fill <= 0:
        raise ValueError("Finished mass and fill mass must be greater than zero.")
    if conc < 0 or conc > 100:
        raise ValueError("Concentrate percentage must be between 0 and 100%.")
    if loss < 0 or loss >= 100:
        raise ValueError("Transfer loss must be between 0% and below 100%.")
    initial_mass = fin / (1.0 - loss / 100.0)
    concentrate_mass = initial_mass * conc / 100.0
    bottles = math.floor((fin + 2.220446049250313e-15 * fin) / fill)
    return {
        "initial_mass": initial_mass,
        "concentrate_mass": concentrate_mass,
        "diluent_mass": initial_mass - concentrate_mass,
        "loss_mass": initial_mass - fin,
        "finished_mass": fin,
        "bottles": bottles,
        "remainder_mass": max(0.0, fin - bottles * fill),
        "disclaimer": DISCLAIMER,
    }


def check_constituent_limit(
    sources: Sequence[Dict[str, float]],
    fragrance_percent: float,
    user_limit_percent: float,
) -> Dict[str, Any]:
    frag = _finite(fragrance_percent, "fragrance_percent")
    lim = _finite(user_limit_percent, "user_limit_percent")
    if frag <= 0 or frag > 100:
        raise ValueError("Fragrance percentage must be > 0 and <= 100%.")
    if lim < 0 or lim > 100:
        raise ValueError("Caller-supplied limit must be between 0 and 100%.")
    if not sources:
        raise ValueError("Provide at least one constituent source.")
    total_share = 0.0
    in_conc = 0.0
    for s in sources:
        f_pct = _finite(s["formula_percent"], "formula_percent")
        s_pct = _finite(s.get("stock_percent", 100.0), "stock_percent")
        c_pct = _finite(s.get("constituent_percent", 100.0), "constituent_percent")
        if not (0 <= f_pct <= 100 and 0 <= s_pct <= 100 and 0 <= c_pct <= 100):
            raise ValueError("Source percentages must be between 0 and 100%.")
        total_share += f_pct
        in_conc += f_pct * (s_pct / 100.0) * (c_pct / 100.0)
    if total_share > 100.0 + 1e-8:
        raise ValueError("Source formula shares cannot exceed 100%.")
    in_fin = in_conc * (frag / 100.0)
    tol = 2.220446049250313e-15 * max(abs(in_fin), abs(lim), 1.0)
    return {
        "in_concentrate": in_conc,
        "in_finished": in_fin,
        "user_limit_percent": lim,
        "within_user_limit": in_fin <= lim + tol,
        "usage_percent": (in_fin / lim * 100.0) if lim > 0 else None,
        "max_fragrance_percent": min(100.0, lim / in_conc * 100.0) if in_conc > 0 else None,
        "disclaimer": DISCLAIMER,
    }


def calculate_cost(
    material_cost: float,
    package_cost: float,
    labor_hours: float,
    hourly_rate: float,
    overhead: float,
    bottles: int,
    pricing_percent: float,
    mode: str = "margin",
) -> Dict[str, Any]:
    if mode not in ("margin", "markup"):
        raise ValueError("Mode must be 'margin' or 'markup'.")
    if isinstance(bottles, bool) or not isinstance(bottles, int) or bottles <= 0:
        raise ValueError("Bottles must be a positive integer.")
    mat = _finite(material_cost, "material_cost")
    pkg = _finite(package_cost, "package_cost")
    hrs = _finite(labor_hours, "labor_hours")
    rate = _finite(hourly_rate, "hourly_rate")
    ovh = _finite(overhead, "overhead")
    pct = _finite(pricing_percent, "pricing_percent")
    if any(x < 0 for x in (mat, pkg, hrs, rate, ovh, pct)):
        raise ValueError("Cost inputs cannot be negative.")
    if mode == "margin" and pct >= 100.0:
        raise ValueError("Margin must be below 100%.")
    batch_cost = mat + pkg * bottles + hrs * rate + ovh
    unit_cost = batch_cost / bottles
    price = unit_cost / (1.0 - pct / 100.0) if mode == "margin" else unit_cost * (1.0 + pct / 100.0)
    profit = price - unit_cost
    return {
        "batch_cost": batch_cost,
        "unit_cost": unit_cost,
        "price": price,
        "profit": profit,
        "margin": (profit / price * 100.0) if price > 0 else 0.0,
        "markup": (profit / unit_cost * 100.0) if unit_cost > 0 else 0.0,
        "disclaimer": DISCLAIMER,
    }
