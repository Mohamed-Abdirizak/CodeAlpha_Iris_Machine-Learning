from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the trained model
model_path = os.path.join('saved_model', 'iris_knn_model.joblib')
model = joblib.load(model_path)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input data
        data = request.get_json()
        
        # Extract features
        sepal_length = float(data['sepal_length'])
        sepal_width = float(data['sepal_width'])
        petal_length = float(data['petal_length'])
        petal_width = float(data['petal_width'])
        
        # Create feature array
        features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
        
        # Make prediction
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        
        # Create probability dictionary
        prob_dict = dict(zip(model.classes_, probabilities))
        
        # Determine confidence level
        max_prob = max(probabilities)
        if max_prob >= 0.9:
            confidence = "Very High"
        elif max_prob >= 0.7:
            confidence = "High"
        elif max_prob >= 0.5:
            confidence = "Medium"
        else:
            confidence = "Low"
        
        # Get species description
        species_info = {
            'Iris-setosa': {
                'description': 'Iris Setosa has very short, narrow petals and is typically found in northern regions.',
                'color': '#FF6B6B',
                'characteristics': 'Small petals, early bloomer, cold-hardy'
            },
            'Iris-versicolor': {
                'description': 'Iris Versicolor has medium-length, medium-width petals and is commonly found in wetlands.',
                'color': '#4ECDC4',
                'characteristics': 'Medium petals, water-loving, adaptable'
            },
            'Iris-virginica': {
                'description': 'Iris Virginica has long, wide petals and is typically found in southern regions.',
                'color': '#45B7D1',
                'characteristics': 'Large petals, late bloomer, heat-tolerant'
            }
        }
        
        result = {
            'prediction': prediction,
            'probabilities': prob_dict,
            'confidence': confidence,
            'confidence_score': round(max_prob * 100, 2),
            'species_info': species_info[prediction],
            'features': {
                'sepal_length': sepal_length,
                'sepal_width': sepal_width,
                'petal_length': petal_length,
                'petal_width': petal_width
            }
        }
        
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 