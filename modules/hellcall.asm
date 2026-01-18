bits 64
default rel

section .data
extern NtAllocateVirtualMemorySSN
extern NtProtectVirtualMemorySSN
extern NtCreateThreadExSSN

section .text
global ft_NtAllocateVirtualMemory
global ft_NtProtectVirtualMemory
global ft_NtCreateThreadEx

ft_NtAllocateVirtualMemory:
    mov r10, rcx
    mov eax, dword [NtAllocateVirtualMemorySSN]
    syscall
    ret

ft_NtProtectVirtualMemory:
    mov r10, rcx
    mov eax, dword [NtProtectVirtualMemorySSN]
    syscall
    ret

ft_NtCreateThreadEx:
    mov r10, rcx
    mov eax, dword [NtCreateThreadExSSN]
    syscall
    ret
