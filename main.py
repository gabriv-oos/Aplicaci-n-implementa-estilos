import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600

    estilo_texto1 = ft.TextStyle(
        bgcolor="#f6e7af",  
        color="#2856b3",    
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )


    estilo_texto2 = ft.TextStyle(
        bgcolor="#d1e7dd",  
        color="#0f5132",    
        weight=ft.FontWeight.W_600,
        font_family="Courier New", 
        size=36,            
        italic=True         
    )

    estilo_texto3 = ft.TextStyle(
        bgcolor="#f8d7da",  
        color="#842029",    
        weight=ft.FontWeight.NORMAL,
        font_family="Verdana",
        size=24,
        decoration=ft.TextDecoration.UNDERLINE 
    )

    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio", style=estilo_texto2) 
    texto3 = ft.Text("Abajo", style=estilo_texto3) 
    
    page.add(texto1, texto2, texto3)

ft.app(target=main)