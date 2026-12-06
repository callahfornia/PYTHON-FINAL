
import pygame
import level
import doctorstuff
import setup


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Doctors and Monsters")

clock = pygame.time.Clock()

scientists = doctorstuff.load_characters()

selected_doctor = doctorstuff.choose_character(screen, clock, scientists)

monster_images = []

level_number = 1

platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door = level.create_level(level_number)

glass = level.create_glass(level_number)

total_antidotes = len(antidotes)

doctor = pygame.Rect(40, 480, 60, 80)

player_velocity = 0
on_ground = True

game = setup.GameManager(3)

running = True

if selected_doctor is None:

    running = False


while running:

    elapsed_ms = clock.tick(60)

    game.update(elapsed_ms)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_q:

                running = False

            if event.key == pygame.K_1:

                level_number = 1

            elif event.key == pygame.K_2:

                level_number = 2

            elif event.key == pygame.K_3:

                level_number = 3

            elif event.key == pygame.K_r:

                 game.restart_game()


            if event.key in [pygame.K_1, pygame.K_2,
                             pygame.K_3, pygame.K_r]:

                platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door = level.create_level(level_number)

                glass = level.create_glass(level_number)

                total_antidotes = len(antidotes)

                doctor.x = 40
                doctor.y = 480

                player_velocity = 0
                on_ground = True

                game.restart_game()


    if game.state == "playing":

        keys = pygame.key.get_pressed()

        doctorstuff.move_doctor(doctor, keys)

        doctorstuff.wall_collision(doctor, walls)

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

        player_velocity, on_ground = doctorstuff.stay_in_bounds(
            doctor, player_velocity, on_ground
        )


        level.move_monsters(
            monsters, speeds, left_limits, right_limits
        )


        if level.check_collision(doctor, monsters, puddles, glass):

            if game.lose_life():

                print("Oh no! We lost a life.")

                doctor.x = 40
                doctor.y = 480

                player_velocity = 0
                on_ground = True


        if game.state == "playing":

            if level.collect_antidotes(doctor, antidotes):

                print("Yay! We collected an antidote!")

                print("Antidotes left:", len(antidotes))


            if level.check_exit(doctor, exit_door, antidotes):

                if level_number < 3:

                    level_number += 1

                    print("Onto the next room!")

                    platforms, walls, monsters, speeds, left_limits, right_limits, puddles, antidotes, exit_door = level.create_level(level_number)

                    glass = level.create_glass(level_number)

                    total_antidotes = len(antidotes)

                    doctor.x = 40
                    doctor.y = 480

                    player_velocity = 0
                    on_ground = True

                else:

                    game.state = "won"


    level.draw_level(
        screen, platforms, walls, monsters,
        puddles, antidotes, exit_door,
        monster_images, glass,
        level_number, total_antidotes
    )


    doctorstuff.draw_doctor(screen, doctor, selected_doctor)

    game.update_hearts(screen)


    font = pygame.font.Font(None, 22)

    instructions = font.render(
        "1, 2, 3: Test Levels | R: Restart | Q: Quit",
        True, (50, 70, 90)
    )

    screen.blit(instructions, (30, 575))


    if game.state == "game_over":

        game.game_over(screen)

    elif game.state == "won":

        game.you_win(screen)


    pygame.display.update()


pygame.quit()
