from django.db import models

class Product(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    category = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    rating = models.FloatField()
    stock = models.IntegerField()
    thumbnail = models.URLField()

    def __str__(self):
        return self.title
# products/models.py

from django.db import models
from django.conf import settings

class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey('Product', on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.product.title}"