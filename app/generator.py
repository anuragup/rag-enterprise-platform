from openai import OpenAI

client = OpenAI()  # assumes OPENAI_API_KEY set


def generate_answer(query, context_chunks):
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a banking assistant. Answer ONLY from the provided context.

Context:
{context}

Question:
{query}

If answer is not in context, say "I don't know".
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content