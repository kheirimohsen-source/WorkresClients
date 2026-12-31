from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from datetime import datetime

class MainMenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(20))
        
        title = Label(text="برنامه شخصی", font_size=dp(24))
        layout.add_widget(title)
        
        btn_ledger = Button(text="دفترچه حسابداری", size_hint_y=None, height=dp(60))
        btn_ledger.bind(on_press=self.go_to_ledger)
        layout.add_widget(btn_ledger)
        
        btn_attendance = Button(text="حضور و غیاب", size_hint_y=None, height=dp(60))
        btn_attendance.bind(on_press=self.go_to_attendance)
        layout.add_widget(btn_attendance)
        
        btn_quotes = Button(text="ابیات خیام", size_hint_y=None, height=dp(60))
        btn_quotes.bind(on_press=self.go_to_quotes)
        layout.add_widget(btn_quotes)
        
        self.add_widget(layout)
    
    def go_to_ledger(self, instance):
        self.manager.current = 'ledger'
    
    def go_to_attendance(self, instance):
        self.manager.current = 'attendance'
        
    def go_to_quotes(self, instance):
        self.manager.current = 'quotes'

class LedgerScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(10))
        
        back_btn = Button(text="بازگشت", size_hint_y=None, height=dp(50))
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)
        
        label = Label(text="بخش دفترچه حسابداری")
        layout.add_widget(label)
        
        self.add_widget(layout)

class AttendanceScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(10))
        
        back_btn = Button(text="بازگشت", size_hint_y=None, height=dp(50))
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)
        
        label = Label(text="بخش حضور و غیاب")
        layout.add_widget(label)
        
        self.add_widget(layout)

class QuotesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(10))
        
        back_btn = Button(text="بازگشت", size_hint_y=None, height=dp(50))
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)
        
        label = Label(text="ابیات خیام", halign='center')
        layout.add_widget(label)
        
        self.add_widget(layout)

class ClockScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(10))
        
        back_btn = Button(text="بازگشت", size_hint_y=None, height=dp(50))
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)
        
        self.time_label = Label(text="", font_size=dp(30))
        layout.add_widget(self.time_label)
        
        self.add_widget(layout)
        self.update_time()
        
    def update_time(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.text = current_time
        Clock.schedule_once(lambda dt: self.update_time(), 1)

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainMenuScreen(name='main'))
        sm.add_widget(LedgerScreen(name='ledger'))
        sm.add_widget(AttendanceScreen(name='attendance'))
        sm.add_widget(QuotesScreen(name='quotes'))
        sm.add_widget(ClockScreen(name='clock'))
        return sm

if __name__ == '__main__':
    MyApp().run()
