# from django.db import models

# # Create your models here.
# from django.db import models
# from django.contrib.auth.models import User
 
# class Product(models.Model):

#     name = models.CharField(max_length=200)

#     price = models.FloatField()

#     description = models.TextField()

#     image = models.URLField(blank=True)
 
#     def __str__(self):

#         return self.name
 
 
# class Order(models.Model):

#     user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

#     created_at = models.DateTimeField(auto_now_add=True)

#     complete = models.BooleanField(default=False)
 
#     def __str__(self):

#         return f"Order {self.id}"
 
 
# class OrderItem(models.Model):

#     product = models.ForeignKey(Product, on_delete=models.CASCADE)

#     order = models.ForeignKey(Order, on_delete=models.CASCADE)

#     quantity = models.IntegerField(default=1)
 
#     def get_total(self):

#         return self.product.price * self.quantity


from django.db import models
#import oracledb

class Product(models.Model):
    # Matches 'PRODUCT_ID' in your image
    product_id = models.IntegerField(primary_key=True, db_column='PRODUCT_ID')
    
    # Matches 'PRODUCT_NAME'
    product_name = models.CharField(max_length=100, db_column='PRODUCT_NAME')
    
    # Matches 'QUANTITY'
    quantity = models.IntegerField(default=0, db_column='QUANTITY')
    
    # Matches 'PRICE'
    price = models.DecimalField(max_digits=10, decimal_places=2, db_column='PRICE')

    class Meta:
        db_table = 'USERS_ORACLE'
        managed = False  # Keep this since you created the table in SQL Developer



 
