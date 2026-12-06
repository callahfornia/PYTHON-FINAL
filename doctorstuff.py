import pygame

speed = 5 
GRAVITY = 0.5
JUMP = -14

def load_characters():
    scientists = []

    for i in range (1,4):
        image = pygame.image.load("images/scientist" + str(i) + ".png")
        scientists.append(image)

    return scientists 

def choose_character(screen, clock, scientists):
    
    font = pygame.font.SysFont(None, 36)
    title_font = pygame.font.SysFont(None, 48)
    
    while True: 
        screen.fill((190, 220, 235))
        
        title = title_font.render("CHOOSE YOUR DOCTOR", True, (0, 0, 0))
        screen.blit(title, (400 - title.get_width() // 2, 100))
        
        for i in range(3):
            picture = pygame.transform.smoothscale(scientists[i], (120, 160))
            screen.blit(picture, (140 + i * 200, 200))

            number = font.render(str(i + 1), True, (0, 0, 0))
            screen.blit(number, (190 + i * 200, 380))

        instructions = font.render("Press 1, 2, or 3 to select", True, (0, 0, 0))
        screen.blit(instructions, (400 - instructions.get_width() / 2, 460))    

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return None 
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_1:
                    return scientists[0]
                elif event.key == pygame.K_2:
                    return scientists[1]
                elif event.key == pygame.K_3:
                    return scientists[2]
        pygame.display.update()
        clock.tick(60)

def move_doctor(doctor, keys):

    if keys[pygame.K_LEFT]:
        doctor.x -= speed 

    if keys[pygame.K_RIGHT]:
        doctor.x += speed

def jump(keys, player_velocity, on_ground):

    if keys[pygame.K_UP] and on_ground:
        player_velocity = JUMP 
        on_ground = False 

    return player_velocity, on_ground

def apply_gravity(doctor, player_velocity):

    player_velocity += GRAVITY 
    doctor.y += player_velocity 

    return player_velocity 

def stay_in_bounds(doctor, player_velocity, on_ground):

    if doctor.left < 0:
        doctor.left = 0 

    if doctor.right > 800:
        doctor.right = 800

    if doctor.top < 0: 
        doctor.top = 0 
        player_velocity = 0 

    if doctor.bottom >= 600:
        doctor.bottom = 600
        player_velocity = 0 
        on_ground = True 

    return player_velocity, on_ground 

def platform_collision(doctor, platforms, player_velocity, on_ground, previous_bottom):

    on_ground = False

    for platform in platforms:

        if doctor.colliderect(platform):

            if player_velocity >= 0 and previous_bottom <= platform.top:

                doctor.bottom = platform.top
                player_velocity = 0
                on_ground = True

    return player_velocity, on_ground

def wall_collision(doctor, walls):

    for wall in walls:

        if doctor.colliderect(wall):

            if wall.x == 0:
                doctor.left = wall.right

            else:
                doctor.right = wall.left

def draw_doctor(screen, doctor, doctor_image, invulnerable_ms=0):

    if invulnerable_ms > 0:
        if invulnerable_ms // 150 % 2 == 0:
            return

    picture = pygame.transform.scale(doctor_image, (60, 80))
    screen.blit(picture, (doctor.x, doctor.y))

