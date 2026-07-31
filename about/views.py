from django.shortcuts import render
from django.db.models import Prefetch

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
# HELPER FUNCTION
# List ko slides/groups me divide karne ke liye
# ============================================================

def chunk_list(items, size):
    """
    Example:

    [1,2,3,4,5,6,7] with size=3

    Result:
    [
        [1,2,3],
        [4,5,6],
        [7]
    ]
    """

    return [
        items[i:i + size]
        for i in range(0, len(items), size)
    ]


# ============================================================
# ABOUT PAGE
# ============================================================

def about(request):

    # ========================================================
    # 1. ABOUT INTRO / HERO
    # ========================================================

    active_features = AboutFeature.objects.filter(
        is_active=True
    ).order_by(
        "order",
        "id"
    )

    about_data = (
        About.objects
        .filter(is_active=True)
        .prefetch_related(
            Prefetch(
                "features",
                queryset=active_features
            )
        )
        .first()
    )


    # ========================================================
    # 2. COMPANY STORY
    # ========================================================

    company_story = (
        CompanyStory.objects
        .filter(is_active=True)
        .order_by("id")
        .first()
    )


    # ========================================================
    # 3. SHOWCASE SECTION HEADINGS
    # ========================================================

    leaders_section = (
        AboutShowcaseSection.objects
        .filter(
            section_type="leaders",
            is_active=True
        )
        .first()
    )


    team_section = (
        AboutShowcaseSection.objects
        .filter(
            section_type="team",
            is_active=True
        )
        .first()
    )


    workplace_section = (
        AboutShowcaseSection.objects
        .filter(
            section_type="workplace",
            is_active=True
        )
        .first()
    )


    # ========================================================
    # 4. LEADERS
    #
    # 3 LEADERS PER SLIDE
    # ========================================================

    leaders = list(
        Leader.objects
        .filter(is_active=True)
        .order_by(
            "order",
            "id"
        )
    )


    leaders_slides = chunk_list(
        leaders,
        3
    )


    # ========================================================
    # 5. TEAM PHOTOS
    #
    # 1 TEAM PHOTO = 1 SLIDE
    # ========================================================

    team_photos = list(
        TeamPhoto.objects
        .filter(is_active=True)
        .order_by(
            "order",
            "id"
        )
    )


    # Team already represents one slide per object.
    # Still keeping team_slides separately so template naming
    # remains clear.

    team_slides = team_photos


    # ========================================================
    # 6. WORKPLACE
    #
    # 5 IMAGES PER SLIDE
    #
    # First image = LARGE
    # Remaining 4 = SMALL
    # ========================================================

    workplace_images = list(
        WorkplaceImage.objects
        .filter(is_active=True)
        .order_by(
            "order",
            "id"
        )
    )


    workplace_slides = chunk_list(
        workplace_images,
        5
    )


    # ========================================================
    # 7. CONTEXT
    # ========================================================

    context = {

        # About intro
        "about": about_data,

        # Story
        "company_story": company_story,


        # ========================
        # LEADERS
        # ========================

        "leaders_section": leaders_section,

        "leaders_slides": leaders_slides,

        "leaders_count": len(leaders),


        # ========================
        # TEAM
        # ========================

        "team_section": team_section,

        "team_slides": team_slides,

        "team_count": len(team_photos),


        # ========================
        # WORKPLACE
        # ========================

        "workplace_section": workplace_section,

        "workplace_slides": workplace_slides,

        "workplace_count": len(workplace_images),
    }


    return render(
        request,
        "about.html",
        context
    )