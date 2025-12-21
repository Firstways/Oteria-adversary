# Conversion string -> int
proc parsePositiveInt(s: string, success: var bool): int =
    success = false
    if s.len == 0:
        return 0

    var value = 0
    for c in s:
        if c < '0' or c > '9':
            return 0
        value = value * 10 + (ord(c) - ord('0'))

    success = true
    return value


# Affichage d'un menu
proc displayMenu(choices: seq[string]) =
    echo "Veuillez faire un choix :"
    for i in 0 ..< choices.len:
        echo $(i + 1) & ". " & choices[i]


# Lecture sécurisée du choix
proc askUserChoice(choices: seq[string]): int =
    while true:
        displayMenu(choices)
        stdout.write("Entrez un numéro : ")
        let input = readLine(stdin)

        var ok: bool
        let number = parsePositiveInt(input, ok)

        if not ok:
            echo "Entrée invalide (nombre attendu)."
            continue

        let index = number - 1
        if index < 0 or index >= choices.len:
            echo "Choix hors plage."
            continue

        return index


proc checkEnd(tab: array[5, int]): bool =
    for x in tab:
        if x == 0:
            return false
    return true

proc menu() =
    var fonctionnalités = @[
        "Format de sortie",
        "Mode d'injection",
        "Evasion",
        "Chiffrement",
        "Anti-analyse"
    ]

    let format = @[
        ".exe",
        ".dll"
    ]

    let injection = @[
        "Option 1",
        "Option 2"
    ]

    let evasion = @[
        "Hell's Gate",
        "Halo's Gate"
    ]

    let chiffrement = @[
        "XOR",
        "Option 2"
    ]

    let antiAnalyse = @[
        "Anti-Debug",
        "Option 2"
    ]

    var passé: array[5, int] = [0, 0, 0, 0, 0]
    var choix: array[5, string]
    while (checkEnd(passé) == false):
        let choixFonctionnalité = askUserChoice(fonctionnalités)
        case choixFonctionnalité
        of 0:
            if passé[0] == 1:
                echo "Fonctionnalité déjà choisie"
            else:
                passé[0] = 1
                fonctionnalités[0] = "Déjà choisie"
                let choixFormat = askUserChoice(format)
                case choixFormat
                of 0:
                    choix[0] = ".exe"
                    echo ".exe"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera les .exe
                    #----------------------------------------------
                of 1:
                    choix[0] = ".dll"
                    echo ".dll"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera les .dll
                    #----------------------------------------------
                else:
                    echo "Hors range"
        of 1:
            if passé[1] == 1:
                echo "Fonctionnalité déjà choisie"
            else:
                passé[1] = 1
                fonctionnalités[1] = "Déjà choisie"
                let choixInjection = askUserChoice(injection)
                case choixInjection
                of 0:
                    choix[1] = "Option 1"
                    echo "Option 1"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera l'option 1
                    #----------------------------------------------
                of 1:
                    choix[1] = "Option 2"
                    echo "Option 2 "
                    #----------------------------------------------
                    # Appel à la fonction qui gérera l'option 2
                    #----------------------------------------------
                else:
                    echo "Hors range"
        of 2:
            if passé[2] == 1:
                echo "Fonctionnalité déjà choisie"
            else:
                passé[2] = 1
                fonctionnalités[2] = "Déjà choisie"
                let choixEvasion = askUserChoice(evasion)
                case choixEvasion
                of 0:
                    choix[2] = "Hell's Gate"
                    echo "Hell's Gate"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera la Hell's Gate
                    #----------------------------------------------
                of 1:
                    choix[2] = "Halo's Gate"
                    echo "Halo's Gate"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera la Halo's Gate
                    #----------------------------------------------
                else:
                    echo "Hors range"
        of 3:
            if passé[3] == 1:
                echo "Fonctionnalité déjà choisie"
            else:
                passé[3] = 1
                fonctionnalités[3] = "Déjà choisie"
                let choixChiffrement = askUserChoice(chiffrement)
                case choixChiffrement
                of 0:
                    choix[3] = "XOR"
                    echo "XOR"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera le XOR
                    #----------------------------------------------
                of 1:
                    choix[3] = "Option 2"
                    echo "Option 2"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera l'option 2'
                    #----------------------------------------------
                else:
                    echo "Hors range"
        of 4:
            if passé[4] == 1:
                echo "Fonctionnalité déjà choisie"
            else:
                passé[4] = 1
                fonctionnalités[4] = "Déjà choisie"
                let choixAnalyse = askUserChoice(antiAnalyse)
                case choixAnalyse
                of 0:
                    choix[4] = "Anti-Debug"
                    echo "Anti-Debug"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera l'Anti Debug'
                    #----------------------------------------------
                of 1:
                    choix[4] = "Option 2"
                    echo "Option 2"
                    #----------------------------------------------
                    # Appel à la fonction qui gérera l'option 2'
                    #----------------------------------------------
                else:
                    echo "Hors range"
        else:
            echo "Choix invalide"

    # ça c'est juste pour le debug
    echo choix[0] & choix[1] & choix[2] & choix[3] & choix[4]
    # A enlever avant de rendre le projet


proc main() = 
    menu()

main()