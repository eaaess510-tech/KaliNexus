
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
import platform
import socket

Window.clearcolor = (0.025, 0.035, 0.07, 1)

class KaliNexus(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(12)
        )

        title = Label(
            text="[b][color=00AFFF]KALI NEXUS[/color][/b]",
            markup=True,
            font_size="30sp",
            size_hint_y=None,
            height=dp(65)
        )
        root.add_widget(title)

        subtitle = Label(
            text="MOBILE SECURITY DASHBOARD",
            font_size="12sp",
            color=(0.5, 0.7, 0.9, 1),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(subtitle)

        self.output = Label(
            text="[+] KALI NEXUS READY\n[+] SYSTEM INITIALIZED",
            color=(0.2, 0.9, 0.8, 1),
            halign="left",
            valign="top",
            size_hint_y=None
        )
        self.output.bind(texture_size=self.update_size)

        scroll = ScrollView()
        scroll.add_widget(self.output)
        root.add_widget(scroll)

        buttons = [
            ("NETWORK CHECK", self.network_check),
            ("SYSTEM INFO", self.system_info),
            ("ABOUT", self.about)
        ]

        for name, action in buttons:
            btn = Button(
                text=name,
                size_hint_y=None,
                height=dp(55),
                background_normal="",
                background_color=(0.02, 0.3, 0.55, 1)
            )
            btn.bind(on_press=action)
            root.add_widget(btn)

        return root

    def update_size(self, instance, size):
        instance.height = size[1] + dp(20)

    def log(self, message):
        self.output.text += "\n" + message

    def network_check(self, instance):
        try:
            socket.create_connection(
                ("1.1.1.1", 53), timeout=3
            ).close()
            self.log("[+] Network: CONNECTED")
        except OSError:
            self.log("[-] Network: UNAVAILABLE")

    def system_info(self, instance):
        self.log("[+] OS: " + platform.system())
        self.log("[+] Python: " + platform.python_version())

    def about(self, instance):
        self.log("[+] KALI NEXUS VERSION 1.0")
        self.log("[+] ANDROID SECURITY DASHBOARD")

KaliNexus().run()
