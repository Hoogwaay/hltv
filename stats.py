"""
HLTV CS2 Parser Dashboard
Запуск: python main.py
"""
import subprocess
import sys
import os


REQUIRED = [
    "streamlit",
    "requests",
    "beautifulsoup4",
    "pandas",
    "plotly",
]


def install_deps() -> None:
    missing = []
    for pkg in REQUIRED:
        import_name = {"beautifulsoup4": "bs4"}.get(pkg, pkg)
        try:
            __import__(import_name)
        except ImportError:
            missing.append(pkg)

    if missing:
        print(f"Устанавливаю недостающие пакеты: {', '.join(missing)}")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--quiet"] + missing,
            check=True,
        )
        print("Готово.\n")


def main() -> None:
    install_deps()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(script_dir, "app.py")

    cmd = [
        sys.executable, "-m", "streamlit", "run", app_path,
        "--server.port", "5000",
        "--server.address", "0.0.0.0",
        "--server.headless", "true",
        "--browser.gatherUsageStats", "false",
    ]

    print("Запускаю HLTV CS2 Parser Dashboard...")
    print("Откройте браузер: http://localhost:5000")
    print("Нажмите Ctrl+C для остановки\n")

    subprocess.run(cmd)


if __name__ == "__main__":
    main()
