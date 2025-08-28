// Initialize Swiper for featured news slider
document.addEventListener('DOMContentLoaded', function() {
    // Check if the featured slider element exists
    const featuredSlider = document.querySelector('.featured-slider');
    if (featuredSlider) {
        const swiper = new Swiper('.featured-slider', {
            // Optional parameters
            loop: true,
            autoplay: {
                delay: 5000,
                disableOnInteraction: false,
            },
            effect: 'fade',
            fadeEffect: {
                crossFade: true
            },
            // Navigation arrows
            navigation: {
                nextEl: '.swiper-button-next',
                prevEl: '.swiper-button-prev',
            },
        });
    }
});