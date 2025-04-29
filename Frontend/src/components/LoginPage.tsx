import React, { useState } from 'react';

const LoginPage: React.FC = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  //login method
  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();

    const loginData = {username, password};
    
    // Simple validation (can be expanded as needed)
    /*if (!username || !password) {
      setError('Please enter both username and password.');
      return;
    }*/

    // Example login process (replace with your actual login logic)
    try {
      // Assuming an API call here (replace this with your actual login request)
      const response = await fetch('http://localhost:5000/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(loginData),
      });

      if (response.ok) {
        const result = await response.json();
        alert(result.message) // success message
        //---------------------------//
        // this is where a redirection will happen -----------------------------
      } else {
        const result = await response.json();
        setError(result.message);
      }
    } catch (error) {
        setError('An error occurred. Please try again later.');
    }
/*
      // If login is successful, navigate to the dashboard
      navigate('/dashboard');
    } catch (err) {
      setError('Invalid username or password');
    }
    */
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
