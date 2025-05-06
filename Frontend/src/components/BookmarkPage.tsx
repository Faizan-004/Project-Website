import React, { useEffect, useState } from 'react';
import PetCard from '../components/PetCard';

interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  description: string;
  imageUrl: string;
  pictureUrl: string;
}

const BookmarkPage: React.FC = () => {
  const [bookmarkedPets, setBookmarkedPets] = useState<Pet[]>([]);

  useEffect(() => {
    // Fetch the list of bookmarked pet IDs
    fetch('http://localhost:5000/bookmarks', {
      method: 'GET',
      credentials: 'include', // send session cookie
    })
      .then(res => {
        // Log the raw response to inspect it
        console.log('Raw response:', res);
        
        // Check if the response is successful (status code 200)
        if (!res.ok) {
          throw new Error('Failed to fetch bookmarks');
        }
        return res.json(); // Parse as JSON
      })
      .then(bookmarks => {
        console.log('Fetched bookmarks:', bookmarks); // Log the bookmark data

        // If bookmarks are available, fetch the pet details for each bookmark
        if (bookmarks.length > 0) {
          const petRequests = bookmarks.map((bookmark: { pet_id: number }) =>
            fetch(`http://localhost:5000/api/pets/${bookmark.pet_id}`)
              .then(res => res.json())
              .then(pet => ({
                ...pet,
                imageUrl: pet.pictureUrl, // Assuming pictureUrl is the correct key
              }))
          );

          // Wait for all pet data to be fetched
          Promise.all(petRequests)
            .then(pets => {
              console.log('Fetched pets:', pets); // Log the fetched pets data
              setBookmarkedPets(pets); // Set the fetched pet details
            })
            .catch(err => {
              console.error('Error fetching pet details:', err);
              setBookmarkedPets([]); // Set empty array on error
            });
        } else {
          setBookmarkedPets([]); // No bookmarks available
        }
      })
      .catch(err => {
        console.error('Error fetching bookmarks:', err);
        setBookmarkedPets([]); // Set empty array on error
      });
  }, []);

  return (
    <div className="bookmark-page">
      <h2>Your Bookmarked Pets</h2>
      <div
        className="pet-list"
        style={{ display: 'flex', flexWrap: 'wrap', gap: '16px' }}
      >
        {bookmarkedPets.length === 0 ? (
          <p>You have no bookmarks yet.</p>
        ) : (
          bookmarkedPets.map(pet => (
            <PetCard key={pet.id} pet={pet} />
          ))
        )}
      </div>
    </div>
  );
};

export default BookmarkPage;
