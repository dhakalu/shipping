"""Quote"""

from dataclasses import dataclass
from src.domain.price import Price
from src.domain.price_adjustment import PriceAdjustment


@dataclass
class Quote:
    """Shipping quote to present to client"""

    chosen_method: str
    base_fee: Price
    sub_charges: Price
    discounts: Price
    subtotal_before_adjustments: Price
    pricing_adjustments: list[PriceAdjustment]
    final_fee: Price
    eta: str

    def __str__(self) -> str:
        """Human-readable quote representation"""
        adjustments_str = (
            "\n    ".join(
                f"- {adj.label}: ${adj.amount}" for adj in self.pricing_adjustments
            )
            if self.pricing_adjustments
            else "None"
        )
        return (
            f"Quote ({self.chosen_method})\n"
            f"  Base Fee: ${self.base_fee.value}\n"
            f"  Sub-charges: ${self.sub_charges.value}\n"
            f"  Discounts: -${self.discounts.value}\n"
            f"  Subtotal (before adjustments): ${self.subtotal_before_adjustments.value}\n"
            f"  Adjustments:\n    {adjustments_str}\n"
            f"  Final Fee: ${self.final_fee.value}\n"
            f"  ETA: {self.eta}"
        )
