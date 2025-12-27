// ============================================
// DAILY CONSISTENCY TRACKER - JavaScript
// Handles form submission, star rating, and log display
// ============================================

document.addEventListener('DOMContentLoaded', function () {
    // Get DOM elements
    const dailyForm = document.getElementById('dailyForm');
    const dateInput = document.getElementById('date');
    const ratingInput = document.getElementById('day_rating');
    const ratingText = document.getElementById('rating-text');
    const stars = document.querySelectorAll('.star');
    const messageDiv = document.getElementById('message');
    const logoutBtn = document.getElementById('logoutBtn');

    // ============================================
    // INITIALIZE PAGE
    // ============================================

    // Set today's date automatically
    const today = new Date().toISOString().split('T')[0];
    dateInput.value = today;

    // Load recent logs
    loadRecentLogs();

    // Load AI suggestions
    loadSuggestions();

    // ============================================
    // STAR RATING FUNCTIONALITY
    // ============================================

    stars.forEach(star => {
        // Hover effect
        star.addEventListener('mouseenter', function () {
            const value = parseInt(this.getAttribute('data-value'));
            highlightStars(value);
        });

        // Click to select rating
        star.addEventListener('click', function () {
            const value = parseInt(this.getAttribute('data-value'));
            ratingInput.value = value;
            highlightStars(value);
            updateRatingText(value);
        });
    });

    // Reset stars on mouse leave
    document.querySelector('.star-rating').addEventListener('mouseleave', function () {
        const currentRating = parseInt(ratingInput.value);
        if (currentRating > 0) {
            highlightStars(currentRating);
        } else {
            highlightStars(0);
        }
    });

    // Highlight stars up to given value
    function highlightStars(value) {
        stars.forEach((star, index) => {
            if (index < value) {
                star.classList.add('active');
            } else {
                star.classList.remove('active');
            }
        });
    }

    // Update rating text
    function updateRatingText(value) {
        const texts = {
            1: 'Poor day',
            2: 'Below average',
            3: 'Average day',
            4: 'Good day',
            5: 'Excellent day!'
        };
        ratingText.textContent = texts[value] || 'Select a rating';
    }

    // ============================================
    // FORM SUBMISSION
    // ============================================

    dailyForm.addEventListener('submit', async function (e) {
        e.preventDefault();

        // Validate rating is selected
        if (ratingInput.value === '0' || ratingInput.value === '') {
            showMessage('Please select a day rating', 'error');
            return;
        }

        // Collect form data
        const formData = {
            date: dateInput.value,
            study_time: document.getElementById('study_time').value,
            playing_time: document.getElementById('playing_time').value,
            screen_time: document.getElementById('screen_time').value,
            video_work: document.getElementById('video_work').value,
            workout: document.getElementById('workout').value,
            day_rating: ratingInput.value,
            notes: document.getElementById('notes').value
        };

        try {
            // Send data to backend
            const response = await fetch('/api/add_daily_log', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (data.success) {
                showMessage(data.message, 'success');
                // Reload recent logs and suggestions
                loadRecentLogs();
                loadSuggestions();
                // Optionally reset form (except date)
                // dailyForm.reset();
                // dateInput.value = today;
            } else {
                showMessage(data.message || 'Failed to save log', 'error');
            }
        } catch (error) {
            showMessage('Error connecting to server', 'error');
            console.error('Submit error:', error);
        }
    });

    // ============================================
    // LOAD RECENT LOGS
    // ============================================

    async function loadRecentLogs() {
        const logsContainer = document.getElementById('recentLogs');
        logsContainer.innerHTML = '<p class="loading">Loading...</p>';

        try {
            const response = await fetch('/api/get_logs');
            const data = await response.json();

            if (data.success && data.logs.length > 0) {
                // Display logs
                logsContainer.innerHTML = '';
                data.logs.forEach(log => {
                    const logElement = createLogElement(log);
                    logsContainer.appendChild(logElement);
                });
            } else {
                logsContainer.innerHTML = '<p class="loading">No logs yet. Start tracking today!</p>';
            }
        } catch (error) {
            logsContainer.innerHTML = '<p class="loading">Error loading logs</p>';
            console.error('Load logs error:', error);
        }
    }

    // Create HTML element for a log
    function createLogElement(log) {
        const div = document.createElement('div');
        div.className = 'log-item';

        // Format date nicely
        const date = new Date(log.date);
        const formattedDate = date.toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });

        // Create star display
        const stars = '⭐'.repeat(log.day_rating);

        div.innerHTML = `
            <div class="log-date">${formattedDate}</div>
            <div class="log-details">
                <div class="log-detail">
                    <strong>Study Time:</strong>
                    <span>${log.study_time} minutes</span>
                </div>
                <div class="log-detail">
                    <strong>Playing Time:</strong>
                    <span>${log.playing_time} minutes</span>
                </div>
                <div class="log-detail">
                    <strong>Screen Time:</strong>
                    <span>${log.screen_time} minutes</span>
                </div>
                <div class="log-detail">
                    <strong>Video Work:</strong>
                    <span>${log.video_work}</span>
                </div>
                <div class="log-detail">
                    <strong>Workout:</strong>
                    <span>${log.workout}</span>
                </div>
                <div class="log-detail">
                    <strong>Rating:</strong>
                    <span>${stars}</span>
                </div>
            </div>
            ${log.notes ? `<div class="log-notes">"${log.notes}"</div>` : ''}
        `;

        return div;
    }

    // ============================================
    // LOAD AI SUGGESTIONS
    // ============================================

    async function loadSuggestions() {
        const suggestionsContainer = document.getElementById('suggestionsContainer');
        suggestionsContainer.innerHTML = '<p class="loading">Loading insights...</p>';

        try {
            const response = await fetch('/api/get_suggestions');
            const data = await response.json();

            if (data.success) {
                const suggestions = data.suggestions;
                suggestionsContainer.innerHTML = '';

                // Display good habits
                if (suggestions.good_habits.length > 0) {
                    const goodSection = document.createElement('div');
                    goodSection.className = 'suggestions-section';
                    goodSection.innerHTML = '<h3 class="suggestion-heading good">✅ Keep It Up!</h3>';

                    suggestions.good_habits.forEach(habit => {
                        const item = document.createElement('div');
                        item.className = 'suggestion-item good-habit';
                        item.innerHTML = `<span class="suggestion-icon">${habit.icon}</span> ${habit.text}`;
                        goodSection.appendChild(item);
                    });

                    suggestionsContainer.appendChild(goodSection);
                }

                // Display areas to improve
                if (suggestions.needs_improvement.length > 0) {
                    const improveSection = document.createElement('div');
                    improveSection.className = 'suggestions-section';
                    improveSection.innerHTML = '<h3 class="suggestion-heading improve">📈 Areas to Improve</h3>';

                    suggestions.needs_improvement.forEach(item => {
                        const itemEl = document.createElement('div');
                        itemEl.className = 'suggestion-item needs-improvement';
                        itemEl.innerHTML = `<span class="suggestion-icon">${item.icon}</span> ${item.text}`;
                        improveSection.appendChild(itemEl);
                    });

                    suggestionsContainer.appendChild(improveSection);
                }

                // Display tips
                if (suggestions.tips.length > 0) {
                    const tipsSection = document.createElement('div');
                    tipsSection.className = 'suggestions-section';
                    tipsSection.innerHTML = '<h3 class="suggestion-heading tips">💡 Personalized Tips</h3>';

                    suggestions.tips.forEach(tip => {
                        const tipEl = document.createElement('div');
                        tipEl.className = 'suggestion-item tip';
                        tipEl.innerHTML = `<span class="suggestion-icon">${tip.icon}</span> ${tip.text}`;
                        tipsSection.appendChild(tipEl);
                    });

                    suggestionsContainer.appendChild(tipsSection);
                }

                // If no suggestions at all
                if (suggestions.good_habits.length === 0 &&
                    suggestions.needs_improvement.length === 0 &&
                    suggestions.tips.length === 0) {
                    suggestionsContainer.innerHTML = '<p class="loading">Keep tracking to get personalized insights!</p>';
                }
            } else {
                suggestionsContainer.innerHTML = '<p class="loading">Unable to load suggestions</p>';
            }
        } catch (error) {
            suggestionsContainer.innerHTML = '<p class="loading">Error loading suggestions</p>';
            console.error('Load suggestions error:', error);
        }
    }

    // ============================================
    // LOGOUT
    // ============================================

    logoutBtn.addEventListener('click', async function () {
        try {
            const response = await fetch('/api/logout', {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {
                window.location.href = '/login';
            }
        } catch (error) {
            console.error('Logout error:', error);
        }
    });

    // ============================================
    // HELPER FUNCTIONS
    // ============================================

    // Show message to user
    function showMessage(text, type) {
        messageDiv.textContent = text;
        messageDiv.className = 'message ' + type;
        messageDiv.style.display = 'block';

        // Auto-hide success messages after 5 seconds
        if (type === 'success') {
            setTimeout(() => {
                messageDiv.style.display = 'none';
            }, 5000);
        }
    }
});
