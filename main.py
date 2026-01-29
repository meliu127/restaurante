import json
import os
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen


Builder.load_file('menu.kv')

class WelcomeScreen(Screen):
    pass

class CategoriesScreen(Screen):
    def on_enter(self):
        self.ids.container.clear_widgets()
        from kivy.uix.button import Button
        # Obtener categorías del JSON global
        app = App.get_running_app()
        categorias = sorted(list(set(item['categoria'] for item in app.menu_data)))
        for cat in categorias:
            btn = Button(text=cat, size_hint_y=None, height=80)
            btn.bind(on_release=self.go_to_products)
            self.ids.container.add_widget(btn)

    def go_to_products(self, instance):
        App.get_running_app().current_category = instance.text
        self.manager.current = 'products'

class ProductsScreen(Screen):
    def on_enter(self):
        self.ids.product_list.clear_widgets()
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.label import Label
        app = App.get_running_app()
        self.ids.category_title.text = f"Menú: {app.current_category}"
        
        productos = [p for p in app.menu_data if p['categoria'] == app.current_category]
        for p in productos:
            row = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
            row.add_widget(Label(text=p['nombre'], halign='left'))
            row.add_widget(Label(text=f"Lps{p['precio']:.2f}", bold=True, halign='right'))
            self.ids.product_list.add_widget(row)

class MenuApp(App):
    menu_data = []
    current_category = ""

    def build(self):
        # Cargar los datos del JSON
        try:
            with open('menu.json', 'r', encoding='utf-8') as f:
                self.menu_data = json.load(f)
        except Exception as e:
            print(f"Error al leer menu.json: {e}")
           
            self.menu_data = [{"nombre": "Error de carga", "precio": 0, "categoria": "Error"}]

        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.add_widget(CategoriesScreen(name='categories'))
        sm.add_widget(ProductsScreen(name='products'))
        return sm

if __name__ == '__main__':
    MenuApp().run()