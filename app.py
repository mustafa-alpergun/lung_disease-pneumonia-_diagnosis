import streamlit as st
import cv2
import numpy as np
from keras.models import load_model

model = load_model('pnomoni_model.h5')
img_size = 150

st.title("Pnömoni Tespit Sistemi")
uploaded_file = st.file_uploader("Röntgen Görüntüsü Yükleyin", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img_array = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)
    st.image(img_array, caption='Yüklenen Görüntü')
    
    yeni_array = cv2.resize(img_array, (img_size, img_size))
    X_yeni = np.array(yeni_array).reshape(-1, img_size, img_size, 1) / 255.0
    
    tahmin = model.predict(X_yeni)
    
    if tahmin[0][0] > 0.5:
        st.error("Sonuç: PNEUMONIA")
    else:
        st.success("Sonuç: NORMAL")