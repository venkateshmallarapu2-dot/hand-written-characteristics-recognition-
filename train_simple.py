"""
Simple training script - Run this if Jupyter doesn't work
Phases 2-6: Data Collection → Model Evaluation
"""

print("🚀 Starting Handwritten Character Recognition Training")
print("=" * 60)

# Import libraries
print("\n📦 Importing libraries...")
try:
    import numpy as np
    import matplotlib.pyplot as plt
    from emnist import extract_training_samples, extract_test_samples
    from tensorflow import keras
    from tensorflow.keras import layers
    from sklearn.model_selection import train_test_split
    import os
    print("✅ All libraries imported successfully!")
except ImportError as e:
    print(f"❌ Error importing libraries: {e}")
    print("\n💡 Please install requirements first:")
    print("   pip install -r requirements.txt")
    exit(1)

# Create directories
os.makedirs('models', exist_ok=True)
print("✅ Models directory created")

# Phase 2: Data Collection
print("\n📊 Phase 2: Loading EMNIST dataset...")
X_train, y_train = extract_training_samples('byclass')
X_test, y_test = extract_test_samples('byclass')

print(f"✅ Training samples: {X_train.shape[0]:,}")
print(f"✅ Test samples: {X_test.shape[0]:,}")
print(f"✅ Classes: {len(np.unique(y_train))}")

# Phase 3: Data Preprocessing
print("\n🔧 Phase 3: Preprocessing data...")
X_train = X_train.astype('float32') / 255.0
X_test = X_test.astype('float32') / 255.0

X_train = X_train.reshape(-1, 28, 28, 1)
X_test = X_test.reshape(-1, 28, 28, 1)

X_train, X_val, y_train, y_val = train_test_split(
    X_train, y_train, test_size=0.1, random_state=42
)

print(f"✅ Training set: {X_train.shape[0]:,}")
print(f"✅ Validation set: {X_val.shape[0]:,}")
print(f"✅ Test set: {X_test.shape[0]:,}")

# Phase 4: Model Design
print("\n🏗️  Phase 4: Building CNN model...")
model = keras.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.MaxPooling2D((2, 2)),
    
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    
    layers.Conv2D(64, (3, 3), activation='relu'),
    
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(62, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

print("✅ Model architecture created")
model.summary()

# Phase 5: Model Training
print("\n🎯 Phase 5: Training model...")
print("⏳ This will take 20-30 minutes...")

callbacks = [
    keras.callbacks.ModelCheckpoint(
        'models/best_model.h5',
        save_best_only=True,
        monitor='val_accuracy',
        verbose=1
    ),
    keras.callbacks.EarlyStopping(
        monitor='val_loss',
        patience=5,
        restore_best_weights=True,
        verbose=1
    ),
    keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=3,
        verbose=1
    )
]

history = model.fit(
    X_train, y_train,
    batch_size=128,
    epochs=20,
    validation_data=(X_val, y_val),
    callbacks=callbacks,
    verbose=1
)

# Phase 6: Model Evaluation
print("\n📈 Phase 6: Evaluating model...")
test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)

print(f"\n{'='*60}")
print(f"🎉 TRAINING COMPLETE!")
print(f"{'='*60}")
print(f"✅ Test Accuracy: {test_accuracy*100:.2f}%")
print(f"✅ Test Loss: {test_loss:.4f}")

# Save final model
model.save('models/character_recognition_model.h5')
print(f"\n💾 Model saved to: models/character_recognition_model.h5")

# Plot training history
print("\n📊 Generating training plots...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.plot(history.history['accuracy'], label='Train')
ax1.plot(history.history['val_accuracy'], label='Validation')
ax1.set_title('Model Accuracy')
ax1.set_xlabel('Epoch')
ax1.set_ylabel('Accuracy')
ax1.legend()
ax1.grid(True)

ax2.plot(history.history['loss'], label='Train')
ax2.plot(history.history['val_loss'], label='Validation')
ax2.set_title('Model Loss')
ax2.set_xlabel('Epoch')
ax2.set_ylabel('Loss')
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.savefig('models/training_curves.png')
print("✅ Training curves saved to: models/training_curves.png")

print(f"\n{'='*60}")
print("🎊 ALL DONE! Next steps:")
print("1. Start backend: python backend/app.py")
print("2. Open frontend: frontend/index.html")
print(f"{'='*60}\n")
