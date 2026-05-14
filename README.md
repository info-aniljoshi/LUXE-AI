# AI Hotel Room Price Prediction

An intelligent hotel room pricing system that uses machine learning to predict optimal room rates based on room type, season, and number of guests.

## Features

- **ML-Powered Predictions**: Uses Random Forest Regressor trained on historical hotel pricing data
- **Real-time Interface**: React frontend with smooth animations for instant price predictions
- **RESTful API**: Flask backend providing prediction endpoints
- **Multiple Room Types**: Standard, Deluxe, Suite, Presidential
- **Seasonal Pricing**: Adjusts rates for Summer, Winter, and Peak seasons
- **Guest Capacity**: Factors in number of guests for accurate pricing

## Project Structure

```
AI_Hotel_room_price_prediction/
├── backend/
│   ├── app.py                 # Flask API server
│   ├── model/
│   │   ├── hotel_pricing_model.pkl   # Trained ML model
│   │   ├── encoder.pkl               # Label encoders for categorical features
│   │   └── train_model.py            # Model training script
│   └── data/                  # Training data (CSV files)
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── index.css        # Styling
│   │   └── main.jsx         # Entry point
│   ├── public/              # Static assets
│   ├── package.json         # Frontend dependencies
│   └── vite.config.js       # Vite configuration
└── README.md
```

## Technology Stack

### Backend
- **Python 3.x**
- **Flask** - Web framework
- **Scikit-learn** - Machine learning library
- **Joblib** - Model serialization
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **Framer Motion** - Animations
- **Axios** - HTTP client

### Machine Learning
- **Random Forest Regressor** - Prediction algorithm
- **Label Encoding** - Categorical feature preprocessing

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the server:
   ```bash
   python app.py
   ```
   The API will be available at `http://127.0.0.1:5000`

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   The app will be available at `http://localhost:5173`

## API Endpoints

### Health Check
```
GET /
```
Returns: "ai backend is running"

### Price Prediction
```
POST /predict
```
Request Body:
```json
{
  "room": "Standard",
  "season": "Summer",
  "guests": 2
}
```
Response:
```json
{
  "predicted_price": 125.50
}
```

## Model Information

The prediction model is a Random Forest Regressor trained on hotel pricing data with the following features:
- **Room Type**: Encoded categorical variable (Standard, Deluxe, Suite, Presidential)
- **Season**: Encoded categorical variable (Summer, Winter, Peak)
- **Guests**: Numerical value (1-10+)

The model outputs predicted price per night in Indian Rupees (Rs).

## File Descriptions

### Backend
- `app.py`: Main Flask application with prediction endpoint
- `model/train_model.py`: Script to train and save the ML model
- `model/hotel_pricing_model.pkl`: Serialized trained model
- `model/encoder.pkl`: Serialized label encoders for room type and season

### Frontend
- `src/App.jsx`: Main application component with prediction form
- `src/index.css`: Custom styling for the application
- `src/main.jsx`: React entry point
- `public/`: Static assets (icons, favicon)

## How It Works

1. User selects room type, season, and number of guests in the frontend
2. Frontend sends a POST request to `/predict` endpoint with the selected values
3. Backend receives the request and encodes categorical values using saved label encoders
4. Features are prepared as a numpy array and passed to the trained Random Forest model
5. Model returns a price prediction which is sent back to the frontend
6. Frontend displays the predicted price with smooth animations

## Development

### Retraining the Model
To retrain the model with new data:
1. Place new CSV data in `backend/data/`
2. Update the path in `backend/model/train_model.py` if needed
3. Run the training script:
   ```bash
   cd backend/model
   python train_model.py
   ```
4. The new model and encoders will be saved automatically

### Environment Variables
The application uses relative paths for model loading, so no environment variables are required for basic operation.

## Acknowledgments

- Built with Flask and React
- Machine learning powered by Scikit-learn
- Animations via Framer Motion
- Icons and UI components designed for clean user experience

## License

This project is licensed under the MIT License - see the LICENSE file for details.