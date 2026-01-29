# Restaurante Nanami - Menú Digital (Kivy)

Esta es una aplicación interactiva desarrollada en Python utilizando el framework Kivy. Permite a los usuarios navegar por las categorías de un restaurante hondureño y visualizar sus productos y precios.

## Características
* **Categorías:** Comidas, Comida Rápida, Bebidas y Postres.
* **Base de Datos:** Carga dinámica de 24 productos desde un archivo JSON.
* **Interfaz:** Diseño adaptativo con colores personalizados y logo del restaurante.

## Cómo ejecutar la app
1. Tener instalado Python 3.x.
2. Crear y activar un entorno virtual.
3. Instalar Kivy: `pip install "kivy[base]"`
4. Ejecutar el comando: `python main.py`

## Estructura del Proyecto
* `main.py`: Lógica principal y manejo de pantallas.
* `menu.kv`: Diseño de la interfaz de usuario.
* `menu.json`: Datos de los platos y precios.
* `logo.png`: Logo oficial de Nanami.