// Preloader Logic
const preloader = document.getElementById('preloader');
if (preloader) {
    if (!sessionStorage.getItem('samman_loaded')) {
        // First time visit in this session
        document.body.style.overflow = 'hidden'; // prevent scrolling while loading
        window.addEventListener('load', () => {
            setTimeout(() => {
                preloader.classList.add('hidden');
                document.body.style.overflow = '';
                sessionStorage.setItem('samman_loaded', 'true');
            }, 800); // minimum 800ms to show the cool animation
        });
    } else {
        // Already visited, hide immediately
        preloader.style.display = 'none';
    }
}

document.addEventListener('DOMContentLoaded', () => {
    // Initialize AOS Animation
    AOS.init({
        once: true, // whether animation should happen only once - while scrolling down
        offset: 100, // offset (in px) from the original trigger point
        easing: 'ease-out-cubic',
    });

    // Navbar Scroll Effect
    const navbar = document.getElementById('navbar');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
    
    // Check initial scroll position
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    }

    // Optional Parallax Effect for Hero Background
    const heroBg = document.querySelector('.hero-bg img');
    window.addEventListener('scroll', () => {
        const scrolled = window.pageYOffset;
        if(heroBg && scrolled < window.innerHeight) {
            heroBg.style.transform = `translateY(${scrolled * 0.4}px) scale(1.05)`;
        }
    });

    // Mobile Menu Toggle
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navLinks = document.querySelector('.nav-links');

    if(mobileToggle) {
        mobileToggle.addEventListener('click', () => {
            mobileToggle.classList.toggle('active');
            navLinks.classList.toggle('active');
        });
    }

    // Category Filtering Logic
    const filterBtns = document.querySelectorAll('.cat-pill');
    const menuItems = document.querySelectorAll('.menu-item-card, .menu-section-title, .menu-sub-title');

    if(filterBtns.length > 0 && menuItems.length > 0) {
        filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                // Remove active class from all
                filterBtns.forEach(b => b.classList.remove('active'));
                // Add to clicked
                btn.classList.add('active');

                const filterValue = btn.getAttribute('data-filter');

                menuItems.forEach(item => {
                    if(filterValue === 'all' || item.getAttribute('data-category') === filterValue) {
                        item.style.display = 'block';
                    } else {
                        item.style.display = 'none';
                    }
                });
            });
        });
    }

    // Dynamic Store Status Logic
    const badges = document.querySelectorAll('.loc-card-header .badge, .loc-card-header .loc-badge');
    if(badges.length > 0) {
        const now = new Date();
        const utc = now.getTime() + (now.getTimezoneOffset() * 60000);
        const wib = new Date(utc + (3600000 * 7)); // UTC+7
        const hours = wib.getHours();
        
        // Buka 09:00 - 21:00 WIB
        const isOpen = hours >= 9 && hours < 21;
        
        badges.forEach(badge => {
            if (isOpen) {
                badge.textContent = 'Buka';
                badge.classList.remove('status-closed');
            } else {
                badge.textContent = 'Tutup';
                badge.classList.add('status-closed');
            }
        });
    }
});
