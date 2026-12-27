import uuid
from django.conf import settings
from django.db import models
from django.utils import timezone


def generate_report_reference():
    return f"TN-LST-{uuid.uuid4().hex[:10].upper()}"


class ItemCategory(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "item categories"

    def __str__(self):
        return self.name


class LostItemReport(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        UNDER_REVIEW = "UNDER_REVIEW", "Under review"
        POSSIBLE_MATCH = "POSSIBLE_MATCH", "Possible match"
        CLAIM_PENDING = "CLAIM_PENDING", "Claim pending"
        RETURNED = "RETURNED", "Returned"
        CLOSED = "CLOSED", "Closed"

    reference = models.CharField(
        max_length=24, unique=True, default=generate_report_reference, editable=False
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lost_item_reports"
    )
    item_name = models.CharField(max_length=120)
    category = models.ForeignKey(
        ItemCategory, on_delete=models.PROTECT, related_name="lost_reports"
    )
    description = models.TextField()
    last_seen_date = models.DateField()
    approximate_location = models.CharField(max_length=180)
    distinguishing_features = models.TextField(blank=True)
    photograph = models.ImageField(upload_to="lost_items/%Y/%m/", blank=True, null=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.ACTIVE
    )
    submitted_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-submitted_at"]
        indexes = [
            models.Index(fields=["status", "last_seen_date"]),
            models.Index(fields=["item_name"]),
        ]

    def __str__(self):
        return f"{self.reference} - {self.item_name}"

    @property
    def is_editable(self):
        return self.status == self.Status.ACTIVE
