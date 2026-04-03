from django.db import models

from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    USER_TYPE_CHOICES = (
        ('librarian', 'Librarian'),
        ('member', 'Member'),
    )
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
    )
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"


    def is_librarian(self):

        return self.user_type == 'librarian'
    def is_member(self):

        return self.user_type == 'member'