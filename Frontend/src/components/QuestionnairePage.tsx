import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';

const QuestionnairePage: React.FC = () => {
  const { petId } = useParams();
  const navigate = useNavigate();

  const [userId, setUserId] = useState<number | null>(null);
  const [age, setAge] = useState<number | null>(null);
  const [ownedPetBefore, setOwnedPetBefore] = useState<'yes' | 'no' | null>(null);
  const [governmentId, setGovernmentId] = useState<File | null>(null);
  const [address, setAddress] = useState<string>('');
  const [flashMessage, setFlashMessage] = useState<string | null>(null);

  const showMessage = (msg: string) => {
    setFlashMessage(msg);
    setTimeout(() => setFlashMessage(null), 3000);
  };

  useEffect(() => {
    const fetchUserId = async () => {
      try {
        const response = await fetch('http://localhost:5000/api/session', {
          method: 'GET',
          credentials: 'include',
        });

        if (response.ok) {
          const user = await response.json();
          setUserId(user.id);
        } else {
          showMessage('Failed to fetch user ID. Please log in again.');
        }
      } catch (error) {
        console.error('Error fetching user ID:', error);
        showMessage('Error fetching user ID.');
      }
    };

    fetchUserId();
  }, []);

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();

    if (!userId) {
      showMessage('User ID is missing. Please log in.');
      return;
    }

    if (!age || ownedPetBefore === null || !governmentId || !address) {
      showMessage('All fields are required.');
      return;
    }

    const formData = new FormData();
    formData.append('pet_id', petId || '');
    formData.append('age', String(age));
    formData.append('ownedpetbefore', ownedPetBefore);
    formData.append('govid', governmentId);
    formData.append('address', address);

    try {
      const response = await fetch('http://localhost:5000/questionnaire/', {
        method: 'POST',
        body: formData,
        credentials: 'include',
      });

      const result = await response.json();

      if (!response.ok) {
        showMessage(result.error || 'Submission failed.');
        return;
      }

      showMessage(result.message || 'Submission successful!');
      navigate(`/pet/${petId}`);
    } catch (error) {
      console.error(error);
      showMessage('Something went wrong. Please try again.');
    }
  };

  return (
    <div style={{ textAlign: 'center', padding: '2rem' }}>
      {flashMessage && (
        <div style={{ background: '#ffd', padding: '0.5rem', border: '1px solid #ccc', borderRadius: '6px', marginBottom: '1rem' }}>
          {flashMessage}
        </div>
      )}

      <h2>Questionnaire for Pet Adoption</h2>
      <form onSubmit={handleSubmit} encType="multipart/form-data">
        <div>
          <label>Age:</label>
          <input
            type="number"
            value={age ?? ''}
            onChange={(e) => setAge(Number(e.target.value))}
            required
          />
        </div>

        <div>
          <label>Have you owned a pet before?</label>
          <div>
            <label>
              <input
                type="radio"
                name="ownedPetBefore"
                value="yes"
                checked={ownedPetBefore === 'yes'}
                onChange={() => setOwnedPetBefore('yes')}
              />
              Yes
            </label>
            <label>
              <input
                type="radio"
                name="ownedPetBefore"
                value="no"
                checked={ownedPetBefore === 'no'}
                onChange={() => setOwnedPetBefore('no')}
              />
              No
            </label>
          </div>
        </div>

        <div>
          <label htmlFor="govid">Upload Government ID:</label>
          <input
            type="file"
            id="govid"
            accept=".pdf,.png,.jpg,.jpeg"
            onChange={(e) => setGovernmentId(e.target.files?.[0] || null)}
            required
          />
        </div>

        <div>
          <label htmlFor="address">Address:</label>
          <input
            type="text"
            id="address"
            value={address}
            onChange={(e) => setAddress(e.target.value)}
            required
          />
        </div>

        <div style={{ marginTop: '1rem' }}>
          <button type="submit">Submit Questionnaire</button>
        </div>
      </form>
    </div>
  );
};

export default QuestionnairePage;
