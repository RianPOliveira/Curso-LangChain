import os
from dotenv import load_dotenv
from groq import Groq

# Variáveis de Ambiente
load_dotenv()
# Importar a Chave
client = Groq(api_key=os.environ.get("GROQ_API"))
# Modelo de Role: Usuário
'''chat = client.chat.completions.create(
    messages=[
        {"role":"user", "content": "Me explique oque é a vida."}
    ],
    model="openai/gpt-oss-120b",
)'''
# Modelo de Role: System
'''chat = client.chat.completions.create(
    messages=[
        {"role":"system","content": "Você é um especialista de IA que me responde de maneira clara, objetiva e extremamente resumida."},
        {"role":"user","content": "Me explique oque é a vida"}
    ],
    model="openai/gpt-oss-120b",
)'''
# Modelo de Role: System, Assistent e User
chat = client.chat.completions.create(
    messages=[
        {"role":"system","content": "Você é um especialista de IA que me responde de maneira clara, objetiva e extremamente resumida."},
        {"role":"user","content": "Me explique oque é a vida."},
        {"role":"assistant","content":"Segundo a NASA, a vida é definida como um sistema químico autossustentável capaz de evolução darwiniana"},
        {"role":"user","content": "oque é essa teoria?"}
    ],
    model="openai/gpt-oss-120b",
)

print(chat.choices[0].message.content)






