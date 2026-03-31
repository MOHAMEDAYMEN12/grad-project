import { useState, useEffect } from 'react'
import SearchBar from '../components/SearchBar'
import Filters from '../components/Filters'
import ProductGrid from '../components/ProductGrid'
import { fetchProducts } from '../api/graphql'

function Home() {
    const [searchQuery, setSearchQuery] = useState('')
    const [products, setProducts] = useState([])
    const [loading, setLoading] = useState(true)
    const [resultsTitle, setResultsTitle] = useState('Trending Products')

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
                '', // No category restriction for Home
                filters.minPrice,
                filters.maxPrice,
                filters.markets,
                sortBy
            )
            setProducts(data)
            setResultsTitle(query ? `Search Results for "${query}"` : 'Trending Products')
        } catch (error) {
            console.error('Error loading products:', error)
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
                    Find the Best Deals <br />
                    <span className="gradient-text">Across the Web</span>
                </h1>
                <p className="subtitle">
                    Search millions of products from your favorite stores in one place.
                </p>

                <SearchBar
                    value={searchQuery}
                    onChange={setSearchQuery}
                    onSearch={handleSearch}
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

export default Home
