const API_URL = 'http://localhost:8000/graphql/'

async function fetchGraphQL(query, variables = {}) {
    const headers = {
        'Content-Type': 'application/json',
    }

    const token = localStorage.getItem('token')
    if (token) {
        headers['Authorization'] = `JWT ${token}`
    }

    const response = await fetch(API_URL, {
        method: 'POST',
        headers: headers,
        body: JSON.stringify({
            query,
            variables,
        }),
    })

    return response.json()
}

export async function fetchProducts(search = "", category = "", minPrice = null, maxPrice = null, markets = [], sortBy = null) {
    const query = `
        query SearchProducts($search: String, $category: String, $minPrice: Float, $maxPrice: Float, $markets: [String], $sortBy: String) {
            searchProducts(search: $search, category: $category, minPrice: $minPrice, maxPrice: $maxPrice, markets: $markets, sortBy: $sortBy) {
                name
                price
                market
                imageUrl
                link
                category
            }
        }
    `

    const variables = {
        search,
        category: category || undefined,
        minPrice: minPrice !== null && minPrice !== undefined ? parseFloat(minPrice) : undefined,
        maxPrice: maxPrice !== null && maxPrice !== undefined ? parseFloat(maxPrice) : undefined,
        markets: markets && markets.length > 0 ? markets : undefined,
        sortBy: sortBy || undefined
    }

    const result = await fetchGraphQL(query, variables);
    return result.data ? result.data.searchProducts : [];
}

export async function login(username, password) {
    const query = `
        mutation {
            tokenAuth(username: "${username}", password: "${password}") {
                token
            }
        }
    `
    const result = await fetchGraphQL(query)
    if (result.data && result.data.tokenAuth) {
        localStorage.setItem('token', result.data.tokenAuth.token)
        localStorage.setItem('username', username)
        return true
    }
    return false
}

export async function register(username, email, password) {
    const query = `
        mutation {
            createUser(username: "${username}", email: "${email}", password: "${password}") {
                user {
                    username
                }
            }
        }
    `
    const result = await fetchGraphQL(query)
    if (result.errors) {
        throw new Error(result.errors[0].message)
    }
    return true
}

export function logout() {
    localStorage.removeItem('token')
    localStorage.removeItem('username')
}

export function isAuthenticated() {
    return !!localStorage.getItem('token')
}

export function getUsername() {
    return localStorage.getItem('username')
}
