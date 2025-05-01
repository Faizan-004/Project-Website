import React, { useEffect, useState } from 'react';
import PetCard from '../components/PetCard'; // adjust path if needed

// ✅ Step 1: Pet interface goes here
interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  description: string;
  imageUrl: string;          // used by PetCard
  picture_url?: string;      // from backend
}

const PetListingPage: React.FC = () => {
  const [pets, setPets] = useState<Pet[]>([]);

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
      .catch(err => {
        console.error('Error fetching pets:', err);
      });
  }, []);

  return (
    <div className="pet-listing-page">
      <h2>Pets Available for Adoption</h2>
      {pets.length === 0 ? (
        <p>No pets found.</p>
      ) : (
        <div className="pet-list" style={{ display: 'flex', flexWrap: 'wrap', gap: '16px' }}>
          {pets.map(pet => (
            <PetCard
              key={pet.id}
              pet={pet}
              onAdopt={(id) => console.log(`Adopt pet ${id}`)}
              onBookmark={(id) => console.log(`Bookmark pet ${id}`)}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default PetListingPage;
