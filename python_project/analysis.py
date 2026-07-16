import pandas as pd
from database import get_connection


conn = get_connection()


df = pd.read_sql("""
SELECT u.username, s.score, s.correct, s.wrong, s.quiz_date
FROM scores s
JOIN users u ON s.user_id = u.user_id
""", conn)


print("\n📊 QUIZ PERFORMANCE REPORT")
print(df)
print("\nAverage Score:", df['score'].mean())
print("Highest Score:", df['score'].max())
print("Lowest Score:", df['score'].min())


conn.close()
