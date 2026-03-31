import { Link } from 'react-router-dom'
import { useState } from 'react'
import { isAuthenticated, getUsername, logout } from '../api/graphql'

function Header() {
    const [showDropdown, setShowDropdown] = useState(false)
    const authenticated = isAuthenticated()
    const username = getUsername()

    const handleLogout = () => {
        logout()
        window.location.href = '/'
    }

    return (
        <header className="glass-header">
            <div className="container header-content">
                <Link to="/" className="logo">
                    <i className="fas fa-cube"></i>
                    <span>Tokat Store</span>
                </Link>

                <nav className="nav-links">
                    <Link to="/" className="nav-link">Home</Link>

                    <div
                        className="nav-dropdown"
                        onMouseEnter={() => setShowDropdown(true)}
                        onMouseLeave={() => setShowDropdown(false)}
                    >
                        <span className="nav-link">
                            Sections <i className="fa-solid fa-chevron-down"></i>
                        </span>
                        {showDropdown && (
                            <div className="dropdown-menu">
                                <div className="dropdown-menu-content">
                                    <Link to="/market" className="dropdown-item">
                                        <i className="fa-solid fa-basket-shopping"></i>
                                        Market
                                    </Link>
                                    <Link to="/electronics" className="dropdown-item">
                                        <i className="fa-solid fa-laptop"></i>
                                        Electronics
                                    </Link>
                                </div>
                            </div>
                        )}
                    </div>
                </nav>

                <div className="header-actions">
                    {authenticated ? (
                        <>
                            <span className="username-display">Hi, {username}</span>
                            <button className="icon-btn" onClick={handleLogout}>
                                <i className="fa-solid fa-sign-out-alt"></i>
                            </button>
                        </>
                    ) : (
                        <>
                            <Link to="/login" className="auth-btn">
                                Sign In / Sign Up
                            </Link>
                        </>
                    )}
                </div>
            </div>
        </header>
    )
}

export default Header
