// src/components/Navbar.tsx
import React from 'react';
import { Link, useLocation } from 'react-router-dom';
 
const Navbar: React.FC = () => {
    const location = useLocation();
    return (
        <nav className="navbar-container">
            <Link to="/" className="navbar-logo">Pet Adoption Co.</Link> 
            {location.pathname !== '/login' && (
                <Link to="/login" className="signin-link">Sign In</Link>)}
        </nav>
    );
};

export default Navbar;