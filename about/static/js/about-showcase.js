document.addEventListener("DOMContentLoaded", () => {

    /* =========================================================
       ABOUT SHOWCASE
       - Tabs
       - Multiple independent carousels
       - Autoplay
       - Prev / Next
       - Dots
       - Counter
       - Leader stack -> spread animation
    ========================================================= */


    const showcase = document.querySelector("#about-showcase");

    // About showcase page par nahi hai to JS yahin stop.
    if (!showcase) return;


    /* =========================================================
       1. TABS
    ========================================================= */

    const tabs = showcase.querySelectorAll("[data-showcase-tab]");
    const panels = showcase.querySelectorAll("[data-showcase-panel]");


    function activateTab(tabName) {

        // -----------------------------
        // Tab active class
        // -----------------------------

        tabs.forEach((tab) => {

            const isActive =
                tab.dataset.showcaseTab === tabName;

            tab.classList.toggle("active", isActive);

        });


        // -----------------------------
        // Panel active class
        // -----------------------------

        panels.forEach((panel) => {

            const isActive =
                panel.dataset.showcasePanel === tabName;

            panel.classList.toggle("active", isActive);

        });


        // -----------------------------
        // Leaders animation
        // If Leaders tab opened
        // -----------------------------

        if (tabName === "leaders") {

            const leadersPanel = showcase.querySelector(
                '[data-showcase-panel="leaders"]'
            );

            if (leadersPanel) {

                const activeLeaderSlide =
                    leadersPanel.querySelector(
                        ".leader-slide.active"
                    );

                if (activeLeaderSlide) {
                    animateLeaderSlide(activeLeaderSlide);
                }

            }

        }

    }


    tabs.forEach((tab) => {

        tab.addEventListener("click", () => {

            const tabName =
                tab.dataset.showcaseTab;

            activateTab(tabName);

        });

    });



    /* =========================================================
       2. LEADER STACK -> SPREAD
    ========================================================= */
function animateLeaderSlide(slide) {

    if (!slide) return;

    slide.classList.remove("spread");

    const observer = new IntersectionObserver(
        (entries) => {

            entries.forEach((entry) => {

                if (entry.isIntersecting) {

                    setTimeout(() => {

                        slide.classList.add("spread");

                    }, 150);

                } else {

                    /*
                    Section viewport se bahar jaane par
                    cards wapas stack ho jayenge.

                    Isliye dubara scroll karne par
                    animation repeat hogi.
                    */

                    slide.classList.remove("spread");

                }

            });

        },

        {
            /*
            Section roughly middle region me
            pahunchne par animation start.
            */
            root: null,

            rootMargin: "-25% 0px -25% 0px",

            threshold: 0.25
        }
    );

    observer.observe(slide);
}
    /* =========================================================
       3. CAROUSEL CLASS
    ========================================================= */

    class PremiumCarousel {

        constructor(element) {

            this.carousel = element;

            this.slides = Array.from(
                element.querySelectorAll("[data-slide]")
            );

            this.prevButton =
                element.querySelector("[data-carousel-prev]");

            this.nextButton =
                element.querySelector("[data-carousel-next]");

            this.dots = Array.from(
                element.querySelectorAll("[data-carousel-dot]")
            );

            this.counter =
                element.querySelector("[data-current-slide]");


            // -----------------------------------------
            // Current slide
            // -----------------------------------------

            this.currentIndex = 0;


            // -----------------------------------------
            // Autoplay setting
            // -----------------------------------------

            this.autoplay =
                element.dataset.autoplay === "true";


            // -----------------------------------------
            // Interval
            // HTML:
            // data-interval="6500"
            // -----------------------------------------

            this.interval = Number(
                element.dataset.interval
            ) || 6500;


            this.timer = null;


            // -----------------------------------------
            // Prevent multiple transitions
            // -----------------------------------------

            this.isChanging = false;


            // -----------------------------------------
            // Touch coordinates
            // -----------------------------------------

            this.touchStartX = 0;
            this.touchEndX = 0;


            this.init();

        }



        /* =====================================================
           INIT
        ===================================================== */

        init() {

            if (!this.slides.length) {
                return;
            }


            // Find active slide from HTML
            const activeIndex =
                this.slides.findIndex(
                    slide => slide.classList.contains("active")
                );


            if (activeIndex !== -1) {
                this.currentIndex = activeIndex;
            }


            // Initial UI
            this.updateUI();


            // Buttons
            this.bindControls();


            // Pause on hover
            this.bindHover();


            // Touch swipe
            this.bindTouch();


            // Visibility API
            this.bindVisibility();


            // Initial leader animation
            const activeSlide =
                this.slides[this.currentIndex];

            if (
                activeSlide &&
                activeSlide.classList.contains("leader-slide")
            ) {

                animateLeaderSlide(activeSlide);

            }


            // Start autoplay
            this.startAutoplay();

        }



        /* =====================================================
           SHOW SLIDE
        ===================================================== */

        showSlide(index, userInteraction = false) {

            if (this.slides.length <= 1) {
                return;
            }


            if (this.isChanging) {
                return;
            }


            // -----------------------------------------
            // Infinite loop
            // -----------------------------------------

            if (index >= this.slides.length) {

                index = 0;

            } else if (index < 0) {

                index = this.slides.length - 1;

            }


            // Same slide
            if (index === this.currentIndex) {
                return;
            }


            this.isChanging = true;


            const oldSlide =
                this.slides[this.currentIndex];

            const newSlide =
                this.slides[index];


            // -----------------------------------------
            // Remove old active
            // -----------------------------------------

            oldSlide.classList.remove(
                "active",
                "spread"
            );


            // -----------------------------------------
            // Set new index
            // -----------------------------------------

            this.currentIndex = index;


            // -----------------------------------------
            // New active
            // -----------------------------------------

            newSlide.classList.add("active");


            // -----------------------------------------
            // Leaders animation
            // -----------------------------------------

            if (
                newSlide.classList.contains("leader-slide")
            ) {

                animateLeaderSlide(newSlide);

            }


            // -----------------------------------------
            // Update dots + counter
            // -----------------------------------------

            this.updateUI();


            // -----------------------------------------
            // Unlock
            // -----------------------------------------

            setTimeout(() => {

                this.isChanging = false;

            }, 750);


            // -----------------------------------------
            // User clicked/swiped:
            // reset autoplay timer
            // -----------------------------------------

            if (userInteraction) {

                this.restartAutoplay();

            }

        }



        /* =====================================================
           NEXT
        ===================================================== */

        next(userInteraction = false) {

            this.showSlide(
                this.currentIndex + 1,
                userInteraction
            );

        }



        /* =====================================================
           PREVIOUS
        ===================================================== */

        previous(userInteraction = false) {

            this.showSlide(
                this.currentIndex - 1,
                userInteraction
            );

        }



        /* =====================================================
           DOT / COUNTER UPDATE
        ===================================================== */

        updateUI() {

            // -------------------------
            // Dots
            // -------------------------

            this.dots.forEach((dot, index) => {

                dot.classList.toggle(
                    "active",
                    index === this.currentIndex
                );


                dot.setAttribute(
                    "aria-current",
                    index === this.currentIndex
                        ? "true"
                        : "false"
                );

            });


            // -------------------------
            // Counter
            // 1 -> 01
            // 2 -> 02
            // -------------------------

            if (this.counter) {

                const number =
                    this.currentIndex + 1;

                this.counter.textContent =
                    String(number).padStart(2, "0");

            }

        }



        /* =====================================================
           CONTROLS
        ===================================================== */

        bindControls() {

            // -------------------------
            // Previous
            // -------------------------

            if (this.prevButton) {

                this.prevButton.addEventListener(
                    "click",
                    () => {

                        this.previous(true);

                    }
                );

            }


            // -------------------------
            // Next
            // -------------------------

            if (this.nextButton) {

                this.nextButton.addEventListener(
                    "click",
                    () => {

                        this.next(true);

                    }
                );

            }


            // -------------------------
            // Dots
            // -------------------------

            this.dots.forEach((dot) => {

                dot.addEventListener(
                    "click",
                    () => {

                        const index =
                            Number(
                                dot.dataset.carouselDot
                            );


                        if (
                            Number.isInteger(index)
                        ) {

                            this.showSlide(
                                index,
                                true
                            );

                        }

                    }
                );

            });

        }



        /* =====================================================
           AUTOPLAY
        ===================================================== */

        startAutoplay() {

            // Disabled
            if (!this.autoplay) {
                return;
            }


            // Only one slide
            if (this.slides.length <= 1) {
                return;
            }


            // Clear old timer
            this.stopAutoplay();


            this.timer = setInterval(
                () => {

                    this.next(false);

                },
                this.interval
            );

        }



        stopAutoplay() {

            if (this.timer) {

                clearInterval(this.timer);

                this.timer = null;

            }

        }



        restartAutoplay() {

            this.stopAutoplay();

            this.startAutoplay();

        }



        /* =====================================================
           HOVER PAUSE

           Mouse card/slider par:
           autoplay temporarily stop.

           Mouse bahar:
           autoplay continue.
        ===================================================== */

        bindHover() {

            this.carousel.addEventListener(
                "mouseenter",
                () => {

                    this.stopAutoplay();

                }
            );


            this.carousel.addEventListener(
                "mouseleave",
                () => {

                    this.startAutoplay();

                }
            );

        }



        /* =====================================================
           TOUCH SWIPE

           Mobile:
           swipe left  -> next
           swipe right -> previous
        ===================================================== */

        bindTouch() {

            const viewport =
                this.carousel.querySelector(
                    ".carousel-viewport"
                );


            if (!viewport) return;


            viewport.addEventListener(
                "touchstart",
                (event) => {

                    this.touchStartX =
                        event.changedTouches[0].screenX;

                },
                {
                    passive: true
                }
            );


            viewport.addEventListener(
                "touchend",
                (event) => {

                    this.touchEndX =
                        event.changedTouches[0].screenX;


                    this.handleSwipe();

                },
                {
                    passive: true
                }
            );

        }



        /* =====================================================
           HANDLE SWIPE
        ===================================================== */

        handleSwipe() {

            const distance =
                this.touchStartX -
                this.touchEndX;


            // Minimum movement
            const threshold = 45;


            // Swipe left
            if (distance > threshold) {

                this.next(true);

            }


            // Swipe right
            else if (distance < -threshold) {

                this.previous(true);

            }

        }



        /* =====================================================
           TAB / BROWSER VISIBILITY

           User dusre browser tab me gaya:
           autoplay stop.

           Wapas:
           autoplay restart.
        ===================================================== */

        bindVisibility() {

            document.addEventListener(
                "visibilitychange",
                () => {

                    if (document.hidden) {

                        this.stopAutoplay();

                    } else {

                        this.startAutoplay();

                    }

                }
            );

        }

    }



    /* =========================================================
       4. INITIALIZE ALL CAROUSELS

       Automatically finds:

       Leaders carousel
       Team carousel
       Workplace carousel
    ========================================================= */

    const carousels =
        showcase.querySelectorAll("[data-carousel]");


    carousels.forEach((carousel) => {

        new PremiumCarousel(carousel);

    });



    /* =========================================================
       5. INITIAL ACTIVE TAB
    ========================================================= */

    const initialActiveTab =
        showcase.querySelector(
            ".showcase-tab.active"
        );


    if (initialActiveTab) {

        activateTab(
            initialActiveTab.dataset.showcaseTab
        );

    }

});