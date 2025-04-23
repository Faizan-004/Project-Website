// src/components/Navbar.tsx
import React from 'react';
import { Link } from 'react-router-dom';
 
const Navbar: React.FC = () => {
    return (
        <nav className="navbar-container">
            <Link to="/" className="navbar-logo">Pet Adoption Co.</Link> 
            <Link to="/login" className="signin-link">Sign In</Link>
        </nav>
    );
};

export default Navbar;