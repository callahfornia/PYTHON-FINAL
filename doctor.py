print("Testing file")

import pygame

width = 800
height = 600
speed = 5
gravity = 0.5
jump_strength = -13

doctor = pygame.Rect(50, 500, 40, 60)
vertical_speed = 0
on_ground = True

platforms = [
    pygame.Rect(0, 560, 800, 40),
    pygame.Rect(150, 440, 150, 20),
    pygame.Rect(350, 340, 150, 20),
    pygame.Rect(550, 240, 150, 20)
]

def load_characters():
    scientists = []

    for i in range(1, 4):
        filename = "images/scientist" + str(i) + ".png"
        picture = pygame.image.load(filename).convert_alpha()
        scientists.append(picture)

    return scientists

def choose_character(screen, clock, scientists):

    font = pygame.font.SysFont("Arial", 48)
    small_font = pygame.font.SysFont("Arial", 22)

    names = ["Scientist 1", "Scientist 2", "Scientist 3"]

    choosing = True

    while choosing:

        screen.fill((30, 40, 50))

        title = font.render(
            "LAB ESCAPE", True, (255, 255, 255)
        )
        screen.blit(title, (250, 35))

        story = small_font.render(
            "Your experiments have escaped!",
            True, (255, 255, 255)
        )
        screen.blit(story, (235, 105))

        instructions = small_font.render(
            "Choose your scientist to escape the lab.",
            True, (255, 255, 255)
        )
        screen.blit(instructions, (200, 140))

        for i in range(len(scientists)):

            x = 100 + i * 225

            picture = pygame.transform.scale(
                scientists[i], (150, 225)
            )

            screen.blit(picture, (x, 200))

            label = small_font.render(
                names[i], True, (255, 255, 255)
            )

            screen.blit(label, (x + 20, 440))

            number = small_font.render(
                "Press " + str(i + 1),
                True, (255, 255, 255)
            )

            screen.blit(number, (x + 35, 475))

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return -1

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_1:
                    return 0

                elif event.key == pygame.K_2:
                    return 1

                elif event.key == pygame.K_3:
                    return 2

        clock.tick(60)


def move_left():

    doctor.x = doctor.x - speed

    if doctor.left < 0:
        doctor.left = 0


def move_right():

    doctor.x = doctor.x + speed

    if doctor.right > width:
        doctor.right = width

def jump():

    global vertical_speed, on_ground

    if on_ground:
        vertical_speed = jump_strength
        on_ground = False

def gravity(platforms):

    global vertical_speed, on_ground

    old_bottom = doctor.bottom

    vertical_speed = vertical_speed + gravity
    doctor.y = doctor.y + int(vertical_speed)

    on_ground = False

    for platform in platforms:

        if doctor.right > platform.left and doctor.left < platform.right:

            if vertical_speed >= 0:

                if old_bottom <= platform.top and doctor.bottom >= platform.top:

                    doctor.bottom = platform.top
                    vertical_speed = 0
                    on_ground = True

    if doctor.top < 0:
        doctor.top = 0
        vertical_speed = 0


def draw_doctor(screen, picture):

    screen.blit(picture, (doctor.x, doctor.y))


def respawn():

    global vertical_speed, on_ground

    doctor.x = 50
    doctor.y = 500

    vertical_speed = 0
    on_ground = True


def main():

    pygame.init()

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Lab Escape")

    clock = pygame.time.Clock()

    scientists = load_characters()
    selected = choose_character(screen, clock, scientists)

    running = selected != -1

    if running:

        picture = pygame.transform.scale(
            scientists[selected], (40, 60)
        )

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    jump()

                elif event.key == pygame.K_r:
                    respawn()

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            move_left()

        if keys[pygame.K_RIGHT]:
            move_right()

        gravity(platforms)

        if doctor.top > height:
            respawn()

        screen.fill((220, 230, 235))

        for platform in platforms:
            pygame.draw.rect(screen, (80, 80, 80), platform)

        draw_doctor(screen, picture)

        pygame.display.update()

        clock.tick(60)

    pygame.quit()

main()