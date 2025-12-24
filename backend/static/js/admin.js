const API_URL = '/api/coffees';

// Fetch and display coffees
async function loadCoffees() {
    try {
        const response = await fetch(API_URL);
        const coffees = await response.json();
        
        const tbody = document.querySelector('#coffee-table tbody');
        tbody.innerHTML = '';
        
        coffees.forEach(coffee => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${coffee.id}</td>
                <td>${coffee.name}</td>
                <td>${coffee.rating}/5</td>
                <td>
                    <button class="btn btn-primary" onclick="editCoffee(${coffee.id})">Edit</button>
                    <button class="btn btn-danger" onclick="deleteCoffee(${coffee.id})">Delete</button>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error('Error loading coffees:', err);
    }
}

// Handle form submit (Create or Update)
document.getElementById('coffee-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const id = document.getElementById('coffee-id').value;
    const method = id ? 'PUT' : 'POST';
    const url = id ? `${API_URL}/${id}` : API_URL;
    
    const data = {
        name: document.getElementById('name').value,
        description: document.getElementById('description').value,
        flavor: document.getElementById('flavor').value,
        ingredients: document.getElementById('ingredients').value,
        recipe: document.getElementById('recipe').value,
        rating: document.getElementById('rating').value
    };
    
    try {
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            alert(id ? 'Updated successfully' : 'Added successfully');
            resetForm();
            loadCoffees();
        } else {
            alert('Error saving coffee');
        }
    } catch (err) {
        console.error(err);
    }
});

// Edit coffee - Populate form
async function editCoffee(id) {
    try {
        const response = await fetch(`${API_URL}/${id}`);
        const coffee = await response.json();
        
        document.getElementById('coffee-id').value = coffee.id;
        document.getElementById('name').value = coffee.name;
        document.getElementById('description').value = coffee.description;
        document.getElementById('flavor').value = coffee.flavor;
        document.getElementById('ingredients').value = coffee.ingredients;
        document.getElementById('recipe').value = coffee.recipe;
        document.getElementById('rating').value = coffee.rating;
        
        window.scrollTo(0, 0); // Scroll to form
    } catch (err) {
        console.error(err);
    }
}

// Delete coffee
async function deleteCoffee(id) {
    if (!confirm('Are you sure you want to delete this coffee?')) return;
    
    try {
        const response = await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
        if (response.ok) {
            loadCoffees();
        } else {
            alert('Error deleting coffee');
        }
    } catch (err) {
        console.error(err);
    }
}

function resetForm() {
    document.getElementById('coffee-form').reset();
    document.getElementById('coffee-id').value = '';
}

// Load on start
loadCoffees();
