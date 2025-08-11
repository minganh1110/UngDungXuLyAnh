import cv2

def nhandienkhuonmat_from_image(image):
    # Tạo bộ phân loại khuôn mặt
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    # Chuyển đổi ảnh sang định dạng xám
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Phát hiện khuôn mặt
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=6, minSize=(30, 30))
    count = 0
    # Vẽ hình chữ nhật quanh các khuôn mặt
    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)
        count += 1
    # Hiển thị số lượng khuôn mặt đã phát hiện
    return image, count
