
import os
# import winim/lean

#[
is_sandbox_check_file est une fonction qui retourne true
si les fichiers spécifiés dans la liste existe
Si un seul n'existe pas retourne faux
#]

# proc is_sandbox_check_file(): bool=
#     filePath: seq[string]
#     filePath = [""]

#     var ex = existsFile("/etc/passwd")
#     return !ex



#[
is_sandbox_empty_dir est une fonction qui retourne true
si le repertoires des fichiers contenues dans une liste
sont vide
#]

# proc is_sandbox_empty_dir():bool=

    # var dirPath: seq[string] = @["~/Downloads", "~/Documents"]
    # var res = true

    # let path : string
    # for dir in dirPath:
    #     path = expandTilde(dir)

    # for _ in walkDir(path):
    #     res = false
    #     break

    # echo res



# proc is_sandbox_win_api_shadow_function():bool  =
#     EventWrite(hWpc, &WPCEVENT_WEB_URLVISIT,
#                ARRAYSIZE(eventData), eventData);


#     return false

# proc is_debbuging_check_PEB():bool {.asmNoStackFrame} =
#     asm """
#     mov rax, gs:[0x60]
#     movzx rax, byte ptr [rax+2]
#     ret
#     """


"""
    concepte de l'iat spoofing:
    L'objectf est de réécrire l'adresse des fonctions utilisé
    1) Récupérer l'adresse de la fonction qui nous intéresse lors
    de l'execution
    2) creer un pointeur de fonction de la fonction qui nous 
    interesse
    3) appeler la fonction avec les arguments
"""
# proc iat_spoofing(function_name:String):LPVOID=



