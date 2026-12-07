import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QDialog, QFileDialog, QMessageBox

from iterators import Iterator
from output import Ui_Dialog

class MyDialog(QDialog, Ui_Dialog):
    """
    Главное окно приложения для просмотра датасета.
    Наследует интерфейс из Qt Designer и реализует логику переключения.
    """

    def __init__(self) -> None:
        """Инициализация окна и привязка обработчиков событий."""
        super().__init__()
        self.setupUi(self)
        self.img.setAlignment(Qt.AlignCenter)
        self.paths: list[str] = []
        self.current_index: int = -1

        self.folder_button.clicked.connect(self.choose_source)
        self.next_img_button.clicked.connect(self.show_next_image)

        self.img.setText("Выберите папку или файл аннотации")

    def choose_source(self) -> None:
        """Открывает диалог выбора папки или CSV-файла и загружает пути."""
        msg: QMessageBox = QMessageBox(self)
        msg.setWindowTitle("Выбор источника")
        msg.setText("Что вы хотите открыть?")
        btn_folder = msg.addButton("Папку", QMessageBox.AcceptRole)
        btn_file = msg.addButton("CSV-файл", QMessageBox.AcceptRole)
        msg.addButton("Отмена", QMessageBox.RejectRole)
        msg.exec_()

        path: str = ""

        if msg.clickedButton() == btn_folder:
            path = QFileDialog.getExistingDirectory(
                self,
                "Выберите папку с данными",
                r"C:\Aplication Programming\Lab2"
            )
        elif msg.clickedButton() == btn_file:
            path, _ = QFileDialog.getOpenFileName(
                self,
                "Выберите CSV-файл аннотации",
                r"C:\Aplication Programming\Lab2",
                "CSV-файлы (*.csv);;Все файлы (*.*)"
            )
        else:
            return

        if not path:
            return

        try:
            it: Iterator = Iterator(path)
            self.paths = list(it)
        except Exception as e:
            QMessageBox.critical(
                self,
                "Ошибка",
                f"Не удалось прочитать источник:\n{e}"
            )
            return

        if not self.paths:
            QMessageBox.warning(
                self,
                "Пусто",
                "В источнике не найдено файлов."
            )
            return

        self.current_index = -1
        self.show_next_image()

    def show_next_image(self) -> None:
        """Отображает следующее изображение из списка с сохранением пропорций."""
        if not self.paths:
            QMessageBox.information(
                self,
                "Нет данных",
                "Сначала выберите папку или CSV-файл."
            )
            return

        self.current_index += 1
        if self.current_index >= len(self.paths):
            self.current_index = 0

        path: str = self.paths[self.current_index]
        pixmap: QPixmap = QPixmap(path)

        if pixmap.isNull():
            self.img.clear()
            self.img.setText(f"Не удалось загрузить:\n{path}")
        else:
            img_w: int = pixmap.width()
            img_h: int = pixmap.height()
            label_w: int = self.img.width()
            label_h: int = self.img.height()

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
    """Основная функция программы: Запуск приложения."""
    app: QApplication = QApplication(sys.argv)
    window: MyDialog = MyDialog()
    window.setWindowTitle('Laba5')
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()