import customtkinter as ctk
import app.db.clientes_dao





class App(ctk.CTk):
    """Interfaz de usuario"""

    def __init__(self):
        super().__init__()

        self.title("Gestor Clientes")
        self.geometry("900x550")
        self.minsize(800, 500)


        self.frame_titulo = ctk.CTkFrame(self,fg_color="#1e1e1e",corner_radius=50)
        self.frame_titulo.place(relx=0.5,rely=0.1, relwidth=0.3, relheight=0.1,anchor="center")

        self.etiqueta_titulo = ctk.CTkLabel(self.frame_titulo,width=100,
                                            text="GESTOR DE CLIENTES",
                                            font=("Segoe UI",25))
        self.etiqueta_titulo.place(relx=0.5,rely=0.5,anchor="center")

        self.frame_crud = ctk.CTkFrame(self,fg_color="#404040")
        self.frame_crud.place(relx=0.5,rely=0.5 ,relwidth=0.6, relheight=0.5,anchor="center")

        self.etiqueta_nombre = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="NOMBRE"
                                            ,corner_radius=50,fg_color="#54a7ec")
        self.etiqueta_nombre.place(relx=0.1,rely=0.1)
        self.etiqueta_apellido = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="APELLIDO"
                                            ,corner_radius=50,fg_color="#54a7ec")
        self.etiqueta_apellido.place(relx=0.1,rely=0.25)
        self.etiqueta_correo = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="CORREO"
                                            ,corner_radius=50,fg_color="#54a7ec")
        self.etiqueta_correo.place(relx=0.1,rely=0.40)
        self.etiqueta_telefono = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="TELEFONO"
                                            ,corner_radius=50,fg_color="#54a7ec")
        self.etiqueta_telefono.place(relx=0.1,rely=0.55)

    def guardar_cliente(self):
        self.nombre = self.entrada_nombre.get()
