from PyQt5 import QtCore, QtWidgets

class Ui_Dialog(object):
    """
    Класс интерфейса, сгенерированный из Qt Designer.
    Отвечает исключительно за создание и расположение виджетов.
    """
    def setupUi(self, Dialog: QtWidgets.QDialog) -> None:
        """
        Настраивает внешний вид окна и создает элементы управления.

        :param Dialog: Окно (QDialog), на которое накладывается интерфейс.
        """
        Dialog.setObjectName("Dialog")
        Dialog.resize(800, 600)
        
        self.next_img_button = QtWidgets.QPushButton(Dialog)
        self.next_img_button.setGeometry(QtCore.QRect(570, 510, 150, 50))
        self.next_img_button.setObjectName("next_img_button")

        self.img = QtWidgets.QLabel(Dialog)
        self.img.setGeometry(QtCore.QRect(70, 30, 600, 450))
        self.img.setObjectName("img")
        
        self.folder_button = QtWidgets.QPushButton(Dialog)
        self.folder_button.setGeometry(QtCore.QRect(110, 510, 150, 50))
        self.folder_button.setObjectName("folder_button")

        self.retranslateUi(Dialog)

    def retranslateUi(self, Dialog: QtWidgets.QDialog) -> None:
        """
        Устанавливает текстовые надписи для элементов интерфейса.

        :param Dialog: Окно (QDialog), на которое накладывается интерфейс.
        """
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.next_img_button.setText(_translate("Dialog", "NEXT"))
        self.img.setText(_translate("Dialog", "TextLabel"))
        self.folder_button.setText(_translate("Dialog", "FOLDER"))