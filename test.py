from dotenv import load_dotenv
from openai import OpenAI
import os
import json


memory=[
    {
        "role": "user",
        "content": "my name is amine"
    }
]

with open("history.json","w") as file:
    
    json.dump(memory,file,ensure_ascii=False,indent=4)
    
    
with open("history.json","r") as file:
    memory=json.load(file)

print(memory)


def save_history(memory):
    with open("history.json","w") as file:
        json.dump(memory,file,ensure_ascii=False,indent=4)
        
def load_history():
    if os.path.exists("history.json"):
        with open("history.json","r") as file:
            return json.load(file)
        
    return []
            
   
   

   
