def reverse(s, b, e):
    while (b < e):
        s[b], s[e] = s[e], s[b]
        b += 1
        e -= 1
