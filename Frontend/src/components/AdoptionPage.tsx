import React, { useState } from 'react';

const AdoptionPage: React.FC = () => {
  const [adoptionStatus, setAdoptionStatus] = useState<string>('pending');

  const handleAdopt = async () => {
    try {
      const response = await fetch('/adoptions/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: 1, // Replace with actual user ID
          pet_id: 1,  // Replace with actual pet ID
        }),
      });

      if (response.ok) {
        setAdoptionStatus('pending');
      } else {
        const data = await response.json();
        setAdoptionStatus('error');
      }
    } catch (error) {
      setAdoptionStatus('error');
    }
  };

  return (
    <div className="adoption-container">
      <h2>Adopt a Pet</h2>
      <button onClick={handleAdopt}>Adopt Pet</button>
      {adoptionStatus === 'pending' && <p>Your adoption request is pending.</p>}
      {adoptionStatus === 'error' && <p>There was an error with your adoption request.</p>}
    </div>
  );
};

export default AdoptionPage;
