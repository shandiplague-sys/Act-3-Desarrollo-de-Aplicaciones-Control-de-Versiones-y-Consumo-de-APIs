import flet as ft
import random
from .slot import Slot
from .card import Card


class Solitaire(ft.Stack):
    def __init__(self):
        super().__init__()
        self.controls = []
        self.slots = []
        self.cards = []
        self.width = 1000
        self.height = 600

    def did_mount(self):
        self.create_deck()
        self.create_slots()
        self.deal_cards()

    def create_deck(self):
        suits = [
            {"name": "hearts", "color": "RED", "symbol": "♥"},
            {"name": "diamonds", "color": "RED", "symbol": "♦"},
            {"name": "clubs", "color": "BLACK", "symbol": "♣"},
            {"name": "spades", "color": "BLACK", "symbol": "♠"},
        ]

        ranks = [{"name": str(i), "value": i} for i in range(1, 14)]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(self, suit, rank))

    def create_slots(self):
        self.stock = Slot(self, 0, 0, ft.border.all(1))
        self.waste = Slot(self, 0, 100, None)

        self.foundations = [Slot(self, 0, 300 + i * 100, ft.border.all(1)) for i in range(4)]
        self.tableau = [Slot(self, 150, i * 100, None) for i in range(7)]

        self.controls.extend([self.stock, self.waste])
        self.controls.extend(self.foundations)
        self.controls.extend(self.tableau)

    def deal_cards(self):
        random.shuffle(self.cards)
        self.controls.extend(self.cards)

        i = 0
        for col in self.tableau:
            for _ in range(i + 1):
                card = self.cards.pop(0)
                card.place(col)
            i += 1

        for card in self.cards:
            card.place(self.stock)

        for col in self.tableau:
            col.get_top_card().turn_face_up()

        self.update()

    def check_tableau_rules(self, card, slot):
        top = slot.get_top_card()
        if top:
            return (
                card.suit["color"] != top.suit["color"]
                and top.rank["value"] - card.rank["value"] == 1
            )
        return card.rank["value"] == 13

    def check_foundations_rules(self, card, slot):
        top = slot.get_top_card()
        if top:
            return (
                card.suit["name"] == top.suit["name"]
                and card.rank["value"] == top.rank["value"] + 1
            )
        return card.rank["value"] == 1

    def restart_stock(self):
        while self.waste.pile:
            card = self.waste.get_top_card()
            card.turn_face_down()
            card.place(self.stock)

    def check_win(self):
        return sum(len(f.pile) for f in self.foundations) == 52

    def winning_sequence(self):
        self.controls.append(ft.Text("🎉 GANASTE 🎉", size=40))