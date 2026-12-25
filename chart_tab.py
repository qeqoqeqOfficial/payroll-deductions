from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QLabel
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record

class ChartTab(QWidget):
    def __init__(self, parent_window=None):
        super().__init__()
        self.parent_window = parent_window
        layout = QVBoxLayout(self)
        filters = QHBoxLayout()
        self.f_union = QComboBox()
        self.f_union.addItems(['Все', 'Да', 'Нет'])
        self.f_year = QComboBox()
        self._reload_years()
        self.draw_button = QPushButton('Гистограмма занятости')
        self.draw_button.clicked.connect(self.draw)
        for widget in (QLabel('Членство в профсоюзе:'), self.f_union, QLabel('Год:'), self.f_year, self.draw_button):
            filters.addWidget(widget)
        layout.addLayout(filters)
        self.figure = Figure(figsize=(7, 5))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        years = sorted({row.year for row in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for year in years:
            self.f_year.addItem(str(year))

    def draw(self):
        selected_year = self.f_year.currentText()
        self._reload_years()
        if selected_year != 'Все':
            self.f_year.setCurrentText(selected_year)
        query = session.query(Record)
        if self.f_union.currentText() != 'Все':
            query = query.filter(Record.union_member == (self.f_union.currentText() == 'Да'))
        if self.f_year.currentText() != 'Все':
            query = query.filter(Record.year == int(self.f_year.currentText()))
        rows = query.order_by(Record.year, Record.id).all()
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center', transform=ax.transAxes)
            self._bars = []
            self._values = []
            self.canvas.draw()
            return
        values = [sum(row.ndfl for row in rows), sum(row.union_fee for row in rows)]
        bars = ax.bar(['НДФЛ', 'Профвзнос'], values, color='#4a90d9')
        ax.set_ylabel('Сумма, руб.')
        ax.set_title(f'Удержания по {len(rows)} записям')
        ax.grid(axis='y', alpha=0.3)
        self._bars = list(bars)
        self._values = values
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes and hasattr(self, '_bars'):
            for index, bar in enumerate(self._bars):
                if bar.contains(event)[0]:
                    name = ['НДФЛ', 'Профвзнос'][index]
                    title = f'{name}: {self._values[index]:.2f} руб.'
                    if self.parent_window is not None:
                        self.parent_window.setWindowTitle(title)
                    else:
                        self.setWindowTitle(title)
                    break

    def on_move(self, event):
        over = bool(event.inaxes and hasattr(self, '_bars') and any(bar.contains(event)[0] for bar in self._bars))
        self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)
