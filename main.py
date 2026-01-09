# main.py
import sys
from PySide6.QtWidgets import QApplication
from core.main_window import MainWindow

from qt_material import apply_stylesheet
import qdarkstyle

def main():
    app = QApplication(sys.argv)

    # 可选：应用样式表
    # with open("resources/styles.qss", "r") as f:
    #     app.setStyleSheet(f.read())

    apply_stylesheet(app, theme='dark_cyan.xml')
    # app.setStyleSheet(qdarkstyle.load_stylesheet_pyside6())

    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()