import tkinter as tk
from PIL import ImageTk,Image
import controller.openimage as openimage
import controller.nhandienkhuonmat as nhandienkhuonmat
import controller.TimbienanhbolocCanny as TimbienanhbolocCanny
import numpy as np
import cv2
class ImageAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ứng dụng xử lý Ảnh")
        self.root.geometry("1100x700")
        

        self.original_image = None
        self.tk_image = None
        self.display_image= None
        self.contrast=1.5
        # Tiêu đề
        tk.Label(root, text="ỨNG DỤNG XỬ LÝ ẢNH", fg="gold",
                 font=("Arial", 20, "bold")).pack(pady=10)

        # Frame chính chia trái - phải
        main_frame = tk.Frame(root, bg="#2c3e50")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # === KHUNG TRÁI (hiển thị ảnh) ===
        left_frame = tk.Frame(main_frame, width=700, height=500)
        left_frame.pack(side="left", fill="both", expand=True)

        self.image_label = tk.Label(left_frame, bg="black", relief="sunken", bd=3)
        self.image_label.pack(expand=True, fill="both", padx=10, pady=10)

        # === KHUNG PHẢI (nút chức năng) ===
        right_frame = tk.Frame(main_frame, bg="#34495e", bd=2, relief="groove", padx=10, pady=10)
        right_frame.pack(side="left", fill="y")

        tk.Label(right_frame, text="Chức năng", bg="#34495e", fg="white",
                 font=("Arial", 14, "bold")).pack(pady=5)

        # Nút "Mở ảnh" gắn sự kiện mở ảnh
        tk.Button(right_frame, text="Mở ảnh", width=25, height=1,
                  bg="blue", fg="white", font=("Arial", 10, "bold"),
                  relief="raised", bd=2, cursor="hand2",
                  command=self.open_image_and_show).pack(pady=4)

        # Các nút còn lại (chưa cần xử lý)
        self.action_buttons = []
        button_labels = [
            ("Reset", self.reset_image),
            ("Chuyển ảnh xám", self.chuyenanhthanhxam),
            ("Làm mờ ảnh", self.lammoanh),
            ("Phản chiếu ngang", self.phanchieungang),
            ("Phản chiếu dọc", self.phanchieudoc),
            ("Làm nét ảnh", self.lamnetanh),
            ("Làm nhiễu ảnh", self.locnhieuanh),
            ("Nhận diện khuôn mặt", self.nhan_dien_khuon_mat),
            ("Biên ảnh bộ lọc Canny", self.TimbienanhbolocCanny),
        ]
        for label, cmd in button_labels:
            btn = tk.Button(right_frame, text=label, width=25, height=1,
                            bg="blue", fg="white", font=("Arial", 10, "bold"),
                            relief="raised", bd=2, cursor="hand2",
                            command=cmd,
                            state="disabled")  
            btn.pack(pady=4)
            self.action_buttons.append(btn)

        # Thanh chỉnh tương phản
        self.scale_frame = tk.LabelFrame(right_frame, text=f"Tương phản: {self.contrast:.1f}", fg="white", bg="#34495e",
                                    font=("Arial", 10, "bold"), padx=5, pady=5)
        self.scale_frame.pack(pady=8)

        


        btn_giam = tk.Button(self.scale_frame, text="-", width=3, bg="#e74c3c", fg="white",
                            font=("Arial", 10, "bold"),command=self.giamdotuongphan,state="disabled")
        btn_giam.pack(side="left", padx=3)

        btn_tang = tk.Button(self.scale_frame, text="+", width=3, bg="#2ecc71", fg="white",
                            font=("Arial", 10, "bold"),command=self.tangdotuongphan,state="disabled")  
        btn_tang.pack(side="left", padx=3)

        btn_apdung = tk.Button(self.scale_frame, text="Áp dụng", width=10, bg="#f39c12", fg="white",
                            font=("Arial", 10, "bold"),command=self.apdungdotuongphan,state="disabled")  
        btn_apdung.pack(side="left", padx=6)

        self.action_buttons.append(btn_giam)
        self.action_buttons.append(btn_tang)
        self.action_buttons.append(btn_apdung)
    


    def show_image_on_gui(self, pil_image):
        resized = pil_image.resize((500, 400))
        self.tk_image = ImageTk.PhotoImage(resized)
        self.image_label.config(image=self.tk_image)
        self.image_label.image = self.tk_image
    def open_image_and_show(self):
        image = openimage.open_image()
        if image:
            self.original_image = image
            self.display_image = image
            self.show_image_on_gui(image)

            for btn in self.action_buttons:
                btn.config(state="normal") 
            
    def chuyenanhthanhxam(self):
        if self.original_image:
            gray_image = self.original_image.convert("L")
            self.display_image = gray_image
            self.show_image_on_gui(gray_image)
    def reset_image(self):
        if self.original_image:
            self.display_image = self.original_image
            self.show_image_on_gui(self.original_image)

    def lammoanh(self):
        if self.display_image:
            # chuyen anh sang openCV
            img_cv= cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            # Lam mo anh
            blurred_cv = cv2.GaussianBlur(img_cv, (5, 5), 0)
            # Chuyen lai ve PIL
           
            blurred_rgb = cv2.cvtColor(blurred_cv, cv2.COLOR_BGR2RGB)
            blurred_pil = Image.fromarray(blurred_rgb)

            # cap nhat anh hien tai de lam mo tiep lan sau
            self.display_image = blurred_pil

            # Hien thi len giao dien
            self.show_image_on_gui(blurred_pil)

    def phanchieungang(self):
        if self.display_image:
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            flipped_cv = cv2.flip(img_cv, 1)

            # Chuyển đổi lại về PIL
            flipped_rgb = cv2.cvtColor(flipped_cv, cv2.COLOR_BGR2RGB)
            flipped_pil = Image.fromarray(flipped_rgb)

            # Cap nhat anh hien tai de lam mo tiep lan sau
            self.display_image = flipped_pil
            #hien thi len giao dien
            self.show_image_on_gui(flipped_pil)
    def phanchieudoc(self):
        if self.display_image:
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            flipped_cv = cv2.flip(img_cv, 0)

            # Chuyển đổi lại về PIL
            flipped_rgb = cv2.cvtColor(flipped_cv, cv2.COLOR_BGR2RGB)
            flipped_pil = Image.fromarray(flipped_rgb)

            # Cap nhat anh hien tai de lam mo tiep lan sau
            self.display_image = flipped_pil
            #hien thi len giao dien
            self.show_image_on_gui(flipped_pil)

    def lamnetanh(self):
        if self.display_image:
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            # Làm nét ảnh bằng bộ lọc kernel

            kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
            sharpened_cv = cv2.filter2D(img_cv, -1, kernel)

            # Chuyển đổi lại về PIL
            sharpened_rgb = cv2.cvtColor(sharpened_cv, cv2.COLOR_BGR2RGB)
            sharpened_pil = Image.fromarray(sharpened_rgb)

            # Cap nhat anh hien tai de lam mo tiep lan sau
            self.display_image = sharpened_pil

            # Hien thi len giao dien
            self.show_image_on_gui(sharpened_pil)
    def locnhieuanh(self):
        if self.display_image:
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            # Lọc nhiễu bằng bộ lọc Non-local Means
            denoised_cv = cv2.fastNlMeansDenoisingColored(img_cv, None, h=10, hColor=10, templateWindowSize=7, searchWindowSize=21)
            # Chuyển đổi lại về PIL
            denoised_rgb = cv2.cvtColor(denoised_cv, cv2.COLOR_BGR2RGB)
            denoised_pil = Image.fromarray(denoised_rgb)
            # Cập nhật ảnh hiện tại
            self.display_image = denoised_pil
            # Hiển thị lên giao diện
            self.show_image_on_gui(denoised_pil)
    def capnhattext(self):
        self.scale_frame.config(text=f"Tương phản: {self.contrast:.1f}")

    def tangdotuongphan(self):
        self.contrast += 0.1
        self.capnhattext()

    def giamdotuongphan(self):
        if self.contrast > 0.1:
            self.contrast -= 0.1
            self.capnhattext()
        else:
            print("Tương phản không thể nhỏ hơn 0.1")
    def apdungdotuongphan(self):
        if self.display_image:
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            # Áp dụng tương phản
            contrast_cv = cv2.convertScaleAbs(img_cv, alpha=self.contrast, beta=0)

            # Chuyển đổi lại về PIL
            contrast_rgb = cv2.cvtColor(contrast_cv, cv2.COLOR_BGR2RGB)
            contrast_pil = Image.fromarray(contrast_rgb)

            # Cập nhật ảnh hiện tại để làm mờ tiếp lần sau
            self.display_image = contrast_pil

            # Hiển thị lên giao diện
            self.show_image_on_gui(contrast_pil)
            
    def nhan_dien_khuon_mat(self):
        if self.original_image:
            # chuyen anh sang openCV
            image = cv2.cvtColor(np.array(self.original_image), cv2.COLOR_RGB2BGR)
            if image is not None :
                detected_image, count = nhandienkhuonmat.nhandienkhuonmat_from_image(image)
                # Chuyển đổi lại về PIL
                detected_rgb = cv2.cvtColor(detected_image, cv2.COLOR_BGR2RGB)
                
                detected_pil = Image.fromarray(detected_rgb)
                self.display_image = detected_pil
                # Hiển thị lên giao diện
                self.show_image_on_gui(detected_pil)
                # Hiển thị số lượng khuôn mặt đã phát hiện
                tk.messagebox.showinfo("Kết quả", f"Đã phát hiện {count} khuôn mặt trong ảnh.")
    def TimbienanhbolocCanny(self):
        if self.display_image:
            # Chuyển đổi ảnh sang định dạng OpenCV
            img_cv = cv2.cvtColor(np.array(self.display_image), cv2.COLOR_RGB2BGR)
            # Áp dụng bộ lọc Canny
            edges_cv = TimbienanhbolocCanny.TimbienanhbolocCanny_from_image(img_cv)

            # Chuyển đổi lại về PIL
            edges_rgb = cv2.cvtColor(edges_cv, cv2.COLOR_BGR2RGB)
            edges_pil = Image.fromarray(edges_rgb)

            # Cập nhật ảnh hiện tại để làm mờ tiếp lần sau
            self.display_image = edges_pil

            # Hiển thị lên giao diện
            self.show_image_on_gui(edges_pil)
    
