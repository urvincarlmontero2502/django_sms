from django.contrib import admin
from .models import SMSLog


@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = ("recipient_phone", "status_label", "is_submitted", "provider_sid", "created_at")
    list_filter = ("is_submitted", "status_label")
    search_fields = ("recipient_phone", "message_body", "provider_sid")
