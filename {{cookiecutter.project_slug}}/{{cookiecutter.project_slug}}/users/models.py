from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CharField
from django.db.models import EmailField
from django.utils.translation import gettext_lazy as _

from {{ cookiecutter.project_slug }}.core.models import SoftDeleteModel
from {{ cookiecutter.project_slug }}.core.models import TimestampedModel
from {{ cookiecutter.project_slug }}.core.models import UUIDModel

from .managers import UserManager


class User(UUIDModel, TimestampedModel, SoftDeleteModel, AbstractUser):
  """
  Default custom user model for {{cookiecutter.project_name}}.
  """

  first_name = CharField(_("first name"), blank=True, max_length=150)
  last_name = CharField(_("last name"), blank=True, max_length=150)
  email = EmailField(_("email address"), unique=True)
  username = None  # type: ignore[assignment]

  USERNAME_FIELD = "email"
  REQUIRED_FIELDS = []

  objects: ClassVar[UserManager] = UserManager()
  all_objects: ClassVar[models.Manager] = models.Manager()

  # Declared explicitly: mixing UUIDModel/TimestampedModel/SoftDeleteModel ahead
  # of AbstractUser means its Meta verbose_name is not inherited, which otherwise
  # leaves the 0001 migration out of sync with the model (spurious AlterModelOptions).
  class Meta:
    verbose_name = _("user")
    verbose_name_plural = _("users")
