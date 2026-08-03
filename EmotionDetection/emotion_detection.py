import requests
import json

def emotion_detector(text_to_analyse):
    """
    Gửi văn bản tới API Watson NLP, trích xuất điểm số cảm xúc 
    và tìm ra cảm xúc thống trị (dominant emotion).
    """
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyse } }
    
    response = requests.post(url, json=myobj, headers=headers)
    
    # Chuyển đổi kết quả trả về từ dạng văn bản (text) sang dạng từ điển (dictionary) của Python
    formatted_response = json.loads(response.text)
    
    # Trích xuất phần dữ liệu chứa điểm số các cảm xúc
    emotions = formatted_response['emotionPredictions'][0]['emotion']
    
    # Lấy điểm số của từng loại cảm xúc
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    
    # Tìm ra cảm xúc có điểm số cao nhất (dominant emotion)
    dominant_emotion = max(emotions, key=emotions.get)
    
    # Trả về kết quả theo đúng định dạng yêu cầu
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }
