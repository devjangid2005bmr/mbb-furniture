from django.shortcuts import render
from .models import (

    Service,
    ServiceSection,
  
)


def home(request):


    service_section = ServiceSection.objects.filter(
        is_active=True
    ).first()

    services = Service.objects.filter(
        is_active=True
    ).order_by("order")

    
    context = {
        
        "service_section": service_section,
        "services": services,
       
    }

    return render(request, "home.html", context)


