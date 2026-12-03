"""Plotting helpers (non-core). ROC curves for monitor / detector evaluation."""

from __future__ import annotations

from collections.abc import Mapping

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

# Fixed categorical order (light surface). Assigned by position, never cycled.
SERIES_COLORS = (
    "#257de0",  # blue
    "#f47230",  # orange
    "#00b894",  # aqua
    "#f2a600",  # yellow
    "#ee7fac",  # magenta
    "#008a17",  # green
)
TEXT_PRIMARY = "#191919"
TEXT_SECONDARY = "#666666"
GRID = "#e6e6e6"


def tpr_at_fpr(fpr: np.ndarray, tpr: np.ndarray, budget: float) -> float:
    """Best TPR achievable by a deterministic threshold with FPR <= budget.

    Conservative: picks an existing ROC vertex, no interpolation between them
    (interpolating assumes a randomized threshold).
    """
    fpr = np.asarray(fpr, dtype=float)
    tpr = np.asarray(tpr, dtype=float)
    ok = fpr <= budget
    return float(tpr[ok].max()) if ok.any() else 0.0


def plot_roc(
    curves: Mapping[str, tuple[np.ndarray, np.ndarray]],
    *,
    audit_budget: float | None = None,
    log_fpr: bool = False,
    title: str | None = None,
    ax: Axes | None = None,
) -> Axes:
    """Plot one or more ROC curves.

    Args:
        curves: name -> (fpr, tpr), as returned by e.g. sklearn.metrics.roc_curve.
            Insertion order fixes the color, so keep it stable across figures.
        audit_budget: if given, draws the FPR = budget operating line and marks
            each curve's TPR there (see ``tpr_at_fpr``).
        log_fpr: log-scale FPR axis; use for small audit budgets (<~5%).
        title: axes title. Defaults to the single curve's name if only one.
        ax: axes to draw on; a new figure is created if None.

    Returns:
        The axes, for further styling or ``fig.savefig``.
    """
    if not curves:
        raise ValueError("curves is empty")
    if len(curves) > len(SERIES_COLORS):
        raise ValueError(
            f"{len(curves)} curves > {len(SERIES_COLORS)} colors; "
            "split into small multiples instead"
        )
    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))

    lo = 1e-4 if log_fpr else 0.0

    # Chance line (TPR = FPR); drawn as a dense curve so it stays correct on log x.
    chance = np.logspace(-4, 0, 200) if log_fpr else np.array([0.0, 1.0])
    ax.plot(chance, chance, color=TEXT_SECONDARY, lw=1, ls="--", label="chance")

    for color, (name, (fpr, tpr)) in zip(SERIES_COLORS, curves.items()):
        fpr = np.asarray(fpr, dtype=float)
        tpr = np.asarray(tpr, dtype=float)
        if fpr.shape != tpr.shape:
            raise ValueError(f"{name}: fpr {fpr.shape} != tpr {tpr.shape}")
        if log_fpr:
            fpr = np.clip(fpr, lo, 1.0)
        ax.plot(fpr, tpr, color=color, lw=2, drawstyle="steps-post", label=name)

        if audit_budget is not None:
            pd = tpr_at_fpr(fpr, tpr, audit_budget)
            ax.plot(
                audit_budget, pd, "o", ms=8, color=color,
                markeredgecolor="white", markeredgewidth=2, zorder=3,
            )
            ax.annotate(
                f"TPR {pd:.2f}", (audit_budget, pd), xytext=(6, -12),
                textcoords="offset points", fontsize=9, color=TEXT_PRIMARY,
            )

    if audit_budget is not None:
        ax.axvline(audit_budget, color=TEXT_SECONDARY, lw=1, ls=":")
        ax.annotate(
            f"audit budget FPR = {audit_budget:g}", (audit_budget, 1.01),
            xytext=(0, 4), textcoords="offset points", fontsize=9,
            color=TEXT_SECONDARY, ha="center", va="bottom",
        )

    if log_fpr:
        ax.set_xscale("log")
    ax.set_xlim(lo, 1.0)
    ax.set_ylim(0.0, 1.01)
    ax.set_xlabel("False positive rate (FPR)", color=TEXT_PRIMARY)
    ax.set_ylabel("True positive rate (TPR / Pd)", color=TEXT_PRIMARY)
    if title is None and len(curves) == 1:
        title = next(iter(curves))
    if title:
        ax.set_title(title, color=TEXT_PRIMARY, loc="left", pad=18)

    ax.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(TEXT_SECONDARY)
    ax.tick_params(colors=TEXT_SECONDARY)
    if len(curves) >= 2:
        ax.legend(frameon=False, loc="lower right", labelcolor=TEXT_PRIMARY)
    return ax
