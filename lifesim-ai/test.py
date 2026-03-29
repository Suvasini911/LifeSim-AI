from google import genai

client = genai.Client(api_key="AIzaSyCl8LfwoXMnLBI3KG46TTGdnGppa1TWhNo")

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Hello"
)

print(response.text)