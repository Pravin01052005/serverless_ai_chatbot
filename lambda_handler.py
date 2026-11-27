import json
import os
import urllib.request

def lambda_handler(event, context):
    """
    Serverless AWS Lambda backend for AI Chatbot with LLM API Integration.
    """
    try:
        body = json.loads(event.get('body', '{}'))
        user_message = body.get('message', '').strip()
        
        if not user_message:
            return {
                "statusCode": 400,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"error": "Message payload cannot be empty."})
            }
        
        api_key = os.environ.get("OPENAI_API_KEY", "mock-secure-api-key")
        
        # Conversational system prompt template
        system_prompt = (
            "You are VIVA-Bot, an expert AI Cloud Engineering and Cybersecurity assistant. "
            "Provide concise, accurate, and professional technical guidance to students."
        )
        
        # Simulated or real API request to LLM
        # In production, payload would be posted to https://api.openai.com/v1/chat/completions
        ai_response = f"Hello! I am VIVA-Bot. Regarding your query about '{user_message}': Cloud-native serverless architectures decouple compute from infrastructure, ensuring automatic scalability and cost efficiency."
        
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "status": "success",
                "user_message": user_message,
                "response": ai_response
            })
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": str(e)})
        }