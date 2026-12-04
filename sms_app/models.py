from django.db import models


class SMSLog(models.Model):
    recipient_phone = models.CharField(max_length=16)
    message_body = models.TextField()
    status_label = models.CharField(max_length=64)
    provider_sid = models.CharField(max_length=64, blank=True, default="")
    detail = models.TextField()
    is_submitted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.recipient_phone} - {self.status_label} ({self.created_at:%Y-%m-%d %H:%M})"
