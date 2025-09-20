import datetime
from django.shortcuts import render
from .utils import send_email_whith_html_body


def create_view(request):
    if request.method == "POST":
        email = request.POST.get("email")

        subjet = "test"
        template = "email.html"
        context= {
            "date": datetime.datetime.today(),
            "email": email
        }
        receivers= [email]

        has_send = send_email_whith_html_body(
            subjet=subjet,
            template=template,
            context=context,
            receivers=receivers

        )
        if has_send:
            return render(request, "index.html", {"etat_msg": "message envoyé avec succèes"})
        else:
            return render(request, "index.html", {"etat_msg": "message non envoyé"})
    return render(request, "index.html")
