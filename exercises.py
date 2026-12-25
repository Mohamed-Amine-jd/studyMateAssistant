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
        "content": "you are a friendly AI assistant .Answer in simple French."
        }
                
    ]

messages.append(
    {
        "role": "user",
        "content": "My name is Mohamed Amine and im 25 years old"
    })


try:
    res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
 
    )


    answer=res.choices[0].message.content
    print("\nAi:",answer)
    
except Exception as e:
    print("Error:",e)




