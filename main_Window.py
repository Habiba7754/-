from PyQt5.QtWidgets import *
import file

class Main(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Yangi film qo'shish ilovasi")
        self.setFixedSize(450, 350)

        self.v_main_lay = QVBoxLayout()

        self.lbl_t = QLabel("Film nomi:")
        self.title_input = QLineEdit()

        self.lbl_d = QLabel("Rejissor")
        self.director_input = QLineEdit()

        self.lbl_y = QLabel("Yili")
        self.year_input = QLineEdit()

        self.lbl_g = QLabel("Janr")
        self.genre_input = QLineEdit()

        self.add_button = QPushButton("Qo'shish")
        self.add_button.clicked.connect(self.add_movie)

        self.v_main_lay.addWidget(self.lbl_t)
        self.v_main_lay.addWidget(self.title_input)

        self.v_main_lay.addWidget(self.lbl_d)
        self.v_main_lay.addWidget(self.director_input)
        
        self.v_main_lay.addWidget(self.lbl_y)
        self.v_main_lay.addWidget(self.year_input)
        
        self.v_main_lay.addWidget(self.lbl_g)
        self.v_main_lay.addWidget(self.genre_input)

        self.v_main_lay.addWidget(self.add_button)

        self.setLayout(self.v_main_lay)

    def add_movie(self):
        title = self.title_input.text().strip()
        director = self.director_input.text().strip()
        year = self.year_input.text().strip()
        genre = self.genre_input.text().strip()

        if not title or not director or not year or not genre:
            QMessageBox.warning(self, "Xatolik", "Iltimos, barcha ma'lumotlarni to'ldiring!")

        if not year.isdigit():
            QMessageBox.warning(self, "Xatolik", "Yil raqam bo'lishi kerak!")

        movie = {
            "title": title,
            "director": director,
            "year": int(year),
            "genre": genre
        }

        file.add_movie(movie)

        QMessageBox.information(self, "Muvaffaqiyat", "Film muvaffaqiyatli qo'shildi!")

        self.title_input.clear()
        self.director_input.clear()
        self.year_input.clear()
        self.genre_input.clear()