import sys
sys.path.append(r"C:\Aplication Programming\Lab2")
import pandas as pd
from iterators import Iterator
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QListWidget, QListWidgetItem, QLabel, QPushButton,
                             QFileDialog)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt




def main() -> None:
    """
    Основная функция программы: Запуск приложения.
    """
    app = QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle('Laba5 - Графическое приложение')
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()