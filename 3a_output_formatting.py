"""
Module for running emotion detection using the Watson NLP API.
"""
import json
import requests

def emotion_detector(text_to_analyze):
    """
    Sends text to Watson NLP EmotionPredict API, formats response into a dictionary,
    and calculates the dominant emotion. Handles error status code 400 and timeouts.
    """
    # Task 7: Guard rail handling for blank or whitespace-only inputs
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    myobj = {"raw_document": {"text": text_to_analyze}}
    
    try:
        response = requests.post(url, json=myobj, headers=headers, timeout=10)
        
        # Task 7: Handle status code 400 (Bad Request / Invalid server input handling)
        if response.status_code == 400:
            return {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
            }
            
        # Task 3: Format the JSON string output to dictionary
        formatted_response = json.loads(response.text)
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        
        # Task 3: Calculate the highest scoring dominant emotion
        dominant_emotion = max(emotions, key=emotions.get)
        
        return {
            'anger': emotions['anger'],
            'disgust': emotions['disgust'],
            'fear': emotions['fear'],
            'joy': emotions['joy'],
            'sadness': emotions['sadness'],
            'dominant_emotion': dominant_emotion
        }

    except (requests.exceptions.RequestException, KeyError, IndexError, ValueError):
        # Network timeout, connection error, or unexpected response formatting
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
