// src/components/Home.tsx
import React from 'react';
import { Link } from 'react-router-dom';

const Home: React.FC = () => {
    return (
    <div className="container">
       <div>
            <h1>Welcome to the Pet Adoption Company!!</h1>
            <p>Find the perfect pet for you.</p>
            {/*
            <Link to="/login">
                <button style={{ padding: '10px 20px', fontSize: '16px' }}>
                    Login
                </button>
            </Link>
            */}
        </div>
    </div>
    );
};

export default Home;