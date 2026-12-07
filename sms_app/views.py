from django.shortcuts import render
from .forms import SMSForm
from .models import SMSLog
from .services import send_sms_via_textbee


def send_sms_view(request):
    result = None

    if request.method == "POST":
        form = SMSForm(request.POST)
        if form.is_valid():
            recipient = form.cleaned_data["recipient"]
            message = form.cleaned_data["message"]
            result = send_sms_via_textbee(recipient, message)

            SMSLog.objects.create(
                recipient=recipient,
                message=message,
                status="SUBMITTED" if result["success"] else "FAILED",
                batch_id=result.get("batch_id", ""),
                detail=result.get("detail") if result["success"] else result.get("error", ""),
            )

            if result["success"]:
                form = SMSForm()
    else:
        form = SMSForm()

    history = SMSLog.objects.all()[:10]

    return render(
        request,
        "sms_app/index.html",
        {"form": form, "result": result, "history": history},
    )