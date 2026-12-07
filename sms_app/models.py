from django.db import models


class SMSLog(models.Model):
    STATUS_CHOICES = [
        ("SUBMITTED", "Submitted (Pending Delivery)"),
        ("FAILED", "Failed"),
    ]

    recipient = models.CharField(max_length=20)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    batch_id = models.CharField(max_length=100, blank=True, default="")
    detail = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.recipient} - {self.status} ({self.created_at:%Y-%m-%d %H:%M})"