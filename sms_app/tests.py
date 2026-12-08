from django.test import SimpleTestCase

from .forms import SMSForm


class SMSFormTests(SimpleTestCase):
    def test_accepts_international_phone_number(self):
        form = SMSForm(
            data={"recipient": "+639171234567", "message": "Hello"}
        )

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["recipient"], "+639171234567")
        self.assertEqual(form.cleaned_data["message"], "Hello")

    def test_accepts_ph_local_phone_number(self):
        form = SMSForm(data={"recipient": "09171234567", "message": "Hello"})

        self.assertTrue(form.is_valid())

    def test_normalizes_phone_number_formatting(self):
        form = SMSForm(
            data={"recipient": "(+63) 917-123-4567", "message": "Hello"}
        )

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["recipient"], "+639171234567")

    def test_rejects_invalid_phone_number(self):
        form = SMSForm(data={"recipient": "12345", "message": "Hello"})

        self.assertFalse(form.is_valid())
        self.assertIn("recipient", form.errors)

    def test_requires_recipient_and_message(self):
        form = SMSForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("recipient", form.errors)
        self.assertIn("message", form.errors)

    def test_rejects_whitespace_only_message(self):
        form = SMSForm(data={"recipient": "09171234567", "message": "   "})

        self.assertFalse(form.is_valid())
        self.assertIn("message", form.errors)

    def test_rejects_message_over_maximum_length(self):
        form = SMSForm(
            data={"recipient": "09171234567", "message": "x" * 1001}
        )

        self.assertFalse(form.is_valid())
        self.assertIn("message", form.errors)
