
import pygame


def create_level(level_number=1):

    if level_number == 1:

        platforms = [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(100, 450, 150, 20),
            pygame.Rect(300, 350, 180, 20),
            pygame.Rect(500, 250, 170, 20),
            pygame.Rect(650, 150, 130, 20)
        ]

        monsters = [
            pygame.Rect(320, 515, 45, 45),
            pygame.Rect(320, 305, 45, 45),
            pygame.Rect(510, 205, 45, 45)
        ]

        speeds = [2, 2, 2]

        left_limits = [300, 300, 500]
        right_limits = [480, 390, 590]

        puddles = [
            pygame.Rect(180, 545, 80, 15),
            pygame.Rect(550, 545, 80, 15)
        ]

        antidotes = [
            pygame.Rect(160, 420, 20, 30),
            pygame.Rect(440, 320, 20, 30),
            pygame.Rect(640, 220, 20, 30)
        ]

        exit_door = pygame.Rect(710, 80, 50, 70)

    elif level_number == 2:

        platforms = [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(110, 460, 180, 20),
            pygame.Rect(330, 360, 180, 20),
            pygame.Rect(110, 260, 180, 20),
            pygame.Rect(340, 160, 180, 20),
            pygame.Rect(570, 160, 190, 20)
        ]

        monsters = [
            pygame.Rect(320, 515, 45, 45),
            pygame.Rect(650, 515, 45, 45),
            pygame.Rect(120, 415, 45, 45),
            pygame.Rect(340, 315, 45, 45),
            pygame.Rect(350, 115, 45, 45)
        ]

        speeds = [3, 3, 2, 3, 3]

        left_limits = [300, 620, 110, 330, 340]
        right_limits = [470, 760, 190, 410, 420]

        puddles = [
            pygame.Rect(180, 545, 80, 15),
            pygame.Rect(490, 545, 70, 15),
            pygame.Rect(690, 545, 60, 15)
        ]

        antidotes = [
            pygame.Rect(260, 430, 20, 30),
            pygame.Rect(480, 330, 20, 30),
            pygame.Rect(160, 230, 20, 30),
            pygame.Rect(490, 130, 20, 30)
        ]

        exit_door = pygame.Rect(690, 90, 50, 70)

    else:

        platforms = [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(120, 460, 180, 20),
            pygame.Rect(340, 370, 180, 20),
            pygame.Rect(570, 280, 180, 20),
            pygame.Rect(340, 190, 180, 20),
            pygame.Rect(100, 100, 180, 20)
        ]

        monsters = [
            pygame.Rect(320, 515, 45, 45),
            pygame.Rect(650, 515, 45, 45),
            pygame.Rect(130, 415, 45, 45),
            pygame.Rect(350, 325, 45, 45),
            pygame.Rect(580, 235, 45, 45),
            pygame.Rect(350, 145, 45, 45),
            pygame.Rect(110, 55, 45, 45)
        ]

        speeds = [4, 4, 3, 3, 4, 3, 3]

        left_limits = [310, 620, 120, 340, 570, 340, 100]
        right_limits = [420, 760, 200, 420, 650, 420, 180]

        puddles = [
            pygame.Rect(180, 545, 70, 15),
            pygame.Rect(430, 545, 70, 15),
            pygame.Rect(550, 545, 60, 15),
            pygame.Rect(700, 545, 60, 15)
        ]

        antidotes = [
            pygame.Rect(270, 430, 20, 30),
            pygame.Rect(490, 340, 20, 30),
            pygame.Rect(720, 250, 20, 30),
            pygame.Rect(490, 160, 20, 30),
            pygame.Rect(250, 70, 20, 30)
        ]

        exit_door = pygame.Rect(220, 30, 50, 70)

    walls = [
        pygame.Rect(0, 0, 20, 600),
        pygame.Rect(780, 0, 20, 600)
    ]

    return platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door


def load_monsters():

    monster_images = []

    for i in range(1, 7):

        image = pygame.image.load("images/monster" + str(i) + ".png")

        monster_images.append(image)

    return monster_images


def create_glass(level_number):

    if level_number == 1:

        glass = []

    elif level_number == 2:

        glass = [
            pygame.Rect(280, 545, 30, 15),
            pygame.Rect(580, 145, 35, 15)
        ]

    else:

        glass = [
            pygame.Rect(130, 545, 35, 15),
            pygame.Rect(510, 545, 35, 15),
            pygame.Rect(650, 265, 30, 15)
        ]

    return glass

def move_monsters(monsters, speeds, left_limits, right_limits):

    for i in range(len(monsters)):

        monsters[i].x += speeds[i]

        if monsters[i].left <= left_limits[i]:

            monsters[i].left = left_limits[i]
            speeds[i] = -speeds[i]

        elif monsters[i].right >= right_limits[i]:

            monsters[i].right = right_limits[i]
            speeds[i] = -speeds[i]


def check_collision(doctor, monsters, puddles, glass=None):

    for monster in monsters:

        if doctor.colliderect(monster):
            return True

    for puddle in puddles:

        if doctor.colliderect(puddle):
            return True

    if glass is not None:

        for piece in glass:

            if doctor.colliderect(piece):
                return True

    return False


def collect_antidotes(doctor, antidotes):

    for antidote in antidotes:

        if doctor.colliderect(antidote):

            antidotes.remove(antidote)

            return True

    return False


def check_exit(doctor, exit_door, antidotes):

    if doctor.colliderect(exit_door):

        if len(antidotes) == 0:
            return True

    return False


def draw_level(screen, platforms, walls, monsters, puddles,
               antidotes, exit_door, monster_images=None,
               glass=None, level_number=1, total_antidotes=3):

    if level_number == 1:

        background = (220, 235, 240)
        tiles = (200, 220, 225)
        platform_color = (140, 165, 180)
        room = "Emergency Room"

    elif level_number == 2:

        background = (210, 230, 210)
        tiles = (185, 210, 185)
        platform_color = (110, 150, 120)
        room = "Contaminated Lab"

    else:

        background = (170, 155, 195)
        tiles = (145, 130, 175)
        platform_color = (100, 80, 135)
        room = "Outbreak Zone"

    screen.fill(background)

    for x in range(0, 800, 50):

        pygame.draw.line(screen, tiles,
                         (x, 0), (x, 600))

    for y in range(0, 600, 50):

        pygame.draw.line(screen, tiles,
                         (0, y), (800, y))

    for wall in walls:

        pygame.draw.rect(screen, (100, 120, 135), wall)

    for x in range(100, 800, 200):

        pygame.draw.rect(screen, (255, 255, 255),
                         (x, 200, 50, 50))

        pygame.draw.rect(screen, (220, 100, 120),
                         (x + 20, 210, 10, 30))

        pygame.draw.rect(screen, (220, 100, 120),
                         (x + 10, 220, 30, 10))

    for platform in platforms:

        pygame.draw.rect(screen, platform_color, platform)

        pygame.draw.rect(screen, (245, 245, 245),
                         (platform.x, platform.y,
                          platform.width, 5))

    for puddle in puddles:

        pygame.draw.ellipse(screen, (100, 210, 70), puddle)

        pygame.draw.circle(screen, (180, 240, 100),
                           (puddle.x + 15, puddle.y + 5), 4)

        pygame.draw.circle(screen, (180, 240, 100),
                           (puddle.x + 35, puddle.y + 7), 3)

    if glass is not None:

        for piece in glass:

            pygame.draw.polygon(screen, (180, 230, 245), [
                (piece.left, piece.bottom),
                (piece.x + 8, piece.top),
                (piece.x + 15, piece.bottom)
            ])

            pygame.draw.polygon(screen, (130, 190, 215), [
                (piece.x + 12, piece.bottom),
                (piece.x + 22, piece.top),
                (piece.right, piece.bottom)
            ])

    colors = [
        (170, 120, 210),
        (100, 190, 110),
        (230, 130, 170)
    ]

    for i in range(len(monsters)):

        monster = monsters[i]

        if monster_images is not None and len(monster_images) > 0:

            image = monster_images[i % len(monster_images)]

            picture = pygame.transform.scale(
                image, (monster.width, monster.height)
            )

            screen.blit(picture, (monster.x, monster.y))

        else:

            color = colors[i % len(colors)]

            pygame.draw.ellipse(screen, color, monster)

            pygame.draw.circle(screen, (255, 255, 255),
                               (monster.x + 12, monster.y + 15), 6)

            pygame.draw.circle(screen, (255, 255, 255),
                               (monster.x + 30, monster.y + 15), 6)

            pygame.draw.circle(screen, (0, 0, 0),
                               (monster.x + 12, monster.y + 15), 3)

            pygame.draw.circle(screen, (0, 0, 0),
                               (monster.x + 30, monster.y + 15), 3)

            pygame.draw.rect(screen, (80, 20, 40),
                             (monster.x + 10, monster.y + 28, 25, 8))

    for antidote in antidotes:

        pygame.draw.rect(screen, (255, 190, 220), antidote)

        pygame.draw.rect(screen, (190, 100, 150), antidote, 2)

        pygame.draw.rect(screen, (100, 100, 110),
                         (antidote.x + 3, antidote.y, 14, 6))

        pygame.draw.rect(screen, (230, 110, 170),
                         (antidote.x + 3, antidote.y + 15, 14, 12))

        pygame.draw.rect(screen, (255, 255, 255),
                         (antidote.x + 8, antidote.y + 16, 4, 10))

        pygame.draw.rect(screen, (255, 255, 255),
                         (antidote.x + 5, antidote.y + 19, 10, 4))

    font = pygame.font.Font(None, 26)

    if len(antidotes) == 0:

        pygame.draw.rect(screen, (90, 190, 130), exit_door)

        sign = font.render("EXIT", True, (0, 100, 0))

    else:

        pygame.draw.rect(screen, (200, 100, 110), exit_door)

        sign = font.render("LOCKED", True, (150, 0, 0))

    pygame.draw.rect(screen, (190, 220, 230),
                     (exit_door.x + 8, exit_door.y + 8, 34, 20))

    pygame.draw.circle(screen, (255, 220, 100),
                       (exit_door.x + 40, exit_door.y + 40), 4)

    screen.blit(sign, (exit_door.x - 5, exit_door.y - 22))

    collected = total_antidotes - len(antidotes)

    counter = font.render(
        "Antidotes: " + str(collected) + "/" + str(total_antidotes),
        True, (160, 70, 120)
    )

    screen.blit(counter, (600, 25))

    title = font.render(
        "Level " + str(level_number) + ": " + room,
        True, (50, 70, 90)
    )

    screen.blit(title, (260, 10))
