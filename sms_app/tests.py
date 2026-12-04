from unittest.mock import patch
from django.test import TestCase
from django.urls import reverse
from .forms import SMSForm
from .models import SMSLog
from .services import SMSResult


class SMSFormTests(TestCase):
    def test_valid_form(self):
        form = SMSForm(data={"recipient_phone": "+639171234567", "message_body": "Hello test"})
        self.assertTrue(form.is_valid())

    def test_invalid_phone_format(self):
        form = SMSForm(data={"recipient_phone": "09171234567", "message_body": "Hello test"})
        self.assertFalse(form.is_valid())
        self.assertIn("recipient_phone", form.errors)

    def test_empty_message(self):
        form = SMSForm(data={"recipient_phone": "+639171234567", "message_body": "   "})
        self.assertFalse(form.is_valid())
        self.assertIn("message_body", form.errors)


class SMSViewTests(TestCase):
    def test_get_send_sms_page(self):
        response = self.client.get(reverse("send_sms"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SMS Dispatcher")

    @patch("sms_app.views.send_sms_via_provider")
    def test_post_valid_sms_creates_log(self, mock_send):
        mock_send.return_value = SMSResult(
            success=True,
            status_label="Submitted to Gateway",
            detail="Request accepted by SMS gateway (ID: SM123).",
            sid="SM123",
        )
        response = self.client.post(
            reverse("send_sms"),
            data={"recipient_phone": "+639171234567", "message_body": "Test message"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(SMSLog.objects.count(), 1)
        log = SMSLog.objects.first()
        self.assertEqual(log.provider_sid, "SM123")
        self.assertTrue(log.is_submitted)