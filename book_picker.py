"""Choose 낱말집 inside a Discord panel: a select menu of books plus search and list buttons.

The picker owns its components; the panel adds them with `items(row)` and passes `on_change`,
an async function that redraws the panel for the interaction. Discord shows at most 25 options in
one select menu, so the full list is split into pages, and a search shows its matches instead.
"""
import math

import discord

from eoin_books import books_label, find_books


OPTIONS = 25
MAX_QUERY = 50


class BookSearchModal(discord.ui.Modal):
    def __init__(self, picker):
        super().__init__(title="낱말집 찾기")
        self.picker = picker
        self.text = discord.ui.TextInput(
            label="낱말집 이름 (일부만 적어도 됩니다)", placeholder="예: 포켓몬, 속담, 대중음악",
            default=picker.query, required=False, max_length=MAX_QUERY)
        self.add_item(self.text)

    async def on_submit(self, interaction):
        self.picker.search(self.text.value)
        await self.picker.redraw(interaction)


class BookPicker:
    def __init__(self, catalog, selected=(), on_change=None):
        self.catalog = catalog
        self.selected = {number for number in selected if 0 <= number < len(catalog.names)}
        self.on_change = on_change
        self.matches = None  # book numbers from the last search, or None for the full list
        self.query = self.notice = ""
        self.page = 0
        self.select = discord.ui.Select(min_values=0, max_values=1, options=[discord.SelectOption(label="-")])
        self.select.callback = self.picked
        self.find_button = discord.ui.Button(label="🔍 낱말집 찾기", style=discord.ButtonStyle.primary)
        self.find_button.callback = self.find
        self.previous_button = discord.ui.Button(label="◀ 목록", style=discord.ButtonStyle.secondary)
        self.previous_button.callback = self.previous
        self.next_button = discord.ui.Button(label="목록 ▶", style=discord.ButtonStyle.secondary)
        self.next_button.callback = self.next
        self.clear_button = discord.ui.Button(label="선택 비우기", style=discord.ButtonStyle.secondary)
        self.clear_button.callback = self.clear
        self.paint()

    def items(self, row):
        """The select menu on `row` and the four buttons on the row under it."""
        self.select.row = row
        buttons = (self.find_button, self.previous_button, self.next_button, self.clear_button)
        for button in buttons:
            button.row = row + 1
        return (self.select, *buttons)

    @property
    def page_count(self):
        return max(1, math.ceil(len(self.catalog.names) / OPTIONS))

    def shown(self):
        if self.matches is not None:
            return self.matches[:OPTIONS]
        start = self.page * OPTIONS
        return list(range(start, min(start + OPTIONS, len(self.catalog.names))))

    def paint(self):
        names, counts = self.catalog.names, self.catalog.counts
        shown = self.shown()
        self.select.options = [
            discord.SelectOption(label=names[number][:100], value=str(number), description=f"{counts[number]:,}단어",
                                 default=number in self.selected)
            for number in shown
        ] or [discord.SelectOption(label="낱말집이 없습니다", value="-")]
        self.select.max_values = max(1, len(shown))
        self.select.disabled = not shown
        if self.matches is not None:
            more = f" · 앞의 {OPTIONS}권만" if len(self.matches) > OPTIONS else ""
            self.select.placeholder = f"찾은 낱말집 {len(self.matches)}권에서 고르기{more}"[:150]
        else:
            self.select.placeholder = f"낱말집 목록 {self.page + 1}/{self.page_count}쪽에서 고르기 (여러 권 가능)"
        listing = self.matches is None
        self.previous_button.label = "◀ 목록" if listing else "📃 전체 목록"
        self.previous_button.disabled = listing and self.page == 0
        self.next_button.disabled = listing and self.page >= self.page_count - 1
        self.clear_button.disabled = not self.selected

    def label(self):
        return books_label(self.catalog.names, self.selected)

    def summary(self):
        """`포켓몬스터 · 속담 (2권 · 12,345단어)` or 없음; the word count adds each book's words."""
        if not self.selected:
            return "없음"
        words = sum(self.catalog.counts[number] for number in self.selected)
        return f"{discord.utils.escape_markdown(self.label())} ({len(self.selected)}권 · {words:,}단어)"

    def search(self, query):
        query = " ".join(query.split())[:MAX_QUERY]
        self.query, self.notice = query, ""
        if not query:
            self.matches = None
            return []
        found = find_books(self.catalog.names, query)
        if found:
            self.matches = found
        else:
            self.matches = None
            self.notice = f"`{discord.utils.escape_markdown(query)}`에 맞는 낱말집이 없습니다. 목록에서 골라 주세요."
        return found

    async def redraw(self, interaction):
        self.paint()
        await self.on_change(interaction)

    async def picked(self, interaction):
        shown = set(self.shown())
        chosen = {int(value) for value in self.select.values if value.isdigit()} & shown
        self.selected = (self.selected - shown) | chosen
        self.notice = ""
        await self.redraw(interaction)

    async def find(self, interaction):
        await interaction.response.send_modal(BookSearchModal(self))

    async def move(self, interaction, delta):
        if self.matches is not None:
            self.matches = None  # back to the full list, on the page it was on
        else:
            self.page = max(0, min(self.page + delta, self.page_count - 1))
        self.notice = ""
        await self.redraw(interaction)

    async def previous(self, interaction):
        await self.move(interaction, -1)

    async def next(self, interaction):
        await self.move(interaction, 1)

    async def clear(self, interaction):
        self.selected.clear()
        self.notice = ""
        await self.redraw(interaction)
