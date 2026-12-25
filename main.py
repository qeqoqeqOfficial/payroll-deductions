import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow, QTabWidget
from input_tab import InputTab
from chart_tab import ChartTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Расчёт расходной части заработной платы')
        self.resize(900, 650)
        tabs = QTabWidget()
        tabs.addTab(InputTab(), 'Ввод данных')
        tabs.addTab(ChartTab(self), 'Диаграмма')
        self.setCentralWidget(tabs)
        self.name_label = QLabel('Разработчик: Каверзин А.В.')
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

