import subprocess

def choice_xor_option():
    xor_program = """
proc xor_tab(tab: array[5, byte]): array[5, byte] =
  var copy: array[5, byte]
  for i in 0 ..< tab.len:
    copy[i] = tab[i] xor 0x41
  return copy

when isMainModule:
  var data: array[5, byte] = [byte 1, 2, 3, 4, 5]
  let result = xor_tab(data)
  echo result
"""

    with open("output.nim", "w") as f:
        f.write(xor_program)


def choose_option():
    choice = int(input("Entrez votre choix (1-3) : "))

    if choice == 1:
        choice_xor_option()
    else:
        print("Option non implémentée")
        return

    subprocess.run(
        ["nim", "c", "-r", "output.nim"],
        check=True
    )


choose_option()
