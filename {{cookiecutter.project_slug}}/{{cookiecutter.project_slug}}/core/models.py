import uuid

from django.db import models
from django.utils import timezone

from .managers import SoftDeleteManager


class UUIDModel(models.Model):
  id = models.UUIDField(primary_key=True, default=uuid.uuid7, editable=False)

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
