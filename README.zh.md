# 工控软件控制台

基于PySide6和Python构建的现代化工业控制控制台。此应用程序为工业自动化系统提供全面的监控和管理界面。

## 功能特点

- **现代化UI**: 使用PySide6构建，原生外观和体验
- **多页面导航**: 清晰的侧边栏导航，包含多个功能页面
- **可折叠侧边栏**: 节省空间的设计，支持展开/折叠导航
- **响应式设计**: 适配不同屏幕尺寸
- **暗色主题支持**: 适用于工业环境的专业暗色主题
- **模块化架构**: UI组件和业务逻辑清晰分离

## 安装

### 先决条件

- Python 3.11 或更高版本
- pip 包管理器

### 设置

1. 克隆仓库：
   ```bash
   git clone <repository-url>
   cd Industrial_System_GUI
   ```

2. 使用 uv (推荐) 或 pip 安装依赖：
   ```bash
   # 使用 uv
   uv sync
   
   # 或使用 pip
   pip install -r requirements.txt
   ```

3. 运行应用程序：
   ```bash
   python main.py
   ```

## 项目结构

```
工控软件控制台/                    # 项目根目录
├── core/                        # 核心业务逻辑
│   ├── __init__.py
│   └── main_window.py           # 主窗口类
├── ui/                          # 用户界面相关
│   ├── __init__.py
│   ├── widgets/                 # 自定义控件（如侧边栏）
│   └── pages/                   # 各个子页面
│       ├── __init__.py
│       ├── overview_page.py     # 系统总览页面
│       ├── monitor_page.py      # 实时监控页面
│       ├── history_page.py      # 历史数据页面
│       ├── alarm_page.py        # 报警信息页面
│       └── settings_page.py     # 设备配置页面
├── resources/                   # 资源文件
│   ├── icons/                   # 图标资源
│   │   ├── overview.png
│   │   ├── monitor.png
│   │   └── ...
│   └── styles.qss               # QSS样式表
├── utils/                       # 工具类
│   ├── __init__.py
│   └── animation_utils.py       # 动画工具（如侧边栏折叠动画）
├── main.py                      # 程序入口
├── pyproject.toml               # 项目依赖和元数据
└── README.md                    # 项目说明文档
```

## 使用方法

应用程序具有响应式UI，带有可折叠侧边栏导航和多页面界面：

1. 使用 `python main.py` 启动应用程序
2. 使用侧边栏在不同的功能区域之间导航
3. 使用底部的折叠/展开按钮切换侧边栏可见性
4. 每个页面显示该特定功能的相关信息

## 使用的技术

- **PySide6**: 基于Qt的跨平台GUI框架
- **QDarkStyle**: Qt应用程序的暗色主题
- **Qt-Material**: Qt应用程序的Material设计风格
- **QAsync**: Qt应用程序的异步支持

## 贡献

1. Fork 仓库
2. 创建功能分支 (`git checkout -b feature/awesome-feature`)
3. 提交更改 (`git commit -m 'Add some awesome feature'`)
4. 推送到分支 (`git push origin feature/awesome-feature`)
5. 开启Pull Request

## 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。