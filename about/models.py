from django.db import models


# ============================================================
# COMPANY STORY
# ============================================================

class CompanyStory(models.Model):

    title = models.CharField(
        max_length=250
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to="about/company/"
    )

    experience_years = models.CharField(
        max_length=20,
        default="20+"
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

    def __str__(self):
        return self.title


# ============================================================
# ABOUT SECTION
# ============================================================

class About(models.Model):

    section_eyebrow = models.CharField(
        max_length=100,
        default="ABOUT US"
    )

    title = models.CharField(
        max_length=200,
        default="Crafted with Purpose."
    )

    highlight_title = models.CharField(
        max_length=150,
        default="Built to Last."
    )

    about_text = models.TextField()

    aboutnext_text = models.TextField(
        blank=True
    )

    about_image = models.ImageField(
        upload_to="about/",
        blank=True,
        null=True
    )

    company_name = models.CharField(
        max_length=150,
        default="MBB Furniture"
    )

    company_location = models.CharField(
        max_length=150,
        default="Ahmedabad, Gujarat"
    )

    badge_number = models.CharField(
        max_length=30,
        default="20+"
    )

    badge_label = models.CharField(
        max_length=100,
        default="Years of Excellence"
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
        verbose_name = "About Section"
        verbose_name_plural = "About Section"

    def __str__(self):
        return self.title


# ============================================================
# ABOUT FEATURES
# ============================================================

class AboutFeature(models.Model):

    about = models.ForeignKey(
        About,
        on_delete=models.CASCADE,
        related_name="features"
    )

    title = models.CharField(
        max_length=150
    )

    description = models.TextField()

    order = models.PositiveIntegerField(
        default=1
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


# ============================================================
# SHOWCASE SECTION HEADINGS
#
# Only 3 records:
# leaders
# team
# workplace
# ============================================================

class AboutShowcaseSection(models.Model):

    SECTION_CHOICES = [

        ("leaders", "Our Leaders"),

        ("team", "Our Team"),

        ("workplace", "Our Workplace"),
    ]

    section_type = models.CharField(
        max_length=20,
        choices=SECTION_CHOICES,
        unique=True
    )

    eyebrow = models.CharField(
        max_length=100,
        blank=True
    )

    title = models.CharField(
        max_length=200
    )

    highlight_title = models.CharField(
        max_length=150,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.get_section_type_display()


# ============================================================
# LEADERS
#
# Unlimited leaders
# Frontend:
# 3 leaders = 1 slide
# 6 leaders = 2 slides
# 7 leaders = 3 slides
# ============================================================

class Leader(models.Model):

    name = models.CharField(
        max_length=150
    )

    role = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True
    )

    image = models.ImageField(
        upload_to="about/leaders/"
    )

    order = models.PositiveIntegerField(
        default=1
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
        ordering = [
            "order",
            "id",
        ]

        verbose_name = "Leader"
        verbose_name_plural = "Leaders"

    def __str__(self):
        return self.name


# ============================================================
# TEAM
#
# IMPORTANT:
# Individual team members nahi.
#
# 1 record = 1 complete team/group photo.
#
# Team 1 -> slide 1
# Team 2 -> slide 2
# Team 3 -> slide 3
# ============================================================

class TeamPhoto(models.Model):

    title = models.CharField(
        max_length=180
    )

    subtitle = models.CharField(
        max_length=180,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    image = models.ImageField(
        upload_to="about/team/"
    )

    order = models.PositiveIntegerField(
        default=1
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

        ordering = [
            "order",
            "id",
        ]

        verbose_name = "Team Photo"
        verbose_name_plural = "Team Photos"

    def __str__(self):
        return self.title


# ============================================================
# WORKPLACE IMAGE
#
# Unlimited images.
#
# Frontend groups them:
#
# Images 1-5   -> Slide 1
# Images 6-10  -> Slide 2
# Images 11-15 -> Slide 3
#
# First image of each group = LARGE
# remaining = smaller gallery
# ============================================================

class WorkplaceImage(models.Model):

    title = models.CharField(
        max_length=180,
        blank=True
    )

    description = models.CharField(
        max_length=300,
        blank=True
    )

    image = models.ImageField(
        upload_to="about/workplace/"
    )

    order = models.PositiveIntegerField(
        default=1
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

        ordering = [
            "order",
            "id",
        ]

        verbose_name = "Workplace Image"
        verbose_name_plural = "Workplace Images"

    def __str__(self):

        if self.title:
            return self.title

        return f"Workplace Image {self.pk}"