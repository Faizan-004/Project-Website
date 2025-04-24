import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Form, Button, Container, Row, Col } from 'react-bootstrap';
import './login.css';

const Login: React.FC = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleLogin = (e: React.FormEvent) => {
    e.preventDefault();
    // Perform login logic here
    /*
    try{
      const response = await fetch('http://localhost:5000/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          username,
          password,
        }),
      });
      if (response.ok) {
        const data = await response.json();
        console.log('Login success:', data);
        navigate('/') // home
      } else {
        const error = await response.json();
        setError(error.message || 'Login failed.');
      }
    } catch (err) {
      console.error('Login error:', err);
      setError('An error occurred. Please try again later.');
    }*/
    setError('Network Error. Please try again later');
  };

  return (
    <Container className="login-container d-flex justify-content-center align-items-center" style={{ minHeight: '100vh' }}>
      <Row className="justify-content-center w-100">
        <Col xs={12} md={6} lg={4}>
          <h3 className="text-center mb-4">Login</h3>
          <Form onSubmit={handleLogin} className="login-form">
            <Form.Group controlId="username">
              <Form.Label>Username</Form.Label>
              <Form.Control
                type="text"
                placeholder="Username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                className="login-input"
              />
            </Form.Group>
            <Form.Group controlId="password">
              <Form.Label>Password</Form.Label>
              <Form.Control
                type="password"
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="login-input"
              />
            </Form.Group>
            {error && <div className="text-danger text-center">{error}</div>}
            <Button variant="primary" type="submit" className="w-100 mt-3 login-btn">
              Login
            </Button>
          </Form>
          <div className="text-center mt-3">
            <span>Don't have an account?</span>
            <Button variant="link" onClick={() => navigate('/signup')} className="signup-btn">
              Sign Up
            </Button>
          </div>
        </Col>
      </Row>
    </Container>
  );
};

export default Login;
