document.addEventListener('DOMContentLoaded', function() {
    const randomVerseBtn = document.getElementById('random-verse-btn');
    const translateBtn = document.getElementById('translate-btn');
    const verseCard = document.querySelector('.verse-card');
    

    translateBtn.addEventListener('click', function() {
        // Set URL parameter to indicate translation is needed
        console.log('Translate button clicked');
        const url = new URL(window.location.href);
        url.searchParams.set('translate', 'true');
        window.location.href = url.toString();
        // Send signal to translate verse to English
        localStorage.setItem('translateToEnglish', 'true');        
    });
    // Add loading animation
    randomVerseBtn.addEventListener('click', function() {
        // Add loading state
        this.innerHTML = '<span class="btn-icon">⏳</span>Loading...';
        this.disabled = true;
        
        // Add fade-out animation
        verseCard.style.opacity = '0.5';
        verseCard.style.transition = 'opacity 0.3s ease';
        
        // Simulate loading (in real app, this would be a fetch request)
        setTimeout(() => {
            // Reload the page to get a new random verse
            window.location.reload();
        }, 1000);
    });
    
    // Add hover effects
    const verseElements = document.querySelectorAll('.verse-card, .btn-primary');
    verseElements.forEach(element => {
        element.addEventListener('mouseenter', function() {
            this.style.cursor = 'pointer';
        });
        
        element.addEventListener('mouseleave', function() {
            this.style.cursor = 'default';
        });
    });
    
    // Add keyboard shortcut (R for random)
    document.addEventListener('keydown', function(event) {
        if (event.key === 'r' || event.key === 'R') {
            randomVerseBtn.click();
        }
    });
    
    // Add animation to verse card
    setTimeout(() => {
        verseCard.style.transform = 'translateY(0)';
        verseCard.style.opacity = '1';
    }, 100);
    
    // Initialize card animation
    verseCard.style.transform = 'translateY(20px)';
    verseCard.style.opacity = '0';
    verseCard.style.transition = 'all 0.6s ease-out';
});

// Function to share verse (optional)
function shareVerse() {
    if (navigator.share) {
        navigator.share({
            title: 'Quran Verse of the Day',
            text: document.querySelector('.arabic-verse').textContent,
            url: window.location.href
        })
        .catch(error => console.log('Error sharing:', error));
    } else {
        alert('Web Share API not supported in your browser');
    }
}