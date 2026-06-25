"""
Flask server deployment file for the Emotion Detector Application.
Handles frontend interface interactions and endpoint requests.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def sent_analyzer():
    """
    Endpoint mapping to analyze query text arguments for emotional sentiments.
    Returns structured summary results or error alerts.
    """
    # Retrieve the text input from the application front-end
    text_to_analyze = request.args.get('textToAnalyze')
    
    # Pass the text to the detector function
    response = emotion_detector(text_to_analyze)
    
    # Task 7: Handling blank, whitespace-only, or invalid input parameters
    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
        
    # Task 6: Return properly formatted presentation output string
    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is <strong>{response['dominant_emotion']}</strong>."
    )

@app.route("/")
def render_index_page():
    """
    Renders base application framework context interface dashboard.
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
