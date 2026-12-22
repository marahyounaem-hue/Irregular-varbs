from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import sqlite3
from kivy.core.text import LabelBase
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Color, RoundedRectangle

LabelBase.register(
    name="Arabic",
    fn_regular="Arabic.ttf"
)
class VerbsApp(App):
    def build(self):
          root = FloatLayout() 
          background = Image(
               source="bb.png",
               allow_stretch=True,
               keep_ratio=False
            )
           
          root.add_widget(background)
          background.size_hint = (1, 1)
          background.pos_hint = {"x": 0, "y": 0}

        
          root.size_hint = (1, 1)

          

          layout = BoxLayout(
             orientation="vertical",
              padding=[20, 10, 20, 20],
              spacing=5,
              size_hint=(1, 0.75),
               pos_hint={"center_x": 0.5, "top": 1}   
         )

          title = Label(
               text="Irregular Verbs",
               font_size=79,
               bold=True,
              color=(0.1, 0.2, 0.65, 1),
               halign="center",
               height=30,
                size_hint=(0.8, 0.43),
                pos_hint={"center_x": 0.5, "center_y": 0.2},
               )
        

          self.search = TextInput(
               hint_text="Enter a verb...",
               size_hint_y=None,
                height=50,
                 size_hint=(0.5, 0.08),
                 font_size=25,
                foreground_color=(0.25, 0.05, 0.4, 1),
               hint_text_color=(0.5, 0.4, 0.6, 1),
               background_color=(0.75, 0.6, 0.9, 0.75),
                 pos_hint={"center_x": 0.5, "center_y": 0.02},
                cursor_color=(0.35, 0.1, 0.55, 1),
             padding=[15, 15],
             halign="center"
           )
          button = Button(
text="Search",
size_hint=(0.5, None),
height=50,
pos_hint={"center_x": 0.5, "center_y": 0.62},
background_normal="",
background_color=(0.3, 0.08, 0.45, 1),
color=(0.95, 0.85, 1, 1),
          font_size=20,
            bold=True
             )

          with button.canvas.before:
             Color(0.15, 0.03, 0.25, 0.35)
          self.button_shadow = RoundedRectangle(
              pos=(button.x + 3, button.y - 4),
              size=button.size,
              radius=[18]
          )

          Color(0.3, 0.08, 0.45, 1)
          self.button_bg = RoundedRectangle(
              pos=button.pos,
              size=button.size,
              radius=[18]
          ) 
          def update_button(instance, value):
             self.button_bg.pos = button.pos
             self.button_bg.size = button.size
             self.button_shadow.pos = (button.x + 3, button.y - 4)
             self.button_shadow.size = button.size

          button.bind(pos=update_button, size=update_button)
          button.canvas.ask_update()
          
      
          results_box = BoxLayout(
            orientation="vertical",
             size_hint=(0.6, 0.43),
            pos_hint={"center_x": 0.5, "center_y": 0.02},
            padding=15,
            spacing=10
             )

          with results_box.canvas.before:
             Color(0.85, 0.75, 0.95, 0.75)
             self.results_bg = RoundedRectangle(
             pos=results_box.pos,
              size=results_box.size,
              radius=[30]
             )

          results_box.bind(
           pos=lambda instance, value: setattr(self.           results_bg, "pos", value),
         size=lambda instance, value: setattr(self.          results_bg, "size", value)
           )

          self.result_label = Label(
           text="Your result will appear here",
             font_size=30,
              bold=True,
            color=(0.25, 0.05, 0.4, 1),
             halign="center"
              )
          self.search.bind(
                on_text_validate=lambda instance:                     self.search_verb(
               self.search.text,
                  self.result_label
                    )
                 )

          self.meaning_label = Label(
             text="",
              font_size=30,
               font_name="Arabic",
              color=(0.25, 0.05, 0.4, 1),
              halign="right"
            )

          results_box.add_widget(self.result_label)
          results_box.add_widget(self.meaning_label)
        

          button.bind(
            on_press=lambda x: self.search_verb(
                self.search.text,
                self.result_label
            )
        )
 
          layout.add_widget(title)
          layout.add_widget(self.search)
          layout.add_widget(button)
          layout.add_widget(results_box)
          root.add_widget(layout)

          return root
       
    def search_verb(self, word, result_label):

        conn = sqlite3.connect("verbs.db")
        cursor = conn.cursor()

        cursor.execute(
        "SELECT * FROM verbs WHERE base = ?",
        (word.lower(),)
        )

        result = cursor.fetchone()
        conn.close()
        if result:
             result_label.text = (
                     f"Base: {result[1]}\n"
                     f"Past: {result[2]}\n"
                     f"Participle: {result[3]}"
            )
             self.meaning_label.text = f"المعنى:{result[4]}"

        else:
               result_label.text = "Verb not found!"
               self.meaning_label.text = ""

    
VerbsApp().run()