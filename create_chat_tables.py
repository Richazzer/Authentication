import sqlite3
import os

# Path to database
db_path = os.path.join(os.path.dirname(__file__), 'db.sqlite3')

# Connect to database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create chat_chatsession table
cursor.execute('''
CREATE TABLE IF NOT EXISTS chat_chatsession (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL DEFAULT 'New Chat',
    created_at DATETIME NOT NULL,
    updated_at DATETIME NOT NULL,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user (id) ON DELETE CASCADE
)
''')

# Create chat_message table
cursor.execute('''
CREATE TABLE IF NOT EXISTS chat_message (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    is_from_user BOOLEAN NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL,
    session_id INTEGER NOT NULL,
    FOREIGN KEY (session_id) REFERENCES chat_chatsession (id) ON DELETE CASCADE
)
''')

# Commit and close
conn.commit()
conn.close()

print("✅ Database tables created successfully!")
print("   - chat_chatsession")
print("   - chat_message")
