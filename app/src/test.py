import flet as ft
from components import components as cp


def main(page: ft.Page):
    # page.horizontal_alignment=ft.CrossAxisAlignment.CENTER
    # page.vertical_alignment=ft.MainAxisAlignment.START
    page.bgcolor="green"
    page.padding=3
    page.spacing=0
    page.fonts={
        "poppin-med":"/fonts/Poppins-Medium.ttf",
        "poppin-reg":"/fonts/Poppins-Regular.ttf",
        "poppin-lig":"/fonts/Poppins-Light.ttf",
        "poppin-bold":"/fonts/Poppins-Bold.ttf"
    }


    center_box = ft.Container(
        width=150,
        height=150,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            stops=[0.33,0.85],
            colors=["#232227","#19181D"],
            tile_mode=ft.GradientTileMode.MIRROR,
        )
    )

    page_bg_grad = ft.Container(
        width=700,
        height=400,
        gradient=ft.RadialGradient(
            stops=[0.03,0.9],
            focal=ft.Alignment(x=0.2,y=-0.3),
            focal_radius=0.2,
            rotation=23,
            colors=["#323131",ft.Colors.with_opacity(0.93,"#19181D")],
        ),
    )
    mix = ft.Stack([page_bg_grad,center_box],alignment=ft.alignment.center)

    page.add(ft.Container(
            expand=True,
            bgcolor="white",
            content=ft.Container(
                ft.Text("have you registered?",font_family="poppin-lig",spans=[ft.TextSpan(text=" NO click here",style=ft.TextStyle(font_family="poppin-bold"))])
            ),
            alignment=ft.alignment.center
        )
    )
    




if __name__ == "__main__":
    ft.app(main)