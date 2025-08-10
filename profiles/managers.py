import uuid

from django.contrib.auth.models import BaseUserManager
from django.utils.translation import gettext_lazy as _

class CustomUserManager(BaseUserManager):
    def create_user(self, username, e_mail, password, **extra_fields):
        if not username:
            raise ValueError("Username must be set")
        if not e_mail:
            raise ValueError("E-Mail must be set")
        if not password:
            raise ValueError("Password must be set")

        extra_fields.setdefault('is_superuser', False)
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_active', True)

        e_mail = self.normalize_email(e_mail)
        user = self.model(e_mail=e_mail, username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self, username, e_mail, password=None, **extra_fields):
        if not username:
            raise ValueError(_("Username must be set"))
        if not e_mail:
            raise ValueError(_("E-Mail must be set"))
        if not password:
            raise ValueError(_("Password must be set"))

        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)

        e_mail = self.normalize_email(e_mail)
        user = self.model(e_mail=e_mail, username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user