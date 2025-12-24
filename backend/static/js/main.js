const API_BASE_URL = '/api';

/**
 * Fetch and display all coffees on the menu page.
 */
async function loadMenu() {
    try {
        const response = await fetch(`${API_BASE_URL}/coffees`);
        if (!response.ok) throw new Error('Failed to fetch menu');
        const coffees = await response.json();
        
        const container = document.getElementById('coffee-list');
        if (!container) return;
        
        container.innerHTML = coffees.map(coffee => `
            <div class="coffee-card">
                <h3>${coffee.name}</h3>
                <p>${coffee.description}</p>
                <p><strong>Flavor:</strong> ${coffee.flavor}</p>
                <a href="/coffee-details?id=${coffee.id}" class="btn">View Recipe</a>
            </div>
        `).join('');
    } catch (err) {
        console.error(err);
        document.getElementById('coffee-list').innerHTML = '<p>Error loading menu.</p>';
    }
}

/**
 * Fetch and display details for a specific coffee.
 */
async function loadCoffeeDetails() {
    const urlParams = new URLSearchParams(window.location.search);
    const id = urlParams.get('id');
    
    if (!id) {
        document.getElementById('coffee-details').innerHTML = '<p>No coffee specified.</p>';
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/coffees/${id}`);
        if (!response.ok) throw new Error('Coffee not found');
        const coffee = await response.json();
        
        document.getElementById('coffee-name').textContent = coffee.name;
        document.getElementById('coffee-description').textContent = coffee.description;
        document.getElementById('coffee-ingredients').textContent = coffee.ingredients;
        document.getElementById('coffee-recipe').innerHTML = coffee.recipe.replace(/\n/g, '<br>');
        document.getElementById('coffee-rating').textContent = `Rating: ${coffee.rating}/5`;
    } catch (err) {
        console.error(err);
        document.getElementById('coffee-details').innerHTML = '<p>Error loading details.</p>';
    }
}

/**
 * Fetch and display top rated coffees.
 */
async function loadBestPicks() {
    try {
        const response = await fetch(`${API_BASE_URL}/top-coffees`);
        if (!response.ok) throw new Error('Failed to fetch top picks');
        const coffees = await response.json();
        
        const container = document.getElementById('best-picks-list');
        if (!container) return;
        
        container.innerHTML = coffees.map(coffee => `
            <div class="coffee-card" style="border: 2px solid gold;">
                <h3>⭐ ${coffee.name}</h3>
                <p>${coffee.description}</p>
                 <a href="/coffee-details?id=${coffee.id}" class="btn">View Details</a>
            </div>
        `).join('');
    } catch (err) {
        console.error(err);
        document.getElementById('best-picks-list').innerHTML = '<p>Error loading top picks.</p>';
    }
}

/**
 * Handle contact form submission.
 */
async function handleContactSubmit(event) {
    event.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const message = document.getElementById('message').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/feedback`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, email, message })
        });
        
        const result = await response.json();
        if (response.ok) {
            alert('Feedback sent successfully!');
            event.target.reset();
        } else {
            alert('Error: ' + result.error);
        }
    } catch (err) {
        console.error(err);
        alert('Failed to send feedback.');
    }
}

// Event Listeners based on page
document.addEventListener('DOMContentLoaded', () => {
    if (document.getElementById('coffee-list')) loadMenu();
    if (document.getElementById('coffee-details')) loadCoffeeDetails();
    if (document.getElementById('best-picks-list')) loadBestPicks();
    
    const contactForm = document.getElementById('contact-form');
    if (contactForm) contactForm.addEventListener('submit', handleContactSubmit);
});
