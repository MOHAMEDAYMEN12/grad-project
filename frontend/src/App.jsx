import { Routes, Route } from 'react-router-dom'
import Header from './components/Header'
import Home from './pages/Home'
import Market from './pages/Market'
import Electronics from './pages/Electronics'
import Login from './pages/Login'

function App() {
    return (
        <>
            <div className="background-glow"></div>
            <Header />
            <Routes>
                <Route path="/" element={<Home />} />
                <Route path="/market" element={<Market />} />
                <Route path="/electronics" element={<Electronics />} />
                <Route path="/login" element={<Login />} />
            </Routes>
        </>
    )
}
export default App
