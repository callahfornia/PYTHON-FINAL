
import pygame
from level import create_level, move_monsters, check_collision, collect_antidotes, check_exit, draw_level

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Doctors and Monsters")

clock = pygame.time.Clock()

platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door = create_level()

doctor = pygame.Rect(50, 520, 30, 40)

running = True
won = False

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_q:
                running = False

            if event.key == pygame.K_r:

                platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door = create_level()

                doctor.x = 50
                doctor.y = 520

                won = False

    if won == False:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            doctor.x -= 4

        if keys[pygame.K_RIGHT]:
            doctor.x += 4

        if keys[pygame.K_UP]:
            doctor.y -= 4

        if keys[pygame.K_DOWN]:
            doctor.y += 4

        if doctor.left < 20:
            doctor.left = 20

        if doctor.right > 780:
            doctor.right = 780

        if doctor.top < 60:
            doctor.top = 60

        if doctor.bottom > 560:
            doctor.bottom = 560

        move_monsters(monsters, speeds, left_limits, right_limits)

        if check_collision(doctor, monsters, puddles):

            print("Oh no! The doctor got hurt.")

            doctor.x = 50
            doctor.y = 520

        if collect_antidotes(doctor, antidotes):

            print("You collected an antidote!")

            print("Antidotes left:", len(antidotes))

            if len(antidotes) == 0:
                print("The exit is unlocked!")

        if check_exit(doctor, exit_door, antidotes):

            print("Yay! You escaped the hospital!")

            won = True

    draw_level(screen, platforms, walls, monsters, puddles, antidotes, exit_door)

    pygame.draw.rect(screen, (255, 255, 255), doctor)

    pygame.draw.circle(screen, (230, 190, 160),
                       (doctor.x + 15, doctor.y + 8), 9)

    pygame.draw.rect(screen, (220, 80, 100),
                     (doctor.x + 12, doctor.y + 20, 6, 15))

    pygame.draw.rect(screen, (220, 80, 100),
                     (doctor.x + 7, doctor.y + 25, 16, 5))

    if won == True:

        font = pygame.font.Font(None, 60)

        message = font.render("You escaped!", True, (160, 70, 120))

        pygame.draw.rect(screen, (255, 230, 240),
                         (150, 200, 500, 180))

        screen.blit(message, (260, 240))

        font = pygame.font.Font(None, 30)

        message = font.render("Press R to restart or Q to quit",
                              True, (80, 80, 100))

        screen.blit(message, (235, 310))

    pygame.display.flip()

pygame.quit()
