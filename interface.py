from PyQt6.QtCharts import QChart, QPieSeries, QChartView
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QTabWidget, QWidget, QPushButton, \
    QLabel, QComboBox, QFormLayout, QScrollArea, QHBoxLayout, QLineEdit, QMessageBox

from ahp import *

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
SPACE_WIDTH = 70


class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.criteria = {}
        self.alternatives = {}
        self.solutions = None

        self.setWindowTitle("Програма МАІ")
        self.setFixedSize(WINDOW_WIDTH, WINDOW_HEIGHT)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout(self.central_widget)

        self.tabs = QTabWidget()
        self.layout.addWidget(self.tabs)

        # Вкладка "Критерії"
        self.tab_criteria = QWidget()
        self.tabs.addTab(self.tab_criteria, "Критерії")

        # Використовуємо QScrollArea для створення прокрутки
        scroll_area = QScrollArea(self.tab_criteria)
        self.tab_criteria.layout = QVBoxLayout(self.tab_criteria)

        # Додаємо інформаційні поля
        criteria_name_label = QLabel("Назва критерію:")
        criteria_score_label = QLabel("Пріоритет критерію(вага):")

        self.first_row_tab_criteria_layout = QHBoxLayout()
        self.first_row_tab_criteria_layout.addSpacing(10)
        self.first_row_tab_criteria_layout.addWidget(criteria_name_label)
        self.first_row_tab_criteria_layout.addSpacing(260)
        self.first_row_tab_criteria_layout.addWidget(criteria_score_label)

        self.first_row_tab_criteria_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.tab_criteria.layout.addLayout(self.first_row_tab_criteria_layout)

        # Додаємо в макет зону прокрутки
        self.tab_criteria.layout.addWidget(scroll_area)
        self.tab_criteria.setLayout(self.tab_criteria.layout)

        scroll_area.setWidgetResizable(True)

        # Вкладка для QScrollArea
        scroll_content = QWidget(scroll_area)
        scroll_area.setWidget(scroll_content)

        self.layout_criteria = QFormLayout(scroll_content)

        # Додаємо перше поле критерію
        name_line = QLineEdit(self)
        name_line.setFixedSize(350, 30)
        score_line = QComboBox(self)
        score_line.setFixedSize(250, 30)
        score_line.addItems([str(i) for i in range(1, 10)])  # Значення від 1 до 9

        # Горизонтальний лейаут для об'єднання назви і оцінки в одному рядку
        row_layout = QHBoxLayout()
        row_layout.addWidget(name_line)
        row_layout.addWidget(score_line)

        self.layout_criteria.addRow(row_layout)

        # Створення кнопки для додавання критеріїв
        self.btn_add_criteria = QPushButton("Додати критерій")
        self.btn_add_criteria.clicked.connect(self.__add_new_criteria)
        self.layout_criteria.addRow(self.btn_add_criteria)

        # Додана кнопка "Зберегти"
        self.btn_save_criteria = QPushButton("Зберегти")
        self.btn_save_criteria.clicked.connect(self.__save_criteria)

        # Задаємо фіксований розмір для кнопок
        button_size = (250, 40)
        self.btn_add_criteria.setFixedSize(*button_size)
        self.btn_save_criteria.setFixedSize(*button_size)

        # Горизонтальний лейаут для розташування обох кнопок
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_add_criteria)
        button_layout.addWidget(self.btn_save_criteria)

        # Притискаємо кнопки до правого краю
        button_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.tab_criteria.layout.addLayout(button_layout)

        # Вкладка альтернативи"
        self.tab_alternative = QWidget()
        self.tabs.addTab(self.tab_alternative, "Альтернативи")
        self.tab_alternative.setDisabled(True)

        # Використовуємо QScrollArea для створення прокрутки
        scroll_area = QScrollArea(self.tab_alternative)
        self.tab_alternative.layout = QVBoxLayout(self.tab_alternative)

        # Додаємо в макет зону прокрутки
        self.tab_alternative.layout.addWidget(scroll_area)
        self.tab_alternative.setLayout(self.tab_alternative.layout)

        scroll_area.setWidgetResizable(True)

        # Вкладка для QScrollArea
        scroll_content = QWidget(scroll_area)
        scroll_area.setWidget(scroll_content)

        self.layout_alternative = QFormLayout(scroll_content)

        # Додаємо інформаційні поля
        alternative_name_label = QLabel("Назва альтернативи:")

        self.first_row_tab_alternative_layout = QHBoxLayout()
        self.first_row_tab_alternative_layout.setSpacing(SPACE_WIDTH)
        self.first_row_tab_alternative_layout.addWidget(alternative_name_label)

        self.first_row_tab_alternative_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.layout_alternative.addRow(self.first_row_tab_alternative_layout)

        # Створення кнопки для додавання алтернатив
        self.btn_add_alternative = QPushButton("Додати альтернативу")
        self.btn_add_alternative.clicked.connect(self.__add_new_alternative)
        self.layout_alternative.addRow(self.btn_add_alternative)

        # Додана кнопка "Зберегти"
        self.btn_save_alternative = QPushButton("Зберегти")
        self.btn_save_alternative.clicked.connect(self.__save_alternatives)

        # Задаємо фіксований розмір для кнопок
        self.btn_add_alternative.setFixedSize(*button_size)
        self.btn_save_alternative.setFixedSize(*button_size)

        # Горизонтальний лейаут для розташування обох кнопок
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_add_alternative)
        button_layout.addWidget(self.btn_save_alternative)

        # Притискаємо кнопки до правого краю
        button_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.tab_alternative.layout.addLayout(button_layout)

        # Вкладка "Результат"
        self.tab_result = QWidget()
        self.tabs.addTab(self.tab_result, "Результат")
        self.tab_result.setDisabled(True)

        # Використовуємо QScrollArea для створення прокрутки
        scroll_area = QScrollArea(self.tab_result)
        self.tab_result.layout = QVBoxLayout(self.tab_result)

        # Додаємо в макет зону прокрутки
        self.tab_result.layout.addWidget(scroll_area)
        self.tab_result.setLayout(self.tab_result.layout)

        scroll_area.setWidgetResizable(True)

        # Вкладка для QScrollArea
        scroll_content = QWidget(scroll_area)
        scroll_area.setWidget(scroll_content)

        self.layout_result = QFormLayout(scroll_content)

        self.chart = QChart()
        self.chart.legend().setVisible(False)
        self.chart_view = QChartView(self.chart)
        self.chart_view.setRenderHint(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)

        # Створіть кнопку для зміни діаграми
        self.btn_change_chart = QPushButton("Змінити діаграму")
        self.btn_change_chart.clicked.connect(self.__change_chart)
        self.btn_change_chart.setFixedSize(*button_size)

        # Горизонтальний лейаут для розташування віджетів
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_change_chart)

        # Притискаємо кнопку до правого краю
        button_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.layout_result.addWidget(self.chart_view)
        self.tab_result.layout.addLayout(button_layout)

    def __add_new_criteria(self):
        if self.layout_criteria.count() == 10:
            self.__show_error("Неможливо створити новий критерій", "Максимальна доступна кількість критеріїв 10.")
            return

        # Додаємо  поле критерію
        name_line = QLineEdit(self)
        name_line.setFixedSize(350, 30)
        score_line = QComboBox(self)
        score_line.setFixedSize(250, 30)
        score_line.addItems([str(i) for i in range(1, 10)])  # Значення від 1 до 9
        btn_delete = QPushButton("Видалити", self)
        btn_delete.setFixedSize(125, 30)
        btn_delete.clicked.connect(lambda: self.layout_criteria.removeRow(row_layout))

        # Горизонтальний лейаут для об'єднання назви і оцінки в одному рядку
        row_layout = QHBoxLayout()
        row_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        row_layout.addWidget(name_line)
        row_layout.addWidget(score_line)
        row_layout.addWidget(btn_delete)

        self.layout_criteria.addRow(row_layout)

    def __add_new_alternative(self):
        if self.layout_alternative.count() - 1 == 10:
            self.__show_error("Неможливо створити нову альтернативу", "Максимальна доступна кількість альтернатив 10.")
            return

        layout = self.first_row_tab_alternative_layout

        # Горизонтальний лейаут для об'єднання назви і оцінки в одному рядку
        row_layout = QHBoxLayout()
        row_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        # Додаємо  поле альтернативи
        name_line = QLineEdit(self)
        name_line.setFixedSize(layout.itemAt(0).widget().size().width() + SPACE_WIDTH - 6, 30)
        row_layout.addWidget(name_line)

        count = len(self.criteria)

        for i in range(1, count + 1):
            width = layout.itemAt(i).widget().size().width()
            score_line = QComboBox(self)
            score_line.setFixedSize(width + SPACE_WIDTH - 6, 30)
            score_line.addItems([str(i) for i in range(1, 10)])  # Значення від 1 до 9
            row_layout.addWidget(score_line)

        btn_delete = QPushButton("Видалити", self)
        btn_delete.setFixedSize(125, 30)
        btn_delete.clicked.connect(lambda: self.layout_alternative.removeRow(row_layout))
        row_layout.addWidget(btn_delete)

        self.layout_alternative.addRow(row_layout)

    def __save_criteria(self):
        self.criteria.clear()
        self.alternatives.clear()
        self.__clear_tab_alternative()
        self.__clear_tab_result()
        self.tab_alternative.setDisabled(True)
        self.tab_result.setDisabled(True)

        count = self.layout_criteria.count()

        if count == 0:
            self.__show_error("Неможливо зберегти критерії", "Повинен бути хоча б один критерій.")
            self.criteria.clear()
            return

        for i in range(0, count):
            row = self.layout_criteria.itemAt(i)
            criterion_name_label = row.itemAt(0).widget()
            criterion_weight_box = row.itemAt(1).widget()
            criterion_name = criterion_name_label.text()
            criterion_weight = int(criterion_weight_box.currentText())

            if self.criteria.get(criterion_name) is not None:
                self.__show_error("Неможливо зберегти критерії", "Усі критерії повинні мати різні назви.")
                self.criteria.clear()
                return
            elif criterion_name == "":
                self.__show_error("Неможливо зберегти критерії", "Усі критерії повинні мати назви.")
                self.criteria.clear()
                return

            self.criteria[criterion_name] = criterion_weight

        keys = list(self.criteria.keys())

        for key in keys:
            criterion = QLabel(key + "(вага):")
            self.first_row_tab_alternative_layout.addWidget(criterion)

        self.tab_alternative.setDisabled(False)

    def __save_alternatives(self):
        self.alternatives.clear()
        self.__clear_tab_result()
        self.tab_result.setDisabled(True)

        count_row = self.layout_alternative.count()

        if count_row - 1 < 2:   # Перший рядок є інформаційним
            self.__show_error("Неможливо зберегти альтернативи", "Мінімальна кількість критеріїв - 2.")
            return

        for i in range(1, count_row):
            row = self.layout_alternative.itemAt(i)
            count_widget = row.count() - 1

            alternative_name_label = row.itemAt(0).widget()
            alternative_name = alternative_name_label.text()
            alternative_weights = []

            if self.alternatives.get(alternative_name) is not None:
                self.__show_error("Неможливо зберегти альтернативи", "Усі альтернативи повинні мати різні назви.")
                self.alternatives.clear()
                return
            elif alternative_name == "":
                self.__show_error("Неможливо зберегти альтернативи", "Усі альтернативи повинні мати назви.")
                self.alternatives.clear()
                return

            for j in range(1, count_widget):
                alternative_weight_box = row.itemAt(j).widget()
                alternative_weight = int(alternative_weight_box.currentText())
                alternative_weights.append(alternative_weight)

            self.alternatives[alternative_name] = alternative_weights

        self.__solve_AHP()
        self.tab_result.setDisabled(False)

    def __show_error(self, text: str, detail: str):
        # Створення діалогового вікна з помилкою
        error_message = QMessageBox(self)
        error_message.setIcon(QMessageBox.Icon.Critical)
        error_message.setWindowTitle("Помилка")
        error_message.setText(text)
        error_message.setInformativeText(detail)
        error_message.setStandardButtons(QMessageBox.StandardButton.Ok)

        # Заблокувати головне вікно поки користувач не закриє діалогове вікно
        error_message.exec()

    def __clear_tab_alternative(self):
        count = self.first_row_tab_alternative_layout.count()

        for i in range(1, count):
            self.first_row_tab_alternative_layout.itemAt(i).widget().deleteLater()

        count_layout = self.layout_alternative.count()

        for i in range(1, count_layout):
            layout = self.layout_alternative.itemAt(i)
            count_widget = layout.count()

            for j in range(count_widget):
                layout.itemAt(j).widget().deleteLater()

            layout.deleteLater()

        self.tab_alternative.setDisabled(True)

    def __clear_tab_result(self):
        self.chart.removeAllSeries()
        self.chart.setTitle("")
        self.tab_result.setDisabled(True)

    def __solve_AHP(self):
        try:
            ahp = AHP(self.criteria, self.alternatives)
            self.solutions = ahp.solve()
            self.__change_chart()
        except:
            self.__show_error("Невідома помилка", "Перегляньте чи правильно розставлені пріоритети.")

    def __change_chart(self):
        solutions_keys = list(self.solutions.keys())
        key = self.chart.title()

        if key:
            inx = solutions_keys.index(key)
        else:
            inx = -1

        # Збільште індекс на 1 (циклічно)
        current_index = (inx + 1) % len(solutions_keys)
        key = solutions_keys[current_index]
        solution = self.solutions.get(key)
        alternatives_names = list(solution.keys())
        series_chart = QPieSeries()

        for i in range(0, len(alternatives_names)):
            series_chart.append(alternatives_names[i], solution.get(alternatives_names[i]))

        self.chart.setTitle(key)

        # Очистіть існуючий QChart та додайте новий QPieSeries
        self.chart.removeAllSeries()
        # Налаштування для відображення значень
        series_chart.setLabelsVisible()

        # Точність відображення
        series_chart.setPieSize(0.8)

        # Встановлюємо значення на кожен сектор
        for slice in series_chart.slices():
            slice.setLabel(f"{slice.label()} - {slice.percentage():.5f}")

        max_percentage_slice = max(series_chart.slices(), key=lambda slice: slice.percentage())

        # Виділення сектора з найбільшим відсотком
        max_percentage_slice.setExploded(True)

        self.chart.addSeries(series_chart)

        # Оновіть відображення
        self.chart_view.repaint()
