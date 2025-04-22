// src/components/Questionnaire.tsx
import React, { useState } from 'react';

const Questionnaire: React.FC = () => {
    const [responses, setResponses] = useState<string>('');

    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        
        const data = { user_id: 1, responses }; // Adjust with real user_id logic

        fetch('/api/questionnaire', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data),
        })
        .then((response) => {
            if (response.ok) {
                alert('Questionnaire submitted for approval!');
            }
        })
        .catch((error) => console.error('Error submitting questionnaire:', error));
    };

    return (
        <form onSubmit={handleSubmit}>
            <h2>Adoption Questionnaire</h2>
            <textarea
                value={responses}
                onChange={(e) => setResponses(e.target.value)}
                placeholder="Describe your experience with pets"
                required
            />
            <button type="submit">Submit Questionnaire</button>
        </form>
    );
}

export default Questionnaire;