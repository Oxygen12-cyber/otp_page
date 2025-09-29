import flet as ft

class otp_box(ft.Container):
    def __init__(
            self, 
            size, 
            value,
        ):
        super().__init__(

        )
        self.content = ft.TextField(
            value=value, max_lines=1, keyboard_type=ft.KeyboardType.NUMBER, max_length=1, on_focus=self.state, text_size=24
        )
        self.height = size
        self.width = size
        self.bgcolor = "#0A0A0A"
        self.border= ft.border.all(3, color="#38373C")
        self.border_radius=12

    def state(self, e):
        if True:
            self.border_color = "#6074F6"

class text_box(ft.TextField):
    def __init__(self, size=70):
        super().__init__(
            max_length=1,
            max_lines=1,
            min_lines=1,
            multiline=False,
            keyboard_type=ft.KeyboardType.NUMBER,
            width=size,
            height=size,
            border_radius=12,
            border_width=3,

            # setting up colors
            bgcolor="#0A0A0A",
            focused_border_color="#6074F6",
            border_color="#38373C",
            cursor_color="white",
            cursor_width=2,

            #setting up the form field
            text_align=ft.TextAlign.CENTER,
            text_vertical_align=ft.VerticalAlignment.CENTER,
            text_size= size * 0.4,
            text_style=ft.TextStyle(color="white",font_family="poppin-lig"),
        )



class box_container(ft.Container):
    def __init__(self, boxes:int=None):
        super().__init__()
        self.boxes = boxes
        self.content = ft.Row(
            [text_box() for _ in range(boxes)],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.START
        )