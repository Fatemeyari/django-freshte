from django.db import models
from django.contrib.auth.models import AbstractBaseUser , PermissionsMixin
from django.contrib.auth.base_user import BaseUserManager
from django.utils.translation import gettext_lazy as _
import uuid

from .validators import validation_iranian_cellphone

class CustomUserManager(BaseUserManager):
    """
    Custom User Manager for UserModel . Uses phone_number instead of username.
    """
    def create_user(self , phone_number , password , **extra_fields):
        """
        Create and return a regular user.
        """
        if not phone_number:
            raise ValueError("Phone number must be provided.")

        user=self.model(phone_number=phone_number,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number , password , **extra_fields):
        """
        Create and return a superuser.
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_verified", True)
        extra_fields.setdefault("type" , UserType.admin.value)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have 'is_staff=True'")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have 'is_superuser=True'")

        return self.create_user(phone_number , password , **extra_fields)


class UserType(models.TextChoices):
    normal="Normal" , _("normal")
    leader="Leader" , _("leader")
    admin="Admin" , _("admin")
    superuser="superuser" , _("superuser")


class UserModel(AbstractBaseUser , PermissionsMixin):
    """
    Custom User model Uses phone_number as the login identifier.
    """
    fresh_id=models.UUIDField(unique=True,default=uuid.uuid4, editable=False)
    is_staff=models.BooleanField(default=False)
    is_active=models.BooleanField(default=True)
    is_verified=models.BooleanField(default=False)
    first_name=models.CharField(max_length=255)
    last_name=models.CharField(max_length=255)
    phone_number=models.CharField(max_length=12 ,unique=True, validators=[validation_iranian_cellphone])
    email=models.EmailField(unique=True , null=True , blank=True)
    national_code=models.CharField(max_length=12, unique=True , null=True , blank=True)
    educational_degree=models.CharField(max_length=255)
    telegram_id=models.CharField(max_length=255 , null=True , blank=True , unique=True)
    field_of_study=models.CharField(max_length=255)
    job=models.CharField(max_length=255)
    type=models.CharField(max_length=10,choices=UserType.choices , default=UserType.normal.value)
    contact_source=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    USERNAME_FIELD="phone_number"
    REQUIRED_FIELDS= ["first_name" , "last_name" , "educational_degree" , "field_of_study" ,"job" , "contact_source"]

    objects = CustomUserManager()

    class Meta:
        ordering= ["-created_at"]

        verbose_name="User"
        verbose_name_plural="Users"

    def __str__(self):
        return self.phone_number

    def get_fullname(self):
        return f'{self.first_name} {self.last_name}'


class ProfileModel(models.Model):
    """
    Profile Model Stores additional info for each user.

    Linked to UserModel via OneToOne relationship.
    """
    user=models.OneToOneField('UserModel' , on_delete=models.CASCADE , related_name="user_profile")
    city=models.CharField(max_length=255 ,blank=True , null=True )
    province=models.CharField(max_length=255 , null=True , blank=True)
    address=models.TextField(blank=True , null=True)
    postal_code=models.CharField(max_length=10 , blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    class Meta:
        ordering= ["-created_at"]

        verbose_name="Profile"
        verbose_name_plural="Profiles"


    def __str__(self):
        return f"{self.id} - {self.user.phone_number}"


