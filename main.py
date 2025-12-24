import flet as ft
from src.ui_components import CurrencyConverterApp

def main(page: ft.Page):
    page.title = "Currency Exchange"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.window_width = 400
    page.window_height = 800
    page.window_resizable = True # Allow resize for dev, lock for mobile later if needed
    
    # Set a premium font if available, otherwise default
    page.fonts = {
        "Roboto": "https://github.com/google/fonts/raw/main/apache/roboto/Roboto-Regular.ttf",
        "RobotoBold": "https://github.com/google/fonts/raw/main/apache/roboto/Roboto-Bold.ttf"
    }
    page.theme = ft.Theme(font_family="Roboto")

    app = CurrencyConverterApp(page)
    page.add(app)

if __name__ == "__main__":
    ft.app(target=main)
