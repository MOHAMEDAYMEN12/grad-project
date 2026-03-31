import { useState, useEffect } from 'react'
import SearchBar from '../components/SearchBar'
import Filters from '../components/Filters'
import ProductGrid from '../components/ProductGrid'
import { fetchProducts } from '../api/graphql'

function Electronics() {
    const [searchQuery, setSearchQuery] = useState('')
    const [products, setProducts] = useState([])
    const [loading, setLoading] = useState(true)
    const [resultsTitle, setResultsTitle] = useState('Electronics')

    // Filter State
    const [filters, setFilters] = useState({
        minPrice: null,
        maxPrice: 50000,
        markets: []
    })

    const [sortBy, setSortBy] = useState(null)

    useEffect(() => {
        loadProducts()
    }, [filters, sortBy])

    const loadProducts = async (query = searchQuery) => {
        setLoading(true)
        try {
            const data = await fetchProducts(
                query,
                'electronics',
                filters.minPrice,
                filters.maxPrice,
                filters.markets,
                sortBy
            )
            setProducts(data)
            setResultsTitle(query ? `Electronics: "${query}"` : 'Electronics')
        } catch (error) {
            console.error('Error loading electronics:', error)
            setProducts([])
        } finally {
            setLoading(false)
        }
    }

    const handleSearch = () => {
        loadProducts(searchQuery)
    }

    return (
        <main className="container">
            <section className="hero">
                <h1>
                    <span className="gradient-text">Electronics & Tech</span>
                </h1>
                <p className="subtitle">
                    Find the latest electronics and tech products at the best prices.
                </p>

                <SearchBar
                    value={searchQuery}
                    onChange={setSearchQuery}
                    onSearch={handleSearch}
                    placeholder="Search for electronics..."
                />
            </section>

            <section className="content-area">
                <Filters filters={filters} onFilterChange={setFilters} />

                <div className="results-section">
                    <div className="results-header">
                        <h2>{resultsTitle}</h2>
                        <div className="sort-dropdown">
                            <span>Sort by:</span>
                            <select onChange={(e) => setSortBy(e.target.value)}>
                                <option value="">Relevance</option>
                                <option value="price_asc">Price: Low to High</option>
                                <option value="price_desc">Price: High to Low</option>
                            </select>
                        </div>
                    </div>

                    <ProductGrid products={products} loading={loading} />
                </div>
            </section>
        </main>
    )
}

export default Electronics
