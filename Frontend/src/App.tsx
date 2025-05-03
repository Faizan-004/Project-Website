import React from 'react';
import { useEffect, useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import axios from 'axios';


// Importing pages/components
import LoginPage from './components/LoginPage';
import PetListingPage from './components/PetListingPage';
import PetDetailPage from './components/PetDetailPage';
import QuestionnairePage from './components/QuestionnairePage';
import BookmarkPage from './components/BookmarkPage';
import AdoptionPage from './components/AdoptionPage';
import NotificationPage from './components/NotificationPage';
import { Link } from 'react-router-dom';

const App: React.FC = () => {
  const [userStatus, setUserStatus] = useState<string>('')
  useEffect(() => {
    const checkSession = async () => {
      try {
        const response = await axios.get('http://localhost:5000/api/session', { withCredentials: true });
        setUserStatus(response.data.message);
      } catch (err){
        setUserStatus('Not logged in');
      }
    };
    checkSession();
  }, []);

  const handleLogout = async () => {
    try {
      await axios.post('http://localhost:5000/api/logout', {}, { withCredentials: true });
      setUserStatus('Not logged in');  // Reset session status
      window.location.href = '/login';  // Redirect to login page
    } catch (err) {
      console.error('Logout error:', err);
    }
  };

  return (
    <Router>
      <div className="app-container">
        <header className="app-header">
          <nav>
            <ul className="nav-links">
              <li><Link to="/">Home</Link></li>
              {userStatus === 'Not logged in' ? (
                <li><Link to="/login">Login</Link></li>
              ) : (
                <li><button onClick={handleLogout}>Logout</button></li>  // Show logout button if logged in
              )}
              <li><Link to="/bookmarks">Bookmarks</Link></li>
              <li><Link to="/notifications">Notifications</Link></li>
            </ul>
          </nav>
        </header>

        <main className="app-main">
          <Routes>
            <Route path="/" element={<PetListingPage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/pets/:petId" element={<PetDetailPage />} />
            <Route path="/questionnaire" element={<QuestionnairePage />} />
            <Route path="/bookmarks" element={<BookmarkPage />} />
            <Route path="/adopt" element={<AdoptionPage />} />
            <Route path="/notifications" element={<NotificationPage />} />
            <Route path="*" element={<h2>Page not found</h2>} />
          </Routes>
        </main>

        <footer className="app-footer">
          <p>&copy; 2025 Pet Adoption App</p>
        </footer>
      </div>
    </Router>
  );
};

export default App;
