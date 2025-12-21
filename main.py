"""

Importamos los modulos para iniciar el programa

"""

from app.ui.ui import App
from app.db.db import creacion_tabla



if __name__ == "__main__":
    creacion_tabla()
    app = App()
    app.mainloop()
