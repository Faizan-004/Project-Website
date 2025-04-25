import React, { useState } from 'react';

const QuestionnairePage: React.FC = () => {
  const [age, setAge] = useState('');
  const [ownedPetBefore, setOwnedPetBefore] = useState(false);
  const [govId, setGovId] = useState('');
  const [address, setAddress] = useState('');
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      const response = await fetch('/questionnaire/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ age, ownedpetbefore: ownedPetBefore, govid: govId, address }),
      });

      if (response.ok) {
        // Handle successful submission (navigate to confirmation or next page)
      } else {
        const data = await response.json();
        setError(data.error);
      }
    } catch (error) {
      setError('An error occurred while submitting the questionnaire.');
    }
  };

  return (
    <div className="questionnaire-container">
      <h2>Adoption Questionnaire</h2>
      {error && <div className="error-message">{error}</div>}
      <form onSubmit={handleSubmit}>
        <div className="input-group">
          <label htmlFor="age">Age</label>
          <input
            type="number"
            id="age"
            value={age}
            onChange={(e) => setAge(e.target.value)}
            required
          />
        </div>
        <div className="input-group">
          <label htmlFor="ownedpetbefore">Have you owned a pet before?</label>
          <input
            type="checkbox"
            id="ownedpetbefore"
            checked={ownedPetBefore}
            onChange={(e) => setOwnedPetBefore(e.target.checked)}
          />
        </div>
        <div className="input-group">
          <label htmlFor="govid">Government ID</label>
          <input
            type="text"
            id="govid"
            value={govId}
            onChange={(e) => setGovId(e.target.value)}
            required
          />
        </div>
        <div className="input-group">
          <label htmlFor="address">Address</label>
          <input
            type="text"
            id="address"
            value={address}
            onChange={(e) => setAddress(e.target.value)}
            required
          />
        </div>
        <button type="submit">Submit Questionnaire</button>
      </form>
    </div>
  );
};

export default QuestionnairePage;
