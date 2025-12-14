def rgb_to_hsv(r, g, b):
    r /= 255
    g /= 255
    b /= 255
    c_max = max(r, g, b)
    c_min = min(r, g, b)
    delta = c_max - c_min
    if delta == 0:
        h = 0
    elif c_max == r:
        h = (60 * ((g - b) / delta)) % 360
    elif c_max == g:
        h = 60 * ((b - r) / delta + 2)
    else:
        h = 60 * ((r - g) / delta + 4)
    if c_max == 0:
        s = 0
    else:
        s = (delta / c_max) * 100
    v = c_max * 100
    return int(round(h)), round(s, 1), round(v, 1)
r, g, b = map(int, input("Введіть три числа через пробіл (R G B), значення від 0 до 255: ").split())
h, s, v = rgb_to_hsv(r, g, b)
print(f"{h}° {s}% {v}%")