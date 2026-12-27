
from product_generator import generate_product, add_product
from data_utils import display_data, display_summary


products = []
used_combinations = set()


# PRODUCT INPUT LISTS

brands = [
    "Maybelline", "Lakme", "MAC",
    "Swiss Beauty", "Colorbar", "Insight"
]

product_names = [
    "Fit Me Foundation",
    "Matte Lipstick",
    "HD Concealer",
    "Oil Control Compact",
    "Volume Mascara"
]

categories = [
    "Foundation", "Lipstick", "Concealer",
    "Compact", "Mascara"
]

shades = [
    "Ivory", "Beige", "Honey", "Cashew",
    "Red", "Pink", "Coral", "Brown", "Black"
]


# GENERATE 500 UNIQUE PRODUCTS

print("\nGenerating 500 Products...\n")

for product_id in range(1, 501):

    product = generate_product(
        product_id,
        used_combinations,
        brands,
        product_names,
        categories,
        shades
    )

    products.append(product)


print("\n500 Products Generated Successfully!")


# DISPLAY INITIAL DATA

df = display_data(products)
display_summary(df)


# ADD NEW PRODUCTS

while True:

    choice = input(
        "\nDo you want to add a new product? (yes/no): "
    ).strip().lower()

    if choice == "yes":

        result = add_product(products, used_combinations)

        if result:

            print("\n========== UPDATED PRODUCT DATA ==========")

            df = display_data(products)

            display_summary(df)

    elif choice == "no":

        print("\nThank you for using GlamSphere!")
        break

    else:

        print("\nInvalid choice! Enter yes or no.")
