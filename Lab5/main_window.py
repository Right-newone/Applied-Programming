import sys
import pandas as pd
from iterators import Iterator
from PyQt5.QtWidgets import QDialog, QFileDialog, QMessageBox, QApplication
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from output import Ui_Dialog

class MyDialog(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.img.setAlignment(Qt.AlignCenter)
        self.paths: list[str] = []
        self.current_index: int = -1

        self.folder_button.clicked.connect(self.choose_source)
        self.next_img_button.clicked.connect(self.show_next_image)

        self.img.setText("Выберите папку или файл аннотации")

    def choose_source(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("Выбор источника")
        msg.setText("Что вы хотите открыть?")
        btn_folder = msg.addButton("📁 Папку", QMessageBox.AcceptRole)
        btn_file   = msg.addButton("📄 CSV-файл", QMessageBox.AcceptRole)
        msg.addButton("Отмена", QMessageBox.RejectRole)
        msg.exec_()

        if msg.clickedButton() == btn_folder:
            path = QFileDialog.getExistingDirectory(
                self, "Выберите папку с данными",
                r"C:\Aplication Programming\Lab2"
            )
        elif msg.clickedButton() == btn_file:
            path, _ = QFileDialog.getOpenFileName(
                self, "Выберите CSV-файл аннотации",
                r"C:\Aplication Programming\Lab2",
                "CSV-файлы (*.csv);;Все файлы (*.*)"
            )
        else:
            return

        if not path:
            return

        try:
            it = Iterator(path)
            self.paths = list(it)
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать источник:\n{e}")
            return

        if not self.paths:
            QMessageBox.warning(self, "Пусто", "В источнике не найдено файлов.")
            return

        self.current_index = -1
        self.show_next_image()

    def show_next_image(self):
        if not self.paths:
            QMessageBox.information(self, "Нет данных",
                "Сначала выберите папку или CSV-файл.")
            return

        self.current_index += 1
        if self.current_index >= len(self.paths):
            self.current_index = 0

        path = self.paths[self.current_index]

        pixmap = QPixmap(path)
        
        if pixmap.isNull():
            self.img.clear()
            self.img.setText(f"Не удалось загрузить:\n{path}")
        else:
            img_w = pixmap.width()
            img_h = pixmap.height()
            label_w = self.img.width()
            label_h = self.img.height()
            if img_w > label_w or img_h > label_h:
                pixmap = pixmap.scaled(
                    label_w, 
                    label_h, 
                    Qt.KeepAspectRatio,           
                    Qt.SmoothTransformation      
                )

            self.img.setPixmap(pixmap)
        self.setWindowTitle(f"[{self.current_index + 1}/{len(self.paths)}]")


def main() -> None:
    """
    Основная функция программы: Запуск приложения.
    """
    app = QApplication(sys.argv)
    window = MyDialog()
    window.setWindowTitle('Laba5 - Графическое приложение')
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()