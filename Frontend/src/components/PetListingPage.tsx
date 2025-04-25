import React, { useEffect, useState } from 'react';

interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  description: string;
  picture_url?: string;
}

const PetListingPage: React.FC = () => {
  const [pets, setPets] = useState<Pet[]>([]);

  useEffect(() => {
    fetch('http://localhost:5000/api/pets/all')
      .then(res => res.json())
      .then(data => {
        console.log('Fetched pets:', data);
        setPets(data);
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
        <ul className="pet-list">
          {pets.map(pet => (
            <li key={pet.id}>
              <h3>{pet.name}</h3>
              <p>{pet.breed} - {pet.age} years old</p>
              <p>{pet.description}</p>
              {pet.picture_url && (
                <img src={pet.picture_url} alt={`${pet.name}`} style={{ width: '150px' }} />
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default PetListingPage;
