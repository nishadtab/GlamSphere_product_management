
import random


# FIXED SKIN TYPES

SKIN_TYPES = [
    "Oily",
    "Dry",
    "Combination",
    "Sensitive",
    "All Skin Types"
]


# DEFAULT CATEGORY DISCOUNTS

CATEGORY_DISCOUNTS = {
    "foundation": 5,
    "concealer": 3,
    "compact": 3,
    "lipstick": 2,
    "liner": 2,
    "mascara": 2
}


# GET DISCOUNT FOR CATEGORY

def get_discount(category):

    category_key = category.lower()

    if category_key not in CATEGORY_DISCOUNTS:

        while True:
            try:
                discount = float(
                    input(
                        f"Enter discount for new category '{category}': "
                    )
                )

                if 0 <= discount <= 100:
                    CATEGORY_DISCOUNTS[category_key] = discount
                    break

                print("Discount must be between 0 and 100.")

            except ValueError:
                print("Enter a valid discount.")

    return CATEGORY_DISCOUNTS[category_key]


# GENERATE PRODUCT

def generate_product(product_id, used_combinations,
                     brands, product_names, categories, shades):

    while True:

        brand = random.choice(brands)
        product_name = random.choice(product_names)
        category = random.choice(categories)
        shade = random.choice(shades)

        combination = (
            brand.lower(),
            product_name.lower(),
            category.lower(),
            shade.lower()
        )

        if combination not in used_combinations:
            break

    discount_percentage = get_discount(category)

    original_price = round(random.uniform(100, 3000), 2)

    selling_price = round(
        original_price -
        (original_price * discount_percentage / 100), 2
    )

    product = {
        "product_id": product_id,
        "product_name": product_name,
        "brand": brand,
        "category": category,
        "shade": shade,
        "skin_type": random.choice(SKIN_TYPES),
        "original_price": original_price,
        "discount_percentage": discount_percentage,
        "selling_price": selling_price,
        "rating": round(random.uniform(3.0, 5.0), 1),
        "stock_quantity": random.randint(0, 500)
    }

    used_combinations.add(combination)

    return product


# MANUAL PRODUCT ADDITION

def add_product(products, used_combinations):

    print("\n========== ADD NEW PRODUCT ==========\n")

    # PRODUCT NAME

    product_name = input("Enter Product Name: ").strip()

    if not product_name:
        print("\nProduct Name cannot be empty!")
        return

    # BRAND

    brand = input("Enter Brand: ").strip()

    if not brand:
        print("\nBrand cannot be empty!")
        return

    # CATEGORY

    category = input("Enter Category: ").strip().title()

    if not category:
        print("\nCategory cannot be empty!")
        return

    # SHADE

    shade = input("Enter Shade: ").strip().title()

    if not shade:
        print("\nShade cannot be empty!")
        return

    # SKIN TYPE VALIDATION

    print("\nAvailable Skin Types:", ", ".join(SKIN_TYPES))

    skin_type = input("Enter Skin Type: ").strip().title()

    if skin_type not in SKIN_TYPES:
        print("\nInvalid Skin Type!")
        print("Choose only from:", ", ".join(SKIN_TYPES))
        return

    # ORIGINAL PRICE

    try:
        original_price = float(input("Enter Original Price: "))
    except ValueError:
        print("\nInvalid Original Price!")
        return

    if original_price <= 0:
        print("\nOriginal Price must be greater than zero!")
        return

    # RATING

    try:
        rating = float(input("Enter Rating: "))
    except ValueError:
        print("\nInvalid Rating!")
        return

    if not 0 <= rating <= 5:
        print("\nRating must be between 0 and 5!")
        return

    # STOCK QUANTITY

    try:
        stock_quantity = int(input("Enter Stock Quantity: "))
    except ValueError:
        print("\nInvalid Stock Quantity!")
        return

    if stock_quantity < 0:
        print("\nStock Quantity cannot be negative!")
        return

    # DUPLICATE COMBINATION CHECK

    combination = (
        brand.lower(),
        product_name.lower(),
        category.lower(),
        shade.lower()
    )

    if combination in used_combinations:
        print("\nProduct combination already exists!")
        return

    # AUTOMATIC DISCOUNT

    discount_percentage = get_discount(category)

    # AUTOMATIC SELLING PRICE

    selling_price = round(
        original_price -
        (original_price * discount_percentage / 100), 2
    )

    # AUTOMATIC PRODUCT ID

    product_id = max(
        [p["product_id"] for p in products],
        default=0
    ) + 1

    # CREATE PRODUCT

    product = {
        "product_id": product_id,
        "product_name": product_name,
        "brand": brand,
        "category": category,
        "shade": shade,
        "skin_type": skin_type,
        "original_price": original_price,
        "discount_percentage": discount_percentage,
        "selling_price": selling_price,
        "rating": rating,
        "stock_quantity": stock_quantity
    }

    # ADD TO EXISTING PRODUCT LIST

    products.append(product)
    used_combinations.add(combination)

    # DISPLAY RESULT

    print("\nProduct added successfully!")
    print("Product ID:", product_id)
    print("Product Name:", product_name)
    print("Brand:", brand)
    print("Category:", category)
    print("Shade:", shade)
    print("Skin Type:", skin_type)
    print("Original Price:", original_price)
    print("Discount:", discount_percentage, "%")
    print("Selling Price:", selling_price)
    print("Rating:", rating)
    print("Stock Quantity:", stock_quantity)

    return
