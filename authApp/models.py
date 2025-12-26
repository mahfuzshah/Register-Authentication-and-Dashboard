from django.db import models
from django.contrib.auth.models import AbstractUser

class authUserModel(AbstractUser):
    USER_TYPE =[
        ('Teacher', 'Teacher'),
        ('Student', 'Student'),
    ]
    full_name = models.CharField(max_length=100, null=True)
    age = models.IntegerField(null=True)
    phone = models.CharField(max_length=20, null=True)
    user_role = models.CharField(choices=USER_TYPE, max_length=30, null=True)
    
    def __str__(self):
        return f'{self.full_name}'