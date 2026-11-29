import pygame

STAMPS: dict[str, list[tuple[int, int]]] = {
    "Планер": [
        (1, 0), (2, 1), (0, 2), (1, 2), (2, 2),
    ],
    "Корабль LWSS": [
        (0, 0), (3, 0), (4, 1), (0, 2), (4, 2),
        (1, 3), (2, 3), (3, 3), (4, 3),
    ],
    "Ружьё Госпера": [
        (0, 4), (0, 5), (1, 4), (1, 5),
        (10, 4), (10, 5), (10, 6), (11, 3), (11, 7),
        (12, 2), (12, 8), (13, 2), (13, 8),
        (14, 5), (15, 3), (15, 7),
        (16, 4), (16, 5), (16, 6), (17, 5),
        (20, 2), (20, 3), (20, 4), (21, 2), (21, 3), (21, 4),
        (22, 1), (22, 5),
        (24, 0), (24, 1), (24, 5), (24, 6),
        (34, 2), (34, 3), (35, 2), (35, 3),
    ],
}

def get_brush_offsets(radius: int) -> list[tuple[int, int]]:
    offsets = []

    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            offsets.append((dx, dy))

    return offsets


def apply_stamp(
    grid: list[list[int]],
    gx: int,
    gy: int,
    offsets: list[tuple[int, int]],
    value: int = 1,
) -> None:
    rows = len(grid)
    cols = len(grid[0])

    for dx, dy in offsets:
        nx = (gx + dx) % cols

        ny = (gy + dy) % rows

        grid[ny][nx] = value


def rotate_offsets(offsets: list[tuple[int, int]]) -> list[tuple[int, int]]:
    rotated = []
    for dx, dy in offsets:
        rotated.append((-dy, dx))

    return rotated

def draw_ghost(
    screen: pygame.Surface,
    gx: int,
    gy: int,
    offsets: list[tuple[int, int]],
    cell_size: int,
    cols: int,
    rows: int,
    is_erasing: bool = False,
) -> None:
    ghost_surf = pygame.Surface((cell_size - 1, cell_size - 1), pygame.SRCALPHA)

    if is_erasing == True:
        fill_color = (255, 70, 70, 100)
        border_color = (255, 110, 110)

    elif is_erasing == False:
        fill_color = (80, 255, 140, 90)
        border_color = (140, 255, 180)

    ghost_surf.fill(fill_color)

    for dx, dy in offsets:
        nx = (gx + dx) % cols 
        ny = (gy + dy) % rows

        px = nx * cell_size
        py = ny * cell_size

        screen.blit(ghost_surf, (px, py))

        pygame.draw.rect(screen, border_color, (px, py, cell_size - 1, cell_size - 1), 1)

    anchor_px = (gx % cols) * cell_size

    anchor_py = (gy % rows) * cell_size

    pygame.draw.rect(
        screen,

        (255, 220, 50),

        (anchor_px, anchor_py, cell_size - 1, cell_size - 1),

        2,
    )

def flip_offsets(offsets: list[tuple[int, int]]) -> list[tuple[int, int]]:
    flipped = []
    for dx, dy in offsets:
        flipped.append((-dx, dy))

    return flipped


# if __name__ == "__main__":
#     glider = STAMPS["Планер"]
#     rotated_90 = rotate_offsets(glider)
#     print("Исходный: ", glider)
#     print("Поворот 90: ", rotated_90)

#     temp = glider
#     for _ in range(4):
#         temp = rotate_offsets(temp)

#     assert temp == glider, "Ошибка, фигура не совпала с исходной!"
#     print("[+]")