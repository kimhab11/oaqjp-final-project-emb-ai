import requests


def emotion_detector(text_to_analyze):
    """Function to run emotion detection using the Watson NLP library.

    Args:
        text_to_analyze (str): The text to be analyzed.

    Returns:
        str or dict: The text attribute of the response object as received
        from the Emotion Detection function.
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, headers=headers, json=input_json, timeout=10)

    # Parse the JSON response and return its 'text' attribute
    response_data = response.json()
    return response_data["text"]