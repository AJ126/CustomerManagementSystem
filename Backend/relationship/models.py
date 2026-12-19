from django.db import models

# Create your models here.
class OldCustomer(models.Model):
    name = models.CharField(max_length=100)
    username = models.CharField(max_length=100,  unique=True, blank=True, null=True)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', null=True, blank=True)

    def __str__(self):
        return self.name

# foreignkey or one to many relation
class Order(models.Model):
    customer = models.ForeignKey(OldCustomer, on_delete=models.CASCADE, related_name='orders')
    product = models.ManyToManyField(Product, through='OrderItem', related_name='orders')
    order_number = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.order_number

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='order_items')
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['order', 'product'],
                name='unique_product_per_order'
            )
        ]
    
# one-to-one connection or relation
class CustomerProfile(models.Model):
    customer = models.OneToOneField(OldCustomer, on_delete=models.CASCADE, related_name='profile')
    address = models.TextField()
    date_of_birth = models.DateField()

# many-to-many relation ship
class Student(models.Model):
    name = models.CharField(max_length=100)

class Course(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)
    students = models.ManyToManyField(Student, related_name='courses')

class PhoneNumber(models.Model):
    customer = models.ForeignKey(OldCustomer, on_delete=models.CASCADE, related_name='phone_numbers')
    number = models.CharField(max_length=15)
    label = models.CharField(max_length=30)
    def __str__(self):
        return self.number