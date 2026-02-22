import os 
import cv2 
import numpy as np  
import matplotlib.pyplot as plt 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score 
from sklearn.metrics import classification_report, confusion_matrix
from keras.models import Sequential 
from keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

categories = ['NORMAL', 'PNEUMONIA'] 
img_size = 150
data = []

def data_creat(data_path):
    for category in categories:
        path = os.path.join(data_path, category)
        class_value = categories.index(category)
        for image in os.listdir(path):
            try:
                img_array = cv2.imread(os.path.join(path,image), cv2.IMREAD_GRAYSCALE)
                new_array = cv2.resize(img_array, (img_size, img_size))
                data.append([new_array, class_value])
            except Exception as e:
                pass
data_creat(r"C:\Users\muham\Downloads\archive (15)\chest_xray\train")

import random 
random.shuffle(data)

X = []
y = []

for features, label in data:
    X.append(features)
    y.append(label)
X = np.array(X).reshape(-1, img_size, img_size, 1)    
X = X/  255.0
y = np.array(y)


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(img_size, img_size, 1)),
    MaxPooling2D(2, 2),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Flatten(),
    Dense(128, activation='relu'),
    Dropout(0.5),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

history = model.fit(X_train, y_train, epochs=10, validation_data=(X_test, y_test))

plt.plot(history.history['accuracy'], label='Educational Accuracy')
plt.plot(history.history['val_accuracy'], label='Verification Accuracy')
plt.legend()
plt.show()

loss, accuracy = model.evaluate(X_test, y_test)
print(f"Test Accuracy: {accuracy * 100:.2f}%")

model.save('pnomoni_model.h5')
y_pred = (model.predict(X_test) > 0.5).astype("int32")


print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))


def tahmin_et(img_path):
    img_array = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    new_array = cv2.resize(img_array, (img_size, img_size))
    X_new = np.array(new_array).reshape(-1, img_size, img_size, 1) / 255.0
    
    predict = model.predict(X_new)
    
    if predict[0][0] > 0.5:
        print("outcome: PNEUMONIA")
    else:
        print("outcome: NORMAL")

tahmin_et(r"C:\Users\muham\Downloads\archive (15)\chest_xray\test\NORMAL\NORMAL2-IM-0380-0001.jpeg")






























































