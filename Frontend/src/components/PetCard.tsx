import React from 'react';
import { useNavigate } from 'react-router-dom';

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
}

const PetCard: React.FC<PetCardProps> = ({ pet }) => {
  const navigate = useNavigate();

  return (
    <div
      onClick={() => navigate(`/pets/${pet.id}`)}
      className="pet-card"
      style={{
        border: '1px solid #ccc',
        padding: '16px',
        width: '200px',
        cursor: 'pointer',
      }}
    >
      <img
        src={`/images/${pet.imageUrl}`}
        alt={pet.name}
        style={{ width: '100%', height: 'auto' }}
      />
      <h3>{pet.name}</h3>
      <p>{pet.breed} - {pet.age} years old</p>
    </div>
  );
};

export default PetCard;
