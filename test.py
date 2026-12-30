"""Small Python example for practicing readable, testable code."""

def calculate_total(price, quantity):
    """Return the total cost for a given price and quantity."""
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must not be negative.")
    return price * quantity


def main():
    """Run a simple example."""
    total = calculate_total(25, 3)
    print(f"Total: {total}")


if __name__ == "__main__":
    main()
