from django.db import models



# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=28)
class Tag(models.Model):
    name=models.CharField(max_length=28,blank=True)

class Product (models.Model):
    name=models.CharField(max_length=50)
    stock=models.PositiveBigIntegerField(default=0)
    price=models.DecimalField(decimal_places=2,max_digits=6)
    description=models.TextField()
    category=models.ForeignKey(Category,null=True,on_delete=models.PROTECT)
    tags=models.ManyToManyField(Tag)
    images=models.URLField(max_length=500 ,null=True,blank=True)
def __str__(self):
    return self.name

class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart {self.id}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"

    def get_total_price(self):
        return self.product.price * self.quantity

    
    
# class Membership(models.Model):
#     user=models.ForeignKey(User)

# class Farmer(models.Model):
#     membership=models.OneToOneField(Membership)
