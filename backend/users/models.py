import uuid
from django.db import models
from django.contrib.auth.models import Permission, AbstractUser

# Create your models here.
class BaseUser(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    email = models.EmailField(unique=True)

    REQUIRED_FIELDS = ['email']