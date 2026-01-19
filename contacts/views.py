from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import ListView

from .forms import ContactForm
from .models import Branch


def contact_view(request):
    branches = Branch.objects.all()
    main_branch = Branch.objects.filter(is_main=True).first()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Ваше сообщение успешно отправлено! Мы свяжемся с вами в ближайшее время.",
            )
            return redirect("contacts")
    else:
        form = ContactForm()

    return render(
        request,
        "contacts/contact.html",
        {
            "form": form,
            "branches": branches,
            "main_branch": main_branch,
        },
    )
