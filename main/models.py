from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name='Bolim'
        verbose_name_plural='Bolimlar'

class Food(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    image = models.ImageField(upload_to='images/')
    composition = models.CharField(max_length=500)
    description = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{ self.name}'

    class Meta:
        verbose_name='Ovqat'
        verbose_name_plural = 'ovqatlar'


class Comment(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    food = models.ForeignKey(Food,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return f'{self.text}'
    
    class Meta:
        verbose_name='Kommentariya'
        verbose_name_plural='Kommentariyalar'
    

class FoodMark(models.Model):
    food = models.ForeignKey(Food,on_delete=models.CASCADE,related_name='foodmark')
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'
    
    class Meta:
        verbose_name='Saqlash'
        verbose_name_plural='Saqlashlar'
    

class Reservation(models.Model):
    full_name = models.CharField(max_length=150)
    phone_number = models.IntegerField()
    day = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    number_people = models.PositiveIntegerField()
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return f'reservation by {self.full_name}'
    
    class Meta:
        verbose_name = 'Buyurtma'
        verbose_name_plural = 'Buyurtmalar'