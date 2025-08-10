import uuid

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext_lazy as _

from .managers import CustomUserManager

# Create your models here.

class User(AbstractBaseUser, PermissionsMixin):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        unique=True
    )
    username = models.CharField(
        max_length=100,
        unique=True,
        help_text=_(
            "Your Username. Must be unique. Can be changed later."
        )
    )
    e_mail = models.EmailField(
        max_length=100,
        unique=True,
        help_text=_(
            "Your E-Mail adress. Must be unique. Can be changed later."
        )
    )
    firstname = models.CharField(
        max_length=100,
        blank=True,
        help_text=_(
            "Your first name. Optional. Can be changed later."
        )
    )
    lastname = models.CharField(
        max_length=100,
        blank=True,
        help_text=_(
            "Your last name. Optional. Can be changed later."
        )
    )
    is_staff = models.BooleanField(
        _("staff status"), 
        default=False,
        help_text=_(
            "Designates whether the user can log into this admin site."
        ),
    )
    is_active = models.BooleanField(
        _("active"),
        default=True,
        help_text=_(
            "Designates whether this user should be treated as active. "
            "Unselect this instead of deleting accounts."
        ),
    )

    USERNAME_FIELD = "username"
    EMAIL_FIELD = "e_mail"
    REQUIRED_FIELDS = ["e_mail", "password"]

    objects = CustomUserManager()

    def __str__(self):
        output = self.username + "("
        if self.firstname and self.lastname:
            output += self.firstname + " " + self.lastname + ", "
        output += self.e_mail + ")"
        return output
