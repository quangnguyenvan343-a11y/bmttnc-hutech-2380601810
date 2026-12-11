import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.rsa import Ui_MainWindow
import requests

BASE = "http://127.0.0.1:5000/api/rsa"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    # ---------- Hàm hỗ trợ ----------
    def show_info(self, text, icon=QMessageBox.Information):
        msg = QMessageBox()
        msg.setIcon(icon)
        msg.setText(text)
        msg.exec_()

    def show_api_error(self, response):
        """Hiện lỗi do server trả về (mã khác 200)."""
        try:
            detail = response.json().get("error", response.text)
        except ValueError:
            detail = response.text
        print("Error while calling API:", response.status_code, detail)
        self.show_info("Error: %s" % detail, QMessageBox.Warning)

    def show_connection_error(self, e):
        print("Error: %s" % str(e))
        self.show_info(
            "Cannot connect to the server.\n"
            "Please run api.py in lab-03 first.",
            QMessageBox.Warning
        )

    # ---------- Gọi API ----------
    def call_api_gen_keys(self):
        url = BASE + "/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                self.show_info(data["message"])
            else:
                self.show_api_error(response)
        except requests.exceptions.RequestException as e:
            self.show_connection_error(e)

    def call_api_encrypt(self):
        url = BASE + "/encrypt"
        payload = {
            "message": self.ui.txt_plain_text.toPlainText(),
            "key_type": "public"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])
                self.show_info("Encrypted Successfully")
            else:
                self.show_api_error(response)
        except requests.exceptions.RequestException as e:
            self.show_connection_error(e)

    def call_api_decrypt(self):
        url = BASE + "/decrypt"
        payload = {
            "ciphertext": self.ui.txt_cipher_text.toPlainText(),
            "key_type": "private"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_message"])
                self.show_info("Decrypted Successfully")
            else:
                self.show_api_error(response)
        except requests.exceptions.RequestException as e:
            self.show_connection_error(e)

    def call_api_sign(self):
        url = BASE + "/sign"
        payload = {
            "message": self.ui.txt_info.toPlainText()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_sign.setText(data["signature"])
                self.show_info("Signed Successfully")
            else:
                self.show_api_error(response)
        except requests.exceptions.RequestException as e:
            self.show_connection_error(e)

    def call_api_verify(self):
        url = BASE + "/verify"
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    self.show_info("Verified Successfully")
                else:
                    self.show_info("Verified Fail")
            else:
                self.show_api_error(response)
        except requests.exceptions.RequestException as e:
            self.show_connection_error(e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())