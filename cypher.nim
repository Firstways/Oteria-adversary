proc xor_tab(tab: array[322,byte]): array[322,byte] =
    var copy: array[322,byte] = tab
    for i in 0 ..< tab.len:
        copy[i] = tab[i] xor 0x41
    return copy

