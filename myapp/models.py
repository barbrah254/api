from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('fertilizers', 'Fertilizers'),
        ('seeds', 'Seeds'),
        ('agrochemicals', 'Agrochemicals'),
        ('animal_feeds', 'Animal Feeds'),
        ('veterinary', 'Veterinary Products'),
        ('farm_equipment', 'Farm Equipment'),
        ('other', 'Other'),
    ]
    product_name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default='other'
    )
    description = models.TextField(blank=True)
    package_size = models.DecimalField(max_digits=10, decimal_places=2, default=1)

    package_unit = models.CharField(
        max_length=20,
        choices=[
            ('kg', 'Kilograms'),
            ('g', 'Grams'),
            ('litre', 'Litres'),
            ('ml', 'Millilitres'),
            ('piece', 'Piece'),
            ('packet', 'Packet'),
            ('bottle', 'Bottle'),
            ('sachet', 'Sachet'),
        ],
        default='piece'
    )
    buying_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    low_stock_limit = models.PositiveIntegerField(default=5)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name


class Customer(models.Model):
    customer_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.customer_name


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.ForeignKey(
        Customer, on_delete=models.SET_NULL, null=True, blank=True
    )
    quantity_sold = models.PositiveIntegerField()
    cost_price_at_sale = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(
        max_length=20,
        choices=[
            ('cash', 'Cash'),
            ('mpesa', 'M-Pesa'),
        ],
        default='cash'
    )
    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('paid', 'Paid'),
            ('failed', 'Failed'),
        ],
        default='paid'
    )
    date_sold = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity_sold}"


class Expense(models.Model):
    expense_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.expense_name

class Income(models.Model):
    income_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.income_name