import os
import openai

openai.api_key = os.getenv('OPENAI_API_KEY')

"""
Request data 

model 
- ID of model to use. 
- https://platform.openai/docs/ models
- https://openai.com/pricing

messages 
- A list of messages comprising the conversation so far. 

temprature
- What sampling temparature to use, between 0 and 2.
- Higher values like 0.8 will make the output more random, while the lower value deterministics. 

max_tokens
- The maximum number of tokens to generate in the chat completions.
"""

response = openai.ChatCompletion.create(
    model = 'gpt-3.5-turbo', 
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'}, 
        {'role': 'user', 'content': 'Which NHL team plays in Pittsburgh?'}
    ], 
    temperature = 0.5, 
    max_tokens = 1024
)
"""
Response data : chat completion object
https://platforms.openai.com/docs/api-reference/chat/object

{
"id": "chatcmpl-7sz349tSCvgxedXZSHbl7XSt6Eein", 
"object": "chat.completion", 
"created": 1693338738, 
"model":"gpt-4-0613"
"choices": [
    {
        "index":0, 
        "message":{
            "role":"assistant", 
            "content" : 'Which NHL team plays in Pittsburgh?'
        }, 
        "finish_reason": "Stop"
    }
], 
"usage" :{
    "prompt_tokens": 24, 
    "completion_tokens":12, 
    "total_tokens": 36
}
}
"""

print(response)
print()
print(response.choices[0].message.content)