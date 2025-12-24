import flet as ft
from src.api_client import CurrencyAPI

class CurrencyConverterApp(ft.Container):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.api = CurrencyAPI()
        self.currencies = []
        self.rates = {}
        
        # Configure the Container properties
        self.expand = True
        self.padding = 0
        self.gradient = ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=[ft.Colors.GREY_900, ft.Colors.BLACK],
        )

        # UI Elements
        # Header
        self.header = ft.Container(
            content=ft.Text(
                "Global Exchange", 
                size=32, 
                weight=ft.FontWeight.BOLD, 
                color=ft.Colors.WHITE,
                font_family="Roboto"
            ),
            padding=ft.padding.only(top=60, bottom=20),
            alignment=ft.alignment.center
        )

        # Input Field
        self.amount_input = ft.TextField(
            value="1", 
            keyboard_type=ft.KeyboardType.NUMBER,
            label="Amount",
            border_color=ft.Colors.WHITE24,
            text_style=ft.TextStyle(size=24, color=ft.Colors.WHITE),
            label_style=ft.TextStyle(color=ft.Colors.CYAN_200),
            cursor_color=ft.Colors.CYAN,
            width=300,
            text_align=ft.TextAlign.CENTER,
            on_change=self.convert
        )

        # Dropdowns & Flags
        self.flag_from = ft.Image(src="", width=40, height=30, fit=ft.ImageFit.CONTAIN, border_radius=3)
        self.flag_to = ft.Image(src="", width=40, height=30, fit=ft.ImageFit.CONTAIN, border_radius=3)

        self.from_currency = ft.Dropdown(
            label="From", 
            width=240,
            border_color=ft.Colors.WHITE24,
            text_style=ft.TextStyle(color=ft.Colors.WHITE),
            label_style=ft.TextStyle(color=ft.Colors.CYAN_200),
            on_change=self.handle_dict_change
        )
        self.to_currency = ft.Dropdown(
            label="To", 
            width=240,
            border_color=ft.Colors.WHITE24,
            text_style=ft.TextStyle(color=ft.Colors.WHITE),
            label_style=ft.TextStyle(color=ft.Colors.CYAN_200),
            on_change=self.handle_dict_change
        )

        # Result Display
        self.result_text = ft.Text(
            value="---", 
            size=40, 
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.CYAN_ACCENT,
            text_align=ft.TextAlign.CENTER
        )
        
        self.conversion_details = ft.Text(
            value="",
            size=14,
            color=ft.Colors.WHITE54,
            text_align=ft.TextAlign.CENTER
        )

        # Buttons
        self.swap_btn = ft.IconButton(
            icon=ft.Icons.SWAP_VERT,
            icon_color=ft.Colors.CYAN_ACCENT,
            icon_size=30,
            on_click=self.swap_currencies,
            tooltip="Swap Currencies"
        )

        self.convert_btn = ft.ElevatedButton(
            text="CONVERT",
            color=ft.Colors.BLACK,
            bgcolor=ft.Colors.CYAN_ACCENT,
            width=200,
            height=50,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
            on_click=self.convert
        )

        # Main Card Structure
        self.card = ft.Container(
            content=ft.Column(
                controls=[
                    self.amount_input,
                    ft.Divider(height=20, color="transparent"),
                    # Row for From Currency + Flag
                    ft.Row(
                        controls=[self.flag_from, self.from_currency],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10
                    ),
                    ft.Container(content=self.swap_btn, alignment=ft.alignment.center),
                    # Row for To Currency + Flag
                    ft.Row(
                        controls=[self.flag_to, self.to_currency],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10
                    ),
                    ft.Divider(height=30, color="transparent"),
                    self.convert_btn,
                    ft.Divider(height=30, color="transparent"),
                    ft.Container(
                        content=ft.Column(
                            [self.result_text, self.conversion_details],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER
                        ),
                        padding=20,
                        border_radius=15,
                        bgcolor=ft.Colors.WHITE10,
                        alignment=ft.alignment.center
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=30,
            border_radius=20,
            bgcolor=ft.Colors.GREY_900,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=20,
                color=ft.Colors.BLACK54,
            ),
            width=360, 
        )

        # Assemble View
        self.content = ft.Column(
            controls=[
                self.header,
                self.card
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO
        )

    def did_mount(self):
        # Load data on startup
        supported = self.api.get_supported_currencies() 
        
        options = []
        for code, name in supported:
            display_text = f"{name} ({code})"
            options.append(ft.dropdown.Option(key=code, text=display_text))
            
        self.from_currency.options = options
        self.to_currency.options = options
        
        # Defaults
        self.from_currency.value = "USD"
        self.to_currency.value = "EUR" 
        
        self.update_flags()

        # Pre-fetch rates
        self.rates = self.api.get_rates("USD").get("rates", {})
        
        self.convert(None) # Initial convert
        self.update()

    def update_flags(self):
        if self.from_currency.value:
            self.flag_from.src = self.api.get_flag_url(self.from_currency.value)
        if self.to_currency.value:
            self.flag_to.src = self.api.get_flag_url(self.to_currency.value)
        self.flag_from.update()
        self.flag_to.update()

    def handle_dict_change(self, e):
        self.update_flags()
        self.convert(e)

    def swap_currencies(self, e):
        from_val = self.from_currency.value
        to_val = self.to_currency.value
        self.from_currency.value = to_val
        self.to_currency.value = from_val
        self.update_flags()
        self.convert(None)
        self.update()

    def convert(self, e):
        if not self.amount_input.value:
            self.result_text.value = "---"
            self.conversion_details.value = ""
            self.update()
            return

        try:
            amount = float(self.amount_input.value)
        except ValueError:
            self.result_text.value = "..."
            self.conversion_details.value = ""
            self.update()
            return 

        from_curr = self.from_currency.value
        to_curr = self.to_currency.value
        
        if from_curr and to_curr and self.rates:
            # Rates are USD-based
            rate_from = self.rates.get(from_curr)
            rate_to = self.rates.get(to_curr)
            
            if rate_from and rate_to:
                usd_amount = amount / rate_from
                final_amount = usd_amount * rate_to
                
                self.result_text.value = f"{final_amount:,.2f}"
                self.conversion_details.value = f"1 {from_curr} = {(rate_to/rate_from):.4f} {to_curr}"
                self.update()
            else:
                self.result_text.value = "Error"
                self.update()

