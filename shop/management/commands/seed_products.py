from django.core.management.base import BaseCommand
from shop.models import Product

# (model, colorway, price, stock, release_year, description)
DATA = [
    # ---- Kobe 4 ----
    ("Kobe 4", "Del Sol", 190, 25, 2022, "Protro retro in the iconic yellow-and-purple Lakers-inspired colors."),
    ("Kobe 4", "Gift of Mamba", 200, 12, 2021, "Black and red Protro celebrating Kobe's legacy."),
    ("Kobe 4", "Carpe Diem", 180, 18, 2023, "Low-top Protro with a bold, clean colorway."),
    ("Kobe 4", "Black Mamba", 190, 30, 2023, "Stealthy all-black low-top built for quickness."),
    ("Kobe 4", "Philly", 220, 9, 2024, "A tribute to Kobe's hometown, Philadelphia."),
    # ---- Kobe 5 ----
    ("Kobe 5", "Bruce Lee", 190, 20, 2020, "The famous yellow-and-black Bruce Lee tribute."),
    ("Kobe 5", "Chaos", 190, 14, 2020, "Joker-inspired green and purple with a chaotic twist."),
    ("Kobe 5", "Alternate Bruce Lee", 200, 10, 2021, "Black-and-yellow alternate of the Bruce Lee pair."),
    ("Kobe 5", "Lakers", 180, 22, 2021, "Classic purple-and-gold Lakers home look."),
    ("Kobe 5", "Think Pink", 210, 8, 2021, "Pink colorway supporting breast cancer awareness."),
    # ---- Kobe 6 ----
    ("Kobe 6", "Grinch", 190, 28, 2020, "Fan-favorite neon green Grinch colorway."),
    ("Kobe 6", "Reverse Grinch", 190, 17, 2021, "A flipped, Christmas-inspired take on the Grinch."),
    ("Kobe 6", "Mambacita Sweet 16", 200, 11, 2022, "Tribute to Gianna Bryant's 16th birthday."),
    ("Kobe 6", "Del Sol", 180, 24, 2022, "Bright yellow with purple accents."),
    ("Kobe 6", "Italian Camo", 210, 6, 2023, "Camo-patterned upper with a premium finish."),
    # ---- Kobe 8 ----
    ("Kobe 8", "Venice Beach", 200, 15, 2024, "Beach-inspired colors with a clean white base."),
    ("Kobe 8", "Halo", 190, 19, 2024, "Light, icy tone with a sleek silhouette."),
    ("Kobe 8", "Radiant Emerald", 200, 13, 2024, "Vivid green Protro with strong on-court style."),
    ("Kobe 8", "Court Purple", 190, 21, 2024, "Deep purple designed for Lakers fans."),
    ("Kobe 8", "Opening Night", 230, 7, 2024, "Special pack colorway inspired by opening night."),
]


class Command(BaseCommand):
    help = "Seed the database with 20 Nike Kobe sneaker products"

    def handle(self, *args, **kwargs):
        for model, color, price, stock, year, desc in DATA:
            Product.objects.update_or_create(
                name=f"Nike Zoom {model} Protro '{color}'",
                defaults={
                    "model": model,
                    "colorway": color,
                    "price": price,
                    "stock": stock,
                    "release_year": year,
                    "description": desc,
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(DATA)} products."))