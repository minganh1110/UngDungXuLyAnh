import cv2 

def TimbienanhbolocCanny_from_image(image):
    # Chuyển đổi ảnh sang định dạng xám
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Áp dụng bộ lọc Canny
    edges = cv2.Canny(gray, 100, 200)
    
    # Chuyển đổi ảnh biên sang định dạng BGR để hiển thị
    edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    return edges_colored