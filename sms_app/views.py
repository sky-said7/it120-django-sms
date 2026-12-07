from django.shortcuts import render
from .forms import SMSForm
from .services import send_sms_via_textbee


def send_sms_view(request):
    result = None

    if request.method == "POST":
        form = SMSForm(request.POST)
        if form.is_valid():
            recipient = form.cleaned_data["recipient"]
            message = form.cleaned_data["message"]
            result = send_sms_via_textbee(recipient, message)
            if result["success"]:
                form = SMSForm()
    else:
        form = SMSForm()

    return render(
        request,
        "sms_app/index.html",
        {"form": form, "result": result},
    )