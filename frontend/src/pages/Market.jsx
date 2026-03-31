import { useState, useEffect } from 'react'
import SearchBar from '../components/SearchBar'
import Filters from '../components/Filters'
import ProductGrid from '../components/ProductGrid'
import { fetchProducts } from '../api/graphql'

function Market() {
    const [searchQuery, setSearchQuery] = useState('')
    const [products, setProducts] = useState([])
    const [loading, setLoading] = useState(true)
    const [resultsTitle, setResultsTitle] = useState('Market Products')

    // Filter State
    const [filters, setFilters] = useState({
        minPrice: null,
        maxPrice: 50000,
        markets: []
    })

    const [sortBy, setSortBy] = useState(null)

    useEffect(() => {
        loadProducts()
    }, [filters, sortBy]) // Reload when filters or sort changes

    const loadProducts = async (query = searchQuery) => {
        setLoading(true)
        try {
            const data = await fetchProducts(
                query,
                'food',
                filters.minPrice,
                filters.maxPrice,
                filters.markets,
                sortBy
            )
            setProducts(data)
            setResultsTitle(query ? `Market: "${query}"` : 'Market Products')
        } catch (error) {
            console.error('Error loading market products:', error)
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
            <section className="hero market-hero">
                <div className="hero-content">
                    <h1>
                        <span className="gradient-text">Market & Groceries</span>
                    </h1>
                    <p className="subtitle">
                        Discover the best deals on market items from A101, Şok, BİM and more.
                    </p>
                </div>

                <SearchBar
                    value={searchQuery}
                    onChange={setSearchQuery}
                    onSearch={handleSearch}
                    placeholder="Search for market products..."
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

export default Market
