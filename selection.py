class SelectNumber:
    def __init__(self, pygame, font):
        self.pygame = pygame
        self.btn_w = 80
        self.btn_h = 80
        self.my_font = font
        self.selected_number = 0

        self.color_selected = (0, 0, 0)
        self.color_normal = (200, 200, 200)

        # Create 9 buttons laid out in a grid-like format
        self.btn_positions = [
            (950 + (i % 2) * 100, 50 + (i // 2) * 100) for i in range(9)
        ]

    def draw(self, pygame, surface):
        for index, pos in enumerate(self.btn_positions):
            pygame.draw.rect(
                surface,
                self.color_selected if self.selected_number - 1 == index else self.color_normal,
                [pos[0], pos[1], self.btn_w, self.btn_h],
                width=3,
                border_radius=10
            )

            if self.button_hover(pos):
                pygame.draw.rect(
                    surface,
                    self.color_selected,
                    [pos[0], pos[1], self.btn_w, self.btn_h],
                    width=3,
                    border_radius=10
                )

            text_surface = self.my_font.render(str(index + 1), False,
                                               self.color_selected if self.selected_number - 1 == index else self.color_normal)
            surface.blit(text_surface, (pos[0] + self.btn_w // 3, pos[1] + self.btn_h // 4))

    def button_clicked(self, mouse_x: int, mouse_y: int) -> None:
        for index, pos in enumerate(self.btn_positions):
            if self.on_button(mouse_x, mouse_y, pos):
                self.selected_number = index + 1
                return self.selected_number
        return 0

    def button_hover(self, pos: tuple) -> bool:
        mouse_pos = self.pygame.mouse.get_pos()
        return self.on_button(mouse_pos[0], mouse_pos[1], pos)

    def on_button(self, mouse_x: int, mouse_y: int, pos: tuple) -> bool:
        return pos[0] <= mouse_x <= pos[0] + self.btn_w and pos[1] <= mouse_y <= pos[1] + self.btn_h
