from django.db import models

# Create your models here.
class Bank(models.Model):
    name = models.CharField(max_length=200)
    account_number = models.CharField(max_length=50)
    opening_balance = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
