import pygame
from doctorstuff import *

# setting up game 

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Selecting a doctor

scientists = load_characters()
doctor_image = choose_character(screen, clock, scientists)

doctor = pygame.Rect(50, 520, 60, 80)

player_velocity = 0
on_ground = True
running = doctor_image is not None

# Main game loop

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Left and right movement

    move_doctor(doctor, keys)

    # Jumping

    player_velocity, on_ground = jump(
        keys, player_velocity, on_ground
    )

    # Gravity

    player_velocity = apply_gravity(doctor, player_velocity)

    # Staying in bounds

    player_velocity, on_ground = stay_in_bounds(
        doctor, player_velocity, on_ground
    )

    # Drawing background and doctor

    screen.fill((190, 220, 235))
    draw_doctor(screen, doctor, doctor_image)

    pygame.display.update()
    clock.tick(60)

pygame.quit()