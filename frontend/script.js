const productGrid = document.getElementById('productGrid');
const searchInput = document.getElementById('searchInput');
const searchBtn = document.getElementById('searchBtn');
const resultsTitle = document.getElementById('resultsTitle');

// Auth State
const token = localStorage.getItem('authToken');
const username = localStorage.getItem('username');

// Update Header UI
function updateHeader() {
    const nav = document.querySelector('nav');
    if (!nav) return; // Not on main page

    if (token) {
        nav.innerHTML = `
            <span style="margin-right: 15px; color: var(--text-secondary);">Hi, ${username}</span>
            <button class="icon-btn" onclick="logout()"><i class="fa-solid fa-sign-out-alt"></i></button>
        `;
    } else {
        nav.innerHTML = `
            <a href="login.html" class="primary-btn" style="text-decoration: none; padding: 8px 20px; font-size: 0.9rem;">Login</a>
        `;
    }
}

function logout() {
    localStorage.removeItem('authToken');
    localStorage.removeItem('username');
    window.location.reload();
}

// Auth API Calls
async function login(username, password) {
    const query = `
        mutation {
            tokenAuth(username: "${username}", password: "${password}") {
                token
            }
        }
    `;

    const result = await fetchGraphQL(query);
    if (result.data && result.data.tokenAuth) {
        localStorage.setItem('authToken', result.data.tokenAuth.token);
        localStorage.setItem('username', username);
        window.location.href = 'front.html';
    } else {
        throw new Error('Login failed');
    }
}

async function register(username, email, password) {
    const query = `
        mutation {
            createUser(username: "${username}", email: "${email}", password: "${password}") {
                user {
                    id
                    username
                }
            }
        }
    `;

    const result = await fetchGraphQL(query);
    if (result.data && result.data.createUser) {
        // Auto login after register
        await login(username, password);
    } else {
        throw new Error('Registration failed');
    }
}

async function fetchGraphQL(query) {
    try {
        const response = await fetch('http://127.0.0.1:8000/graphql', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                ...(token ? { 'Authorization': `JWT ${token}` } : {})
            },
            body: JSON.stringify({ query }),
        });
        const json = await response.json();
        if (json.errors) {
            console.error('GraphQL Errors:', json.errors);
            alert('Error: ' + json.errors[0].message);
        }
        return json;
    } catch (error) {
        console.error('Network Error:', error);
        alert('Network Error: Check console for details');
        return { errors: [error] };
    }
}

async function fetchProducts(search = "") {
    const query = `
        query {
            searchProducts(search: "${search}") {
                name
                price
                market
                imageUrl
                link
            }
        }
    `;

    const result = await fetchGraphQL(query);
    return result.data ? result.data.searchProducts : [];
}

function renderProducts(items) {
    if (!productGrid) return; // Not on main page

    productGrid.innerHTML = '';

    if (items.length === 0) {
        productGrid.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: var(--text-secondary);">No products found. (Ensure backend is running)</p>';
        return;
    }

    items.forEach(product => {
        const card = document.createElement('div');
        card.className = 'product-card';

        const imageSrc = product.imageUrl || 'https://via.placeholder.com/300x200?text=No+Image';

        card.innerHTML = `
            <div class="store-badge">${product.market}</div>
            <img src="${imageSrc}" alt="${product.name}" class="card-image">
            <div class="card-content">
                <h3 class="product-title">${product.name}</h3>
                <div class="product-price">${product.price.toLocaleString()} TL</div>
                <a href="${product.link}" target="_blank" class="view-btn" style="display:block; text-align:center; text-decoration:none;">View Deal</a>
            </div>
        `;

        productGrid.appendChild(card);
    });
}

// Event Listeners for Login Page
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');

if (loginForm) {
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const user = document.getElementById('loginUsername').value;
        const pass = document.getElementById('loginPassword').value;
        try {
            await login(user, pass);
        } catch (err) {
            document.getElementById('loginError').style.display = 'block';
        }
    });
}

if (registerForm) {
    registerForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const user = document.getElementById('regUsername').value;
        const email = document.getElementById('regEmail').value;
        const pass = document.getElementById('regPassword').value;
        try {
            await register(user, email, pass);
        } catch (err) {
            document.getElementById('registerError').style.display = 'block';
        }
    });
}

// Initial Load
document.addEventListener('DOMContentLoaded', () => {
    updateHeader();
    if (productGrid) {
        fetchProducts().then(renderProducts);
    }
});

// Search Functionality
async function handleSearch() {
    if (!searchInput) return;
    const query = searchInput.value;
    resultsTitle.textContent = query ? `Search Results for "${query}"` : 'Trending Products';

    productGrid.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: var(--text-secondary);">Loading...</p>';

    const products = await fetchProducts(query);
    renderProducts(products);
}

if (searchBtn) {
    searchBtn.addEventListener('click', handleSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleSearch();
    });
}

// Animation Observer
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, { threshold: 0.1 });
