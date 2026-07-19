from django.db import models

class Company(models.Model):
    company_name = models.CharField(max_length=100)
    tagline = models.CharField(max_length=200)

    phone = models.CharField(max_length=20)

    email = models.EmailField()

    address = models.TextField()

    logo = models.ImageField(upload_to="company/")

    whatsapp = models.CharField(max_length=20)

    instagram = models.URLField(blank=True)

    facebook = models.URLField(blank=True)

    youtube = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

class About(models.Model):
    section_eyebrow = models.CharField(max_length=100, default="")
    title = models.CharField(max_length=100, default="")
    highlight_title = models.CharField(max_length=100, default="")

    about_text = models.TextField(default="")
    aboutnext_text = models.TextField(default="", blank=True)

    about_image = models.ImageField(upload_to="about/", blank=True, null=True)

    company_name = models.CharField(max_length=100, default="")
    company_location = models.CharField(max_length=100, default="")

    badge_number = models.CharField(max_length=20, default="")
    badge_label = models.CharField(max_length=100, default="")

    def __str__(self):
        return self.section_eyebrow


class AboutFeature(models.Model):
    about = models.ForeignKey(
        About,
        on_delete=models.CASCADE,
        related_name="features"
    )

    title = models.CharField(max_length=100, default="")
    description = models.TextField(default="")

    def __str__(self):
        return self.title
    





#models 

from django.db import models
from django.utils.text import slugify


class ServiceSection(models.Model):
    eyebrow = models.CharField(max_length=100, default="What We Do")
    title = models.CharField(max_length=100)
    highlight_title = models.CharField(max_length=100)

    button_text = models.CharField(max_length=100)
    button_link = models.CharField(max_length=255)

    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Service Section"
        verbose_name_plural = "Service Section"

    def __str__(self):
        return self.title


class Service(models.Model):

    section = models.ForeignKey(
        ServiceSection,
        on_delete=models.CASCADE,
        related_name="services"
    )

    order = models.PositiveIntegerField(default=1)

    title = models.CharField(max_length=150)

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    short_description = models.TextField()

    image = models.ImageField(
        upload_to="services/"
    )

    icon = models.ImageField(
        upload_to="service_icons/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    

class ServiceDetail(models.Model):

    service = models.OneToOneField(
        Service,
        on_delete=models.CASCADE,
        related_name="detail"
    )

    heading = models.CharField(max_length=200)

    description = models.TextField()

    banner = models.ImageField(
        upload_to="service_detail/"
    )

    gallery_title = models.CharField(
        max_length=150,
        blank=True
    )

    process = models.TextField(
        blank=True
    )

    features = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.service.title
    




class TeamSection(models.Model):
    subtitle = models.CharField(
        max_length=100,
        default="OUR STORY"
    )

    title = models.CharField(
        max_length=200,
        default="Meet Our"
    )

    highlight_title = models.CharField(
        max_length=100,
        default="Founder"
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        verbose_name = "Our Story Section"
        verbose_name_plural = "Our Story Section"

    def __str__(self):
        return self.title


class TeamMember(models.Model):
    section = models.ForeignKey(
        TeamSection,
        on_delete=models.CASCADE,
        related_name="members"
    )

    image = models.ImageField(
        upload_to="our_story/"
    )

    name = models.CharField(
        max_length=150
    )

    role = models.CharField(
        max_length=150,
        default="Founder & Managing Director"
    )

    description = models.TextField()

    location = models.CharField(
        max_length=150,
        default="Ahmedabad, Gujarat"
    )

    display_order = models.PositiveIntegerField(
        default=1,
        help_text="Smaller number shows first."
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Team Member"
        verbose_name_plural = "Team Members"

    def __str__(self):
        return f"{self.display_order} - {self.name}"