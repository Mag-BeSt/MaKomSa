import copy
import numpy as np
import random
from colorama import Fore, Back, Style

linioj = 3
kolumnoj = 4
labirinto = []
maks_sumo = 0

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

def print_kolore():
    for ln in labirinto:
        for n in ln:
            if (n%2==0):
                print(Back.GREEN + " " +str(n) + "\t", end="")
                print(Style.RESET_ALL, end="")
            else:
                print(" " + str(n) + "\t", end="")
            # print(Fore.RED + 'some red text')
        print()

def eliro(lab_ok, i, j):
    visited = np.zeros_like(lab_ok)
    stack = [(i, j, 0)]
    while stack:
        x, y, steps = stack.pop()
        if (x == 0 and y == 0):
            return steps
        if (x > 0 and lab_ok[x-1][y] == 1 and visited[x-1][y] == 0):
            visited[x-1][y] = 1
            stack.append((x-1, y, steps + 1))
        if (y > 0 and lab_ok[x][y-1] == 1 and visited[x][y-1] == 0):
            visited[x][y-1] = 1
            stack.append((x, y-1, steps + 1))
        if (x < linioj-1 and lab_ok[x+1][y] == 1 and visited[x+1][y] == 0):
            visited[x+1][y] = 1
            stack.append((x+1, y, steps + 1))
        if (y < kolumnoj-1 and lab_ok[x][y+1] == 1 and visited[x][y+1] == 0):
            visited[x][y+1] = 1
            stack.append((x, y+1, steps + 1))
    return -1

def pasxo(sumo, lab_ok_pre, i, j):
    global maks_sumo
    sumo += labirinto[i][j]
    lab_ok = copy.deepcopy(lab_ok_pre)
    lab_ok[i, j] = 0
    #print(lab_ok)
    if (maks_sumo < sumo):
        # todo
        # funkcja sprawdzająca czy jest wyjście z labiryntu tylko po polach z 1 w tabeli lab_ok. Wyjście jest w polu lab_ok[0,0].
        if eliro(lab_ok, i, j) != -1:
            maks_sumo = sumo

    # nepara fino
    if (labirinto[i][j] % 2 == 1): return

    # supren
    if (i > 0):
        if lab_ok[i-1][j]:
            pasxo(sumo, lab_ok, i - 1, j)
    # maldekstren
    if (j > 0):
        if lab_ok[i][j-1]:
            pasxo(sumo, lab_ok, i, j - 1)
    # suben
    if (i < linioj-1):
        if lab_ok[i+1][j]:
            pasxo(sumo, lab_ok, i + 1, j)
    # dekstren
    if (j < kolumnoj-1):
        if lab_ok[i][j+1]:
            pasxo(sumo, lab_ok, i, j + 1)
    return


def algoritmo():
    sumo = 0
    lab_ok = np.ones((linioj, kolumnoj))
    i = linioj-1
    j = kolumnoj-1
    pasxo(sumo, lab_ok, i, j)
    return


# wykonaj ten kod 10 razy
print("MaKomSa ~Ben")
for idx in range(10):
    print(f"\nLabirynt nr {idx+1}:")
    init_labirinto()
    print_kolore()
    algoritmo()
    print(Back.BLUE, "Maksymalna suma:", maks_sumo, Style.RESET_ALL)
