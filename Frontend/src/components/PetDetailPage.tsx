import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';

interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  temperament: number;
  pictureUrl: string;
}

const PetDetailPage: React.FC = () => {
  const { petId } = useParams();
  const [pet, setPet] = useState<Pet | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isBookmarked, setIsBookmarked] = useState<boolean>(false);
  const [isLoggedIn, setIsLoggedIn] = useState<boolean>(false);
  const [flashMessage, setFlashMessage] = useState<string | null>(null);

  // Fetch pet data
  useEffect(() => {
    fetch(`http://localhost:5000/api/pets/${petId}`)
      .then(res => {
        if (!res.ok) throw new Error('Failed to fetch pet');
        return res.json();
      })
      .then(data => setPet(data))
      .catch(err => setError(err.message));
  }, [petId]);

  useEffect(() => {
    fetch('http://localhost:5000/api/session', {
      credentials: 'include',
    })
      .then(res => res.json())
      .then(async data => {
        if (data.message && data.message.startsWith('Logged in')) {
          setIsLoggedIn(true);
  
          try {
            const res = await fetch(`http://localhost:5000/bookmarks/check?pet_id=${petId}`, {
              credentials: 'include',
            });
  
            if (res.ok) {
              const result = await res.json();
              setIsBookmarked(result.isBookmarked);
            } else {
              // Gracefully handle cases like "pet not bookmarked" or "no bookmarks"
              const errorData = await res.json();
              console.log('Bookmark status not confirmed:', errorData.error);
              setIsBookmarked(false);  // assume not bookmarked if unclear
            }
          } catch (err) {
            console.error('Network or unexpected error during bookmark check:', err);
          }
  
        } else {
          setIsLoggedIn(false);
        }
      })
      .catch(err => {
        console.error('Session check error:', err);
      });
  }, [petId]);

  const showMessage = (msg: string) => {
    setFlashMessage(msg);
    setTimeout(() => setFlashMessage(null), 3000);
  };

  const handleBookmarkToggle = () => {
    if (!isLoggedIn) {
      showMessage('You must be logged in to bookmark pets.');
      return;
    }

    const url = 'http://localhost:5000/bookmarks';
    const method = isBookmarked ? 'DELETE' : 'POST';

    fetch(url, {
      method,
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({ pet_id: pet?.id }),
    })
      .then(async res => {
        const result = await res.json();
        console.log('Bookmark response:', result.status, result);

        if (res.ok) {
          setIsBookmarked(!isBookmarked);
          showMessage(isBookmarked ? 'Bookmark removed.' : 'Pet bookmarked!');
        } else {
          // Handle known cases gracefully
          if (res.status === 409 && method === 'POST') {
            showMessage('Pet already bookmarked.');
            setIsBookmarked(true);
          } else if (res.status === 404 && method === 'DELETE') {
            showMessage('Bookmark already removed.');
            setIsBookmarked(false);
          } else {
            throw new Error(result.error || 'Failed to update bookmark');
          }
        }
      })
      .catch(err => {
        console.error('Bookmark toggle error:', err);
        showMessage('Something went wrong.');
      });
  };


  const handleAdopt = () => {
    if (!isLoggedIn) {
      showMessage('You must be logged in to apply for adoption.');
      return;
    }
    alert('Redirecting to adoption form...');
  };

  if (error) return <div>Error: {error}</div>;
  if (!pet) return <div>Loading...</div>;

  return (
    <div style={{ textAlign: 'center', padding: '2rem' }}>
      {flashMessage && (
        <div style={{
          background: '#ffd',
          padding: '0.5rem',
          border: '1px solid #ccc',
          borderRadius: '6px',
          marginBottom: '1rem',
        }}>
          {flashMessage}
        </div>
      )}
      <h2>{pet.name}</h2>
      <img
        src={pet.pictureUrl}
        alt={pet.name}
        style={{ maxWidth: '300px', borderRadius: '12px' }}
      />
      <div style={{ marginTop: '1rem', fontSize: '1.1rem' }}>
        <p><strong>Breed:</strong> {pet.breed}</p>
        <p><strong>Age:</strong> {pet.age} years</p>
        <p><strong>Temperament:</strong> {pet.temperament}/10</p>
      </div>
      <div style={{ marginTop: '1.5rem' }}>
        <button onClick={handleAdopt} style={{ marginRight: '1rem' }}>
          Apply to Adopt
        </button>
        <button onClick={handleBookmarkToggle}>
          {isBookmarked ? 'Unbookmark' : 'Bookmark'}
        </button>
      </div>
    </div>
  );
};

export default PetDetailPage;
