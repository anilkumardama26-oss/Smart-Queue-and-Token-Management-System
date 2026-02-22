from django.db import models
from django.utils import timezone

try:
    # Django >= 3.1 provides JSONField on models
    from django.db.models import JSONField as BuiltinJSONField
    JSON_AVAILABLE = True
except Exception:
    BuiltinJSONField = None
    JSON_AVAILABLE = False


class NotificationLog(models.Model):
    to = models.CharField(max_length=255)
    channel = models.CharField(max_length=10)
    subject = models.CharField(max_length=255, blank=True)
    message = models.TextField(blank=True)
    if JSON_AVAILABLE:
        token = BuiltinJSONField(null=True, blank=True)
    else:
        token = models.TextField(null=True, blank=True)
    provider_response = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=50, default='pending')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.channel} -> {self.to} [{self.status}]"
