import sys
from PyQt5.QtWidgets import * #импорт библиотек

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лист задач") 
        self.resize(400, 400) 
        self.main_layout = QVBoxLayout() #Слой для надписи и первой задачи

        self.main_layout.addWidget(QLabel("Введите свои задачи в текстовые поля: ")) #Надпись
        self.main_layout.addWidget(QLineEdit()) # первая задача
        self.main_layout.addWidget(QCheckBox("Отметье, если задача выше выполнена")) #Создание кнопки для отметки задачи

        self.main_layout.addWidget(QCheckBox("Высокий уровень задачи"))
        self.main_layout.addWidget(QCheckBox("Средний уровень задачи"))
        self.main_layout.addWidget(QCheckBox("Низкий уровень задачи"))
        
        self.layout_tasks = QVBoxLayout() # слой для новых задач
        self.main_layout.addLayout(self.layout_tasks)

        self.add_btn = QPushButton(("Добавить поле для задачи")) #кнопка для добавления новых задач
        self.add_btn.clicked.connect(self.add_task)
        self.main_layout.addWidget(self.add_btn)
        

        self.setLayout(self.main_layout)

    def add_task(self): # функция для добавления задач
        self.layout_tasks.addWidget(QLineEdit())
        self.layout_tasks.addWidget(QCheckBox("Отметье, если задача выше выполнена"))
        self.layout_tasks.addWidget(QCheckBox("Высокий уровень задачи"))
        self.layout_tasks.addWidget(QCheckBox("Средний уровень задачи"))
        self.layout_tasks.addWidget(QCheckBox("Низкий уровень задачи"))


        

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = App() 
    win.show()
    sys.exit(app.exec_())