from PIL import Image, ImageSequence
import time

CLEAR = "\033[cls"
RESET = "\033[0m"
BLOCK = "█"

# Paleta básica CMD
PALETTE = [
    (0, 0, 0, "\033[30m"),       # negro
    (255, 0, 0, "\033[31m"),     # rojo
    (0, 255, 0, "\033[32m"),     # verde
    (255, 255, 0, "\033[33m"),   # amarillo
    (0, 0, 255, "\033[34m"),     # azul
    (255, 0, 255, "\033[35m"),   # magenta
    (0, 255, 255, "\033[36m"),   # cyan
    (255, 255, 255, "\033[37m"), # blanco
]

def nearest_color(r, g, b):
    return min(
        PALETTE,
        key=lambda c: (r-c[0])**2 + (g-c[1])**2 + (b-c[2])**2
    )[3]

gif = Image.open("cat.gif")

dim = 32

try:
    while True:
        for frame in ImageSequence.Iterator(gif):
            frame = frame.convert("RGB")
            frame = frame.resize((dim, dim), Image.NEAREST)
            pixels = frame.load()

            print("\033[H", end="") # Ocultar cursor al inicio

            for y in range(dim):
                for x in range(dim):
                    r, g, b = pixels[x, y]
                    print(nearest_color(r, g, b) + BLOCK*2, end="")
                print(RESET)

            time.sleep(0.02)

except KeyboardInterrupt:
    print(RESET)
