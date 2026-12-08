from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
import socket
import threading
import time

Window.clearcolor = (0.01, 0.01, 0.01, 1)
Window.size = (420, 700)

PORT_INFO = {
    21: "FTP - File Transfer",
    22: "SSH - Remote Login",
    25: "SMTP - Mail Send",
    53: "DNS - Internet Name",
    80: "HTTP - Website",
    110: "POP3 - Mail Receive",
    443: "HTTPS - Secure Website",
    3306: "MySQL - Database",
    8080: "Web Alt Port"
}

class TDToolApp(App):
    def build(self):
        self.title = "TD Tool"
        main = BoxLayout(orientation='vertical', padding=0, spacing=0)

        top = BoxLayout(size_hint_y=None, height=6)
        with top.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(0, 1, 0.3, 1)
            Rectangle(pos=top.pos, size=top.size)
        main.add_widget(top)

        body = BoxLayout(orientation='vertical', padding=25, spacing=12)
        body.add_widget(Label(text="TD TOOL", font_size=46, bold=True, color=(0, 1, 0.3, 1), size_hint_y=None, height=60))
        body.add_widget(Label(text="CHECK YOUR COMPUTER", font_size=14, color=(1, 1, 1, 1), size_hint_y=None, height=22))
        body.add_widget(Label(text="--------------------------------", font_size=12, color=(0.3, 0.3, 0.3, 1), size_hint_y=None, height=12))
        body.add_widget(Label(text="TARGET IP ADDRESS", font_size=12, bold=True, color=(0.7, 0.7, 0.7, 1), size_hint_y=None, height=16))

        self.target_input = TextInput(text="127.0.0.1", size_hint_y=None, height=50, background_color=(0.12, 0.12, 0.12, 1), foreground_color=(0, 1, 0.3, 1), font_size=22, halign='center')
        body.add_widget(self.target_input)

        self.detail_label = Label(text="STATUS : READY\nTARGET : ---\nFOUND : ---", font_size=14, color=(0, 0.9, 1, 1), size_hint_y=None, height=75)
        body.add_widget(self.detail_label)

        self.result_label = Label(text="Press START SCAN", font_size=17, bold=True, color=(0, 1, 0.3, 1))
        body.add_widget(self.result_label)

        btn = Button(text="START SCAN >>>", size_hint_y=None, height=60, background_color=(0, 0.7, 0.2, 1), color=(0, 0, 0, 1), font_size=21, bold=True)
        btn.bind(on_press=self.start_scan)
        body.add_widget(btn)

        body.add_widget(Label(text="SCAN ONLY YOUR OWN DEVICE", font_size=11, bold=True, color=(1, 0.8, 0, 1), size_hint_y=None, height=18))
        body.add_widget(Label(text="POWERED BY TD", font_size=14, bold=True, color=(0, 1, 0.3, 1), size_hint_y=None, height=20))

        main.add_widget(body)
        return main

    def start_scan(self, instance):
        threading.Thread(target=self.do_scan).start()

    def do_scan(self):
        target = self.target_input.text.strip()
        start = time.time()
        self.result_label.text = "SCANNING..."
        self.detail_label.text = "STATUS : SCANNING...\nPLEASE WAIT..."
        open_ports = []
        details = ""
        for port in range(1, 101):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)
            if s.connect_ex((target, port)) == 0:
                name = PORT_INFO.get(port, "Unknown Service")
                open_ports.append(str(port))
                details += f"Port {port} : {name}\n"
            s.close()
        elapsed = round(time.time() - start, 1)
        self.detail_label.text = f"STATUS : DONE in {elapsed}s\nTARGET : {target}\nFOUND : {len(open_ports)} Open Ports"
        if open_ports:
            self.result_label.text = "OPEN PORTS FOUND:\n" + details
        else:
            self.result_label.text = "ALL CLOSED!\nYOUR COMPUTER IS SAFE!"

if __name__ == '__main__':
    TDToolApp().run()