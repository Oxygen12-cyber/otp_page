import flet as ft
from components import components
from components.components import box_container

def main(page: ft.Page):
    page.bgcolor="green"

    #remove this later
    page.padding=0

    page.fonts={
        "poppin-med":"/fonts/Poppins-Medium.ttf",
        "poppin-reg":"/fonts/Poppins-Regular.ttf",
        "poppin-lig":"/fonts/Poppins-Light.ttf",
        "poppin-bold":"/fonts/Poppins-Bold.ttf"
    }


    center_box = ft.Container(
        ft.Column(
            [
                ft.Container(
                    ft.Image(
                        src="/logos/my_logo.png",
                        fit=ft.ImageFit.COVER
                    ),
                    padding=ft.padding.only(top=10),width=150, height=150,alignment=ft.alignment.bottom_center
                ),
                ft.Container(
                    ft.Text(
                        "Please check your email",
                        font_family="poppin-bold",
                        color="white",
                        size=36
                    )
                ),
                ft.Container(
                    ft.Text(
                        "we've sent you a code to Oxy********@gmail.com",
                        size=20,
                        color="white",
                        font_family="poppin-lig"
                    )
                ),
                ft.Container(box_container(6),alignment=ft.alignment.center),
                ft.Container(
                    ft.FilledButton(
                        content=ft.Text("Verify",font_family="poppin-reg",color="white",size=16),
                        bgcolor="#122BCD", 
                        style=ft.ButtonStyle(alignment=ft.alignment.center,shape=ft.RoundedRectangleBorder(6)),
                        width=400
                    )
                ),
                ft.Container(
                    ft.Text(
                        "Didn't receive any code?",
                        color="white",
                        font_family="poppin-lig",
                        size=16,
                        spans=[
                            ft.TextSpan(text=" Resend", style=ft.TextStyle(font_family="poppin-med", color="white",size=20))
                        ]
                    )
                )
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        ),
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            stops=[0.33,0.85],
            colors=["#232227","#19181D"],
            tile_mode=ft.GradientTileMode.REPEATED,
        ),
        width=800,height=500,margin=ft.margin.only(top=45),border_radius=12,border=ft.border.all(2,"#403B3B")
    )

    page.add(
        ft.Container(
            expand=True,
            gradient=ft.RadialGradient(
                stops=[0.03,0.9],
                focal=ft.Alignment(x=0.2,y=-0.3),
                focal_radius=0.2,
                rotation=23,
                colors=["#323131",ft.Colors.with_opacity(0.98,"#232227")],
            ),
            alignment=ft.alignment.center,
            content=center_box
        )       
    )

if __name__ == "__main__":
    ft.app(main, assets_dir="/src/assets")

