import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';


// Importing pages/components
import LoginPage from './components/LoginPage';
import PetListingPage from './components/PetListingPage';
import PetDetailPage from './components/PetDetailPage';
import QuestionnairePage from './components/QuestionnairePage';
import BookmarkPage from './components/BookmarkPage';
import AdoptionPage from './components/AdoptionPage';
import NotificationPage from './components/NotificationPage';

const App: React.FC = () => {
  return (
    <Router>
      <div className="app-container">
        <header className="app-header">
          <nav>
            <ul className="nav-links">
              <li><a href="/">Home</a></li>
              <li><a href="/login">Login</a></li>
              <li><a href="/bookmarks">Bookmarks</a></li>
              <li><a href="/notifications">Notifications</a></li>
            </ul>
          </nav>
        </header>

        <main className="app-main">
          <Routes>
            {/* Define the routes and map them to components */}
            <Route path="/" element={<PetListingPage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/pet/:petId" element={<PetDetailPage />} />
            <Route path="/questionnaire" element={<QuestionnairePage />} />
            <Route path="/bookmarks" element={<BookmarkPage />} />
            <Route path="/adopt" element={<AdoptionPage />} />
            <Route path="/notifications" element={<NotificationPage />} />
            {/* Catch-all route for undefined paths */}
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
