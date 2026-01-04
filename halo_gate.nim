import winim/lean
import winim/core

proc ft_halo_syscall0(sysId: uint32,syscallAddr: pointer): int32 {.asmNoStackFrame.} =
    asm """
        xor %r10, %r10          
        mov %rcx, %rax
        jmp *%rdx               
    """

proc ft_halo_syscall1(sysId: uint32,arg1: pointer,syscallAddr: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10      
        mov %rcx, %rax      
        jmp *%r8           
    """

proc ft_halo_syscall2(sysId: uint32,arg1: pointer,arg2: pointer,syscallAddr: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10 
        mov %rcx, %rax
        jmp *%r9
    """

proc ft_halo_syscall3(sysId: uint32,arg1: pointer,arg2: pointer,arg3: pointer,syscallAddr: pointer): int32 {.asmNoStackFrame.} =
    asm """
        mov %rdx, %r10
        mov %rcx, %rax
        mov 0x28(%rsp), %r11
        jmp *%r11
    """

proc is_stub_hooked(p: ptr UncheckedArray[byte]): bool =
    # Un stub Nt sain commence toujours par : 4C 8B D1 B8
    if p[0] != 0x4C or p[1] != 0x8B or p[2] != 0xD1 or p[3] != 0xB8:
        return true
    return false

proc extract_syscall_id(p: ptr UncheckedArray[byte]): uint32 =
    return uint32(p[4]) or
        (uint32(p[5]) shl 8) or
        (uint32(p[6]) shl 16) or
        (uint32(p[7]) shl 24)


proc find_syscall_addr(base: pointer): pointer =
    let p = cast[ptr UncheckedArray[byte]](base)
    for i in 0 ..< 64:
        if p[i] == 0x0F and p[i+1] == 0x05:
            return cast[pointer](cast[uint64](base) + uint64(i))
    return nil

proc ft_halo_gate(ft_func: string, search_range: int = 20): (uint32, pointer) =
    let hNtdll = GetModuleHandleA("ntdll.dll")
    if hNtdll == 0:
        return (0, nil)

    let target = GetProcAddress(hNtdll, ft_func)
    if target == nil:
        return (0, nil)

    let base = cast[ptr UncheckedArray[byte]](target)

    # Cas sans hook
    if not is_stub_hooked(base):
        let id = extract_syscall_id(base)
        let address = find_syscall_addr(target)
        return (id, address)

    # Cas avec hook
    for i in 1 .. search_range:
        # ---- scan vers le bas ----
        let down = cast[pointer](cast[uint64](target) - uint64(i * 0x20))
        let pDown = cast[ptr UncheckedArray[byte]](down)

        if not is_stub_hooked(pDown):
            let id = extract_syscall_id(pDown)
            let realId = id + uint32(i)
            let address = find_syscall_addr(down)
            return (realId, address)

        # ---- scan vers le haut ----
        let up = cast[pointer](cast[uint64](target) + uint64(i * 0x20))
        let pUp = cast[ptr UncheckedArray[byte]](up)

        if not is_stub_hooked(pUp):
            let id = extract_syscall_id(pUp)
            let realId = id - uint32(i)
            let address = find_syscall_addr(up)
            return (realId, address)
    
    return (0, nil)


#############################################################################
#       Valeurs de tests ci-dessous, inutile dans le code final             #
#############################################################################

# type PROCESSOR_NUMBER = object
#   Group: uint16
#   Number: uint8
#   Reserved: uint8

# var pn: PROCESSOR_NUMBER

# let (sysId, sysAdr) = ft_halo_gate("NtGetCurrentProcessorNumberEx")

# if sysAdr == nil:
#   echo "Halo's Gate failed"
# else:
#   discard ft_halo_syscall1(sysId, addr pn, sysAdr)
#   echo "CPU number = ", pn.Number
#   echo "CPU group  = ", pn.Group

# let (sysId, sysAdr) = ft_halo_gate("NtQueryTimerResolution")

# var minRes: uint32
# var maxRes: uint32
# var curRes: uint32

# let status =  ft_halo_syscall3(
#   sysId,
#   addr minRes,
#   addr maxRes,
#   addr curRes,
#   sysAdr
# )

# echo "Status = ", status
# echo "Min = ", minRes
# echo "Max = ", maxRes
# echo "Cur = ", curRes
