from NER_module import entity_extraction
from Pdf import generate_pdf
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import ListProperty
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton, MDFillRoundFlatButton
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.list import TwoLineListItem
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.list import MDList
from kivymd.uix.selectioncontrol import MDSwitch
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivy.utils import get_color_from_hex
from kivy.metrics import dp
from plyer import filechooser
import os
try:
    from android.permissions import request_permissions, Permission
    ANDROID = True
except ImportError:
    ANDROID = False

class InputScreen(MDScreen):
    pass

class OutputScreen(MDScreen):
    pass

class Clincial_PDF_Gen(MDApp):
    label_color = ListProperty([0,0,0,1])

    def build(self):

        self._app_directory = os.getcwd()
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.accent_palette = "Teal"
        self.theme_cls.theme_style = "Light"
        screen = Builder.load_file("app.kv")
        for scr in screen.screens:
            scr.md_bg_color = get_color_from_hex("#FFFFFF")

        self.update_colors()

        return screen
        
    def toggle_theme(self, is_active):
        self.theme_cls.theme_style = "Dark" if is_active else "Light"
        new_bg = get_color_from_hex("#55565970") if is_active else get_color_from_hex("#FFFFFF")

        # Update all screens' backgrounds
        for scr in self.root.screens:  # ScreenManager root
            scr.md_bg_color = new_bg

        self.update_colors()
    
    def update_colors(self):
        if self.theme_cls.theme_style == "Light":
            self.label_color = get_color_from_hex("#2F2F2F") 
        else:
            self.label_color = get_color_from_hex("#FFFFFF")

    def go_to_input(self):
        self.root.current = 'input'

    def process_input(self, text):

        if not text.strip():
            print("Input cannot be empty!")
            return
        response = entity_extraction(text)
        
        print("patient details", text)
        print(response)
        self.NER_Output = response

        self.root.current = 'output'
        output_screen = self.root.get_screen('output')

        ner_list = output_screen.ids.ner_list
        ner_list.clear_widgets()

        for item in response:
            entity = item.get('word', 'N/A')
            tag = item.get('entities', 'N/A')

            item_widget = TwoLineListItem(
                text = f"entity: {entity}",
                secondary_text = f"Tag: {tag}",
                text_color = self.theme_cls.primary_color,
            )
            ner_list.add_widget(item_widget)

    def toggle_NER_scroll(self, scroll_view, button):
        if scroll_view.height == dp(150):
            scroll_view.height = dp(250)
            scroll_view.do_scroll_y = True
            button.text = 'Show Less'
        else:
            scroll_view.height = dp(150)
            scroll_view.do_scroll_y = False
            button.text = 'Show More'

    def save_doctor_info(self, about_text):
        about_text = about_text.strip()
        if not about_text:
            print("")
            return
        if len(about_text) > 80:
            print("doctor info is too long! please keep it under 80 characters")
            return
        self.about_doctor_info = about_text
        print("Doctor Info Saved: ", self.about_doctor_info)
    
    def request_storage_permission(self):
        if ANDROID:
            try:
                if not check_permission(permission.READ_EXTERNAL_STORAGE):
                    request_permissions([
                        Permission.READ_EXTERNAL_STORAGE,
                        Permission.WRITE_EXTERNAL_STORAGE
                    ])
            except Exception as e:
                print(f"Permission error: {e}")
    
    def select_logo(self):
        try:
            if ANDROID:
                self.request_storage_permission()
            
            filechooser.open_file(
                on_selection = self.handle_logo_selection,
                filters =["*.png","*.jpg","*.jpeg","*.bmp"]
            )
        except Exception as e:
            print(f"Error opening file chooser: {e}")
    
    def handle_logo_selection(self, selection):
        if selection:
            self.logo_path = selection[0]
            filename = os.path.basename(self.logo_path)
            print(f"logo selected: {filename}")

            try:
                output_screen = self.root.get_screen('output')
                if 'logo_label' in output_screen.ids:
                    output_screen.ids.logo_label.text = f"✓ {filename}"
            except:
                pass
        else:
            print("no file selection")

    def PDF_Gen(self, logo_path = None, about_doctor = ''):
        if not hasattr(self, 'NER_Output') or not self.NER_Output:
            print("no NER output available for PDF Generation!")
            return
        about_doctor = getattr(self, "about_doctor_info", "")
        logo_path = getattr(self, 'logo_path', None)

        os.chdir(self._app_directory)
        generate_pdf(self.NER_Output, logo_path= logo_path, about_doctor = about_doctor)
        print("PDF generated successfully!")


if __name__ =="__main__":
    Clincial_PDF_Gen().run()


