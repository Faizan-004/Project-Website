import React from 'react';

interface Props {
  formData: {
    age: string;
    ownedpetbefore: string; // 'yes' or 'no' for radio button values
    govid: File | null; // govid will be a File object for file upload
    address: string;
  };
  onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => void;
  onSubmit: (e: React.FormEvent<HTMLFormElement>) => void;
  petId: string | undefined;
  petName: string; // Accept pet name as prop
}

const Questionnaire: React.FC<Props> = ({ formData, onChange, onSubmit, petId, petName }) => {
  return (
    <form onSubmit={onSubmit} style={{ maxWidth: '500px', margin: '0 auto' }}>
      <h2>Adoption Questionnaire for {petName}</h2> {/* Display pet's name here */}

      <label>Age:</label>
      <input
        type="number"
        name="age"
        value={formData.age}
        onChange={onChange}
        required
      />

      <label>Have you owned a pet before?</label>
      <div>
        <label>
          <input
            type="radio"
            name="ownedpetbefore"
            value="yes"
            onChange={onChange}
            checked={formData.ownedpetbefore === 'yes'}
          />
          Yes
        </label>
        <label>
          <input
            type="radio"
            name="ownedpetbefore"
            value="no"
            onChange={onChange}
            checked={formData.ownedpetbefore === 'no'}
          />
          No
        </label>
      </div>

      <label>Government ID:</label>
      <input
        type="file"
        name="govid"
        onChange={onChange}
        required
      />

      <label>Address:</label>
      <textarea
        name="address"
        value={formData.address}
        onChange={onChange}
        required
      />

      <button type="submit" style={{ marginTop: '1rem' }}>
        Submit Questionnaire
      </button>
    </form>
  );
};

export default Questionnaire;
