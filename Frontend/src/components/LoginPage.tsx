import React, { useState } from 'react';
import axios from 'axios';


const LoginPage = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [message, setMessage] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      const response = await axios.post('http://localhost:5000/login', {
        username,
        password
      });

      if (response.status === 200) {
        // Handle success (e.g., redirect or show message)
        window.location.href = '/';  // Redirect to home page
        setMessage(response.data.message); // "Login successful"
      } else {
        setError('An unexpected error occurred. Please try again.');
      }
    } catch (err: unknown) {
      // Type the error as AxiosError, so we can access .response
      if (axios.isAxiosError(err)) {
        if (err.response) {
          // If the error response is from the backend (e.g., 400, 401)
          setError(err.response.data.error || 'Invalid credentials');
        } else {
          setError('Network error or server is down.');
        }
      } else {
        setError('An unknown error occurred.');
      }
    }
  };

  return (
    <div>
      <h1>Login</h1>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <button type="submit">Login</button>
      </form>

      {error && <p style={{ color: 'red' }}>{error}</p>}
      {message && <p style={{ color: 'green' }}>{message}</p>}
    </div>
  );
};

export default LoginPage;


/*
import React, { useState } from 'react';

const LoginPage: React.FC = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  //login method
  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();

    const loginData = {username, password};
    
    // Example login process (replace with your actual login logic)
    try {
      // Assuming an API call here (replace this with your actual login request)
      const response = await fetch('http://localhost:5000', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(loginData),
      });
      const result = await response.json();

      if (response.ok) {
        alert(result.message) // success message
        //---------------------------//
        // this is where a redirection will happen -----------------------------
        window.location.href = '/';  // Redirect to home page

      } else {
        setError(result.error || 'Login failed.');
      }
    } catch (error) {
        setError('An error occurred. Please try again later.');
    }

  };

  return (
    <div className="login-container">
      <h1>Login</h1>
      <form onSubmit={handleLogin} className="login-form">
        <div className="form-group">
          <label htmlFor="username">Username:</label>
          <input
            type="text"
            id="username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            placeholder="Enter your username"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="password">Password:</label>
          <input
            type="password"
            id="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="Enter your password"
            required
          />
        </div>

        {error && <p className="error-message">{error}</p>}

        <button type="submit" className="login-button">Log In</button>
      </form>
    </div>
  );
};

export default LoginPage;
*/