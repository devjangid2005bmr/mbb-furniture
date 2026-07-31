from django.db import models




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