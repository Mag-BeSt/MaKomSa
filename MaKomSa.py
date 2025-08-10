import copy
import numpy as np
import random
from colorama import Fore, Back, Style

linioj = 3
kolumnoj = 4
labirinto = []
maks_sumo = 0
maks_lab_vojo = None

# funkcja inicjalizująca labirynt
def init_labirinto():
    labirinto.clear()
    for i in range(linioj):
        ln = []
        for j in range(kolumnoj):
            temp = random.randint(1,9)
            ln.append(temp)
        labirinto.append(ln)
    labirinto[-1][-1] = 0

def print_kolore(labirinto):
    output = "┌" + "───────" * len(labirinto[0])
    print(output[0:-1] + "┐")
    for ln in labirinto:
        print("│", end="")
        for n in ln:
            cell = f"{int(n):^5}" if n != 0 else "  .  "
            if n == 0:
                print(cell, end=" │")
            elif n % 2 == 0:
                print(Back.GREEN + cell + Style.RESET_ALL, end=" │")
            else:
                print(Back.RED + cell + Style.RESET_ALL, end=" │")
        print()
    output = "└" + "───────" * len(labirinto[0])
    print(output[0:-1] + "┘")

def eliro(lab_vojo_pre, i, j, sumo):
    lab_vojo = copy.deepcopy(lab_vojo_pre)
    visited = np.zeros_like(lab_vojo)
    stack = [(i, j, 0)]
    while stack:
        x, y, steps = stack.pop()
        if (x == 0 and y == 0):
            global maks_sumo, maks_lab_vojo
            maks_sumo = sumo
            maks_lab_vojo = lab_vojo
            return steps
        if (x > 0 and lab_vojo[x-1][y] == 0 and visited[x-1][y] == 0):
            visited[x-1][y] = 1
            stack.append((x-1, y, steps + 1))
        if (y > 0 and lab_vojo[x][y-1] == 0 and visited[x][y-1] == 0):
            visited[x][y-1] = 1
            stack.append((x, y-1, steps + 1))
        if (x < linioj-1 and lab_vojo[x+1][y] == 0 and visited[x+1][y] == 0):
            visited[x+1][y] = 1
            stack.append((x+1, y, steps + 1))
        if (y < kolumnoj-1 and lab_vojo[x][y+1] == 0 and visited[x][y+1] == 0):
            visited[x][y+1] = 1
            stack.append((x, y+1, steps + 1))
    return -1

def pasxo(sumo, lab_vojo_pre, i, j, krok):
    global maks_sumo, maks_lab_vojo
    sumo += labirinto[i][j]
    lab_vojo = copy.deepcopy(lab_vojo_pre)
    lab_vojo[i, j] = krok
    

    # nepara fino
    if (labirinto[i][j] % 2 == 1): 
        if (maks_sumo < sumo):
            eliro(lab_vojo, i, j, sumo)
            return
        return

    # supren
    if (i > 0):
        if lab_vojo[i-1][j] == 0:
            pasxo(sumo, lab_vojo, i - 1, j, krok + 1)
    # maldekstren
    if (j > 0):
        if lab_vojo[i][j-1] == 0:
            pasxo(sumo, lab_vojo, i, j - 1, krok + 1)
    # suben
    if (i < linioj-1):
        if lab_vojo[i+1][j] == 0:
            pasxo(sumo, lab_vojo, i + 1, j, krok + 1)
    # dekstren
    if (j < kolumnoj-1):
        if lab_vojo[i][j+1] == 0:
            pasxo(sumo, lab_vojo, i, j + 1, krok + 1)
    return

def algoritmo():
    sumo = 0
    lab_vojo = np.zeros((linioj, kolumnoj))
    i = linioj-1
    j = kolumnoj-1
    pasxo(sumo, lab_vojo, i, j, 1)
    return

# wykonaj ten kod 10 razy
print("MaKomSa ~Ben")
for idx in range(10):
    maks_sumo = 0
    maks_lab_vojo = None

    print()
    print(Back.YELLOW, f"Labirynt nr {idx+1}:", Style.RESET_ALL)
    init_labirinto()
    print_kolore(labirinto)
    print()
    print(Back.YELLOW, "Droga:", Style.RESET_ALL)
    algoritmo()
    print_kolore(maks_lab_vojo)
    print(Back.BLUE, "Maksymalna suma:", maks_sumo, Style.RESET_ALL)
