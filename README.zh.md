```bash
工控软件控制台/                 # 项目根目录
├── core/                    # 核心业务逻辑
│   ├── __init__.py
│   └── main_window.py       # 主窗口类 (由原MainWindow拆分而来)
├── ui/                      # 用户界面相关
│   ├── __init__.py
│   ├── widgets/             # 自定义控件（如侧边栏）
│   └── pages/               # 各个子页面
│       ├── __init__.py
│       ├── overview_page.py      # 系统总览页面
│       ├── monitor_page.py       # 实时监控页面
│       ├── history_page.py        # 历史数据页面
│       ├── alarm_page.py          # 报警信息页面
│       └── settings_page.py       # 设备配置页面
├── resources/               # 资源文件
│   ├── icons/               # 图标资源
│   │   ├── overview.png
│   │   ├── monitor.png
│   │   └── ...
│   └── styles.qss           # QSS样式表
├── utils/                   # 工具类
│   ├── __init__.py
│   └── animation_utils.py   # 动画工具（如侧边栏折叠动画）
├── main.py                  # 程序入口
├── requirements.txt         # 项目依赖
└── README.md               # 项目说明
```