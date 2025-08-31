from flask import Flask, request, jsonify
import boto3
import json
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Initialize Bedrock client
bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')

@app.route('/')
def health_check():
    logging.info("Health check called")
    return jsonify({"status": "healthy"})

@app.route('/analyze', methods=['POST'])
def analyze_sentiment():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'No text provided'}), 400

        response = bedrock.invoke_model(
            modelId='anthropic.claude-v2',  # Replace if needed
            body=json.dumps({
                'prompt': f"\n\nHuman: Analyze the sentiment of this text: {text}\n\nAssistant:",
                'max_tokens_to_sample': 100
            }),
            contentType='application/json',
            accept='application/json'
        )
        result = json.loads(response['body'].read().decode('utf-8'))
        sentiment = result.get('completion', 'Unknown')
        logging.info(f"Sentiment analysis result: {sentiment}")
        return jsonify({'text': text, 'sentiment': sentiment})

    except Exception as e:
        logging.error(f"Error in sentiment analysis: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)