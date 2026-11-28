from django.db import models


class Product(models.Model):
    MODEL_CHOICES = [
        ("Kobe 4", "Kobe 4"),
        ("Kobe 5", "Kobe 5"),
        ("Kobe 6", "Kobe 6"),
        ("Kobe 8", "Kobe 8"),
    ]

    name = models.CharField(max_length=150)
    model = models.CharField(max_length=20, choices=MODEL_CHOICES)
    colorway = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    release_year = models.PositiveIntegerField(null=True, blank=True)
    image_url = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["model", "name"]

    def __str__(self):
        return self.name