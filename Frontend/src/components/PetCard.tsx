import React from 'react';
import './PetCard.css';

type Pet = {
  id: number;
  name: string;
  picture_url: string; // e.g., "dog1.jpg"
  age: number;
  breed: string;
  description: string;
};

type Props = {
  pet: Pet;
  onAdopt: (id: number) => void;
  onBookmark: (id: number) => void;
};

const PetCard: React.FC<Props> = ({ pet, onAdopt, onBookmark }) => {
  return (
    <div className="pet-card">
      <h2 className="pet-name">{pet.name}</h2>
      <img 
          src={`/images/${pet.picture_url}`} 
          alt={pet.name} 
          />

      <div className="pet-info">
        <p><strong>Breed:</strong> {pet.breed}</p>
        <p><strong>Age:</strong> {pet.age}</p>
        <p>{pet.description}</p>
      </div>
      <div className="pet-actions">
        <button onClick={() => onAdopt(pet.id)}>Adopt</button>
        <button onClick={() => onBookmark(pet.id)}>Bookmark</button>
      </div>
    </div>
  );
};

export default PetCard;
