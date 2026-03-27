# Inheritance Program Catalog Example
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_for(self, quantity):
        return self.price * quantity
    
class BulkProduct(Product):
    def __init__(self, name, price, discount_threshold, discount_rate):
        super().__init__(name, price)
        self.discount_threshold = discount_threshold
        self.discount_rate = discount_rate

    def price_for(self, quantity):
        if quantity >= self.discount_threshold:
            return self.price * quantity * (1 - self.discount_rate)
        else:
            return super().price_for(quantity)
        
class BuyXGetYProduct(Product):
    def __init__(self, name, price, x, y):
        super().__init__(name, price)
        self.x = x
        self.y = y

    def price_for(self, quantity):
        free_items = (quantity // (self.x + self.y)) * self.y
        paid_items = quantity - free_items
        return self.price * paid_items
    
def main():
    catalog = {
        1: Product("Birra", 0.5),
        2: BulkProduct("Lomito", 1.5, 3, 0.1),
        3: BuyXGetYProduct("Tacos", 0.2, 2, 1)
    }
    
    cart = []
    
    while True:
        user_input = input("Choose an item (1= Birra, 2= Lomito, 3= Tacos," 
                           "add to the cart, or type 'done' to finish: ")
        
        if user_input.lower() == 'done':
            break
        
        product = None

        try:
            item_id = int(user_input)
            if item_id in catalog:
                product = catalog[item_id]
        except ValueError:
            for item in catalog.values():
                if item.name.lower() == user_input.lower():
                    product = item
                    break
        
        if not product:
            print("Item not in the catalog. Please try again.")
            continue
        
        quantity = int(input("Enter quantity: "))
        cart.append((product, quantity))
        print (f"Added {quantity} of {product.name} to the cart.")
    
    print("\nReceipt:")
    subtotal = 0
    for product, quantity in cart:
        line_total = product.price_for(quantity)
        subtotal += line_total
        print(f"{product.name}: ")
        print(f"Unit Price ${product.price:.2f}")
        print(f"Quantity: {quantity}")
        print(f"Line Total: ${line_total:.2f}")
    
    tax = subtotal * 0.10
    grand_total = subtotal + tax
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Grand Total: ${grand_total:.2f}")

main()
