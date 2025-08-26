from django.db import models

class Cake(models.Model):
    FLAVOR_CHOICES = [
        ('vanilla', 'Vanilla'),
        ('chocolate', 'Chocolate'),
        ('strawberry', 'Strawberry'),
        ('red_velvet', 'Red Velvet'),
        ('carrot', 'Carrot'),
        ('lemon', 'Lemon'),
        ('coffee', 'Coffee'),
        ('funfetti', 'Funfetti'),
    ]
    
    SIZE_CHOICES = [
        ('small', 'Small (6-8 people)'),
        ('medium', 'Medium (10-12 people)'),
        ('large', 'Large (15-20 people)'),
        ('extra_large', 'Extra Large (25+ people)'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    flavor = models.CharField(max_length=20, choices=FLAVOR_CHOICES, default='vanilla')
    size = models.CharField(max_length=20, choices=SIZE_CHOICES, default='medium')
    image = models.ImageField(upload_to='cakes/',null=True,blank=True)
    ingredients = models.TextField(help_text="List main ingredients")



    def __str__(self):
        return self.name
