import React, { useState, useEffect } from 'react'

function Filters({ filters, onFilterChange }) {
    // Local state for immediate UI feedback
    const [priceRange, setPriceRange] = useState(filters.maxPrice || 50000)

    // Available markets (Must match Database values exactly)
    const markets = ['Amazon', 'Vatan Bilgisayar', 'A101', 'Sok', 'Bim']

    const handlePriceChange = (e) => {
        const value = e.target.value
        setPriceRange(value)
        onFilterChange({ ...filters, maxPrice: value })
    }

    const handleMarketChange = (market) => {
        const currentMarkets = filters.markets || []
        let newMarkets

        if (currentMarkets.includes(market)) {
            newMarkets = currentMarkets.filter(m => m !== market)
        } else {
            newMarkets = [...currentMarkets, market]
        }

        onFilterChange({ ...filters, markets: newMarkets })
    }

    return (
        <aside className="filters glass-panel">
            <h3>Filters</h3>

            <div className="filter-group">
                <label>Max Price: {parseInt(priceRange).toLocaleString()} TL</label>
                <div className="range-slider">
                    <input
                        type="range"
                        min="0"
                        max="50000"
                        step="100"
                        value={priceRange}
                        onChange={handlePriceChange}
                        className="slider"
                    />
                </div>
            </div>

            <div className="filter-group">
                <label>Store</label>
                <div className="checkbox-group">
                    {markets.map(market => (
                        <label key={market} className="checkbox-container">
                            {market}
                            <input
                                type="checkbox"
                                checked={filters.markets?.includes(market) || false}
                                onChange={() => handleMarketChange(market)}
                            />
                            <span className="checkmark"></span>
                        </label>
                    ))}
                </div>
            </div>
        </aside>
    )
}

export default Filters
