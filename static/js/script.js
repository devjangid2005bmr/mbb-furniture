 // ─── LOADER
  window.addEventListener('load', () => {
    setTimeout(() => {
      document.getElementById('loader').classList.add('hidden');
    }, 2000);
  });
 
  // ─── NAVBAR SCROLL
  window.addEventListener('scroll', () => {
    const nav = document.getElementById('navbar');
    nav.classList.toggle('scrolled', window.scrollY > 60);
  });
 
  // ─── COUNTER ANIMATION
  function animateCounters() {
    document.querySelectorAll('[data-count]').forEach(el => {
      const target = parseInt(el.dataset.count);
      const suffix = target >= 100 ? '+' : '+';
      let current = 0;
      const inc = target / 60;
      const timer = setInterval(() => {
        current += inc;
        if (current >= target) {
          current = target;
          clearInterval(timer);
        }
        el.textContent = Math.floor(current) + suffix;
      }, 25);
    });
  }
 
  // ─── SCROLL REVEAL
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('visible');
        // Trigger counters when hero stats visible
        if (e.target.closest('#hero')) animateCounters();
        revealObserver.unobserve(e.target);
      }
    });
  }, { threshold: 0.15 });
 
  document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
 
  // Trigger counter on load if hero is visible
  setTimeout(() => {
    if (window.scrollY < 200) animateCounters();
  }, 2200);
 
  // ─── PARALLAX HERO 3D
  const scene = document.getElementById('scene3d');
  if (scene) {
    document.addEventListener('mousemove', (e) => {
      const cx = window.innerWidth / 2;
      const cy = window.innerHeight / 2;
      const dx = (e.clientX - cx) / cx;
      const dy = (e.clientY - cy) / cy;
      scene.style.transform = `translateY(-50%) rotateY(${dx * 4}deg) rotateX(${-dy * 2}deg)`;
    });
  }
 
  // ─── TESTIMONIALS
  let currentT = 0;
  function setTestimonial(i) {
    document.querySelectorAll('.testimonial-item').forEach((el, idx) => {
      el.classList.toggle('active', idx === i);
    });
    document.querySelectorAll('.t-dot').forEach((d, idx) => {
      d.classList.toggle('active', idx === i);
    });
    currentT = i;
  }
  setInterval(() => {
    setTestimonial((currentT + 1) % 3);
  }, 5000);
 
  // ─── FORM SUBMIT
  function handleSubmit() {
    const btn = document.querySelector('.form-submit');
    btn.textContent = '✓ Enquiry Sent! We\'ll contact you soon.';
    btn.style.background = '#4CAF50';
    btn.style.color = 'white';
    setTimeout(() => {
      btn.textContent = 'Send Enquiry →';
      btn.style.background = '';
      btn.style.color = '';
    }, 3500);
  }
 
  // ─── MOBILE MENU
  function toggleMenu() {
    // Simple scroll to contact on mobile
    document.getElementById('contact').scrollIntoView({behavior:'smooth'});
  }
 
  // ─── GALLERY KEYBOARD HINT
  document.querySelectorAll('.gallery-item').forEach(item => {
    item.addEventListener('mouseenter', () => {
      document.querySelectorAll('.gallery-item').forEach(i => {
        i.style.filter = i === item ? 'brightness(1)' : 'brightness(0.5)';
      });
    });
    item.addEventListener('mouseleave', () => {
      document.querySelectorAll('.gallery-item').forEach(i => {
        i.style.filter = 'brightness(0.7)';
      });
    });
  });





// ===============================
// OUR STORY SLIDER
// ===============================

const slides = document.querySelectorAll(".story-slide");
const dots = document.querySelectorAll(".story-dot");

let currentSlide = 0;
let autoSlide;

// Agar ek hi slide hai to JS band
if (slides.length > 1) {

    function showSlide(index) {

        slides.forEach((slide) => {
            slide.classList.remove("active");
        });

        dots.forEach((dot) => {
            dot.classList.remove("active");
        });

        slides[index].classList.add("active");
        dots[index].classList.add("active");

        currentSlide = index;
    }

    function nextSlide() {

        let next = currentSlide + 1;

        if (next >= slides.length) {
            next = 0;
        }

        showSlide(next);

    }

    function startSlider() {

        autoSlide = setInterval(nextSlide, 5000);

    }

    function stopSlider() {

        clearInterval(autoSlide);

    }

    dots.forEach((dot, index) => {

        dot.addEventListener("click", () => {

            stopSlider();

            showSlide(index);

            startSlider();

        });

    });

    const section = document.querySelector("#our-story");

    section.addEventListener("mouseenter", stopSlider);

    section.addEventListener("mouseleave", startSlider);

    showSlide(0);

    startSlider();

}