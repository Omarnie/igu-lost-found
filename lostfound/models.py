from django.db import models

class Item(models.Model):

    CATEGORIES = [
        ('Electronics', 'Electronics'),
        ('ID Cards', 'ID Cards'),
        ('Keys', 'Keys'),
        ('Books', 'Books'),
        ('Bags', 'Bags'),
        ('Accessories', 'Accessories'),
        ('Other', 'Other'),
    ]

    LOCATIONS = [
        ('Block A', 'Block A'),
        ('Block J', 'Block J'),
    ]

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORIES)
    location = models.CharField(max_length=50, choices=LOCATIONS)
    description = models.TextField()
    date_reported = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    

    def __str__(self):
        return self.title