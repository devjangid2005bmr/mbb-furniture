from django.shortcuts import render
from .models import (
    Company,
    About,
    Service,
    ServiceSection,
    TeamSection,
    TeamMember,
)


def home(request):

    about = About.objects.first()

    service_section = ServiceSection.objects.filter(
        is_active=True
    ).first()

    services = Service.objects.filter(
        is_active=True
    ).order_by("order")

    team_section = TeamSection.objects.filter(
        is_active=True
    ).first()

    team_members = TeamMember.objects.filter(
        is_active=True
    ).order_by("display_order")

    context = {
        "about": about,
        "service_section": service_section,
        "services": services,
        "team_section": team_section,
        "team_members": team_members,
    }

    return render(request, "home.html", context)