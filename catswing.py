import time

# ▌ ▐

# 220 ▄

# 219 █

# 223 ▀

# 254 ■


# Código ANSI True Colors
# \033[38;2;R;G;Bm
# 38: foreground
# 2: modo RGB

GREEN = "\033[38;2;0;255;0m"
GREEN2 = "\033[38;2;22;100;22m"
GREEN3 = "\033[38;2;0;70;0m"
BLACK = "\033[0;30m"
END   = "\033[0m"

palette = {
    "g": GREEN,
    "h": GREEN2,
    "z": GREEN3,
    "#": BLACK
}

# Imágenes de 32 x 32 pixeles, 2 letras = 1 pixel
cats = ["""
                                 gghh               
             hhgghh              hhgg
             hhgggggg              gg
             hhgggggggggg          ggh
             gggggggggggggg     gggggg
           gggggggggggggggghhggggggggg
             gghhggggggggggggggghhgg
                    gggggggggg
           hhhhhggggggggggggg
        hhggggghhgggggggggggggg
        hh         gggggggggggg
                   gggggggggggg
                   gggggggggggg
                   gggggggggggg
                 hhggggggggggggggh
                 gggggggggggg   hggg            hhhh 
                 ggggggggggggh    gggghh      hhggg
                 ggggggggggggggg    hhggggggggggh
                 ggggggghhgggggggggh
                   gggghh    hhggggh
                   gggggg        hhg
                     gg           gg
                 zzgghh         gggg
                 
""",
"""
                                  gghh
               hhghh                gg
               hhggggghh            gggg
                gggggggggh          gggg
               ggggggggggggg        gggg
             hhgggggggggggggghhhgggggggg
               ggggggggggggggggggggggggg
                      gggggggggg
           hhhhggggggggggggggg
         ggggggggghhgggggggggg
         gghh       gggggggggggh
                    gggggggggggg
                    gggggggggggg
                  hhgggggggggggghh
                  hhgggggggggggghh
                  gggggggggggg  gggghh             gggg
                  gggggggggggghh  hhgg        ggggggg
                  gggggggggggggghh  hhggggggggggghh
                   hggggggggggggggghh
                    gggggg    hhhhgghh
                      gggg          gg
                      gggg          gg
                   hhgghh         gggg
                   hhhhhh         hhhh
 
"""
]


WIDTH = 60

for cat in cats:
    lines = cat.splitlines()
    filled_lines = [
        line.ljust(WIDTH).replace(" ", "#")
        for line in lines
    ]

result = "\n".join(filled_lines)

for row in result.splitlines():
    line = "".join(f"{palette[c]}█{END}" for c in row)
    print(line)


try:
    while True:
        for cat in cats:
            print("\033[H\033[J")
            print(cat)
            time.sleep(0.05)
except KeyboardInterrupt:
    print("Fin del programa")
