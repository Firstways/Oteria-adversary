proc is_debbuging_check_PEB():bool {.asmNoStackFrame} =
    asm """
    mov rax, gs:[0x60]
    movzx rax, byte ptr [rax+2]
    ret
    """


proc main()=
    echo "main"