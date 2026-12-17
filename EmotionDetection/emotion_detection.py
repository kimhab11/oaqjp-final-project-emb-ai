import requests
import json

def emotion_detector(text_to_analyze):
    # URL and headers for the Emotion Predict function
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Input JSON payload
    input_json = { "raw_document": { "text": text_to_analyze } }
    
    # Make the POST request
    response = requests.post(url, headers=headers, json=input_json)
    
    # Error handling for blank entries (status code 400)
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    # 1. Convert the response text into a dictionary using the json library
    response_dict = json.loads(response.text)
    
    # 2. Extract the required set of emotions and their scores
    emotions = response_dict['emotionPredictions'][0]['emotion']
    
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    
    # 3. Find the dominant emotion (the one with the highest score)
    scores = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score
    }
    
    dominant_emotion = max(scores, key=scores.get)
    
    # 4. Return the output in the specified format
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }