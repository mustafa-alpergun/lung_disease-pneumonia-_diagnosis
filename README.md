English 
Hello In this project, I developed an end-to-end medical diagnostic system that detects pneumonia 
from chest X-ray images using a hybrid deep learning architecture.

Project Overview:🔹 Model Architecture: Designed a hybrid model combining Convolutional Neural Networks
(CNN) for spatial feature extraction and Artificial Neural Networks (ANN) for high-level classification.
🔹Objective: To automate the classification of medical X-rays into "NORMAL" or "PNEUMONIA" categories with high reliability.
🔹Dataset: Chest X-ray Images (Pneumonia) Dataset.
🔹Technical Pipeline & Deployment:
Image Engineering: Images were processed into 150x150 grayscale arrays and normalized ($1/255$) to ensure 
optimal gradient descent.
Hybrid Layers: Utilized multiple Conv2D and MaxPooling2D layers (CNN) to capture lung patterns,
followed by Flatten and Dense layers (ANN) to perform the final diagnostic logic.
Overfitting Control: Integrated Dropout layers to enhance the model's ability to generalize to unseen 
patient data.
Web Deployment: Built a fully functional web application using Streamlit, allowing users to upload X-ray 
files and receive instant diagnostic outcomes.
🔹 Performance Evaluation: Validated using Confusion Matrix and Classification Report to monitor precision and recall, ensuring the model meets clinical evaluation standards.


Tech Stack: Python, Keras, TensorFlow, OpenCV, Streamlit, Matplotlib.
Feel free to review the code and share your feedback!
Author: Mustafa Alpergün



Türkçe 
Merhaba Bu projede, göğüs röntgeni görüntülerini analiz ederek zatürre teşhisi koyan, hibrit bir 
derin öğrenme mimarisi ve web arayüzüne sahip uçtan uca bir sistem geliştirdim.

Proje Detayları:
🔹 Model Mimarisi: Görüntülerden mekansal özellikleri çıkarmak için Evrişimli Sinir Ağları (CNN) ve bu özellikleri anlamlandırıp 
sınıflandırmak için Yapay Sinir Ağları (ANN) katmanlarını birleştiren hibrit bir yapı tasarlandı.
🔹 Amaç: Tıbbi röntgen görüntülerini "NORMAL" veya "PNÖMONİ" (Zatürre) olarak yüksek güvenilirlikle otomatik olarak sınıflandırmak.
🔹 Veri Seti: Chest X-ray Images (Pneumonia) Dataset.
🔹 Teknik Süreç ve Dağıtım:
Görüntü Mühendisliği: Veriler 150x150 boyutunda gri tonlamalı matrislere dönüştürüldü ve eğitim verimliliği için $1/255$ oranında normalize edildi.
Katman Yapısı: Akciğerdeki karakteristik desenleri yakalamak için Conv2D katmanları (CNN), nihai teşhis kararını vermek için ise Flatten ve Dense (ANN) katmanları kullanıldı.
Regülasyon: Modelin yeni hasta verilerinde ezber yapmasını önlemek adına %50 oranında Dropout uygulandı.
Web Entegrasyonu: Eğitilen model, Streamlit kütüphanesi ile kullanıcı dostu bir web arayüzüne dönüştürüldü; böylece kullanıcıların sisteme röntgen yükleyerek anlık sonuç alması sağlandı.
🔹 Performans Değerlendirmesi: Klinik doğruluğu ölçmek amacıyla Karmaşıklık Matrisi (Confusion Matrix) ve Sınıflandırma Raporu metrikleri kullanılarak modelin hassasiyeti (precision) ve duyarlılığı (recall) optimize edildi.

Kullanılan Teknolojiler: Python, Keras, TensorFlow, OpenCV, Streamlit, Matplotlib.
 
 Kodları incelemek ve geliştirme önerilerinizi paylaşmak isterseniz geri bildirimleriniz benim için çok değerli!👇 Yazar: Mustafa Alpergün
