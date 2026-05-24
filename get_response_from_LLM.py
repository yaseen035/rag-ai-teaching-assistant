from google import genai

with open("prompt.txt")as f:
    prompt = f.read()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
)

print(response.text)