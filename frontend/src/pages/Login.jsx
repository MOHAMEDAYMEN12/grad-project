import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { login, register } from '../api/graphql'

function Login() {
    const navigate = useNavigate()
    const [isLogin, setIsLogin] = useState(true)
    const [formData, setFormData] = useState({
        username: '',
        email: '',
        password: ''
    })
    const [error, setError] = useState('')
    const [loading, setLoading] = useState(false)

    const handleSubmit = async (e) => {
        e.preventDefault()
        setError('')
        setLoading(true)

        try {
            if (isLogin) {
                await login(formData.username, formData.password)
            } else {
                await register(formData.username, formData.email, formData.password)
            }
            navigate('/')
            window.location.reload() // Refresh to update header
        } catch (err) {
            setError(err.message || 'Authentication failed')
        } finally {
            setLoading(false)
        }
    }

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        })
    }

    return (
        <main className="container">
            <div className="auth-container">
                <div className="auth-card glass-panel">
                    <h1 className="auth-title">
                        {isLogin ? 'Sign In' : 'Sign Up'}
                    </h1>
                    <p className="auth-subtitle">
                        {isLogin
                            ? 'Welcome back! Sign in to your account'
                            : 'Create a new account to get started'}
                    </p>

                    <form onSubmit={handleSubmit} className="auth-form">
                        <div className="form-group">
                            <label>Username</label>
                            <input
                                type="text"
                                name="username"
                                value={formData.username}
                                onChange={handleChange}
                                required
                                className="form-input"
                                placeholder="Enter your username"
                            />
                        </div>

                        {!isLogin && (
                            <div className="form-group">
                                <label>Email</label>
                                <input
                                    type="email"
                                    name="email"
                                    value={formData.email}
                                    onChange={handleChange}
                                    required
                                    className="form-input"
                                    placeholder="Enter your email"
                                />
                            </div>
                        )}

                        <div className="form-group">
                            <label>Password</label>
                            <input
                                type="password"
                                name="password"
                                value={formData.password}
                                onChange={handleChange}
                                required
                                className="form-input"
                                placeholder="Enter your password"
                            />
                        </div>

                        {error && (
                            <div className="error-message">
                                <i className="fa-solid fa-exclamation-circle"></i>
                                {error}
                            </div>
                        )}

                        <button
                            type="submit"
                            className="primary-btn auth-btn"
                            disabled={loading}
                        >
                            {loading ? 'Please wait...' : (isLogin ? 'Sign In' : 'Sign Up')}
                        </button>
                    </form>

                    <div className="auth-switch">
                        {isLogin ? "Don't have an account? " : "Already have an account? "}
                        <button
                            onClick={() => {
                                setIsLogin(!isLogin)
                                setError('')
                            }}
                            className="switch-btn"
                        >
                            {isLogin ? 'Sign Up' : 'Sign In'}
                        </button>
                    </div>
                </div>
            </div>
        </main>
    )
}

export default Login
