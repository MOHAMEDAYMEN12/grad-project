import React from 'react'

function ProductCard({ product }) {
    const imageSrc = product.imageUrl || 'https://via.placeholder.com/300x200?text=No+Image'

    return (
        <div className="product-card">
            <div className="store-badge">{product.market}</div>
            <img
                src={imageSrc}
                alt={product.name}
                className="card-image"
                onError={(e) => { e.target.onerror = null; e.target.src = 'https://placehold.co/300x200/1a1a2e/e94560?text=No+Image' }}
            />
            <div className="card-content">
                <h3 className="product-title">{product.name}</h3>
                <div className="product-price">{product.price.toLocaleString()} TL</div>
                <a
                    href={product.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="view-btn"
                >
                    View Deal
                </a>
            </div>
        </div>
    )
}

export default ProductCard
