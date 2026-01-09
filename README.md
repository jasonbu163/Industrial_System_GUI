# Industrial System Console

A modern industrial control system console built with PySide6 and Python. This application provides a comprehensive monitoring and management interface for industrial automation systems.

## Features

- **Modern UI**: Built with PySide6 for native look and feel
- **Multi-page Navigation**: Clean sidebar navigation with multiple functional pages
- **Collapsible Sidebar**: Space-saving design with expandable/collapsible navigation
- **Responsive Design**: Adapts to different screen sizes
- **Dark Theme Support**: Professional dark theme for industrial environments
- **Modular Architecture**: Clean separation of UI components and business logic

## Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Industrial_System_GUI
   ```

2. Install dependencies using uv (recommended) or pip:
   ```bash
   # Using uv
   uv sync
   
   # Or using pip
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python main.py
   ```

## Project Structure

```
Industrial_System_GUI/              # Project root directory
├── core/                          # Core business logic
│   ├── __init__.py
│   └── main_window.py             # Main window class
├── ui/                            # User interface related
│   ├── __init__.py
│   ├── widgets/                   # Custom widgets (like sidebar)
│   └── pages/                     # Individual pages
│       ├── __init__.py
│       ├── overview_page.py       # System overview page
│       ├── monitor_page.py        # Real-time monitoring page
│       ├── history_page.py        # Historical data page
│       ├── alarm_page.py          # Alarm information page
│       └── settings_page.py       # Device configuration page
├── resources/                     # Resource files
│   ├── icons/                     # Icon resources
│   │   ├── overview.png
│   │   ├── monitor.png
│   │   └── ...
│   └── styles.qss                 # QSS stylesheet
├── utils/                         # Utility classes
│   ├── __init__.py
│   └── animation_utils.py         # Animation utilities (e.g., sidebar collapse animations)
├── main.py                        # Program entry point
├── pyproject.toml                 # Project dependencies and metadata
└── README.md                      # Project documentation
```

## Usage

The application features a responsive UI with a collapsible sidebar navigation and multi-page interface:

1. Launch the application using `python main.py`
2. Use the sidebar to navigate between different functional areas
3. Toggle the sidebar visibility using the collapse/expand button at the bottom
4. Each page displays relevant information for that specific function

## Technologies Used

- **PySide6**: Cross-platform GUI framework based on Qt
- **QDarkStyle**: Dark theme for Qt applications
- **Qt-Material**: Material design styling for Qt applications
- **QAsync**: Asynchronous support for Qt applications

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.