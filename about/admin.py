from django.contrib import admin
from django.utils.html import format_html

from .models import (
    CompanyStory,
    About,
    AboutFeature,
    AboutShowcaseSection,
    Leader,
    TeamPhoto,
    WorkplaceImage,
)


# ============================================================
# ABOUT FEATURE INLINE
# ============================================================

class AboutFeatureInline(admin.TabularInline):

    model = AboutFeature

    extra = 1

    fields = (
        "order",
        "title",
        "description",
        "is_active",
    )

    ordering = (
        "order",
        "id",
    )


# ============================================================
# ABOUT
# ============================================================

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "highlight_title",
        "badge_number",
        "is_active",
        "updated_at",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "title",
        "highlight_title",
        "company_name",
    )

    readonly_fields = (
        "about_image_preview",
        "created_at",
        "updated_at",
    )

    inlines = [
        AboutFeatureInline,
    ]

    fieldsets = (

        ("Section Heading", {
            "fields": (
                "section_eyebrow",
                "title",
                "highlight_title",
            )
        }),

        ("Content", {
            "fields": (
                "about_text",
                "aboutnext_text",
            )
        }),

        ("Image", {
            "fields": (
                "about_image",
                "about_image_preview",
            )
        }),

        ("Company", {
            "fields": (
                "company_name",
                "company_location",
            )
        }),

        ("Experience Badge", {
            "fields": (
                "badge_number",
                "badge_label",
            )
        }),

        ("Settings", {
            "fields": (
                "is_active",
            )
        }),

        ("Information", {
            "classes": ("collapse",),
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def about_image_preview(self, obj):

        if obj.about_image:

            return format_html(
                '<img src="{}" width="220" height="150" '
                'style="object-fit:cover; border-radius:8px;">',
                obj.about_image.url
            )

        return "No image"

    about_image_preview.short_description = "Preview"


# ============================================================
# ABOUT FEATURE
# ============================================================

@admin.register(AboutFeature)
class AboutFeatureAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "title",
        "about",
        "is_active",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "order",
        "is_active",
    )

    list_filter = (
        "about",
        "is_active",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "order",
        "id",
    )


# ============================================================
# COMPANY STORY
# ============================================================

@admin.register(CompanyStory)
class CompanyStoryAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "experience_years",
        "story_image_preview",
        "is_active",
        "updated_at",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "is_active",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
    )

    readonly_fields = (
        "story_image_preview",
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Story", {
            "fields": (
                "title",
                "description",
            )
        }),

        ("Image", {
            "fields": (
                "image",
                "story_image_preview",
            )
        }),

        ("Experience", {
            "fields": (
                "experience_years",
            )
        }),

        ("Settings", {
            "fields": (
                "is_active",
            )
        }),

        ("Information", {
            "classes": ("collapse",),
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def story_image_preview(self, obj):

        if obj.image:

            return format_html(
                '<img src="{}" width="240" height="160" '
                'style="object-fit:cover; border-radius:8px;">',
                obj.image.url
            )

        return "No image"

    story_image_preview.short_description = "Preview"


# ============================================================
# SHOWCASE SECTION
#
# Only:
# Our Leaders
# Our Team
# Our Workplace
# ============================================================

@admin.register(AboutShowcaseSection)
class AboutShowcaseSectionAdmin(admin.ModelAdmin):

    list_display = (
        "section_type",
        "title",
        "highlight_title",
        "is_active",
    )

    list_display_links = (
        "section_type",
        "title",
    )

    list_editable = (
        "is_active",
    )

    list_filter = (
        "section_type",
        "is_active",
    )

    search_fields = (
        "title",
        "highlight_title",
        "description",
    )

    fieldsets = (

        ("Section Type", {
            "fields": (
                "section_type",
            )
        }),

        ("Heading", {
            "fields": (
                "eyebrow",
                "title",
                "highlight_title",
            )
        }),

        ("Description", {
            "fields": (
                "description",
            )
        }),

        ("Settings", {
            "fields": (
                "is_active",
            )
        }),
    )


# ============================================================
# LEADERS
#
# Unlimited records.
# Frontend automatically makes groups of 3.
# ============================================================

@admin.register(Leader)
class LeaderAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "name",
        "role",
        "leader_image_preview",
        "is_active",
        "updated_at",
    )

    list_display_links = (
        "name",
    )

    list_editable = (
        "order",
        "is_active",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
        "role",
        "description",
    )

    ordering = (
        "order",
        "id",
    )

    readonly_fields = (
        "leader_image_preview",
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Leader Details", {
            "fields": (
                "name",
                "role",
                "description",
            )
        }),

        ("Leader Photo", {
            "fields": (
                "image",
                "leader_image_preview",
            )
        }),

        ("Display Settings", {
            "fields": (
                "order",
                "is_active",
            )
        }),

        ("Information", {
            "classes": ("collapse",),
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def leader_image_preview(self, obj):

        if obj.image:

            return format_html(
                '<img src="{}" width="120" height="155" '
                'style="object-fit:cover; object-position:center; '
                'border-radius:8px;">',
                obj.image.url
            )

        return "No image"

    leader_image_preview.short_description = "Preview"


# ============================================================
# TEAM PHOTOS
#
# ONE RECORD = ONE COMPLETE TEAM PHOTO = ONE SLIDE
# ============================================================

@admin.register(TeamPhoto)
class TeamPhotoAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "title",
        "subtitle",
        "team_image_preview",
        "is_active",
        "updated_at",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "order",
        "is_active",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "subtitle",
        "description",
    )

    ordering = (
        "order",
        "id",
    )

    readonly_fields = (
        "team_image_preview",
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Team Information", {
            "fields": (
                "title",
                "subtitle",
                "description",
            )
        }),

        ("Complete Team Photo", {
            "fields": (
                "image",
                "team_image_preview",
            )
        }),

        ("Display Settings", {
            "fields": (
                "order",
                "is_active",
            )
        }),

        ("Information", {
            "classes": ("collapse",),
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def team_image_preview(self, obj):

        if obj.image:

            return format_html(
                '<img src="{}" width="280" height="160" '
                'style="object-fit:cover; object-position:center; '
                'border-radius:8px;">',
                obj.image.url
            )

        return "No image"

    team_image_preview.short_description = "Team Preview"


# ============================================================
# WORKPLACE
#
# Unlimited images.
# Frontend groups 5 images per slide.
# ============================================================

@admin.register(WorkplaceImage)
class WorkplaceImageAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "title",
        "workplace_image_preview",
        "is_active",
        "updated_at",
    )

    list_display_links = (
        "title",
    )

    list_editable = (
        "order",
        "is_active",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "order",
        "id",
    )

    readonly_fields = (
        "workplace_image_preview",
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Workplace Information", {
            "fields": (
                "title",
                "description",
            )
        }),

        ("Workplace Photo", {
            "fields": (
                "image",
                "workplace_image_preview",
            )
        }),

        ("Display Settings", {
            "fields": (
                "order",
                "is_active",
            )
        }),

        ("Information", {
            "classes": ("collapse",),
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def workplace_image_preview(self, obj):

        if obj.image:

            return format_html(
                '<img src="{}" width="260" height="155" '
                'style="object-fit:cover; object-position:center; '
                'border-radius:8px;">',
                obj.image.url
            )

        return "No image"

    workplace_image_preview.short_description = "Preview"