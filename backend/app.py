from flask import Flask, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load conversation tree data
def load_data():
    # Try current directory first (for PythonAnywhere), then data/ subfolder (for local dev)
    current_dir = os.path.dirname(__file__) or '.'

    # Try same directory first (PythonAnywhere deployment)
    data_path = os.path.join(current_dir, 'conversation_tree.json')
    if not os.path.exists(data_path):
        # Fall back to data/ subdirectory (local development)
        data_path = os.path.join(current_dir, 'data', 'conversation_tree.json')

    with open(data_path, 'r') as f:
        return json.load(f)

@app.route('/')
def home():
    return jsonify({
        "status": "ok",
        "message": "Jobber Support Bot API",
        "endpoints": [
            "/api/welcome",
            "/api/categories",
            "/api/category/<category_id>",
            "/api/answer/<answer_id>"
        ]
    })

@app.route('/api/welcome')
def welcome():
    """Return welcome message and top-level category options"""
    data = load_data()
    welcome_data = data['welcome']
    categories = data['categories']

    options = []
    for cat_id in welcome_data['options']:
        cat = categories[cat_id]
        options.append({
            "id": cat['id'],
            "label": cat['label']
        })

    return jsonify({
        "message": welcome_data['message'],
        "options": options
    })

@app.route('/api/categories')
def get_categories():
    """Return all top-level categories"""
    data = load_data()
    categories = data['categories']

    result = []
    for cat_id, cat in categories.items():
        result.append({
            "id": cat['id'],
            "label": cat['label']
        })

    return jsonify({"categories": result})

@app.route('/api/category/<category_id>')
def get_category(category_id):
    """Return subcategories for a given category"""
    data = load_data()
    categories = data['categories']
    subcategories = data['subcategories']

    if category_id not in categories:
        return jsonify({"error": "Category not found"}), 404

    cat = categories[category_id]

    subs = []
    for sub_id in cat['subcategories']:
        sub = subcategories[sub_id]
        subs.append({
            "id": sub['id'],
            "label": sub['label']
        })

    return jsonify({
        "category": {
            "id": cat['id'],
            "label": cat['label'],
            "message": cat['message']
        },
        "subcategories": subs
    })

@app.route('/api/answer/<answer_id>')
def get_answer(answer_id):
    """Return the answer for a given subcategory"""
    data = load_data()
    answers = data['answers']

    if answer_id not in answers:
        return jsonify({"error": "Answer not found"}), 404

    answer = answers[answer_id]

    return jsonify({
        "title": answer['title'],
        "answer": answer['answer'],
        "link": answer['link'],
        "linkText": answer['linkText']
    })

@app.route('/api/reset')
def reset():
    """Return to welcome state"""
    return welcome()

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)
