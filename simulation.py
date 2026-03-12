import pygame
import sys
import cv2

# ── Colors ──────────────────────────────────────────
WHITE      = (255, 255, 255)
BLACK      = (20,  20,  20)
DARK_GREY  = (50,  50,  50)
ROAD_GREY  = (90,  90,  90)
PAVEMENT   = (200, 200, 195)
RED        = (220, 50,  50)
GREEN      = (50,  205, 50)
YELLOW     = (255, 200, 0)
BLUE       = (30,  100, 220)
ORANGE     = (255, 140, 0)
LIGHT_BLUE = (173, 216, 230)
BG_COLOR   = (240, 240, 235)

# ── Window & Layout ──────────────────────────────────
WIN_W, WIN_H = 1100, 620
ROAD_W = 120   # width of road strip

# Road positions
VERT_X  = 300  # x start of vertical road (Lane A)
HORIZ_Y = 230  # y start of horizontal road (Lane B)


def draw_road(screen):
    """Draw the 2-lane intersection"""
    # Background
    screen.fill(BG_COLOR)

    # Vertical road - Lane A (North ↕ South)
    pygame.draw.rect(screen, ROAD_GREY, (VERT_X, 0, ROAD_W, WIN_H))

    # Horizontal road - Lane B (East ↔ West)
    pygame.draw.rect(screen, ROAD_GREY, (0, HORIZ_Y, WIN_W // 2 + 50, ROAD_W))

    # Intersection box
    pygame.draw.rect(screen, ROAD_GREY, (VERT_X, HORIZ_Y, ROAD_W, ROAD_W))

    # Centre dashed lines - vertical
    for y in range(0, WIN_H, 30):
        if (y // 30) % 2 == 0:
            pygame.draw.rect(screen, YELLOW, (VERT_X + ROAD_W // 2 - 3, y, 6, 18))

    # Centre dashed lines - horizontal
    for x in range(0, WIN_W // 2 + 50, 30):
        if (x // 30) % 2 == 0:
            pygame.draw.rect(screen, YELLOW, (x, HORIZ_Y + ROAD_W // 2 - 3, 18, 6))

    # Direction labels on road
    font_small = pygame.font.SysFont('Arial', 14, bold=True)
    screen.blit(font_small.render('NORTH', True, WHITE), (VERT_X + 30, 15))
    screen.blit(font_small.render('SOUTH', True, WHITE), (VERT_X + 30, WIN_H - 25))
    screen.blit(font_small.render('WEST', True, WHITE), (10, HORIZ_Y + 50))
    screen.blit(font_small.render('EAST', True, WHITE), (WIN_W // 2, HORIZ_Y + 50))


def draw_traffic_light(screen, x, y, green_on):
    """Draw a traffic light box with red + green bulbs"""
    # Housing
    pygame.draw.rect(screen, DARK_GREY, (x, y, 50, 110), border_radius=8)

    # Red bulb
    red_color = RED if not green_on else (80, 20, 20)
    pygame.draw.circle(screen, red_color, (x + 25, y + 30), 18)

    # Green bulb
    green_color = GREEN if green_on else (10, 60, 10)
    pygame.draw.circle(screen, green_color, (x + 25, y + 80), 18)

    # Glow effect when active
    if green_on:
        glow = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.circle(glow, (50, 205, 50, 60), (30, 30), 28)
        screen.blit(glow, (x - 5, y + 52))
    else:
        glow = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.circle(glow, (220, 50, 50, 60), (30, 30), 28)
        screen.blit(glow, (x - 5, y + 2))


def draw_info_panel(screen, fonts, green_lane, a_count, b_count, reason, timer, emergency, cycle, green_duration):
    """Draw the right-side info panel"""
    panel_x = WIN_W // 2 + 80
    font_title, font_big, font_med, font_small = fonts

    # Panel background
    pygame.draw.rect(screen, WHITE, (panel_x - 15, 10, 460, 600), border_radius=12)
    pygame.draw.rect(screen, BLUE, (panel_x - 15, 10, 460, 60), border_radius=12)

    # Title
    title = font_title.render("🚦 Smart Traffic Signal", True, WHITE)
    screen.blit(title, (panel_x, 25))

    y = 90

    # Emergency alert
    if emergency:
        pygame.draw.rect(screen, ORANGE, (panel_x - 10, y, 445, 40), border_radius=8)
        alert = font_med.render("🚨  EMERGENCY VEHICLE DETECTED!", True, WHITE)
        screen.blit(alert, (panel_x, y + 8))
        y += 55

    # Green Lane
    label = font_big.render(f"GREEN LANE:  Lane {green_lane}", True, GREEN)
    screen.blit(label, (panel_x, y))
    y += 45

    # Timer bar
    font_small2 = pygame.font.SysFont('Arial', 18)
    screen.blit(font_small2.render(f"Time remaining: {timer}s", True, DARK_GREY), (panel_x, y))
    y += 25
    bar_w = 420
    filled = int(bar_w * timer / green_duration)
    pygame.draw.rect(screen, (220, 220, 220), (panel_x - 10, y, bar_w, 14), border_radius=6)
    bar_color = GREEN if timer > 5 else ORANGE if timer > 2 else RED
    pygame.draw.rect(screen, bar_color, (panel_x - 10, y, filled, 14), border_radius=6)
    y += 30

    # Divider
    pygame.draw.line(screen, (200, 200, 200), (panel_x - 10, y), (panel_x + 435, y), 1)
    y += 15

    # Lane A stats
    a_color = GREEN if green_lane == 'A' else RED
    pygame.draw.rect(screen, (240, 255, 240) if green_lane == 'A' else (255, 240, 240),
                     (panel_x - 10, y, 210, 80), border_radius=8)
    pygame.draw.rect(screen, a_color, (panel_x - 10, y, 210, 80), 2, border_radius=8)
    screen.blit(font_med.render("Lane A  (N↕S)", True, DARK_GREY), (panel_x, y + 8))
    screen.blit(font_big.render(f"{a_count} vehicles", True, a_color), (panel_x, y + 35))
    sig_a = font_small2.render("● GREEN" if green_lane == 'A' else "● RED", True, a_color)
    screen.blit(sig_a, (panel_x, y + 58))

    # Lane B stats
    b_color = GREEN if green_lane == 'B' else RED
    bx = panel_x + 225
    pygame.draw.rect(screen, (240, 255, 240) if green_lane == 'B' else (255, 240, 240),
                     (bx - 10, y, 210, 80), border_radius=8)
    pygame.draw.rect(screen, b_color, (bx - 10, y, 210, 80), 2, border_radius=8)
    screen.blit(font_med.render("Lane B  (E↔W)", True, DARK_GREY), (bx, y + 8))
    screen.blit(font_big.render(f"{b_count} vehicles", True, b_color), (bx, y + 35))
    sig_b = font_small2.render("● GREEN" if green_lane == 'B' else "● RED", True, b_color)
    screen.blit(sig_b, (bx, y + 58))
    y += 100

    # Reason
    pygame.draw.line(screen, (200, 200, 200), (panel_x - 10, y), (panel_x + 435, y), 1)
    y += 12
    screen.blit(font_small2.render("Decision Reason:", True, DARK_GREY), (panel_x, y))
    y += 22
    screen.blit(font_small2.render(reason[:55], True, BLUE), (panel_x, y))
    y += 30

    # Cycle count
    screen.blit(font_small2.render(f"Signal cycles completed: {cycle}", True, DARK_GREY), (panel_x, y))
    y += 30

    # DB note
    screen.blit(font_small2.render("📄 Logging to: traffic_log.db", True, (100, 100, 100)), (panel_x, y))


def run_simulation(controller, log_decision_func, lane_videos, use_demo_mode=False, emergency_demo_lane=None):
    """
    Main simulation loop.
    use_demo_mode=True → use random vehicle counts (no real video needed)
    emergency_demo_lane='A' or 'B' → force emergency on that lane for demo
    """
    import random

    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("Smart Traffic Signal System — 2 Lane Intersection")

    # Fonts
    font_title = pygame.font.SysFont('Arial', 22, bold=True)
    font_big   = pygame.font.SysFont('Arial', 26, bold=True)
    font_med   = pygame.font.SysFont('Arial', 20)
    font_small = pygame.font.SysFont('Arial', 16)
    fonts = (font_title, font_big, font_med, font_small)

    clock = pygame.time.Clock()
    GREEN_DURATION = 10   # seconds each lane stays green (minimum hold)
    timer = GREEN_DURATION
    cycle_count = 0
    last_emergency_lane = None

    print("\n🚦 Simulation started! Close the window to stop.\n")

    while True:
        # ── Event handling ──
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:   # Press E to toggle emergency demo
                    emergency_demo_lane = 'A' if emergency_demo_lane is None else None
                    print(f"Emergency demo: {'ON (Lane A)' if emergency_demo_lane else 'OFF'}")

        # Timer countdown (1 tick per second)
        clock.tick(1)
        timer -= 1
        if timer < 0:
            timer = 0

        # ── Get vehicle counts ──
        if use_demo_mode:
            # Demo mode: random counts so you can test without real videos
            a_count = random.randint(0, 20)
            b_count = random.randint(0, 20)
            a_emergency = (emergency_demo_lane == 'A')
            b_emergency = (emergency_demo_lane == 'B')
        else:
            from detector import count_vehicles
            from emergency import detect_emergency
            a_count = count_vehicles(lane_videos['A'])
            b_count = count_vehicles(lane_videos['B'])
            a_emergency = detect_emergency(lane_videos['A'])
            b_emergency = detect_emergency(lane_videos['B'])

        # ── Update greedy controller ──
        controller.update_lane('A', a_count, a_emergency)
        controller.update_lane('B', b_count, b_emergency)

        # Decision: switch on emergency; otherwise alternate every GREEN_DURATION
        emergency_lane = controller.emergency_lane()
        emergency_present = emergency_lane is not None

        # Reset timer only when a new emergency appears or changes lanes
        if emergency_present and emergency_lane != last_emergency_lane:
            timer = GREEN_DURATION
        if emergency_lane and emergency_lane != controller.current_green:
            green_lane = emergency_lane
            controller.current_green = green_lane
            reason = f"EMERGENCY VEHICLE in Lane {green_lane}!"
            cycle_count += 1
        elif emergency_present:
            green_lane = controller.current_green
            reason = f"Holding Lane {green_lane} (emergency)"
        else:
            if timer <= 0:
                green_lane = 'B' if controller.current_green == 'A' else 'A'
                controller.current_green = green_lane
                reason = f"Timed switch to Lane {green_lane}"
                timer = GREEN_DURATION
                cycle_count += 1
            else:
                green_lane = controller.current_green
                reason = f"Holding Lane {green_lane} (no emergency)"
        last_emergency_lane = emergency_lane


        # ── Log to database ──
        emergency = a_emergency or b_emergency
        log_decision_func(green_lane, a_count, b_count, reason, emergency)

        # ── Print to terminal ──
        print(f"[Cycle {cycle_count+1}] Green → Lane {green_lane} | A:{a_count} B:{b_count} | {reason}")

        # ── Draw everything ──
        draw_road(screen)

        # Traffic light for Lane A (above intersection, on vertical road)
        draw_traffic_light(screen, VERT_X + 35, HORIZ_Y - 130, green_on=(green_lane == 'A'))

        # Traffic light for Lane B (left of intersection, on horizontal road)
        draw_traffic_light(screen, VERT_X - 80, HORIZ_Y + 10, green_on=(green_lane == 'B'))

        # Info panel
        draw_info_panel(screen, fonts, green_lane, a_count, b_count, reason, timer, emergency, cycle_count, GREEN_DURATION)

        pygame.display.flip()
