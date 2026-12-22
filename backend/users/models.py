from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager
from classes.models import ModelClass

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
    USER_TYPE_CHOICES = (
        (0, 'Student'),
        (1, 'Teacher'),
        (2, 'Admin'),
    )
    username = models.CharField(max_length=20, unique=True)
    user_type = models.SmallIntegerField(choices=USER_TYPE_CHOICES, default=0)
    email = models.EmailField()
    user_type = models.SmallIntegerField(choices=USER_TYPE_CHOICES, default=0)
    classes_in = models.ManyToManyField(ModelClass, related_name="students", blank=True)
    grad_year = models.IntegerField(blank=True, null=True)
    
    github_id = models.CharField(
        max_length=255,
        unique=True,
        null=True,
        blank=True
    )

    objects = UserManager()

    def __str__(self):
        return self.username