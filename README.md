# ✍️ Handwritten Character Recognition System

A professional full-stack deep learning application for recognizing handwritten digits (0-9) and letters (A-Z, a-z) using CNN.

## 🎯 Features

- **62 Character Classes**: Digits (0-9), Uppercase (A-Z), Lowercase (a-z)
- **Real-time Recognition**: Draw and get instant predictions
- **High Accuracy**: ~92%+ accuracy on test data
- **Interactive UI**: Beautiful canvas-based interface
- **Top-5 Predictions**: See confidence scores for top predictions
- **REST API**: Flask backend for easy integration

## 🚀 Quick Start

### Step 1: Install Dependencies

**Option A - Using batch file (Recommended for Windows):**
```cmd
install.bat
```

**Option B - Manual installation:**
```cmd
pip install -r requirements.txt
```

### Step 2: Train the Model

**Option A - Simple Python script (Recommended):**
```cmd
python train_simple.py
```

**Option B - Jupyter Notebook:**
```cmd
jupyter notebook
```
Then open `notebooks/train_model.ipynb` and run all cells.

⏳ Training takes 20-30 minutes on CPU

### Step 3: Start Backend

```cmd
python backend/app.py
```

You should see:
```
✅ Model loaded successfully!
🌐 API available at http://localhost:5000
```

### Step 4: Open Frontend

Simply open `frontend/index.html` in your web browser!

## 📁 Project Structure

```
├── backend/
│   └── app.py              # Flask API server
├── frontend/
│   ├── index.html          # Web interface
│   ├── style.css           # Styling
│   └── script.js           # Drawing & API logic
├── models/                 # Trained models (created after training)
│   ├── character_recognition_model.h5
│   └── training_curves.png
├── train_simple.py         # Simple training script
├── install.bat             # Windows installer
├── requirements.txt        # Python dependencies
└── README.md
```

## 🏗️ Architecture

### Model (CNN)
```
Input (28x28x1)
    ↓
Conv2D (32) → ReLU → MaxPool
    ↓
Conv2D (64) → ReLU → MaxPool
    ↓
Conv2D (64) → ReLU
    ↓
Flatten → Dense (128) → Dropout
    ↓
Dense (62) → Softmax
```

### Tech Stack
- **Frontend**: HTML5 Canvas, Vanilla JavaScript
- **Backend**: Flask, Python
- **ML**: TensorFlow/Keras
- **Dataset**: EMNIST (814,255 samples)

## 📊 Performance

| Metric | Value |
|--------|-------|
| Test Accuracy | ~92%+ |
| Training Time | 20-30 min (CPU) |
| Inference Time | <100ms |
| Model Size | ~5MB |
| Parameters | 137,598 |

## 🎨 Usage

1. **Draw** a character in the canvas
2. **Click** "🔍 Recognize" button
3. **View** prediction and confidence scores

**Keyboard Shortcuts:**
- `C` - Clear canvas
- `Enter` - Recognize character

## 🔧 Troubleshooting

### TensorFlow Import Error
```cmd
pip uninstall tensorflow -y
pip install tensorflow==2.16.1
```

### Model Not Found
Make sure you've trained the model first:
```cmd
python train_simple.py
```

### API Connection Error
- Ensure backend is running on port 5000
- Check firewall settings
- Try restarting the backend

### Low Accuracy
- Draw characters clearly and large
- Center your drawing
- Try different writing styles

## 📚 Development Phases

✅ **Phase 1**: Problem Definition  
✅ **Phase 2**: Data Collection (EMNIST)  
✅ **Phase 3**: Data Preprocessing  
✅ **Phase 4**: Model Design (CNN)  
✅ **Phase 5**: Model Training  
✅ **Phase 6**: Model Evaluation  
✅ **Phase 7**: Backend Development (Flask)  
✅ **Phase 8**: Frontend Development  
✅ **Phase 9**: Integration & Testing  

## 🎓 Learning Resources

- [TensorFlow Documentation](https://www.tensorflow.org/)
- [EMNIST Dataset](https://www.nist.gov/itl/products-and-services/emnist-dataset)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [CNN Explained](https://cs231n.github.io/)

## 🚀 Future Enhancements

- [ ] Real-time webcam input
- [ ] Multi-character recognition
- [ ] Mobile app version
- [ ] Docker containerization
- [ ] Cloud deployment
- [ ] Model optimization (TFLite)
- [ ] Data augmentation
- [ ] Ensemble methods

## 📝 License

MIT License - Feel free to use for learning and projects!

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 💡 Tips for Best Results

1. **Draw clearly** - Use bold strokes
2. **Center your drawing** - Keep it in the middle
3. **Use the full canvas** - Don't draw too small
4. **Try different styles** - See how the model handles variations
5. **Clear between draws** - Start fresh for each character

---

Built with ❤️ using TensorFlow, Keras & Flask

**Happy Coding!** 🎉
