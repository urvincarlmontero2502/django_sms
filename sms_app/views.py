from django.contrib import messages
from django.shortcuts import render
from .forms import SMSForm
from .models import SMSLog
from .services import send_sms_via_provider


def send_sms_view(request):
    last_result = None

    if request.method == "POST":
        form = SMSForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data["recipient_phone"]
            body = form.cleaned_data["message_body"]
            result = send_sms_via_provider(phone, body)
            last_result = result

            SMSLog.objects.create(
                recipient_phone=phone,
                message_body=body,
                status_label=result.status_label,
                provider_sid=result.sid,
                detail=result.detail,
                is_submitted=result.success,
            )

            if result.success:
                messages.success(request, f"{result.status_label}: {result.detail}")
                form = SMSForm()
            else:
                messages.error(request, f"{result.status_label}: {result.detail}")
        else:
            messages.error(request, "Please correct the highlighted form errors before sending.")
    else:
        form = SMSForm()

    recent_logs = SMSLog.objects.all()[:10]
    context = {
        "form": form,
        "last_result": last_result,
        "recent_logs": recent_logs,
    }
    return render(request, "sms_app/send_sms.html", context)