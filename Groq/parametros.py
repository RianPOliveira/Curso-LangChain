import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API"))

prompt = "Escreva uma frase de amor para casais."
# Temperature Baixa - Mais Determinística (min 0.0 - max 1.0)
'''response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role":"system","content":"Você é um poeta minimalista que escreve de maneira simples e direta"},
        {"role":"user","content": prompt}
    ],
    temperature=0.0
) '''
# Temperature Alta - Mais Criativa
# Top_p Baixo = Mais focado (min 0.1 - max 0.9)
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role":"system","content":"Você é um poeta minimalista que escreve de maneira simples e direta"},
        {"role":"user","content": prompt}
    ],
    temperature=1.0,
    top_p=0.1,
    max_completion_tokens=10 # Limite de Tokens
)

print(f"\nRESPOSTA: {response.choices[0].message.content}\n")