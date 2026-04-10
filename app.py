from textual.app import App, ComposeResult
from textual.widgets import Button, Footer, Header, Input, Label
from textual.containers import HorizontalGroup, VerticalGroup
from textual import on
from main import Main

class DictionaryApp(App):

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Enter Filename:")
        yield Input(id="filename_input")
        yield Button("Submit filename", id="filename")
        yield Footer()

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

    @on(Button.Pressed, "#filename")
    def showMenu(self):
         if self.query("#menu"):
            return
         self.mount(Button("Load", id="load"))
    
    @on(Button.Pressed, "#load")
    def load_dictionary(self):
        self.main = Main(self.query_one("#filename_input").value)
        self.main.load()
        self.mount(HorizontalGroup(Button("Insert", id="insert"), Button("Search", id="search"), id="menu"))
    
    @on(Button.Pressed, "#insert")
    def insert(self):
        if not self.query("#input_word"):
            self.mount(Input(id="input_word"))
            self.mount(Button("Insert word", id="insert_word"))

    @on(Button.Pressed, "#insert_word")
    def insert_word(self):
        input_widget = self.query_one("#input_word")
        word = input_widget.value
        size, bh, h, inserted = self.main.insert(word=word)
        if(inserted):
            self.mount(VerticalGroup(Label(f"Size: {size}"), Label(f"Height: {h}"), Label(f"Black height: {bh}\n")))
        else: 
            self.mount(Label("Word already exists!"))
        input_widget.value = ""  

    @on(Button.Pressed, "#search")
    def lookup(self):
        if not self.query("#lookup_input"):
            self.mount(Input(id="lookup_input"))
            self.mount(Button("Search", id="lookup_word"))
    
    @on(Button.Pressed, "#lookup_word")
    def lookup_word(self):
        input_widget = self.query_one("#lookup_input")
        word = input_widget.value
        found = self.main.lookup(word=word)

        self.mount(Label("NO\n" if found == -1 else "YES\n"))

        input_widget.value = ""   
        


if __name__ == "__main__":
    app = DictionaryApp()
    app.run()
