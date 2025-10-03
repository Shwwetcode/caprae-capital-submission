# In ai_analyzer.py

from groq import Groq
import json

def get_active_model(api_key):
    """
    Connects to Groq to find an active, suitable LLM.
    """
    try:
        client = Groq(api_key=api_key)
        model_list = client.models.list().data
        
        preferred_models = [m for m in model_list if 'llama3' in m.id]
        
        if preferred_models:
            active_model = preferred_models[0].id
            print(f"Found active preferred model: {active_model}")
            return active_model
        elif model_list:
            active_model = model_list[0].id
            print(f"No preferred models found. Using first available: {active_model}")
            return active_model
        else:
            print("Error: No active models found in Groq account.")
            return None
            
    except Exception as e:
        print(f"Error fetching Groq models: {e}")
        return None


def analyze_company_text(api_key, model_name, company_url, scraped_text):
    """
    Analyzes scraped text using a dynamically provided Groq model name.
    """
    try:
        client = Groq(api_key=api_key)
        print(f"  -> Sending content from {company_url} to Groq using model {model_name}...")
        
        chat_completion = client.chat.completions.create(
            messages=[{
                "role": "user",
                "content": f"""
                Analyze the following text scraped from the company website: {company_url}
                
                Scraped Text:
                ---
                {scraped_text[:4000]}
                ---
                
                Based on the text, provide the following information. Your entire response must be a single, valid JSON object and nothing else:
                {{
                  "company_name": "The name of the company",
                  "one_sentence_summary": "A single, compelling sentence describing what the company does.",
                  "relevance_score_10": "A score from 1 to 10 indicating how relevant this company is for a B2B SaaS sales team. Provide only the number.",
                  "sales_talking_points": [
                    "A key product or service they offer that a salesperson could mention.",
                    "A point about their company mission or a recent achievement to build rapport.",
                    "A potential business need they might have based on their services."
                  ]
                }}
                """,
            }],
            model=model_name,
            response_format={"type": "json_object"},
        )

        json_response = chat_completion.choices[0].message.content
        return json.loads(json_response)

    except Exception as e:
        print(f"  -> Groq API call failed for {company_url}: {e}")
        return None