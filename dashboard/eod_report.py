import duckdb
import os
from groq import Groq

DUCKDB_PATH = "data/focuslog.duckdb"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

con = duckdb.connect(DUCKDB_PATH)
df = con.sql("SELECT * FROM mart_daily_summary ORDER BY total_minutes DESC").df()
con.close()

data_summary = df.to_string(index=False)

prompt = f"""
You are a personal productivity coach analyzing someone's daily app usage.

Here is today's app usage data:
{data_summary}

Please provide:
1. A brief summary of today's screen time patterns
2. Which app consumed the most time and whether that's concerning
3. One specific actionable suggestion to improve tomorrow
4. An overall productivity score out of 10

Keep the tone friendly but honest. Be specific with the numbers.
"""

client = Groq(api_key=GROQ_API_KEY)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\n=== YOUR EOD REPORT ===\n")
print(response.choices[0].message.content)