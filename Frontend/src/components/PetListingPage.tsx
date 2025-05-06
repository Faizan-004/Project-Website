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

const PetListingPage: React.FC = () => {
  const [pets, setPets] = useState<Pet[]>([]);

  useEffect(() => {
    fetch('http://localhost:5000/api/pets/all')
      .then(res => res.json())
      .then(data => {
        console.log('Fetched pet data:', data);

        const mappedPets = data.map((pet: any) => ({
          ...pet,
          imageUrl: pet.pictureUrl,
        }));
        setPets(mappedPets);
      })
      .catch(err => console.error('Error fetching pets:', err));
  }, []);

  return (
    <div className="pet-listing-page">
      <h2>Pets Available for Adoption</h2>
      <div
        className="pet-list"
        style={{ display: 'flex', flexWrap: 'wrap', gap: '16px' }}
      >
        {pets.map(pet => (
          <PetCard key={pet.id} pet={pet} />
        ))}
      </div>
    </div>
  );
};

export default PetListingPage;
