import matplotlib.pyplot as plt

# -------- DDA Line Drawing Algorithm --------
def dda_line(x1, y1, x2, y2):
    points_x = []
    points_y = []

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for i in range(int(steps) + 1):
        points_x.append(round(x))
        points_y.append(round(y))
        x += x_inc
        y += y_inc

    return points_x, points_y


# -------- Bresenham Circle Drawing Algorithm --------
def bresenham_circle(xc, yc, r):
    x = 0
    y = r
    d = 3 - 2 * r

    points_x = []
    points_y = []

    def plot_circle_points(xc, yc, x, y):
        pts = [
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x)
        ]
        return pts

    while x <= y:
        pts = plot_circle_points(xc, yc, x, y)
        for pt in pts:
            points_x.append(pt[0])
            points_y.append(pt[1])

        if d < 0:
            d = d + 4 * x + 6
        else:
            d = d + 4 * (x - y) + 10
            y -= 1
        x += 1

    return points_x, points_y


# -------- Draw Rectangle (Car Body) --------
# Coordinates: Top-left (15,15), Bottom-right (90,55)

rect_lines = [
    (15, 15, 90, 15),  # bottom
    (90, 15, 90, 55),  # right
    (90, 55, 15, 55),  # top
    (15, 55, 15, 15)   # left
]

# -------- Plotting --------
plt.figure()

# Draw rectangle using DDA
for (x1, y1, x2, y2) in rect_lines:
    x, y = dda_line(x1, y1, x2, y2)
    plt.plot(x, y, 'b.')

# Draw wheels using Bresenham
# Left wheel
x, y = bresenham_circle(35, 5, 10)
plt.plot(x, y, 'r.')

# Right wheel
x, y = bresenham_circle(75, 5, 10)
plt.plot(x, y, 'r.')

# Formatting
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Car Structure using DDA and Bresenham Algorithms")
plt.grid(True)

plt.show()