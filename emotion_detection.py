import requests

def emotion_detector(text_to_analyze):
    # URL for the Emotion Predict function
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Headers required by the API
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Input JSON payload
    input_json = { "raw_document": { "text": text_to_analyze } }
    
    # Make the POST request
    response = requests.post(url, headers=headers, json=input_json)
    
    # Return the 'text' attribute of the response object
    # (Note: The response object from requests has a .text attribute which contains the raw JSON string)
    return response.text