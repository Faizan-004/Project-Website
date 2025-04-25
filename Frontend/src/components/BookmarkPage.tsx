import React, { useState, useEffect } from 'react';

const BookmarkPage: React.FC = () => {
  const [bookmarks, setBookmarks] = useState<any[]>([]);

  useEffect(() => {
    const fetchBookmarks = async () => {
      try {
        const response = await fetch('/bookmarks/1'); // Replace with actual user ID
        const data = await response.json();
        setBookmarks(data);
      } catch (error) {
        console.error('Failed to fetch bookmarks', error);
      }
    };

    fetchBookmarks();
  }, []);

  return (
    <div className="bookmark-container">
      <h2>Your Bookmarked Pets</h2>
      {bookmarks.length === 0 ? (
        <p>You have no bookmarks yet.</p>
      ) : (
        <ul>
          {bookmarks.map((bookmark) => (
            <li key={bookmark.pet_id}>{bookmark.pet_name}</li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default BookmarkPage;
