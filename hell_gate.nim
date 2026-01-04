import winim/lean
import winim/core

proc ft_hell_syscall0(sysId: uint32): uint32 {.asmNoStackFrame.} =
    asm """
        mov %rcx, %rax
        syscall
        ret
    """

proc ft_hell_syscall1(sysId: uint32, arg1: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10
        mov %rcx, %rax
        syscall
        ret
    """

proc ft_hell_syscall2(sysId: uint32, arg1: pointer, arg2: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10    
        mov %rcx, %rax    
        syscall
        ret
    """

proc ft_hell_syscall3(sysId: uint32, arg1: pointer, arg2: pointer, arg3: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10    
        mov %rcx, %rax   
        syscall
        ret
    """

proc ft_get_syscall_id(ft_func: string): uint32 =
    # Récupérer le module ntdll.dll chargé en mémoire
    let hNtdll = GetModuleHandleA("ntdll.dll")
    if hNtdll == 0:
        echo "ntdll.dll introuvable."
        return

    # Récupérer l'adresse de la fonction exportée
    let funcAddr = GetProcAddress(hNtdll, ft_func)
    if funcAddr == nil:
        echo "Fonction introuvable dans ntdll."
        return

    let basePtr = cast[ptr UncheckedArray[byte]](funcAddr)
    var syscall_id: uint32 = 0

    for i in 0 ..< 120:
        if basePtr[i]     == 0x4C and
            basePtr[i + 1] == 0x8B and
            basePtr[i + 2] == 0xD1 and
            basePtr[i + 3] == 0xB8:

            syscall_id =
                uint32(basePtr[i + 4]) or
                (uint32(basePtr[i + 5]) shl 8) or
                (uint32(basePtr[i + 6]) shl 16) or
                (uint32(basePtr[i + 7]) shl 24)
            break

    return syscall_id

#############################################################################
#       Valeurs de tests ci-dessous, inutile dans le code final             #
#############################################################################

# echo ft_hell_syscall0(ft_get_syscall_id("NtGetCurrentProcessorNumber"))

# type PROCESSOR_NUMBER = object
#     Group: uint16
#     Number: uint8
#     Reserved: uint8
# var pn: PROCESSOR_NUMBER
# let err = ft_hell_syscall1(ft_get_syscall_id("NtGetCurrentProcessorNumberEx"), addr pn)

# echo "CPU number = ", pn.Number
# echo "CPU group  = ", pn.Group

# var minRes: uint32
# var maxRes: uint32
# var curRes: uint32

# let status = ft_hell_syscall3(
#   ft_get_syscall_id("NtQueryTimerResolution"),
#   addr minRes,
#   addr maxRes,
#   addr curRes
# )

# echo "Status = ", status
# echo "Min = ", minRes
# echo "Max = ", maxRes
# echo "Cur = ", curRes
