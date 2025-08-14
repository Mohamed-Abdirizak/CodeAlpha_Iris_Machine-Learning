# 🌸 Iris Flower Classifier Web Application

A beautiful, interactive web application for predicting Iris flower species using machine learning. Built with Flask and featuring a modern, responsive UI.

## 🚀 Features

- **Beautiful UI**: Modern, responsive design with gradient backgrounds and smooth animations
- **Real-time Prediction**: Instant species classification with confidence scores
- **Interactive Results**: Detailed probability distribution and species information
- **Sample Data**: Built-in sample data for testing the model
- **Mobile Responsive**: Works perfectly on all device sizes
- **Model Information**: Displays model accuracy and algorithm details

## 🏗️ Architecture

- **Backend**: Flask web server
- **Model**: K-Nearest Neighbors (KNN) classifier
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with modern design principles
- **Icons**: Font Awesome for beautiful icons

## 📊 Model Details

- **Algorithm**: K-Nearest Neighbors (KNN)
- **Accuracy**: 100% on test data
- **Features**: 4 measurements (Sepal Length, Sepal Width, Petal Length, Petal Width)
- **Classes**: 3 Iris species (Setosa, Versicolor, Virginica)
- **Training Data**: 150 samples from the classic Iris dataset

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step 1: Clone/Download the Project
Make sure you have the following files in your project directory:
- `app.py` - Flask application
- `templates/index.html` - Web interface
- `saved_model/iris_knn_model.joblib` - Trained model
- `requirements.txt` - Dependencies

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Website
Open your web browser and navigate to:
```
http://localhost:5000
```

## 🎯 How to Use

1. **Input Measurements**: Enter the four flower measurements in centimeters:
   - Sepal Length (cm)
   - Sepal Width (cm)
   - Petal Length (cm)
   - Petal Width (cm)

2. **Get Prediction**: Click the "Predict Species" button

3. **View Results**: See the predicted species with:
   - Confidence score and level
   - Probability distribution for all species
   - Detailed species information
   - Input features summary

4. **Try Sample Data**: Use the built-in sample data buttons to test the model

## 🧪 Testing the Model

The application includes sample data for testing:

- **Setosa Sample**: [5.1, 3.5, 1.4, 0.2] - Should predict Iris-setosa
- **Versicolor Sample**: [5.9, 2.7, 4.2, 1.3] - Should predict Iris-versicolor

## 📱 Features Breakdown

### Input Section
- Clean, intuitive form design
- Input validation and constraints
- Responsive input fields with focus effects

### Results Section
- **Species Card**: Beautiful gradient card showing predicted species
- **Confidence Bar**: Visual confidence score and level indicator
- **Probability Distribution**: Bar chart showing all species probabilities
- **Features Display**: Grid showing input measurements

### Information Section
- Model algorithm details
- Accuracy information
- Feature and class counts

## 🎨 Design Features

- **Gradient Backgrounds**: Beautiful purple-blue gradients
- **Glass Morphism**: Semi-transparent cards with backdrop blur
- **Smooth Animations**: Hover effects and transitions
- **Color Coding**: Different colors for each species
- **Responsive Grid**: Adapts to different screen sizes
- **Modern Typography**: Clean, readable fonts

## 🔧 Technical Implementation

### Backend (Flask)
- RESTful API endpoint for predictions
- Model loading and inference
- Error handling and validation
- JSON response formatting

### Frontend (JavaScript)
- Asynchronous form submission
- Dynamic content updates
- Loading states and error handling
- Sample data functionality

### Styling (CSS)
- CSS Grid and Flexbox layouts
- CSS custom properties (variables)
- Media queries for responsiveness
- Smooth transitions and animations

## 📊 Model Performance

The KNN model achieves:
- **Training Accuracy**: 100%
- **Test Accuracy**: 100%
- **Cross-validation**: Excellent performance
- **Prediction Speed**: Real-time (< 100ms)

## 🌟 Future Enhancements

Potential improvements for the application:
- User authentication and prediction history
- Batch prediction for multiple flowers
- Model retraining capabilities
- Export predictions to CSV/PDF
- API documentation and integration
- Additional visualization charts

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Kill process using port 5000
   lsof -ti:5000 | xargs kill -9
   ```

2. **Model Loading Error**
   - Ensure `saved_model/iris_knn_model.joblib` exists
   - Check file permissions

3. **Dependencies Issues**
   ```bash
   # Upgrade pip and reinstall
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

### Debug Mode
The application runs in debug mode by default. For production:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving the UI/UX
- Optimizing the model
- Adding new visualizations

---

**Happy Flower Classifying! 🌸✨** 