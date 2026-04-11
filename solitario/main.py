import flet as ft
from solitario.solitaire import Solitaire


def main(page: ft.Page):
    page.title = "solitario Flet"
    page.bgcolor = ft.Colors.GREEN

    game = Solitaire()
    page.add(game)


ft.run(main)