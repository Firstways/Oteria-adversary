def entropyDilution():
    return """
proc entropyDilution() =
  var buf = newSeq[uint8](64 * 1024) # 64 KB de données à faible entropie

  # Pattern déterministe et répétitif
  for i in 0 ..< buf.len:
    buf[i] = uint8((i * 7) mod 256)

  # Forcer l'utilisation réelle du buffer
  var checksum: uint32 = 0
  for b in buf:
    checksum = (checksum shl 1) xor uint32(b)

  # Empêche l'optimisation agressive
  if checksum == 0xFFFFFFFF'u32:
    echo "impossible"
"""

