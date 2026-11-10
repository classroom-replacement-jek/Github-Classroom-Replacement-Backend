from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager

class UserManager(UserManager):
    def create_user(self,username,email,password,**extra_fields):
        if not email:
            raise ValueError('Email must be set, use the email that you used to sign up for Github')
        email = self.normalize_email(email)
        user = self.model(username=username,email=email,**extra_fields)
        user.set_password(password)
        user.save()
        return user

class User(AbstractUser):
    username = models.CharField(max_length=20)
    email = models.EmailField()
    user_type = models.SmallIntegerField(choices=[(0,'Student'),(1,'Teacher'),(2,'Admin')],default=0)
    classes_in = models.ManyToManyField('classes.Class', related_name='students', blank=True, null=True)
    grad_year = models.IntegerField()

    objects = UserManager()

    def __str__(self):
        return self.username