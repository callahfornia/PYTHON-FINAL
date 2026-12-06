
import pygame


def create_level():

    platforms = [
        pygame.Rect(0, 560, 800, 40),
        pygame.Rect(100, 450, 150, 20),
        pygame.Rect(300, 350, 150, 20),
        pygame.Rect(500, 250, 150, 20),
        pygame.Rect(650, 150, 130, 20)
    ]

    walls = [
        pygame.Rect(0, 0, 20, 600),
        pygame.Rect(780, 0, 20, 600)
    ]

    monsters = [
        pygame.Rect(300, 525, 35, 35),
        pygame.Rect(330, 315, 35, 35),
        pygame.Rect(530, 215, 35, 35)
    ]

    speeds = [2, 3, 4]

    left_limits = [270, 300, 500]
    right_limits = [480, 450, 650]

    puddles = [
        pygame.Rect(180, 545, 80, 15),
        pygame.Rect(550, 545, 80, 15)
    ]

    antidotes = [
        pygame.Rect(160, 420, 20, 30),
        pygame.Rect(410, 320, 20, 30),
        pygame.Rect(610, 220, 20, 30)
    ]

    exit_door = pygame.Rect(710, 80, 50, 70)

    return platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door


def move_monsters(monsters, speeds, left_limits, right_limits):

    for i in range(len(monsters)):

        monsters[i].x += speeds[i]

        if monsters[i].left <= left_limits[i]:
            monsters[i].left = left_limits[i]
            speeds[i] = -speeds[i]

        elif monsters[i].right >= right_limits[i]:
            monsters[i].right = right_limits[i]
            speeds[i] = -speeds[i]


def check_collision(doctor, monsters, puddles):

    for monster in monsters:

        if doctor.colliderect(monster):
            return True

    for puddle in puddles:

        if doctor.colliderect(puddle):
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


def draw_level(screen, platforms, walls, monsters, puddles, antidotes, exit_door):

    screen.fill((220, 235, 240))

    for x in range(0, 800, 50):

        pygame.draw.line(screen, (200, 220, 225),
                         (x, 0), (x, 600))

    for y in range(0, 600, 50):

        pygame.draw.line(screen, (200, 220, 225),
                         (0, y), (800, y))

    for wall in walls:

        pygame.draw.rect(screen, (100, 120, 135), wall)

    for x in range(100, 800, 200):

        pygame.draw.rect(screen, (255, 255, 255),
                         (x, 180, 50, 50))

        pygame.draw.rect(screen, (220, 100, 120),
                         (x + 20, 190, 10, 30))

        pygame.draw.rect(screen, (220, 100, 120),
                         (x + 10, 200, 30, 10))

    for platform in platforms:

        pygame.draw.rect(screen, (140, 165, 180), platform)

        pygame.draw.rect(screen, (245, 245, 245),
                         (platform.x, platform.y,
                          platform.width, 5))

    for puddle in puddles:

        pygame.draw.ellipse(screen, (100, 210, 70), puddle)

        pygame.draw.circle(screen, (180, 240, 100),
                           (puddle.x + 20, puddle.y + 5), 5)

        pygame.draw.circle(screen, (180, 240, 100),
                           (puddle.x + 50, puddle.y + 7), 4)

    colors = [
        (170, 120, 210),
        (100, 190, 110),
        (230, 130, 170)
    ]

    for i in range(len(monsters)):

        monster = monsters[i]

        pygame.draw.ellipse(screen, colors[i], monster)

        pygame.draw.circle(screen, colors[i],
                           (monster.x + 5, monster.y + 5), 5)

        pygame.draw.circle(screen, colors[i],
                           (monster.x + 30, monster.y + 5), 5)

        pygame.draw.circle(screen, colors[i],
                           (monster.x + 5, monster.y + 30), 5)

        pygame.draw.circle(screen, colors[i],
                           (monster.x + 30, monster.y + 30), 5)

        pygame.draw.circle(screen, (255, 255, 255),
                           (monster.x + 10, monster.y + 12), 6)

        pygame.draw.circle(screen, (255, 255, 255),
                           (monster.x + 25, monster.y + 12), 6)

        pygame.draw.circle(screen, (0, 0, 0),
                           (monster.x + 11, monster.y + 13), 3)

        pygame.draw.circle(screen, (0, 0, 0),
                           (monster.x + 24, monster.y + 13), 3)

        pygame.draw.line(screen, (0, 0, 0),
                         (monster.x + 12, monster.y + 25),
                         (monster.x + 23, monster.y + 25), 2)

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

    collected = 3 - len(antidotes)

    counter = font.render("Antidotes: " + str(collected) + "/3",
                          True, (160, 70, 120))

    screen.blit(counter, (600, 25))

    title = font.render("Doctors and Monsters",
                        True, (50, 70, 90))

    screen.blit(title, (290, 25))
