import os
import django
import sys

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'food_delivery_api.settings')
try:
    django.setup()
except Exception as e:
    print(f"Error setting up Django: {e}")
    sys.exit(1)

from django.contrib.auth.models import User
from api.models import Category, MenuItem, Order
from decimal import Decimal

def seed():
    print("====================================================")
    print("Resetting and Seeding the Database (Localized with more users)...")
    print("====================================================")

    # 1. Clear existing data
    print("Clearing database tables...")
    Order.objects.all().delete()
    MenuItem.objects.all().delete()
    Category.objects.all().delete()
    
    User.objects.filter(is_superuser=False).delete()
    User.objects.filter(username='admin').delete()

    # 2. Create Users
    print("\nCreating users...")
    admin = User.objects.create_superuser('admin', 'admin@zestybites.com', 'admin123')
    admin.first_name = "ZestyBites"
    admin.last_name = "Admin"
    admin.save()
    print("- Superuser created: admin / admin123")

    john = User.objects.create_user('john_doe', 'john@zestybites.com', 'john123')
    john.first_name = "John"
    john.last_name = "Doe"
    john.save()
    print("- Customer created: john_doe / john123")

    jane = User.objects.create_user('jane_smith', 'jane@zestybites.com', 'jane123')
    jane.first_name = "Jane"
    jane.last_name = "Smith"
    jane.save()
    print("- Customer created: jane_smith / jane123")

    # Three requested custom accounts
    c1 = User.objects.create_user('customer1', 'c1@gmail.com', 'c1')
    c1.first_name = "Aarav"
    c1.last_name = "Sharma"
    c1.save()
    print("- Customer created: customer1 / c1")

    c2 = User.objects.create_user('customer2', 'c2@gmail.com', 'c2')
    c2.first_name = "Diya"
    c2.last_name = "Patel"
    c2.save()
    print("- Customer created: customer2 / c2")

    c3 = User.objects.create_user('customer3', 'c3@gmail.com', 'c3')
    c3.first_name = "Kabir"
    c3.last_name = "Mehta"
    c3.save()
    print("- Customer created: customer3 / c3")

    courier = User.objects.create_user('courier', 'courier@zestybites.com', 'courier123')
    courier.first_name = "Ravi"
    courier.last_name = "Kumar"
    courier.save()
    print("- Courier created: courier / courier123")

    # 3. Create Categories
    print("\nCreating categories...")
    categories_data = [
        {"name": "Gourmet Burgers", "description": "Handcrafted fusion burgers with toasted brioche buns and premium fillings."},
        {"name": "Artisanal Pizzas", "description": "Authentic wood-fired stoneoven pizzas with custom toppings and rich cheese blends."},
        {"name": "Fresh Sushi & Bowls", "description": "Artfully rolled sushi, sashimi, and warm poke bowls made with fresh ingredients."},
        {"name": "Organic Bowls & Greens", "description": "Nourishing salads and quinoa power bowls loaded with organic, farm-fresh greens."},
        {"name": "Decadent Desserts", "description": "Delightful confectionery, cakes, and fusion desserts prepared fresh daily."},
        {"name": "Crafted Beverages", "description": "Slow-steeped cold brews, refreshing coolers, and specialty custom mocktails."}
    ]

    categories = {}
    for cat_info in categories_data:
        cat = Category.objects.create(name=cat_info["name"], description=cat_info["description"])
        categories[cat_info["name"]] = cat
        print(f"- Category created: {cat.name}")

    # 4. Create Menu Items
    print("\nCreating menu items with INR prices...")
    menu_items_data = [
        # Gourmet Burgers
        {
            "name": "Tandoori Paneer Burger",
            "price": Decimal("249.00"),
            "category": categories["Gourmet Burgers"],
            "description": "Succulent chargrilled paneer slab marinated in tandoori spices, topped with mint mayo, cucumber slices, and pickled onions on a brioche bun.",
            "is_available": True
        },
        {
            "name": "Masala Crispy Chicken Burger",
            "price": Decimal("279.00"),
            "category": categories["Gourmet Burgers"],
            "description": "Golden crispy fried chicken breast fillet seasoned with local ground spices, masala spreads, pepper jack, and crunchy lettuce.",
            "is_available": True
        },
        {
            "name": "Smoked Gouda Mushroom Burger",
            "price": Decimal("349.00"),
            "category": categories["Gourmet Burgers"],
            "description": "Double juicy patty burger with smoked gouda, roasted wild button mushrooms, caramelized onions, and rosemary aioli.",
            "is_available": True
        },
        # Artisanal Pizzas
        {
            "name": "Paneer Tikka Butter Masala Pizza",
            "price": Decimal("399.00"),
            "category": categories["Artisanal Pizzas"],
            "description": "Stone-baked crust topped with rich makhani sauce base, tandoori paneer tikka cubes, capsicum, red onions, and loads of premium mozzarella.",
            "is_available": True
        },
        {
            "name": "Fiery Pepperoni & Hot Honey Pizza",
            "price": Decimal("499.00"),
            "category": categories["Artisanal Pizzas"],
            "description": "Classic Italian crust loaded with beef pepperoni, jalapeño rings, mozzarella, and finished with a hot organic honey drizzle.",
            "is_available": True
        },
        {
            "name": "Chili Flake Sausage Pizza",
            "price": Decimal("429.00"),
            "category": categories["Artisanal Pizzas"],
            "description": "Wood-fired pizza topped with minced spicy chicken sausage, sweet corn, charred red bell pepper, and dried chili flakes.",
            "is_available": True
        },
        # Fresh Sushi & Bowls
        {
            "name": "Signature Rainbow Sushi Roll",
            "price": Decimal("529.00"),
            "category": categories["Fresh Sushi & Bowls"],
            "description": "Craft roll with crab meat, avocado, and cucumber, topped with fresh tuna, salmon, yellowtail, and avocado slices.",
            "is_available": True
        },
        {
            "name": "Spicy Salmon Mango Poke Bowl",
            "price": Decimal("449.00"),
            "category": categories["Fresh Sushi & Bowls"],
            "description": "Cubed fresh salmon tossed in sriracha-sesame glaze, served over sushi rice with mango cubes, edamame, and seaweed salad.",
            "is_available": True
        },
        {
            "name": "Avocado Crispy Tempura Roll",
            "price": Decimal("399.00"),
            "category": categories["Fresh Sushi & Bowls"],
            "description": "Crispy tempura fried green beans and cream cheese, topped with sliced Haas avocado and sweet unagi sauce.",
            "is_available": True
        },
        # Organic Bowls & Greens
        {
            "name": "Mediterranean Quinoa Power Bowl",
            "price": Decimal("299.00"),
            "category": categories["Organic Bowls & Greens"],
            "description": "Fluffy organic quinoa, roasted sweet potatoes, fresh kale, crispy spiced chickpeas, and cherry tomatoes with lemon-tahini dressing.",
            "is_available": True
        },
        {
            "name": "Avocado Caesar Salad",
            "price": Decimal("279.00"),
            "category": categories["Organic Bowls & Greens"],
            "description": "Crisp romaine lettuce hearts, shaved aged parmesan cheese, garlic croutons, fresh sliced avocado, and house Caesar dressing.",
            "is_available": True
        },
        {
            "name": "Roasted Goat Cheese & Fig Salad",
            "price": Decimal("329.00"),
            "category": categories["Organic Bowls & Greens"],
            "description": "A mix of field baby greens, sweet honey-steeped black mission figs, toasted walnuts, goat cheese crumble, and balsamic glaze.",
            "is_available": True
        },
        # Decadent Desserts
        {
            "name": "Saffron Chocolate Lava Cake",
            "price": Decimal("229.00"),
            "category": categories["Decadent Desserts"],
            "description": "Indulgent warm chocolate cake with a molten dark chocolate center infused with premium Kashmiri saffron, served with vanilla bean ice cream.",
            "is_available": True
        },
        {
            "name": "Gulab Jamun Cheesecake",
            "price": Decimal("199.00"),
            "category": categories["Decadent Desserts"],
            "description": "Creamy baked cheesecake with a saffron-cardamom crust, layered with actual soft gulab jamuns and pistachios.",
            "is_available": True
        },
        {
            "name": "Mascarpone Matcha Tiramisu",
            "price": Decimal("249.00"),
            "category": categories["Decadent Desserts"],
            "description": "Italian-Japanese fusion with ladyfingers soaked in sweet Uji matcha, layered with whipped mascarpone cream and green tea powder.",
            "is_available": True
        },
        # Crafted Beverages
        {
            "name": "Mango Cardamom Lassi",
            "price": Decimal("149.00"),
            "category": categories["Crafted Beverages"],
            "description": "A thick, creamy traditional yogurt shake blended with fresh Alphonso mango pulp and ground green cardamom.",
            "is_available": True
        },
        {
            "name": "Hibiscus Rose Lemonade",
            "price": Decimal("129.00"),
            "category": categories["Crafted Beverages"],
            "description": "Freshly squeezed lemon juice cold-infused with dried hibiscus petals and organic rose water extract, served over crushed ice.",
            "is_available": True
        },
        {
            "name": "18hr Cold Brew Coffee",
            "price": Decimal("159.00"),
            "category": categories["Crafted Beverages"],
            "description": "Low-acidity premium Arabica coffee beans slow-steeped in cold water for 18 hours, served chilled over large ice spheres.",
            "is_available": True
        }
    ]

    menu_items = {}
    for item_info in menu_items_data:
        item = MenuItem.objects.create(
            name=item_info["name"],
            price=item_info["price"],
            category=item_info["category"],
            description=item_info["description"],
            is_available=item_info["is_available"]
        )
        menu_items[item.name] = item
        print(f"- Menu item created: {item.name} (Rs. {item.price})")

    # 5. Create Orders
    print("\nCreating demo orders...")
    orders_data = [
        # John's orders
        {
            "customer": john,
            "customer_name": "John Doe",
            "item": menu_items["Tandoori Paneer Burger"],
            "quantity": 2,
            "status": "delivered",
            "delivery_address": "789 Park Street, Kolkata, West Bengal 700016",
            "latitude": Decimal("22.550000"),
            "longitude": Decimal("88.350000")
        },
        {
            "customer": john,
            "customer_name": "John Doe",
            "item": menu_items["Paneer Tikka Butter Masala Pizza"],
            "quantity": 1,
            "status": "pending",
            "delivery_address": "789 Park Street, Kolkata, West Bengal 700016",
            "latitude": Decimal("22.550000"),
            "longitude": Decimal("88.350000")
        },
        # Jane's orders
        {
            "customer": jane,
            "customer_name": "Jane Smith",
            "item": menu_items["Spicy Salmon Mango Poke Bowl"],
            "quantity": 1,
            "status": "preparing",
            "delivery_address": "12 Marina Drive, Mumbai, Maharashtra 400021",
            "latitude": Decimal("18.920000"),
            "longitude": Decimal("72.820000")
        },
        {
            "customer": jane,
            "customer_name": "Jane Smith",
            "item": menu_items["Gulab Jamun Cheesecake"],
            "quantity": 2,
            "status": "delivered",
            "delivery_address": "12 Marina Drive, Mumbai, Maharashtra 400021",
            "latitude": Decimal("18.920000"),
            "longitude": Decimal("72.820000")
        },
        # Customer 1 orders
        {
            "customer": c1,
            "customer_name": "Aarav Sharma",
            "item": menu_items["Masala Crispy Chicken Burger"],
            "quantity": 1,
            "status": "delivered",
            "delivery_address": "Flat 304, Rajendra Nagar, New Delhi 110060",
            "latitude": Decimal("28.638200"),
            "longitude": Decimal("77.189500")
        },
        {
            "customer": c1,
            "customer_name": "Aarav Sharma",
            "item": menu_items["Hibiscus Rose Lemonade"],
            "quantity": 2,
            "status": "pending",
            "delivery_address": "Flat 304, Rajendra Nagar, New Delhi 110060",
            "latitude": Decimal("28.638200"),
            "longitude": Decimal("77.189500")
        },
        # Customer 2 orders
        {
            "customer": c2,
            "customer_name": "Diya Patel",
            "item": menu_items["Paneer Tikka Butter Masala Pizza"],
            "quantity": 1,
            "status": "delivered",
            "delivery_address": "102, Shanti Kunj, Satellite Road, Ahmedabad 380015",
            "latitude": Decimal("23.030000"),
            "longitude": Decimal("72.580000")
        },
        # Customer 3 orders
        {
            "customer": c3,
            "customer_name": "Kabir Mehta",
            "item": menu_items["Signature Rainbow Sushi Roll"],
            "quantity": 1,
            "status": "preparing",
            "delivery_address": "A-502, Prestige Palms, Whitefield, Bangalore 560066",
            "latitude": Decimal("12.969800"),
            "longitude": Decimal("77.750000")
        },
        {
            "customer": c3,
            "customer_name": "Kabir Mehta",
            "item": menu_items["Saffron Chocolate Lava Cake"],
            "quantity": 3,
            "status": "delivered",
            "delivery_address": "A-502, Prestige Palms, Whitefield, Bangalore 560066",
            "latitude": Decimal("12.969800"),
            "longitude": Decimal("77.750000")
        }
    ]

    for ord_info in orders_data:
        order = Order.objects.create(
            customer=ord_info["customer"],
            customer_name=ord_info["customer_name"],
            item=ord_info["item"],
            quantity=ord_info["quantity"],
            status=ord_info["status"],
            delivery_address=ord_info["delivery_address"],
            latitude=ord_info["latitude"],
            longitude=ord_info["longitude"]
        )
        print(f"- Order #{order.id} placed by {order.customer_name} ({order.item.name} x{order.quantity}) - Status: {order.status}")

    print("====================================================")
    print("Database seeding completed successfully!")
    print("====================================================")

if __name__ == "__main__":
    seed()
