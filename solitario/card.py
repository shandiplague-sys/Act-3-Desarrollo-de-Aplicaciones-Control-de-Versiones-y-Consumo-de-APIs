import flet as ft

CARD_WIDTH = 70
CARD_HEIGHT = 100


class Card(ft.GestureDetector):
    def __init__(self, solitaire, suit, rank):
        super().__init__()

        self.solitaire = solitaire
        self.suit = suit
        self.rank = rank
        self.face_up = False

        self.mouse_cursor = ft.MouseCursor.MOVE
        self.drag_interval = 5
        self.on_pan_start = self.start_drag
        self.on_pan_update = self.drag
        self.on_pan_end = self.drop

        self.left = 0
        self.top = 0

        self.content = ft.Container(
            width=CARD_WIDTH,
            height=CARD_HEIGHT,
            bgcolor=ft.Colors.WHITE,
            border_radius=10,
            content=ft.Text(f"{rank['name']} {suit['symbol']}"),
        )

    def turn_face_up(self):
         self.face_up = False
         self.content.bgcolor = ft.Colors.WHITE
         self.content.content = ft.Text(f"{self.rank['name']} {self.suit['symbol']}")
         self.solitaire.update()

    def move_on_top(self):
        self.solitaire.controls.remove(self)
        self.solitaire.controls.append(self)
        self.solitaire.update()

    def start_drag(self, e):
        self.move_on_top()

    def drag(self, e):
        self.top = max(0, self.top + e.local_delta.y)
        self.left = max(0, self.left + e.local_delta.x)
        self.update()

    def drop(self, e):
        for slot in self.solitaire.slots:
            if abs(self.top - slot.top) < 20 and abs(self.left - slot.left) < 20:
                self.place(slot)
                return

        self.bounce_back()

    def place(self, slot):
        if self.slot:
            self.slot.pile.remove(self)

        self.slot = slot
        slot.pile.append(self)

        self.top = slot.top
        self.left = slot.left

        self.solitaire.update()

    def bounce_back(self):
        if self.slot:
            self.top = self.slot.top
            self.left = self.slot.left
            self.solitaire.update()