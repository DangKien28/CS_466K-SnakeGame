# database.py
import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="snake_game.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Tạo bảng nếu chưa tồn tại"""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER,
                played_at TEXT
            )
        """)
        self.conn.commit()

    def add_record(self, score):
        """Lưu điểm số mới"""
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO history (score, played_at) VALUES (?, ?)", (score, date_str))
        self.conn.commit()

    def get_top_records(self, limit=10):
        """Lấy danh sách điểm cao nhất"""
        self.cursor.execute("SELECT score, played_at FROM history ORDER BY score DESC LIMIT ?", (limit,))
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()