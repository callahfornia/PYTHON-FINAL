import pygame

class GameManager:
    def __init__(self, starting_lives=3):
        self.starting_lives = starting_lives
        self.lives = starting_lives
        self.state = "playing"
        self.invulnerable_ms = 0

        self.large_font = pygame.font.Font(None, 76)
        self.small_font = pygame.font.Font(None, 36)

    def lose_life(self):
        if self.state != "playing" or self.invulnerable_ms > 0:
            return False
        self.lives -= 1
        self.invulnerable_ms = 1200  # Prevent repeated losses from one collision
        if self.lives <= 0:
            self.lives = 0
            self.state = "game_over"
        return True

    def update(self, elapsed_ms):
        if self.invulnerable_ms > 0:
            self.invulnerable_ms = max(0, self.invulnerable_ms - elapsed_ms)

    def update_hearts(self, screen):
        for i in range(self.lives):
           x = 38 + i * 44
           y = 17

           flask_points = [
               (x - 5, y),
               (x + 5, y),
               (x + 5, y + 10),
               (x + 14, y + 29),
               (x + 14, y + 34),
               (x - 14, y + 34),
               (x - 14, y + 29),
               (x - 5, y + 10),
           ]

           pygame.draw.polygon(screen, (215, 240, 245), flask_points)

           liquid_points = [
               (x - 10, y + 25),
               (x + 10, y + 25),
               (x + 12, y + 31),
               (x + 12, y + 32),
               (x - 12, y + 32),
               (x - 12, y + 31),
           ]
           pygame.draw.polygon(screen, (45, 190, 170), liquid_points)

           pygame.draw.polygon(screen, (35, 75, 90), flask_points, width=2)

           pygame.draw.line(screen, (35, 75, 90), (x - 6, y), (x + 6, y), width=3)

           pygame.draw.circle(screen, (255, 255, 255), (x + 5, y + 27), 2)

    def _draw_message(self, screen, heading, message):
        width = screen.get_width()
        height = screen.get_height()

        overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 190))  # Semi-transparent
        screen.blit(overlay, (0, 0))

        title = self.large_font.render(heading, True, (255, 255, 255))
        instruction = self.small_font.render(message, True, (255, 255, 255))

        screen.blit(title, title.get_rect(center=(width // 2, height // 2 - 35)))
        screen.blit(instruction, instruction.get_rect(center=(width // 2, height // 2 + 30)))

    def game_over(self, screen):
        width = screen.get_width()
        height = screen.get_height()

        screen.fill((33, 18, 25))

        title_font = pygame.font.SysFont("arial", 75, bold=True)

        text_font = pygame.font.SysFont("arial", 30)
        small_font = pygame.font.SysFont("arial", 23)

        pygame.draw.rect(screen, (45, 25, 33), (80, 50, width - 160, height - 100),
                         border_radius=20)

        title = title_font.render("GAME OVER", True, (255, 107, 107))
        screen.blit(title, title.get_rect(center=(width // 2, 150)))

        message = text_font.render("You lost all you lives!", True, (255, 255, 255))

        screen.blit(message, message.get_rect(center=(width // 2, 230)))

        description = small_font.render("You ran out of lives before escaping the hospital.", True, (225, 191, 196))

        screen.blit(description, description.get_rect(center=(width // 2, 290)))

        restart = text_font.render("PRESS R TO TRY AGAIN", True, (255, 107, 107))

        screen.blit(restart, restart.get_rect(center=(width // 2, 400)))

        quit_text = small_font.render("Press Q to quit", True, (200, 200, 200))

        screen.blit(quit_text, quit_text.get_rect(center=(width // 2, 460)))

    def restart_game(self):
        self.lives = self.starting_lives
        self.state = "playing"
        self.invulnerable_ms = 0

    def you_win(self, screen):
        width = screen.get_width()
        height = screen.get_height()

        screen.fill((13, 36, 32))

        title_font = pygame.font.SysFont("arial", 75, bold=True)

        text_font = pygame.font.SysFont("arial", 30)
        small_font = pygame.font.SysFont("arial", 23)

        pygame.draw.rect(screen, (21, 53, 41), (80, 50, width - 160, height - 100),
                         border_radius=20)

        title = title_font.render("YOU WIN!", True, (99, 230, 194))
        screen.blit(title, title.get_rect(center=(width // 2, 150)))

        message = text_font.render("You escaped the hospital!", True, (247, 215, 116))

        screen.blit(message, message.get_rect(center=(width // 2, 230)))

        description = small_font.render("Congratulations! You collected all antidotes and escaped.", True,
                                        (225, 255, 255))

        screen.blit(description, description.get_rect(center=(width // 2, 285)))

        restart = text_font.render("PRESS R TO PLAY AGAIN", True, (99, 230, 194))

        screen.blit(restart, restart.get_rect(center=(width // 2, 400)))

        quit_text = small_font.render("Press Q to quit", True, (200, 200, 200))

        screen.blit(quit_text, quit_text.get_rect(center=(width // 2, 460)))

    
def title_screen(screen, clock):

    width = screen.get_width()
    height = screen.get_height()

    title_font = pygame.font.SysFont("arial", 55, bold=True)
    text_font = pygame.font.SysFont("arial", 25)
    small_font = pygame.font.SysFont("arial", 20)

    waiting = True

    while waiting:

        screen.fill((16, 29, 45))

        title = title_font.render(
            "DOCTOR'S ADVENTURE", True, (99, 230, 194)
        )

        screen.blit(title, title.get_rect(
            center=(width // 2, 100)
        ))

        # Instructions box
        pygame.draw.rect(
            screen, (28, 48, 69),
            (width // 2 - 330, 190, 660, 270),
            border_radius=15
        )

        instructions = [
            "HOW TO PLAY",
            "Use the left and right arrow keys to move.",
            "Use the up arrow key to jump.",
            "Avoid monsters and toxic puddles.",
            "Collect all 3 antidotes to unlock the exit.",
            "You have 3 lives. Escape before losing them!"
        ]

        y = 220

        for line in instructions:
            text = text_font.render(
                line, True, (255, 255, 255)
            )

            screen.blit(text, text.get_rect(
                center=(width // 2, y)
            ))

            y += 40

        # Start message
        start = text_font.render(
            "PRESS ENTER TO START", True, (99, 230, 194)
        )

        screen.blit(start, start.get_rect(
            center=(width // 2, height - 90)
        ))

        quit_text = small_font.render(
            "Press Q to quit", True, (200, 200, 200)
        )

        screen.blit(quit_text, quit_text.get_rect(
            center=(width // 2, height - 45)
        ))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return True

                elif event.key == pygame.K_q:
                    return False

        pygame.display.update()
        clock.tick(60)