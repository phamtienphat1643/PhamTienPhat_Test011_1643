import sys
from PyQt5.QtWidgets import QApplication, QDialog, QMessageBox
import requests
from ui.Transposition import Ui_Dialog 

class TranspositionApp(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.base_url = "http://127.0.0.1:5000/api/transposition"

        self.ui.btn_encrypt.clicked.connect(self.encrypt_text_api)
        self.ui.btn_decrypt.clicked.connect(self.decrypt_text_api)

    def encrypt_text_api(self):
        plain_text = self.ui.txt_plainText.toPlainText()
        key_str = self.ui.txt_key.toPlainText().strip()
        
        if not plain_text or not key_str:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ Plain Text và Key!")
            return
            
        try:
            payload = {
                "plain_text": plain_text,
                "key": key_str
            }
            response = requests.post(f"{self.base_url}/encrypt", json=payload)
            
            if response.status_code == 200:

                encrypted_result = response.json().get("encrypted_text", "")
                self.ui.txt_cipherText.setPlainText(encrypted_result)
            else:
                QMessageBox.warning(self, "Lỗi", f"Server báo lỗi {response.status_code}:\n{response.text[:200]}")
                
        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Lỗi hệ thống", "Không thể kết nối đến server Flask (127.0.0.1:5000)!")

    def decrypt_text_api(self):
        cipher_text = self.ui.txt_cipherText.toPlainText()
        key_str = self.ui.txt_key.toPlainText().strip()
        
        if not cipher_text or not key_str:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ Cipher Text và Key!")
            return
            
        try:
            payload = {
                "cipher_text": cipher_text,
                "key": key_str
            }
            response = requests.post(f"{self.base_url}/decrypt", json=payload)
            
            if response.status_code == 200:
                decrypted_result = response.json().get("decrypted_text", "")
                self.ui.txt_plainText.setPlainText(decrypted_result)
            else:
                QMessageBox.warning(self, "Lỗi", f"Server báo lỗi {response.status_code}:\n{response.text[:200]}")
                
        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Lỗi hệ thống", "Không thể kết nối đến server Flask (127.0.0.1:5000)!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TranspositionApp()
    window.show()
    sys.exit(app.exec_())