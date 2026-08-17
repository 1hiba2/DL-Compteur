# Real-Time Water Meter Digit Detection and Recognition Web Application

A complete web application for real-time detection and recognition of water meter digits from video, using Flask for the backend and React for the frontend.

## 🎯 Features

* ✅ Detect water meter digits from video
* ✅ Automatically recognize digits using a pre-trained CNN model
* ✅ Display the current meter reading in real time
* ✅ Apply logical prediction correction, since a water meter reading should never decrease
* ✅ Save prediction history every `0.30` seconds
* ✅ Support 4 meter types: `T1`, `T2`, `T3`, and `T4`, each with specific digit crop zones

## 📁 Project Structure

```text
DL_Compteur/
├── backend/                       # Flask application
│   ├── .venv/                    # Virtual environment (to create)
│   ├── app.py                    # Main Flask application
│   ├── requirements.txt          # Python dependencies
│   ├── config/
│   │   └── digit_borders.py      # Digit crop regions
│   ├── services/
│   │   ├── video_processor.py    # Video processing
│   │   ├── digit_extractor.py    # Digit extraction
│   │   ├── preprocessing.py      # Image preprocessing
│   │   ├── predictor.py          # CNN predictions
│   │   └── logic_validator.py    # Logical validation
│   └── model/
│       └── cnn_model.h5           # CNN model (to add)
│
└── frontend/                      # React application
    ├── src/
    │   ├── pages/
    │   │   ├── Welcome.jsx        # Welcome page
    │   │   └── Dashboard.jsx      # Dashboard
    │   ├── components/
    │   │   ├── MeterSelector.jsx  # Meter selection
    │   │   ├── VideoPlayer.jsx    # Video player
    │   │   └── PredictionTable.jsx # Prediction table
    │   ├── services/
    │   │   └── api.js             # API client
    │   └── App.jsx
    └── package.json
```

## 🚀 Installation and Setup

### Prerequisites

* Python 3.8 or higher
* Node.js 16 or higher
* npm or yarn

## Backend - Flask

### 1. Navigate to the backend directory

```bash
cd backend
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add the CNN model

Place your trained model:

```text
cnn_model.h5
```

inside:

```text
backend/model/
```

If no model is available, a placeholder model is automatically created. This placeholder model is not trained and should only be used for development and testing.

### 6. Start the Flask server

```bash
python app.py
```

The backend runs at:

```text
http://localhost:5000
```

## Frontend - React

### 1. Navigate to the frontend directory

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Start the development server

```bash
npm run dev
```

The application runs at:

```text
http://localhost:3000
```

## 📖 Usage

### 1. Open the Application

Open the following URL in your browser:

```text
http://localhost:3000
```

### 2. Welcome Page

Click the **Start** button.

### 3. Select a Meter Type

Choose one of the supported meter types:

```text
T1
T2
T3
T4
```

Each meter type uses predefined digit crop regions.

### 4. Upload a Video

Click:

```text
📹 Upload Video
```

Then select a video containing the water meter.

### 5. Real-Time Processing

During processing:

* The video is processed automatically
* Bounding boxes are drawn around the digit regions
* The detected meter reading is displayed above the video
* Prediction history is saved every `0.30` seconds

### 6. View Prediction History

The table below the video displays recorded predictions.

Columns include:

```text
Timestamp
Raw Value
Status
Corrected Value
Final Value
```

## 🔧 Configuration

### Digit Crop Regions

Digit regions are configured in:

```text
backend/config/digit_borders.py
```

Each meter type contains 8 predefined digit crop regions:

* `T1`: 8 regions
* `T2`: 8 regions
* `T3`: 8 regions
* `T4`: 8 regions

Each region is defined as:

```text
(x, y, width, height)
```

## Image Preprocessing

The preprocessing pipeline is implemented in:

```text
backend/services/preprocessing.py
```

Each digit image is processed using:

* Grayscale conversion
* Resize to `20 × 32` pixels
* Pixel normalization between `0` and `1`

## Logical Validation

The validation system is implemented in:

```text
backend/services/logic_validator.py
```

It:

* Checks that the meter reading does not decrease
* Automatically corrects inconsistent predictions
* Stores previous readings for possible smoothing and validation

## 🧪 CNN Model

### Placeholder Model

If no trained CNN model is available, the application creates a placeholder model automatically.

The placeholder model:

* Is **not trained**
* Uses randomly initialized weights
* Is intended only for development and testing
* Must be replaced with a trained model for real predictions

### Model Format

Expected model format:

```text
.h5
```

Input shape:

```text
(1, 32, 20, 1)
```

This represents a grayscale image of size `20 × 32`.

Output shape:

```text
(10,)
```

The output represents probabilities for the 10 digit classes:

```text
0 1 2 3 4 5 6 7 8 9
```

## Training Your Own Model

To train your own CNN model:

1. Prepare a dataset containing digit images from `0` to `9`
2. Use `preprocess_image_from_array` for preprocessing
3. Train a CNN using TensorFlow/Keras
4. Save the trained model in `.h5` format
5. Place the model at:

```text
backend/model/cnn_model.h5
```

## 🐛 Troubleshooting

### Python Import Error

If you encounter import errors, make sure:

* The virtual environment is activated
* You are running the application from the `backend` directory
* All dependencies have been installed

### Model Not Found

Check that the following file exists:

```text
backend/model/cnn_model.h5
```

If it does not exist, the application creates a placeholder model automatically.

For real predictions, replace the placeholder with a trained model.

### CORS Error

Make sure:

* The backend is running before the frontend
* `Flask-CORS` is installed
* The proxy configuration in `vite.config.js` is correct

### Video Does Not Load

Make sure:

* The video format is supported
* The backend server is running
* There are no errors in the browser console

Supported formats include:

```text
mp4
avi
mov
mkv
webm
```

## 📝 Important Notes

* ⚠️ **Virtual environment required:** Python dependencies should be installed inside `.venv`
* ⚠️ **Trained model required:** A trained CNN model is required for meaningful predictions
* ⚠️ **Logical validation:** The system prevents decreasing water meter readings
* ⚠️ **Prediction history:** Predictions are stored every `0.30` seconds

## 🛠️ Technologies Used

### Backend

* Flask 3.0.0
* OpenCV 4.8.1.78
* TensorFlow 2.14.0
* Keras 3.10.0
* NumPy 1.24.3
* Pillow 10.1.0

### Frontend

* React 18.2.0
* React Router 6.20.0
* Axios 1.6.2
* Vite 5.0.8



**Happy coding! 🚀**
