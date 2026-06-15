import sys
import os
import requests
from PyQt5.QtWidgets import QMainWindow, QApplication

# Tự động xử lý đường dẫn để tránh lỗi ModuleNotFoundError
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))
from transposition_ui import Ui_MainWindow

class TranspositionUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # URL kết nối tới Server API Flask
        self.api_url = "http://127.0.0.1:5000/api/transposition"
        
        # Kết nối sự kiện Click
        self.ui.btn_encrypt.clicked.connect(self.handle_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.handle_decrypt)

    def handle_encrypt(self):
        plain_text = self.ui.text_input.toPlainText().strip()
        # Dùng .value() mượt mà vì spin_key đã là Spin Box chuẩn
        key = self.ui.spin_key.value() 
        
        if not plain_text:
            self.ui.text_output.setPlainText("Vui lòng nhập văn bản cần mã hóa!")
            return
            
        payload = {"plain_text": plain_text, "key": key}
        try:
            response = requests.post(f"{self.api_url}/encrypt", json=payload)
            if response.status_code == 200:
                result = response.json().get('encrypted_text', '')
                self.ui.text_output.setPlainText(result)
            else:
                self.ui.text_output.setPlainText(f"Lỗi Server: Mã lỗi {response.status_code}")
        except requests.exceptions.ConnectionError:
            self.ui.text_output.setPlainText("Lỗi kết nối: Bạn đã bật Server Flask (api.py) chưa?")

    def handle_decrypt(self):
        cipher_text = self.ui.text_input.toPlainText().strip()
        key = self.ui.spin_key.value()
        
        if not cipher_text:
            self.ui.text_output.setPlainText("Vui lòng nhập văn bản cần giải mã!")
            return
            
        payload = {"cipher_text": cipher_text, "key": key}
        try:
            response = requests.post(f"{self.api_url}/decrypt", json=payload)
            if response.status_code == 200:
                result = response.json().get('decrypted_text', '')
                self.ui.text_output.setPlainText(result)
            else:
                self.ui.text_output.setPlainText(f"Lỗi Server: Mã lỗi {response.status_code}")
        except requests.exceptions.ConnectionError:
            self.ui.text_output.setPlainText("Lỗi kết nối: Bạn đã bật Server Flask (api.py) chưa?")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TranspositionUI()
    window.show()
    sys.exit(app.exec_())