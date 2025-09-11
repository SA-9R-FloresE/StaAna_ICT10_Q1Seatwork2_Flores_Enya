from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
restaurant_name = "Enhypen"
owner_name = "Hybe & Jay :("

# Integer data type
year_since = 2020

# Float data type
tax_rate = 0.08  # 8% tax

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List data type
product_names = ["Jungwon", "Sunghoon", "Sunoo"]
beverages = ["Jake", "Niki", "Heeseung"]

# Tuple data type
business_hours = ("11:00 AM", "10:00 PM")

# Dictionary data type
menu = {
    "Jungwon": 79.99,
    "Sunghoon": 150.00,
    "Sunoo": 50.00,
    "Jake": 30.00,
    "Niki": 20.00,
    "Heeseung":150.00,
    "Jay": 50.00
}

# Stock data type (list for each product)
stocks = [15, 30, 20, 50, 40, 60]  # example values


# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Jungwon']:.2f}", target="price1")
display(f"{stocks[0]} pcs", target="stock1")

display(product_names[1], target="prod2")
display(f"₱{menu['Sunghoon']:.2f}", target="price2")
display(f"{stocks[0]} pcs", target="stock2")

display(product_names[2], target="prod3")
display(f"₱{menu['Sunoo']:.2f}", target="price3")
display(f"{stocks[0]} pcs", target="stock3")

display(beverages[0], target="prod4")
display(f"₱{menu['Jake']:.2f}", target="price4")
display(f"{stocks[0]} pcs", target="stock4")

display(beverages[1], target="prod5")
display(f"₱{menu['Niki']:.2f}", target="price5")
display(f"{stocks[0]} pcs", target="stock5")

display(beverages[2], target="prod6")
display(f"₱{menu['Heeseung']:.2f}", target="price6")
display(f"{stocks[0]} pcs", target="stock6")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

# Display order type
display(f"Dine-in Available", target="orderType")