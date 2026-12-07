import re
from django import forms


PHONE_REGEX = re.compile(r"^(\+[1-9]\d{7,14}|09\d{9})$")


class SMSForm(forms.Form):
    recipient = forms.CharField(
        label="Recipient Phone Number",
        max_length=20,
        required=True,
        widget=forms.TextInput(
            attrs={
                "placeholder": "+639171234567 or 09171234567",
                "autocomplete": "tel",
            }
        ),
        error_messages={"required": "Please enter a recipient phone number."},
    )
    message = forms.CharField(
        label="Message",
        max_length=1000,
        required=True,
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "placeholder": "Type your SMS message here...",
            }
        ),
        error_messages={"required": "Please enter a message before sending."},
    )

    def clean_recipient(self):
        raw = self.cleaned_data.get("recipient", "")
        cleaned = re.sub(r"[\s\-()]", "", raw).strip()
        if not cleaned:
            raise forms.ValidationError("Please enter a recipient phone number.")
        if not PHONE_REGEX.match(cleaned):
            raise forms.ValidationError(
                "Invalid phone number format. Use international (+639171234567) or PH local (09171234567)."
            )
        return cleaned

    def clean_message(self):
        msg = self.cleaned_data.get("message", "").strip()
        if not msg:
            raise forms.ValidationError("Message cannot be empty or whitespace only.")
        return msg