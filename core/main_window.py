# core/main_window.py
import sys
import os

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QVBoxLayout, QHBoxLayout, QListWidget, 
    QStackedWidget, QListWidgetItem,
    QToolButton, QButtonGroup, QSizePolicy
)
from PySide6.QtGui import QIcon, QPixmap, QColor
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("工控软件控制台")
        self.resize(1200, 700)  # 设置窗口初始大小

        # 初始化UI
        self.setup_ui()

    def setup_ui(self):
        """设置主界面画布"""

        # 创建中央部件和主水平布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.main_layout = QHBoxLayout(central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)  # 移除边距，使布局紧贴窗口
        self.main_layout.setSpacing(0)  # 移除部件间的间隔

        # 创建左侧导航栏（侧边栏）
        self.setup_sidebar_with_buttons()

        # 创建右侧多页面堆栈
        self.setup_stacked_pages()

        # 配置界面
        self.setup_pages()
        self.connect_signals()

    def setup_sidebar_with_buttons(self):
        """使用QToolButton创建可折叠的导航栏"""

        # 侧边栏状态变量
        self.sidebar_collapsed = False
        self.sidebar_expanded_width = 180 # 侧边栏展开宽度
        self.sidebar_collapsed_width = 60 # 侧栏折叠宽度

        # 侧边栏主容器
        self.sidebar_widget = QWidget()
        self.sidebar_widget.setFixedWidth(self.sidebar_expanded_width)
        self.sidebar_widget.setStyleSheet("""
            QWidget {
                background-color: #2b2b2b;
            }
        """)

        self.sidebar_layout = QVBoxLayout(self.sidebar_widget)
        self.sidebar_layout.setSpacing(5)  # 按钮间距
        self.sidebar_layout.setContentsMargins(5, 10, 5, 10)  # 按钮外边距， 调整边距适应折叠状态
        
        # 创建按钮组，实现互斥选择
        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)  # 确保互斥选择
        
        # 导航项信息（文本，图标路径）- 使用内置图标或简单颜色块代替
        nav_items = [
            ("系统总览", "ui/icons/overview.png"),
            ("实时监控", "ui/icons/monitor.png"),
            ("历史数据", "ui/icons/history.png"),
            ("报警信息", "ui/icons/alarm.png"),
            ("设备配置", "ui/icons/settings.png")
        ]

        # 1. 创建导航按钮
        self.tool_buttons = []
        for index, (text, icon_path) in enumerate(nav_items):
            button = QToolButton()
            button.setText(text)

            if os.path.exists(icon_path):
                # 如果存在图标文件，则设置图标
                button.setIcon(QIcon(icon_path))
            else:
                # 如果不存在图标文件，则使用默认图标
                pixmap = QPixmap(QSize(16, 16))
                colors = ['#ff6b6b', '#48dbfb', '#1dd1a1', '#f368e0', '#ff9f43']
                pixmap.fill(QColor(colors[index % len(colors)]))
                button.setIcon(QIcon(pixmap))
            
            # 设置按钮图标
            button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)  # 图标文本并列显示
            button.setCheckable(True)  # 设置为可勾选
            button.setFixedHeight(50)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
            button.setStyleSheet("""
                QToolButton{
                    background-color: #3b3b3b;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    text-align: left;
                    padding: 8px;
                    margin: 1px;
                }
                QToolButton:checked{
                    background-color: #3daee9;
                }
                QToolButton:hover {
                    background-color: #4b4b4b;
                }
            """)
            
            self.button_group.addButton(button, index)  # 将按钮加入组，并分配ID
            self.sidebar_layout.addWidget(button)
            self.tool_buttons.append(button)
        
        # 2. 添加弹性空间， 将占据导航按钮下方的所有可用空间
        self.sidebar_layout.addStretch(1)

        # 3. 最后创建并添加折叠按钮，它现在位于底部
        self.toggle_button = QToolButton()
        self.toggle_button.setText("折叠")
        self.toggle_button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
        self.toggle_button.setFixedSize(40, 30)
        self.toggle_button.setIconSize(QSize(16, 16))
        self.toggle_button.setStyleSheet("""
            QToolButton {
                background-color: transparent;
                border: none;
                border-radius: 3px;
                color: #cccccc;
                qproperty-icon: none;
            }
            QToolButton:hover {
                background-color: #5b5b5b;
                color: white;
            }
        """)
        self.sidebar_layout.addWidget(self.toggle_button)

        # 将sidebar_widget添加到主布局中
        self.main_layout.addWidget(self.sidebar_widget)

    def setup_stacked_pages(self):
        """创建右侧多页面堆栈"""
        self.stacked_pages = QStackedWidget()
        self.stacked_pages.setStyleSheet("""
            QStackedWidget {
                background-color: #f0f0f0;
                border: none;
            }
        """)
        self.main_layout.addWidget(self.stacked_pages, 1)  # 参数1表示这个部件将占用布局剩余的所有空间

    def setup_pages(self):
        """创建多个子页面并添加到堆栈中"""
        # 定义页面名称和对应的背景色（用于演示）
        page_info = [
            ("系统总览", "#e9f5db"),
            ("实时监控", "#d4e6f1"),
            ("历史数据", "#f9ebdf"),
            ("报警信息", "#fadbd8"),
            ("设备配置", "#e8daef"),
            ("系统设置", "#d0ece7")
        ]

        for name, bg_color in page_info:
            # 为每个页面创建一个简单的QLabel作为内容展示
            page = QLabel(f"<h1>{name} 页面</h1><p>这里是{name}的相关内容。</p>")
            page.setAlignment(Qt.AlignmentFlag.AlignCenter)
            page.setStyleSheet(f"background-color: {bg_color}; font-size: 16px; padding: 20px;")
            self.stacked_pages.addWidget(page)

    def connect_signals(self):
        """连接信号与槽：点击导航项切换页面"""
        self.button_group.buttonClicked.connect(self.on_button_clicked)
        self.toggle_button.clicked.connect(self.toggle_sidebar)

        if self.tool_buttons:
            self.tool_buttons[0].setChecked(True)
            self.stacked_pages.setCurrentIndex(0)
    def on_button_clicked(self, button):
        """按键点击槽函数"""
        index = self.button_group.id(button)
        self.stacked_pages.setCurrentIndex(index)

    def toggle_sidebar(self):
        """切换侧边栏折叠状态"""
        # 创建宽度动画
        self.animation = QPropertyAnimation(self.sidebar_widget, b"minimumWidth")
        self.animation.setDuration(300)  # 动画时长300ms
        self.animation.setEasingCurve(QEasingCurve.Type.InOutQuart)  # 平滑的缓动曲线

        if self.sidebar_collapsed:
            # 展开侧边栏
            self.animation.setStartValue(self.sidebar_collapsed_width)
            self.animation.setEndValue(self.sidebar_expanded_width)
            self.toggle_button.setText("折叠") # 指向左的箭头
        else:
            # 折叠侧边栏
            self.animation.setStartValue(self.sidebar_expanded_width)
            self.animation.setEndValue(self.sidebar_collapsed_width)
            self.toggle_button.setText("展开") # 指向右的箭头
        
        self.animation.start()
        self.sidebar_collapsed = not self.sidebar_collapsed

        # 更新按钮样式（折叠时只显示图标）
        self.update_button_style()

    def update_button_style(self):
        """根据侧边栏状态更新按钮样式"""
        for button in self.tool_buttons:
            if self.sidebar_collapsed:
                # 折叠状态：只显示图标
                button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
            else:
                # 展开状态：显示图标和文本
                button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)