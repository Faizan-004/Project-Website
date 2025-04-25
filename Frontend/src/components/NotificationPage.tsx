import React, { useState, useEffect } from 'react';

const NotificationPage: React.FC = () => {
  const [notifications, setNotifications] = useState<any[]>([]);

  useEffect(() => {
    const fetchNotifications = async () => {
      try {
        const response = await fetch('/notifications/1'); // Replace with actual user ID
        const data = await response.json();
        setNotifications(data);
      } catch (error) {
        console.error('Failed to fetch notifications', error);
      }
    };

    fetchNotifications();
  }, []);

  return (
    <div className="notification-container">
      <h2>Your Notifications</h2>
      {notifications.length === 0 ? (
        <p>You have no notifications.</p>
      ) : (
        <ul>
          {notifications.map((notification) => (
            <li key={notification.id}>
              {notification.message} - {notification.n_type}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default NotificationPage;
