from django.db import models

# Create your models here.
class Collection(models.Model):
    title = models.CharField(max_length=255)

class Product(models.Model):
     title = models.CharField(max_length=255)
     description = models.TextField()
     price = models.DecimalField(max_digits=6, decimal_places=2)
     inventory = models.IntegerField()
     last_update = models.DateTimeField(auto_now=True)
     collection = models.ForeignKey(Collection, on_delete=models.PROTECT)

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=100)
    birth_date = models.DateField(null=True)

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, null=True)
    PAYMENT_STATUS_PENDING = 'PENDING'
    PAYMENT_STATUS_CANCELLED = 'CANCELLED'
    PAYMENT_STATUS_FAILED = 'FAILED'
    STATUS_CHOICES = [
        (PAYMENT_STATUS_PENDING, "pending"),
        (PAYMENT_STATUS_CANCELLED, "canceled"),
        (PAYMENT_STATUS_FAILED, "failed")
    ]
    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=100, choices=STATUS_CHOICES, default=PAYMENT_STATUS_PENDING)


class Adress(models.Model):
        street = models.CharField(max_length=100)
        city = models.CharField(max_length=100)
        customer =models.OneToOneField(Customer, on_delete=models.CASCADE, primary_key=True)

class OrderItem(models.Model):
    order =models.ForeignKey(Order, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)

class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)