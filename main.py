
import pygame
import setup
import level
import doctorstuff


pygame.init()

def play_music(level):

    pygame.mixer.music.load("sounds/level" + str(level) + ".mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

WIDTH = 965
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doctor's Adventure")

clock = pygame.time.Clock()

level_number = 1

pygame.mixer.music.load("sounds/level" + str(level_number) + ".mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

if not setup.title_screen(screen, clock):
    pygame.quit()
    raise SystemExit

scientists = doctorstuff.load_characters()

selected_doctor = doctorstuff.choose_character(screen, clock, scientists)

if selected_doctor is not None:
    level_number = 1
    play_music(level_number)

    doctor = pygame.Rect(40, 480, 60, 80)

    (platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door) = level.create_level()

    player_velocity = 0
    on_ground = False
    game = setup.GameManager(3)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if game.state != "playing":

                    if event.key == pygame.K_q:
                        running = False

                    elif event.key == pygame.K_r:
                        game.restart_game()

                        level_number = 1
                        play_music(level_number)

                        doctor = pygame.Rect(40, 480, 60, 80)

                        (platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door) = level.create_level()

                        player_velocity = 0
                        on_ground = False

        if game.state == "playing":

            keys = pygame.key.get_pressed()

            doctorstuff.move_doctor(doctor, keys)

            player_velocity, on_ground = doctorstuff.jump(keys, player_velocity, on_ground)

            previous_bottom = doctor.bottom

            player_velocity = doctorstuff.apply_gravity(doctor, player_velocity)

            player_velocity, on_ground = doctorstuff.platform_collision(doctor, platforms, player_velocity, on_ground, previous_bottom)

            doctorstuff.wall_collision(doctor, walls)

            level.move_monsters(monsters, speeds, left_limits, right_limits)

            if level.check_collision(doctor, monsters, puddles):
                game.lose_life()

            level.collect_antidotes(doctor, antidotes)

            if game.state == "playing":
                if level.check_exit(doctor, exit_door, antidotes):
                    game.state = "won"

        level.draw_level(screen, platforms, walls, monsters, puddles, antidotes, exit_door)

        doctorstuff.draw_doctor(screen, doctor, selected_doctor)
        game.update_hearts(screen)

        if game.state == "game_over":
            game.game_over(screen)

        elif game.state == "won":
            game.you_win(screen)

        pygame.display.update()

        elapsed_ms = clock.tick(60)
        game.update(elapsed_ms)

pygame.quit()
