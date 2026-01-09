# ui/pages/overview.py
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt

class Overview(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """设置页面UI"""
        layout = QVBoxLayout(self)
        
        title_label = QLabel("<h1>系统总览页面</h1>")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        content_label = QLabel("<p>这里是系统总览的相关内容。</p>")
        
        layout.addWidget(title_label)
        layout.addWidget(content_label)
        
        # 可以在这里添加更多特定的控件和逻辑
        # 例如：仪表盘、状态指示器等工控元素