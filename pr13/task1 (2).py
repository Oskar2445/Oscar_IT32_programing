"""Завдання 1. Калькулятор ремонту."""
import math

from student import print_header

# --- Умовні (не виміряні) розміри кімнати, метри ---
ROOM_LENGTH = 4.4
ROOM_WIDTH = 3.3
ROOM_HEIGHT = 2.6
DOOR_WIDTH, DOOR_HEIGHT = 0.9, 2.0
WINDOW_WIDTH, WINDOW_HEIGHT = 1.5, 1.4
TILE_WIDTH, TILE_HEIGHT = 0.30, 0.30
TILE_PRICE = 42.30      # грн за плитку
# ------------------------------------------------

SPARE = 1.10            # запас плитки 10 %
PAINT_AREA = 10         # м2 на 1 л фарби за один шар
LAYERS = 2
CAN_VOLUME = 2.5        # л


def ceil_count(value):
    """Округлює вгору, відкидаючи похибку float (напр. 110.00000000000001)."""
    return math.ceil(round(value, 9))


def show(label, value):
    print(f"{label:<15}{value}")


def main():
    print_header()
    floor_area = ROOM_LENGTH * ROOM_WIDTH
    wall_area = (2 * (ROOM_LENGTH + ROOM_WIDTH) * ROOM_HEIGHT
                 - DOOR_WIDTH * DOOR_HEIGHT - WINDOW_WIDTH * WINDOW_HEIGHT)
    floor_diag = math.hypot(ROOM_LENGTH, ROOM_WIDTH)
    room_diag = math.dist((0, 0, 0), (ROOM_LENGTH, ROOM_WIDTH, ROOM_HEIGHT))

    show("room:", f"{ROOM_LENGTH} x {ROOM_WIDTH} x {ROOM_HEIGHT} m")
    show("floor area:", f"{floor_area:.2f} m2")
    show("wall area:", f"{wall_area:.2f} m2 (without door and window)")
    show("floor diag:", f"{floor_diag:.2f} m")
    show("room diag:", f"{room_diag:.2f} m")
    print()

    tiles_exact = floor_area / (TILE_WIDTH * TILE_HEIGHT)
    tiles_to_buy = ceil_count(tiles_exact * SPARE)
    paint = wall_area * LAYERS / PAINT_AREA
    cans = ceil_count(paint / CAN_VOLUME)

    show("tiles exact:", f"{tiles_exact:.2f}")
    show("  round:", round(tiles_exact))
    show("  floor:", math.floor(tiles_exact))
    show("  ceil:", math.ceil(tiles_exact))
    show("tiles to buy:", f"{tiles_to_buy} (+10% spare)")
    show("paint:", f"{paint:.2f} l -> {cans} cans of {CAN_VOLUME} l")
    print()

    cost_mul = tiles_to_buy * TILE_PRICE
    cost_sum = 0.0
    for _ in range(tiles_to_buy):
        cost_sum += TILE_PRICE

    show("tiles cost:", f"{cost_mul:.2f} UAH")
    show("sum == mul:", cost_sum == cost_mul)
    show("isclose:", math.isclose(cost_sum, cost_mul))
    show("difference:", abs(cost_sum - cost_mul))


if __name__ == "__main__":
    main()
