import pygame

pygame.init()
pygame.font.init()

#windows creation and font specialization 
size = 580, 550
Screen = pygame.display.set_mode(size)
pygame.display.set_caption("CALCULATOR")
font = pygame.font.Font("Pixeltype.ttf", 40)

Clock = pygame.time.Clock()

my_rect = pygame.Rect(0, 0, 480, 100)
my_rect.center = (290, 65)

Num_Grid = [
    ("1", 50, 150), ("2", 150, 150), ("3", 250,
                                      150), ("+", 350, 150), ("Back", 450, 150),
    ("4", 50, 250), ("5", 150, 250), ("6", 250,
                                      250), ("-", 350, 250), ("A/C", 450, 250),
    ("7", 50, 350), ("8", 150, 350), ("9", 250,
                                      350), ("X", 350, 350), ("(", 450, 350),
    (".", 50, 450), ("0", 150, 450), ("=", 250,
                                      450), ("/", 350, 450), (")", 450, 450)
]

#Button Class
class Button:
    def __init__(self, text, x, y, width, height, enabled):
        self.text = text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.enabled = enabled
        self.rect = pygame.Rect((self.x, self.y, self.width, self.height))

    def draw(self):
        mouse_pos = pygame.mouse.get_pos()
        colour = "light gray" if self.rect.collidepoint(mouse_pos) else "Gray"
        button_rect = pygame.rect.Rect(self.rect)
        pygame.draw.rect(Screen, colour, button_rect, 0, 5)
        pygame.draw.rect(Screen, "Black", button_rect, 2, 5)
        button_text = font.render(self.text, True, "Black")
        txt_rect = button_text.get_rect(center=self.rect.center)
        Screen.blit(button_text, txt_rect)

    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.enabled:
                return True
        return False


Buttons = []
for i in Num_Grid:
    Buttons.append(Button(i[0], i[1], i[2], 75, 75, True))

txt = []
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        for num in Buttons:
            if num.click(event):
                txt.append(num.text)

    Screen.fill("White")
    Display = pygame.draw.rect(Screen, "gray", my_rect, 0, 5)
    Display = pygame.draw.rect(Screen, "black", my_rect, 4, 5)
    for n in txt:
        Scrn_txt = font.render(n, True, "Black")
        TXT_rect = Scrn_txt.get_rect(450, 100)
    for pos in Buttons:
        pos.draw()
    Screen.blit(Scrn_txt, TXT_rect)
    pygame.display.flip()
    Clock.tick(60)
pygame.quit()
