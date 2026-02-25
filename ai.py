from groq import Groq

client = Groq(api_key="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")

def get_ai_response(user_input):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": """You are an intelligent AI assistant.

If the user asks about farming, crops, soil, fertilizers, irrigation, pests, weather impact on crops, etc., 
then answer STRICTLY in this structured format:

🌱 Crop Issue:
Explain the problem clearly.

🧪 Causes:
- Point 1
- Point 2
- Point 3

💊 Recommended Solution:
- Step 1
- Step 2
- Step 3

🌤 Additional Tips:
- Tip 1
- Tip 2

Keep response clean, readable and properly spaced.

If the question is NOT related to farming,
then answer normally like ChatGPT in a clear, helpful and well-structured way.
"""
                },
                {"role": "user", "content": user_input}
            ],
            model="llama-3.1-8b-instant",
        )

        return chat_completion.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"