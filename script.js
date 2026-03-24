document.addEventListener('DOMContentLoaded', () => {
    // Mobile Menu Toggle
    const menuToggle = document.querySelector('.menu-toggle');
    const navMenu = document.querySelector('.nav-menu');

    if (menuToggle) {
        menuToggle.addEventListener('click', () => {
            menuToggle.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
    }

    // Sticky Header
    const header = document.querySelector('.header');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // Check initial scroll position
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    }

    // Scroll Animations
    const fadeElements = document.querySelectorAll('.fade-up');
    
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.15
    };

    const fadeObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    fadeElements.forEach(el => {
        fadeObserver.observe(el);
    });

    // Auto-scroll Testimonials
    const testimonialGrid = document.querySelector('.testimonial-grid');
    if (testimonialGrid) {
        let scrollInterval;
        let isInteracting = false;

        const startScroll = () => {
            if (scrollInterval) clearInterval(scrollInterval);
            scrollInterval = setInterval(() => {
                if (isInteracting) return;
                
                const item = testimonialGrid.querySelector('.testimonial-item');
                if (!item) return;

                const gap = 32; // 2rem
                const itemWidth = item.offsetWidth + gap;
                const maxScroll = testimonialGrid.scrollWidth - testimonialGrid.clientWidth;
                
                if (testimonialGrid.scrollLeft >= maxScroll - 15) {
                    // Reached the end, smooth scroll back to the start
                    testimonialGrid.scrollTo({ left: 0, behavior: 'smooth' });
                } else {
                    // Scroll right by exactly one item width
                    testimonialGrid.scrollBy({ left: itemWidth, behavior: 'smooth' });
                }
            }, 3000);
        };

        startScroll();

        // Pause on interaction
        testimonialGrid.addEventListener('mouseenter', () => isInteracting = true);
        testimonialGrid.addEventListener('mouseleave', () => isInteracting = false);
        testimonialGrid.addEventListener('touchstart', () => isInteracting = true, {passive: true});
        testimonialGrid.addEventListener('touchend', () => {
            setTimeout(() => { isInteracting = false; }, 2000); // Wait 2s before resuming scroll
        });
    }
});
