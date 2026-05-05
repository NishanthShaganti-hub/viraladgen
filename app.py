import os
from flask import Flask, request, jsonify, render_template
from google import genai
from dotenv import load_dotenv

# Load variables from .env into the environment
load_dotenv()

app = Flask(__name__)

# Initialize the Gemini client. In production, use environment variables.
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    product = data.get('product')
    audience = data.get('audience')
    platform = data.get('platform')

    if not product or not audience or not platform:
        return jsonify({'error': 'Missing required fields'}), 400

    prompt = f"""
Generate a complete ad package.

Product: {product}
Target Audience: {audience}
Platform: {platform}

Output format:
Caption:
Hashtags:
Image Idea:
Video Idea:

Do not ask questions. Directly generate output.
"""

    try:
        # Use the gemini model via the new genai client
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        
        return jsonify({
            'caption': response.text
        })
    except Exception as e:
        return jsonify({
            'caption': f"An error occurred: {str(e)}\n\n(Did you forget to set your GEMINI_API_KEY?)"
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
