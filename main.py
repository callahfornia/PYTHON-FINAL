
import pygame
import setup
import level
import doctorstuff


pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doctors vs. Monsters")

clock = pygame.time.Clock()

level_number = 1
final_level = 3

pygame.mixer.music.load("sounds/selection.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

if not setup.title_screen(screen, clock):
    pygame.quit()
    raise SystemExit

scientists = doctorstuff.load_characters()

selected_doctor = doctorstuff.choose_character(screen, clock, scientists)


if selected_doctor is not None:
    pygame.mixer.music.load("sounds/level" + str(level_number) + ".mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
    doctor = pygame.Rect(40, 480, 60, 80)

    (platforms, walls, monsters, speeds,
     left_limits, right_limits, puddles,
     antidotes, exit_door) = level.create_level(level_number)

    glass = level.create_glass(level_number)
    total_antidotes = len(antidotes)

    player_velocity = 0
    on_ground = False
    game = setup.GameManager(3)
    immunity_timer = 0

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
                        was_won = game.state == "won"
                        game.restart_game()

                        if was_won:
                            level_number = 1

                        doctor = pygame.Rect(40, 480, 60, 80)

                        (platforms, walls, monsters, speeds,
                         left_limits, right_limits, puddles,
                         antidotes, exit_door) = level.create_level(level_number)

                        glass = level.create_glass(level_number)
                        total_antidotes = len(antidotes)

                        player_velocity = 0
                        on_ground = False

                        pygame.mixer.music.load("sounds/level" + str(level_number) + ".mp3")
                        pygame.mixer.music.play(-1)

        if game.state == "playing":

            keys = pygame.key.get_pressed()

            doctorstuff.move_doctor(doctor, keys)

            player_velocity, on_ground = doctorstuff.jump(
                keys, player_velocity, on_ground
            )

            previous_bottom = doctor.bottom

            player_velocity = doctorstuff.apply_gravity(
                doctor, player_velocity
            )

            player_velocity, on_ground = doctorstuff.platform_collision(
                doctor, platforms, player_velocity,
                on_ground, previous_bottom
            )

            doctorstuff.wall_collision(doctor, walls)

            level.move_monsters(
                monsters, speeds, left_limits, right_limits
            )

            if immunity_timer <= 0:
                if level.check_collision(doctor, monsters, puddles, glass):
                    game.lose_life()

            level.collect_antidotes(doctor, antidotes)

            if game.state == "playing":
                if level.check_exit(doctor, exit_door, antidotes):

                    if level_number < final_level:

                        level_number += 1
                        immunity_timer = 3000

                        doctor = pygame.Rect(40, 480, 60, 80)

                        (platforms, walls, monsters, speeds,
                         left_limits, right_limits, puddles,
                         antidotes, exit_door) = level.create_level(level_number)

                        glass = level.create_glass(level_number)
                        total_antidotes = len(antidotes)

                        player_velocity = 0
                        on_ground = False

                        pygame.mixer.music.load("sounds/level" + str(level_number) + ".mp3")
                        pygame.mixer.music.play(-1)

                    else:
                        game.state = "won"

        level.draw_level(
            screen, platforms, walls, monsters,
            puddles, antidotes, exit_door,
            glass, level_number, total_antidotes
        )

        doctorstuff.draw_doctor(screen, doctor, selected_doctor,game.invulnerable_ms)

        game.update_hearts(screen)
        if immunity_timer > 0:
            font = pygame.font.Font(None, 26)

            immunity_text = font.render(
                f"Immunity: {immunity_timer // 1000 + 1} seconds",
                True, (0, 130, 80)
            )
            screen.blit(immunity_text, (25, 65))

        if game.state == "game_over":
            game.game_over(screen)

        elif game.state == "won":
            game.you_win(screen)

        pygame.display.update()

        elapsed_ms = clock.tick(60)
        game.update(elapsed_ms)
        if immunity_timer > 0:
            immunity_timer -= elapsed_ms
pygame.quit()
