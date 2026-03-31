import React from 'react'
import ProductCard from './ProductCard'

function ProductGrid({ products, loading }) {
    if (loading) {
        return (
            <div className="product-grid">
                <p style={{ gridColumn: '1/-1', textAlign: 'center', color: 'var(--text-secondary)' }}>
                    Loading...
                </p>
            </div>
        )
    }

    if (products.length === 0) {
        return (
            <div className="product-grid">
                <p style={{ gridColumn: '1/-1', textAlign: 'center', color: 'var(--text-secondary)' }}>
                    No products found.
                </p>
            </div>
        )
    }

    return (
        <div className="product-grid">
            {products.map((product, index) => (
                <ProductCard key={index} product={product} />
            ))}
        </div>
    )
}

export default ProductGrid
