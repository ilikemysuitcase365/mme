from goggle import genai
from google.genai import types
import config
client = genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt, temperature=0.3):
    try:
      contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
      config_params = types.GenerationConfig(temperature=temperature)
      response = client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
      return response.text
    except Exception as e:
      return f"Error: {str(e)}"
def run_activity():
   category = input("enter a category(e.g., fruit, city,animal): ")
   item = input(f"enter a {category}: ")
   print("zero shot")
   zero_prompt = f"Is {item"} a {category}? Answer with yes or no."
   print(f"Prompt: {zero_prompt}")
   print(generate_response(zero_prompt))
   print("one shot")
   one_prompt = f"""Determine if the item belongs to the category"""
   Example:
   Category: fruit
   Item: apple
   Answer: yes
   Noy you try:
    Category: {category}
    Item: {item}
    Answer:"""
      print("response:", generate_response(one_prompt)))

     print("few shot")
    few_prompt = f"""Determine if the item belongs to the category"""
    Example:
      Category: fruit
      Item: apple
      Answer: yes
    example2:
    Category: fruit
    Item: carrot
     Answer: no
    Example3:
     Category: vehicle
      Item: bicycle
      Answer: yes
      Now you try:
      Category: {category}
      Item: {item}
      Answer:"""
      print("response:", generate_response(few_prompt)))
     print("creative few shot")
      creative_prompt = f"""Determine if the item belongs to the category"""
      Example:
      Category: fruit
      Item: apple
      Answer: yes

      Example2:
      Category: fruit
      Item: carrot
      Answer: no
      Example3:
      Category: vehicle
      Item: bicycle
      Answer: yes
if __name__ == "__main__"
  run_activity()