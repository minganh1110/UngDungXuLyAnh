from tkinter import filedialog
from PIL import Image

def open_image():
    """Hiển thị hộp thoại chọn ảnh và trả về ảnh PIL (Image) nếu chọn thành công"""
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif")]
    )
    if file_path:
        return Image.open(file_path)
    return None
