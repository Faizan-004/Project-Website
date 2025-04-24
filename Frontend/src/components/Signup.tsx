import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const SignUp: React.FC = () => {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    firstName: '',
    lastName: '',
    email: '',
    username: '',
    password: '',
    phone: ''
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      const response = await fetch('/signup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });

      if (response.ok) {
        navigate('/login');
      } else {
        console.error('Failed to sign up');
      }
    } catch (err) {
      console.error('Error:', err);
    }
  };

  return (
    <div className="signup-container">
      <h2>Sign Up</h2>
      <form onSubmit={handleSubmit} className="signup-form">
        <label>First Name</label>
        <input name="firstName" placeholder="First Name" onChange={handleChange} required />

        <label>Last Name</label>
        <input name="lastName" placeholder="Last Name" onChange={handleChange} required />

        <label>Email</label>
        <input type="email" name="email" placeholder="Email" onChange={handleChange} required />

        <label>Username</label>
        <input name="username" placeholder="Username" onChange={handleChange} required />

        <label>Password</label>
        <input type="password" name="password" placeholder="Password" onChange={handleChange} required />

        <label>Phone Number</label>
        <input name="phone" placeholder="Phone Number" onChange={handleChange} required />

        <button type="submit">Create Account</button>
      </form>

      <p style={{ marginTop: '1rem' }}>
        Already have an account? <a href="/login">Sign in</a>
      </p>
    </div>
  );
};

export default SignUp;
