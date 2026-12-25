from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QComboBox, QSpinBox, QSlider, QLineEdit, QPushButton, QLabel, QMessageBox
from database import session, Record

SALARY = 28000.0
EMPLOYEE_DEDUCTION = 500.0
DEPENDENT_DEDUCTION = 1200.0
UNION_PERCENT = 1.0

class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.object = QComboBox()
        self.object.addItem('Работник — оклад 28 000 руб.')
        self.dependents = QSpinBox()
        self.dependents.setRange(1, 10)
        self.dependents.setValue(1)
        self.union_member = QComboBox()
        self.union_member.addItems(['Да', 'Нет'])
        self.year = QLineEdit('2026')
        self.year.setPlaceholderText('Год')
        self.ndfl_slider = QSlider(Qt.Horizontal)
        self.ndfl_slider.setRange(10, 20)
        self.ndfl_slider.setValue(13)
        self.ndfl_percent_label = QLabel('13%')
        slider_row = QHBoxLayout()
        slider_row.addWidget(self.ndfl_slider)
        slider_row.addWidget(self.ndfl_percent_label)
        slider_widget = QWidget()
        slider_widget.setLayout(slider_row)

        form.addRow('Справочный объект:', self.object)
        form.addRow('Количество иждивенцев:', self.dependents)
        form.addRow('Членство в профсоюзе:', self.union_member)
        form.addRow('Год:', self.year)
        form.addRow('Процент НДФЛ:', slider_widget)
        layout.addLayout(form)
        self.ndfl_slider.valueChanged.connect(self._update_percent_label)

        self.ndfl_result = QLineEdit()
        self.union_result = QLineEdit()
        self.total_result = QLineEdit()
        for field in (self.ndfl_result, self.union_result, self.total_result):
            field.setReadOnly(True)
        results = QFormLayout()
        results.addRow('НДФЛ, руб.:', self.ndfl_result)
        results.addRow('Профсоюзный взнос, руб.:', self.union_result)
        results.addRow('Итого удержано, руб.:', self.total_result)
        layout.addLayout(results)

        buttons = QHBoxLayout()
        self.ndfl_button = QPushButton('НДФЛ')
        self.union_button = QPushButton('Профсоюзный взнос')
        self.total_button = QPushButton('Итого удержано')
        buttons.addWidget(self.ndfl_button)
        buttons.addWidget(self.union_button)
        buttons.addWidget(self.total_button)
        layout.addLayout(buttons)
        self.save_button = QPushButton('Сохранить в БД')
        layout.addWidget(self.save_button)
        layout.addStretch()

        self.ndfl_button.clicked.connect(self.calculate_ndfl)
        self.union_button.clicked.connect(self.calculate_union)
        self.total_button.clicked.connect(self.calculate_total)
        self.save_button.clicked.connect(self.save)

    def _update_percent_label(self, value):
        self.ndfl_percent_label.setText(f'{value}%')

    def _calculate_ndfl(self):
        taxable = SALARY - EMPLOYEE_DEDUCTION - self.dependents.value() * DEPENDENT_DEDUCTION
        return taxable * self.ndfl_slider.value() / 100

    def _calculate_union(self):
        if self.union_member.currentText() == 'Да':
            return SALARY * UNION_PERCENT / 100
        return 0.0

    def calculate_ndfl(self):
        value = self._calculate_ndfl()
        self.ndfl_result.setText(f'{value:.2f}')
        return value

    def calculate_union(self):
        value = self._calculate_union()
        self.union_result.setText(f'{value:.2f}')
        return value

    def calculate_total(self):
        ndfl = self.calculate_ndfl()
        union_fee = self.calculate_union()
        total = ndfl + union_fee
        self.total_result.setText(f'{total:.2f}')
        return total

    def save(self):
        if not self.year.text().isdigit() or not 2000 <= int(self.year.text()) <= 2100:
            QMessageBox.warning(self, 'Ошибка', 'Введите корректный год')
            return
        ndfl = self.calculate_ndfl()
        union_fee = self.calculate_union()
        total = ndfl + union_fee
        record = Record(
            dependents=self.dependents.value(),
            year=int(self.year.text()),
            union_member=self.union_member.currentText() == 'Да',
            ndfl_percent=float(self.ndfl_slider.value()),
            ndfl=ndfl,
            union_fee=union_fee,
            total_withheld=total
        )
        session.add(record)
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
