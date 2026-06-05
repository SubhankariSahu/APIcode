from google import genai

API_KEY = "AQ.Ab8RN6JeZk8nam8QO14ELspIDPk4-RvbjYoHmrZstiMZ6b3gLw"

client = genai.Client(api_key=API_KEY)

while True:
    message = input("You: ")

    if message.lower() in ["exit", "quit"]:
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message
    )

    print("Gemini:", response.text)