
proc xor_tab(tab: array[5, byte]): array[5, byte] =
  var copy: array[5, byte]
  for i in 0 ..< tab.len:
    copy[i] = tab[i] xor 0x41
  return copy

when isMainModule:
  var data: array[5, byte] = [byte 1, 2, 3, 4, 5]
  let result = xor_tab(data)
  echo result
