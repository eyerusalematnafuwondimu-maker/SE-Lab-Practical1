// Small JavaScript example for ESLint practice.
function calculateTotal(price, quantity) {
  if (price < 0 || quantity < 0) {
    throw new Error("Price and quantity must not be negative.");
  }

  return price * quantity;
}

const total = calculateTotal(25, 3);
console.log(`Total: ${total}`);
