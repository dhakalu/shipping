# Shipping Label Generation System

A production-grade shipping label and quote generation system that leverages the **Strategy pattern** to support multiple carrier options with flexible pricing models.

## Overview

This project demonstrates a clean, extensible architecture for computing shipping quotes based on different carrier strategies. Each strategy encapsulates its own pricing logic, business rules, and constraints, allowing new carriers to be added without modifying existing code.

### Key Features

- **Strategy Pattern Implementation**: Multiple carrier strategies (Express, Eco, Flat Rate, Weight-Based) with a unified interface
- **Domain-Driven Design**: Type-safe value objects for Price, Percentage, and Order with clear business constraints
- **Flexible Pricing**: Support for surcharges, discounts, adjustments, and destination-based multipliers
- **Production-Ready**: Comprehensive domain model, type hints, and clear separation of concerns

## Architecture

### Directory Structure

```
src/
├── domain/              # Domain models and value objects
│   ├── order.py         # Order entity with metadata
│   ├── quote.py         # Quote/result domain object
│   ├── price.py         # Price and Percentage value objects
│   ├── price_adjustment.py  # Pricing adjustments and metadata
│   ├── customer_tier.py # Customer tier enum
│   ├── destination_zone.py  # Geographic zone enum
│   └── items_category.py    # Item category enum
├── strategies/          # Shipping strategy implementations
│   ├── base.py         # ShippingStrategy protocol
│   ├── express_carrier.py   # Express carrier with hazmat/fragile support
│   ├── eco_carrier.py       # Eco carrier with distance limits
│   ├── flat_rate.py         # Flat rate regardless of order
│   └── weighted.py          # Weight-based pricing
├── service.py          # QuoteService (context for strategies)
└── __init__.py

main.py                # Entry point with example usage
```

### Design Patterns

#### Strategy Pattern
Each shipping option is implemented as a standalone strategy class implementing the `ShippingStrategy` protocol:

```python
class ShippingStrategy(Protocol):
    def get_quote(self, order: Order) -> Quote | None:
        """Returns a quote for the given order, or None if not deliverable"""
```

Concrete strategies:
- **ExpressCarrierStrategy**: Fast shipping with surcharges for fragile items and remote destinations
- **EcoCarrierStrategy**: Eco-friendly option with distance limits and green discounts
- **FlatRateStrategy**: Simple flat rate regardless of order properties
- **WeightBasedStrategy**: Pricing scaled by weight with optional weight caps

#### Domain-Driven Design
Value objects enforce business invariants:
- `Price`: Represents monetary amounts using Decimal for precision
- `Percentage`: Constrained to 0–1 range, prevents invalid percentage values
- `Order`: Immutable dataclass with type-safe categorical metadata
- `Quote`: Complete pricing breakdown including adjustments

## Usage

### Basic Example

```python
from src.domain import Order, Category, CustomerTier, DestinationZone, Price, Percentage
from src.strategies import ExpressCarrierStrategy
from src.service import QuoteService

# Define a strategy with parameters
strategy = ExpressCarrierStrategy(
    base_fee=Price(10.00),
    fragile_sub_charge=Price(4.00),
    remote_multiplier=Percentage(0.35),
    supports_hazardous=True,
)

# Create a service with the strategy
service = QuoteService(strategy)

# Get a quote for an order
order = Order(
    weight=Decimal("1.0"),
    distance=2000.0,
    tags=[Category.HAZARDOUS, Category.FRAGILE],
    subtotal=Price(10.0),
    customer_tier=CustomerTier.STANDARD,
    destination_zone=DestinationZone.REMOTE,
)

quote = service.get_quote(order)
if quote:
    print(f"Final fee: {quote.final_fee.value}")
else:
    print("Order not deliverable")
```

### Running the Example

```bash
uv run python main.py
```

## Value Objects

### Price
```python
Price(10.50)  # Accepts float or Decimal
price.add(another_price)
price.subtract(another_price)
price.get_discount_and_price_with_discount(percentage)
price.get_surcharge_and_price_with_surcharge(percentage)
```

### Percentage
```python
Percentage(0.10)  # 10% (0.0–1.0 range)
# Raises ValueError if < 0 or > 1
```

### Order
```python
Order(
    weight=Decimal("5.0"),           # kg
    distance=150.0,                  # km
    tags=[Category.FRAGILE],         # List of categories
    subtotal=Price(25.0),            # Item subtotal
    customer_tier=CustomerTier.GOLD, # Tier enum
    destination_zone=DestinationZone.REMOTE
)
```

### Quote
Complete pricing breakdown with all adjustments:
- `base_fee`: Strategy's starting price
- `sub_charges`: Additional fees (e.g., fragile, hazmat)
- `discounts`: Percentage-based reductions
- `subtotal_before_adjustments`: Sum before surcharges/adjustments
- `pricing_adjustments`: List of all adjustments with metadata
- `final_fee`: Total charge
- `eta`: Estimated time to arrival

## Strategy Selection & Extension

To add a new strategy:

1. Create a class implementing the `ShippingStrategy` protocol:
   ```python
   class MyStrategy:
       def __init__(self, ...):
           # Store configuration
           pass

       def get_quote(self, order: Order) -> Quote | None:
           # Compute and return Quote or None
           pass
   ```

2. Use it with the service:
   ```python
   service = QuoteService(MyStrategy(...))
   quote = service.get_quote(order)
   ```

3. Or add to a strategy registry for dynamic selection:
   ```python
   strategies = {
       "my_carrier": MyStrategy(...),
       "express": ExpressCarrierStrategy(...),
   }
   service = QuoteService(strategies[carrier_name])
   ```

## Type Safety & Constraints

- **Decimal arithmetic**: All monetary values use `Decimal` to avoid floating-point rounding errors
- **Enum-based categories**: Order tags and zones are strongly-typed enums, preventing invalid values
- **Percentage bounds**: `Percentage` class validates that values are between 0 and 1
- **Protocol-based dispatch**: Strategies implement a protocol for safe duck-typing

## Best Practices Demonstrated

1. **Separation of Concerns**: Domain logic, strategies, and service are isolated
2. **Immutable Value Objects**: Order and Quote use dataclasses with read-only semantics
3. **Type Hints**: Full type annotations for IDE support and static analysis
4. **Business Rules in Code**: Constraints (e.g., max distance, weight caps) are explicit
5. **Protocol over ABC**: Using `typing.Protocol` for structural subtyping
6. **Direct Module Imports**: Avoiding circular dependencies with explicit imports

## Testing & Validation

The codebase uses `pytest` and mirrors the `src/` layout inside `tests/` for easy navigation:

```text
tests/
├── domain/
│   ├── order_test.py
│   ├── price_test.py
│   ├── price_adjustment_test.py
│   └── quote_test.py
├── strategies/
│   ├── base_test.py
│   ├── eco_carrier_test.py
│   ├── express_carrier_test.py
│   ├── flat_rate_test.py
│   └── weighted_test.py
└── service_test.py
```

Run the full suite with:

```bash
uv run pytest
```

The tests cover the key strategy behaviors, domain value objects, and service delegation.

## Python Version & Dependencies

- **Python**: 3.14+
- **Dependencies**: None (standard library only)
- **Dev Tools**: `ruff` (format/lint), `uv` (package manager)

## Contributing

When extending this system:
1. Ensure new strategies implement the `ShippingStrategy` protocol
2. Add type hints to all public methods
3. Keep value object invariants strong
4. Update Quote fields consistently (base_fee, sub_charges, discounts, subtotal_before_adjustments, final_fee)
5. Add test cases for edge cases (max distance, weight caps, hazmat, discounts)

## License

This is a learning/demonstration project. Use as reference for production implementations.
