from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Company,
    About,
    AboutFeature,
    ServiceSection,
    
    Service,
    ServiceDetail
)

admin.site.register(Company)
class AboutFeatureInline(admin.TabularInline):
    model = AboutFeature
    extra = 1


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    inlines = [AboutFeatureInline]


admin.site.register(AboutFeature)




class ServiceInline(admin.TabularInline):
    model = Service
    extra = 1

@admin.register(ServiceSection)
class ServiceSectionAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "button_text",
        "is_active",
    )

    list_editable = (
        "is_active",
    )

    inlines = [
        ServiceInline,
    ]

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "title",
        "service_image",
        "is_active",
        "created_at",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "order",
        "is_active",
    )

    search_fields = (
        "title",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    ordering = (
        "order",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
        "service_image",
    )

    fieldsets = (

        ("Basic Information", {

            "fields": (
                "section",
                "order",
                "title",
                "slug",
            )

        }),

        ("Content", {

            "fields": (
                "short_description",
            )

        }),

        ("Images", {

            "fields": (
                "image",
                "icon",
                "service_image",
            )

        }),

        ("Status", {

            "fields": (
                "is_active",
            )

        }),

        ("Dates", {

            "fields": (
                "created_at",
                "updated_at",
            )

        }),

    )

    def service_image(self, obj):

        if obj.image:

            return format_html(

                '<img src="{}" width="80" style="border-radius:8px;">',

                obj.image.url

            )

        return "-"

    service_image.short_description = "Preview"

@admin.register(ServiceDetail)
class ServiceDetailAdmin(admin.ModelAdmin):

    list_display = (
        "service",
        "banner_preview",
    )

    search_fields = (
        "service__title",
    )

    readonly_fields = (
        "banner_preview",
    )

    def banner_preview(self, obj):

        if obj.banner:

            return format_html(

                '<img src="{}" width="120" style="border-radius:8px;">',

                obj.banner.url

            )

        return "-"

    banner_preview.short_description = "Banner"