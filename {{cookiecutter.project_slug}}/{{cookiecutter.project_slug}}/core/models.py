import os
import time
import uuid

from django.db import models
from django.utils import timezone

from .managers import SoftDeleteManager


def _uuid7() -> uuid.UUID:
  """RFC 9562 UUIDv7 (time-ordered). Backport for Python < 3.14."""
  ms = int(time.time() * 1000)
  rand = os.urandom(10)
  data = bytearray(ms.to_bytes(6, "big") + rand)
  data[6] = (data[6] & 0x0F) | 0x70
  data[8] = (data[8] & 0x3F) | 0x80
  return uuid.UUID(bytes=bytes(data))


# Python 3.14+ ships uuid.uuid7; fall back to the backport on 3.13.
uuid7 = getattr(uuid, "uuid7", _uuid7)


class UUIDModel(models.Model):
  id = models.UUIDField(primary_key=True, default=uuid7, editable=False)

  class Meta:
    abstract = True


class TimestampedModel(models.Model):
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  class Meta:
    abstract = True


class SoftDeleteModel(models.Model):
  deleted_at = models.DateTimeField(null=True, blank=True, db_index=True)

  objects = SoftDeleteManager()
  all_objects = models.Manager()

  class Meta:
    abstract = True

  def delete(self, using=None, keep_parents=False):
    self.deleted_at = timezone.now()
    self.save(update_fields=["deleted_at"])

  def hard_delete(self, using=None, keep_parents=False):
    super().delete(using=using, keep_parents=keep_parents)

  def restore(self):
    self.deleted_at = None
    self.save(update_fields=["deleted_at"])

  @property
  def is_deleted(self) -> bool:
    return self.deleted_at is not None


class BaseModel(UUIDModel, TimestampedModel, SoftDeleteModel):
  class Meta:
    abstract = True
