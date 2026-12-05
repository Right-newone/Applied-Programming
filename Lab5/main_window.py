import sys
import pandas as pd
from PyQt5.QtWidgets import (QApplication, QWidget, QTableWidget, QVBoxLayout, QTableWidgetItem)

app = QApplication(sys.argv)

dataset = r"C:\Aplication Programming\Lab2\annotation.csv"
try:
    df = pd.read_csv(dataset, sep=';')
except FileNotFoundError:
    print("Ошибка: Файл не найден! Проверьте путь.")
    sys.exit()


window = QWidget()
window.setWindowTitle("Просмотр датасета из Лабы №2")
window.resize(800, 720)

table = QTableWidget()
table.setRowCount(df.shape[0])
table.setColumnCount(df.shape[1])

table.setHorizontalHeaderLabels(df.columns)

for col in range(df.shape[1]):
    for row in range(df.shape[0]):
        item = QTableWidgetItem(str(df.iat[row, col]))
        table.setItem(row, col, item)

layout = QVBoxLayout()
layout.addWidget(table)
window.setLayout(layout)

window.show()


sys.exit(app.exec_())