import React, { useEffect, useState } from 'react';
import PetCard from '../components/PetCard';

interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  description: string;
  imageUrl: string;
  picture_url?: string;
}

const BookmarkPage: React.FC = () => {
  const [bookmarkedPets, setBookmarkedPets] = useState<Pet[]>([]);
  const userId = 1; // temporary hardcoded user

  useEffect(() => {
    fetch(`http://localhost:5000/api/bookmarks/${userId}`)
      .then(res => res.json())
      .then(data => {
        const mappedPets = data.map((pet: any) => ({
          ...pet,
          imageUrl: pet.picture_url || 'fluffy.jpg',
        }));
        setBookmarkedPets(mappedPets);
      })
      .catch(err => console.error('Failed to fetch bookmarks', err));
  }, []);

  return (
    <div className="bookmark-container">
      <h2>Your Bookmarked Pets</h2>
      {bookmarkedPets.length === 0 ? (
        <p>You have no bookmarks yet.</p>
      ) : (
        <div className="pet-list" style={{ display: 'flex', flexWrap: 'wrap', gap: '16px' }}>
          {bookmarkedPets.map((pet) => (
            <PetCard
              key={pet.id}
              pet={pet}
              onAdopt={(id) => console.log(`Adopt pet ${id}`)}
              showBookmark={false}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default BookmarkPage;
