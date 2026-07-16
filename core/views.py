from django.shortcuts import render
from .models import Company, About, Service, ServiceSection


def home(request):

    about = About.objects.first()

    service_section = ServiceSection.objects.filter(is_active=True).first()

    services = Service.objects.filter(is_active=True).order_by("order")

    context = {
        "about": about,
        "service_section": service_section,
        "services": services,
    }

    return render(request, "home.html", context)