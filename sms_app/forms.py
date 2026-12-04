import re
from django import forms


PHONE_REGEX = re.compile(r"^\+[1-9]\d{7,14}$")


class SMSForm(forms.Form):
    recipient_phone = forms.CharField(
        label="Recipient Phone Number",
        max_length=16,
        widget=forms.TextInput(
            attrs={
                "placeholder": "+639171234567",
                "autocomplete": "tel",
            }
        ),
    )
    message_body = forms.CharField(
        label="Message",
        max_length=1600,
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "placeholder": "Enter your SMS message...",
            }
        ),
    )

    def clean_recipient_phone(self):
        phone = self.cleaned_data.get("recipient_phone", "").strip()
        if not phone:
            raise forms.ValidationError("Recipient phone number is required.")
        if not PHONE_REGEX.match(phone):
            raise forms.ValidationError(
                "Enter a valid phone number in international format (e.g., +639171234567)."
            )
        return phone

    def clean_message_body(self):
        message = self.cleaned_data.get("message_body", "").strip()
        if not message:
            raise forms.ValidationError("Message body cannot be empty.")
        return message
