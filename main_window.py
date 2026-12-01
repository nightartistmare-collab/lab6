from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        self.task_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.counter_label = QLabel("Количество задач: 0")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.task_label)
        layout.addLayout(input_layout)
        layout.addWidget(self.task_list)
        layout.addLayout(buttons_layout)
        layout.addWidget(self.counter_label)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)

    def add_task(self):
        task = self.task_input.text().strip()
        if not task:
            QMessageBox.warning(self, "Пустая задача", "Введите название задачи")
            return

        self.task_list.addItem(task)
        self.task_input.clear()
        self.update_counter()

    def delete_task(self):
        row = self.task_list.currentRow()
        if row == -1:
            QMessageBox.warning(self, "Задача не выбрана", "Выберите задачу для удаления")
            return

        answer = QMessageBox.question(
            self,
            "Подтверждение удаления",
            "Удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(row)
            self.update_counter()

    def clear_tasks(self):
        if self.task_list.count() == 0:
            return

        answer = QMessageBox.question(
            self,
            "Подтверждение очистки",
            "Удалить все задачи?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()

    def update_counter(self):
        count = self.task_list.count()
        self.counter_label.setText(f"Количество задач: {count}")
