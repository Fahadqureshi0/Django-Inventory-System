from django.db import models

# Product Models_______!

class Product(models.Model):
    Product_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    sku = models.CharField(max_length=50, unique=True)
    price = models.FloatField()
    quantity = models.IntegerField(max_length=100)
    supplier = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

