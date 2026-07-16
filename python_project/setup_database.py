import mysql.connector


def setup_db():
 conn = mysql.connector.connect(
host="localhost",
user="root",
password="Muthu@005" # change if needed
)
 cur = conn.cursor()


 cur.execute("CREATE DATABASE IF NOT EXISTS quiz_db")
 cur.execute("USE quiz_db")


 cur.execute("""
CREATE TABLE IF NOT EXISTS users(
user_id INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(50)
)
""")


 cur.execute("""
CREATE TABLE IF NOT EXISTS scores(
score_id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT,
score INT,
correct INT,
wrong INT,
quiz_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")


 conn.commit()
 conn.close()
print("✅ Database & tables created successfully")


if __name__ == '__main__':
 setup_db()
