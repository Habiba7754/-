from PyQt5.QtWidgets import *
from main_Window import Main

app = QApplication([])
win = Main()
win.show()
app.exec_()