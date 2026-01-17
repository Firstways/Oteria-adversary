def inject_dll(func_name ):
    return"""
proc NimMain() {.cdecl, importc.}

""" + f"""proc {func_name}()""" + """{.stdcall, exportc, dynlib.}
    MessageBox(0, "DLL Loaded!", "Nim is Powerful", MB_OK)


proc DllMain(hinstDLL: HINSTANCE, fdwReason: DWORD, lpvReserved: LPVOID): BOOL {.stdcall, exportc, dynlib.} =
  if fdwReason == DLL_PROCESS_ATTACH:
    NimMain()
    """+f"""{func_name}()
  return true
"""