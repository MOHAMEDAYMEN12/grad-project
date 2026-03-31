import React from 'react'

function SearchBar({ value, onChange, onSearch, placeholder }) {
    const handleKeyPress = (e) => {
        if (e.key === 'Enter') {
            onSearch()
        }
    }

    return (
        <div className="search-container glass-panel">
            <i className="fa-solid fa-search search-icon"></i>
            <input
                type="text"
                value={value}
                onChange={(e) => onChange(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder={placeholder || "Search for laptops, phones, shoes..."}
            />
            <button onClick={onSearch} className="primary-btn">Search</button>
        </div>
    )
}

export default SearchBar
