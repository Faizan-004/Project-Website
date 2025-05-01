import React from 'react';

interface Pet {
  id: number;
  name: string;
  breed: string;
  age: number;
  description: string;
  imageUrl: string;
}

interface PetCardProps {
  pet: Pet;
  onAdopt: (id: number) => void;
  onBookmark?: (id: number) => void;
  showBookmark?: boolean; // default true
}

const PetCard: React.FC<PetCardProps> = ({ pet, onAdopt, onBookmark, showBookmark = true }) => {
  return (
    <div className="pet-card" style={{ border: '1px solid #ccc', padding: '16px', width: '200px' }}>
      <img
        src={`/images/${pet.imageUrl}`}
        alt={pet.name}
        style={{ width: '100%', height: 'auto' }}
      />
      <h3>{pet.name}</h3>
      <p>{pet.breed} - {pet.age} years old</p>
      <p>{pet.description}</p>
      <button onClick={() => onAdopt(pet.id)}>Adopt</button>
      {showBookmark && onBookmark && (
        <button onClick={() => onBookmark(pet.id)}>Bookmark</button>
      )}
    </div>
  );
};

export default PetCard;
