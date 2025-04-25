import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';

const PetDetailPage: React.FC = () => {
  const { petId } = useParams<{ petId: string }>();
  const [pet, setPet] = useState<any | null>(null);

  useEffect(() => {
    const fetchPetDetails = async () => {
      try {
        const response = await fetch(`/pets/${petId}`);
        const data = await response.json();
        setPet(data);
      } catch (error) {
        console.error('Failed to fetch pet details', error);
      }
    };

    fetchPetDetails();
  }, [petId]);

  if (!pet) return <div>Loading...</div>;

  return (
    <div className="pet-detail-container">
      <h2>{pet.name}</h2>
      <img src={pet.image_url} alt={pet.name} />
      <p>{pet.description}</p>
      <button>Adopt {pet.name}</button>
    </div>
  );
};

export default PetDetailPage;
