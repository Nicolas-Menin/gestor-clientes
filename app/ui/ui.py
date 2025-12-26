"""

Importamos librerias para la UI

"""

import csv
import os
from tkinter import ttk
from CTkMessagebox import CTkMessagebox
import customtkinter as ctk
from app.db.clientes_dao import crear_cliente,eliminar_cliente,actualizar_cliente,obtener_clientes




class App(ctk.CTk):
    """Interfaz de usuario"""

    def __init__(self):
        super().__init__()

        self.title("Gestor Clientes")
        self.geometry("1200x550")
        self.minsize(1100, 500)


        # FRAMES

        self.frame_titulo = ctk.CTkFrame(self,fg_color="#1e1e1e",corner_radius=50)
        self.frame_titulo.place(relx=0.5,rely=0.08, relwidth=0.3, relheight=0.1,anchor="center")

        self.frame_crud = ctk.CTkFrame(self,fg_color="#404040")
        self.frame_crud.place(relx=0.25,rely=0.5 ,relwidth=0.4, relheight=0.7,anchor="center")

        # ETIQUETAS
        self.etiqueta_titulo = ctk.CTkLabel(self.frame_titulo,width=100,
                                            text="GESTOR DE CLIENTES",
                                            font=("Segoe UI",25))
        self.etiqueta_titulo.place(relx=0.5,rely=0.5,anchor="center")

        self.etiqueta_nombre = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="NOMBRE"
                                            ,corner_radius=50,fg_color="#54a7ec",
                                            font=("Segoe UI",13))
        self.etiqueta_nombre.place(relx=0.1,rely=0.1)
        self.etiqueta_apellido = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="APELLIDO"
                                            ,corner_radius=50,fg_color="#54a7ec",
                                            font=("Segoe UI",13))
        self.etiqueta_apellido.place(relx=0.1,rely=0.25)
        self.etiqueta_correo = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="CORREO"
                                            ,corner_radius=50,fg_color="#54a7ec",
                                            font=("Segoe UI",13))
        self.etiqueta_correo.place(relx=0.1,rely=0.40)
        self.etiqueta_telefono = ctk.CTkLabel(self.frame_crud,width=20,height=20,text="TELEFONO"
                                            ,corner_radius=50,fg_color="#54a7ec",
                                            font=("Segoe UI",13))
        self.etiqueta_telefono.place(relx=0.1,rely=0.55)


        #  ENTRADAS DE TEXTO

        self.entrada_nombre = ctk.CTkEntry(self.frame_crud,width=300,
                                           placeholder_text="Ingrese nombre de cliente...",
                                           placeholder_text_color="#7dd8ff",
                                           corner_radius=50)
        self.entrada_nombre.place(relx= 0.28, rely=0.09 )
        self.entrada_apellido = ctk.CTkEntry(self.frame_crud,width=300,
                                           placeholder_text="Ingrese apellido de cliente...",
                                           placeholder_text_color="#7dd8ff",
                                           corner_radius=50)
        self.entrada_apellido.place(relx= 0.28, rely=0.23 )
        self.entrada_correo = ctk.CTkEntry(self.frame_crud,width=300,
                                           placeholder_text="Ingrese correo de cliente...",
                                           placeholder_text_color="#7dd8ff",
                                           corner_radius=50)
        self.entrada_correo.place(relx= 0.28, rely=0.38 )
        self.entrada_telefono = ctk.CTkEntry(self.frame_crud,width=300,
                                           placeholder_text="Ingrese telefono de cliente...",
                                           placeholder_text_color="#7dd8ff",
                                           corner_radius=50)
        self.entrada_telefono.place(relx= 0.28, rely=0.53 )

        # BOTONES

        self.boton_guardar = ctk.CTkButton(self.frame_crud,width=100,
                                           corner_radius=50,text="GUARDAR",font=("Segui UI",20),
                                           fg_color="#13bb4b",
                                           hover_color="#0b9145",
                                           command=self.guardar_cliente)
        self.boton_guardar.place(relx=0.05,rely=0.8)
        self.boton_eliminar = ctk.CTkButton(self.frame_crud,width=100,
                                           corner_radius=50,text="ELIMINAR",font=("Segui UI",20),
                                           fg_color="#bb1313",
                                           hover_color="#910b0b",
                                           command=self.eliminar_cliente)
        self.boton_eliminar.place(relx=0.35,rely=0.8)
        self.boton_actualizar= ctk.CTkButton(self.frame_crud,width=100,
                                           corner_radius=50,text="ACTUALIZAR",font=("Segui UI",20),
                                           fg_color="#bb8013",
                                           hover_color="#916b0b",
                                           command=self.actualizar_cliente)
        self.boton_actualizar.place(relx=0.63,rely=0.8)
        self.boton_limpiar = ctk.CTkButton(self.frame_crud,width=100,
                                           corner_radius=50,text="LIMPIAR",font=("Segui UI",20),
                                           fg_color="#1345bb",
                                           hover_color="#140b91",
                                           command=self._borrar_datos)
        self.boton_limpiar.place(relx=0.36,rely=0.91)

        self.exportar_cvs = ctk.CTkButton(self,width=100,
                                           corner_radius=50,text="EXPORTAR CVS",
                                           font=("Segui UI",20),
                                           fg_color="#bb13bb",
                                           hover_color="#810b75",
                                           command=self.exportacion_csv)
        self.exportar_cvs.place(relx= 0.63, rely= 0.8)
        #ARBOL

        self.tabla_clientes = ttk.Treeview(self,columns=["id_cliente",
                                                         "nombre",
                                                         "apellido",
                                                         "correo",
                                                         "telefono"],
                                           show="headings")
        self.tabla_clientes.place(relx=0.5, rely=0.25,relheight=0.5)
        self.tabla_clientes.heading("id_cliente",text="ID",anchor="center")
        self.tabla_clientes.heading("nombre",text="Nombre",anchor="center")
        self.tabla_clientes.heading("apellido",text="Apellido",anchor="center")
        self.tabla_clientes.heading("correo",text="Correo",anchor="center")
        self.tabla_clientes.heading("telefono",text="Telefono",anchor="center")
        self.tabla_clientes.column("id_cliente",width=50,anchor="center" )
        self.tabla_clientes.column("nombre",width=150,anchor="center")
        self.tabla_clientes.column("apellido",width=150,anchor="center")
        self.tabla_clientes.column("correo",width=150,anchor="center")
        self.tabla_clientes.column("telefono",width=150,anchor="center")


        # EVENTOS
        self._cargar_datos()
        self.tabla_clientes.bind("<<TreeviewSelect>>", self.seleccion_columna)

    # EXPORTACION


    def exportacion_csv(self):
        """Exportar cvs de clientes"""
        clientes = obtener_clientes()
        if not os.path.exists("exports"):
            os.makedirs("exports")

        if clientes:

            with open("exports/clientes.csv","w",encoding="utf-8",newline="") as cvs_file:
                escritor = csv.writer(cvs_file,delimiter=";")
                escritor.writerow(["ID","Nombre","Apellido","Correo","Telefono"])
                escritor.writerows(clientes)

            mensaje = self.mensaje("EXPORTADO","EXPORTADO CORRECTAMENTE, ABRIR DIRECTORIO?",
                         "check"," NO","SI")

            if mensaje == "SI":
                os.startfile(os.path.abspath("exports/clientes.csv"))


    # FUNCIONES DEL CRUD

    def eliminar_cliente(self):
        """Eliminar clientes"""
        id_cliente = self._obtener_id()


        if id_cliente is None:
            self.mensaje("ESPERA","NO HAS SELECCIONADO NINGUN CLIENTE!","warning","OK",None)


        else:


            mensaje = self.mensaje("SEGURO?","ESTAS SEGURO DE QUERER ELIMINAR ESTE CLIENTE?",
                         "question","NO","SI")

            if mensaje == "SI":

                resultado = eliminar_cliente(id_cliente)
                if resultado:
                    self._cargar_datos()
                    self.mensaje("ELIMINADO","CLIENTE ELIMINADO CORRECTAMENTE!","check","OK",None)
                    self._borrar_datos()
                else:
                    self.mensaje("ERROR","NO SE A PODIDO ELIMINAR EL CLIENTE","cancel","OK",None)


    def guardar_cliente(self):
        """Guardar clientes"""
        datos = self._obtener_datos()

        if datos[1] == "" or datos[2]  == "" or datos[3]  == "" or datos[4]  =="":
            self.mensaje("ERROR","COMPLETE LOS CAMPOS!","cancel","OK",None)


        else:
            resultado = crear_cliente(datos[1] ,datos[2] ,datos[3] ,datos[4] )

            if resultado:
                self._cargar_datos()
                self.mensaje("GUARDADO","SE HA GUARDADO CORRECTAMENTE EL CLIENTE","info","OK",None)
                self._borrar_datos()
            else:
                self.mensaje("ERROR","NO SE HA PODIDO GUARDAR EL CLIENTE CORRECTAMENTE",
                             "cancel","OK",None)


    def actualizar_cliente(self):
        """Actualizar datos de cliente"""

        datos = self._obtener_datos()
        print(datos)
        if (datos[1] == "" or datos[2]  == "" or datos[3]  == ""
              or datos[4]  =="") and datos[0] is not None:
            self.mensaje("ESPERA","NO PUEDES ACTUALIZAR UN CLIENTE CON CAMPOS VACIOS",
                         "warning","OK",None)

        elif datos[1] == "" or datos[2]  == "" or datos[3]  == "" or datos[4]  =="":
            self.mensaje("ESPERA","NO HAS SELECCIONADO NINGUN CLIENTE!","warning","OK",None)


        else:

            resultado = actualizar_cliente(datos[0],datos[1] ,datos[2] ,datos[3] ,datos[4])

            if resultado:

                id_columna = self.tabla_clientes.selection()
                self.tabla_clientes.item(id_columna,values=datos)
                self.tabla_clientes.selection_remove(self.tabla_clientes.selection())
                self.mensaje("ACTUALIZADO","CLIENTE ACTUALIZADO CORRECTAMENTE!","check","OK",None)
                self._borrar_datos()

            else:
                self.mensaje("ERROR","NO SE A PODIDO ACTUALIZAR EL CLIENTE","cancel","OK",None)
                self._borrar_datos()


    def seleccion_columna(self,event):
        """Seleccion de columna del Treeview"""
        seleccion = self.tabla_clientes.selection()

        if not seleccion:
            return
        valores = self.tabla_clientes.item(seleccion,"values")
        nombre = valores[1]
        apellido = valores[2]
        correo = valores[3]
        telefono = valores[4]

        self._borrar_datos()
        self.entrada_nombre.insert(0,nombre)
        self.entrada_apellido.insert(0,apellido)
        self.entrada_correo.insert(0,correo)
        self.entrada_telefono.insert(0,telefono)


    # FUNCIONES DE DATOS

    def _borrar_datos(self):
        """Borrar datos de los Entry's"""
        self.entrada_nombre.delete(0,"end")
        self.entrada_apellido.delete(0,"end")
        self.entrada_correo.delete(0,"end")
        self.entrada_telefono.delete(0,"end")
        self.entrada_nombre.focus()




    def _obtener_datos(self):
        """Obtener datos de los Entrys"""
        nombre = self.entrada_nombre.get()
        apellido = self.entrada_apellido.get()
        correo = self.entrada_correo.get()
        telefono = self.entrada_telefono.get()
        id_columna = self._obtener_id()



        return id_columna,nombre,apellido,correo,telefono

    def _obtener_id(self):
        """Obtener id especifico del cliente"""
        columna = self.tabla_clientes.selection()
        if not columna:
            return
        valor = self.tabla_clientes.item(columna,"values")
        return valor[0]

    def _cargar_datos(self):
        """Cargar datos en el Treeview"""

        for item in self.tabla_clientes.get_children():
            self.tabla_clientes.delete(item)
        clientes = obtener_clientes()
        for cliente in clientes:
            self.tabla_clientes.insert("","end",values=cliente)


    # FUNCION DE MENSAJE

    def mensaje(self,titulo,mensaje,icono,opcion_1,opcion_2):
        """Funcion para crear mensajes"""
        mensaje = CTkMessagebox(self,
                      width=350,
                      title=titulo,
                      message=mensaje,
                      icon=icono,
                      option_1=opcion_1,
                      option_2=opcion_2)

        return mensaje.get()
