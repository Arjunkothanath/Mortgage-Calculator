from django.db import models

class calculator(models.Model):
    repayment ='repayment'
    interest ='interest'
    TYPE_CHOICES = [
        (repayment,'repayment'),
        (interest,'interest')
    ]
    amount = models.FloatField(default=0)
    year = models.IntegerField(default=1)
    rate = models.DecimalField(default=0.0,decimal_places=2,max_digits=4)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=repayment)
    