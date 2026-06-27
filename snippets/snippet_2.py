# Mentalidad "escribir prompt"
prompt = (
    "Eres un clasificador experto. Clasifica el siguiente email "
    "en 'spam' o 'ham'. Responde SOLO con una palabra.\n\n"
    f"Email: {email}"
)
response = openai.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
)
label = response.choices[0].message.content.strip()