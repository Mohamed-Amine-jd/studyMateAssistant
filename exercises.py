from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")


#question=input("Ask your programming question:: ")


#convesation history
messages=[
      
        {
        "role": "system",
        "content": "you are a java teacher explain cncepts in simple french  with practicl examples."
        },
        {
        "role": "user",
        "content": "what is OOP in java ?"
        }
                
    ]


res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
 
)

answer=res.choices[0].message.content
print("\nAi:",answer)
