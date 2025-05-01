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

const PetListingPage: React.FC = () => {
  const [pets, setPets] = useState<Pet[]>([]);
  const userId = 1; // temporary placeholder

  useEffect(() => {
    fetch('http://localhost:5000/api/pets/all')
      .then(res => res.json())
      .then(data => {
        const mappedPets = data.map((pet: any) => ({
          ...pet,
          imageUrl: pet.picture_url || 'fluffy.jpg',
        }));
        setPets(mappedPets);
      })
      .catch(err => console.error('Error fetching pets:', err));
  }, []);

  const handleBookmark = (petId: number) => {
    fetch('http://localhost:5000/api/bookmarks', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id: userId, pet_id: petId })
    })
      .then(res => res.json())
      .then(data => console.log('Bookmark response:', data))
      .catch(err => console.error('Error bookmarking pet:', err));
  };

  return (
    <div className="pet-listing-page">
      <h2>Pets Available for Adoption</h2>
      <div className="pet-list" style={{ display: 'flex', flexWrap: 'wrap', gap: '16px' }}>
        {pets.map(pet => (
          <PetCard
            key={pet.id}
            pet={pet}
            onAdopt={(id) => console.log(`Adopt pet ${id}`)}
            onBookmark={handleBookmark}
            showBookmark={true}
          />
        ))}
      </div>
    </div>
  );
};

export default PetListingPage;
