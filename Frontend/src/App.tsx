// src/App.tsx
import React from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './components/Home';
import PetsList from './components/PetsList';
import Questionnaire from './components/Questionnaire';
import Login from './components/Login'; 

const App: React.FC = () => {
  return (
    <Router>
      <div>
        <Navbar /> {/* Include the navigation bar */}
        <Routes>
          <Route path="/" element={<Home />} />                {/* Home component for the root route */}
          <Route path="/pets" element={<PetsList />} />       {/* Pets list route */}
          <Route path="/questionnaire" element={<Questionnaire />} /> // Questionnaire route
          <Route path="/login" element={<Login />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;