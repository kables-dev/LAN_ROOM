from textual import on
from textual.app import App, ComposeResult, events
from textual.widgets import Footer, Header , Label, Input , RichLog , Rule 

from servier import run_server
from client import run_client

class chat_log():
    def __init__(self):
        pass 
#make module

class message():
    def __init__(self):
        self.text_message: str = text_message
        self.message_time: str = message_time

class chat_room_app(App):
    CSS_PATH = "app.tcss"
    ENABLE_COMMAND_PALETTE = False

    def compose(self) -> ComposeResult:
        yield Label("Giovani's chat room")
        yield Rule(orientation= "horizontal")

        yield RichLog(id="log", highlight=True, markup=True)

        #find somewhere to store these things
        yield Input(placeholder="send message")

        yield Rule(orientation= "horizontal")

        #make a better way to log oot 
        yield Label("Quit : Press Escape", id = "bottom_label")


    
    @on(Input.Submitted)
    def handle_input_submit(self, event: Input.Submitted) -> None:
        # Ignore empty submissions
        if not event.value.strip():
            return

        # 1. Query the RichLog and write the input's value
        log = self.query_one("#log", RichLog)
        log.write(f"[bold green]You:[/] {event.value}")

        # 2. Clear the Input field for the next message
        event.input.clear()

    def on_key(self, event: events.Key) -> None:
        key = event.key

        if key == "escape":
            App.exit(self)
        
   

if __name__ == "__main__":
    print("are you hosting? y:n")
    response = input()

    if response == "y":
        #app = chat_room_app()
        #app.run()
        run_server()
    else:
        #app = chat_room_app()
        #app.run()
        run_client()