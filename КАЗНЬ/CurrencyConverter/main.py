import sys
from PyQt5 import QtWidgets
from ui import Ui_MainWindow

class CurrencyConv(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.init_UI()

    def init_UI(self):
        self.ui.input_currency.setPlaceholderText("Из валюты: USD")
        self.ui.input_amount.setPlaceholderText("У меня есть: 100")
        self.ui.output_currency.setPlaceholderText("В валюту: EUR")
        self.ui.output_amount.setPlaceholderText("Я получу: ...")
        self.ui.button_convert.clicked.connect(self.converter)

    def converter(self):
        self.ui.output_amount.clear()
        for field in self.findChildren(QtWidgets.QLineEdit):
            text = field.text().strip().replace(",", ".")
            try:
                amount = float(text)
                result = round(amount * 0.9245, 2)
                self.ui.output_amount.setText(str(result))
                return
            except ValueError:
                pass
        self.ui.output_amount.setText("Введите число!")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = CurrencyConv()
    window.show()
    sys.exit(app.exec_())