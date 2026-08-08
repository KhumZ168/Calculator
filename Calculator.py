import pygame

pygame.init()
pygame.font.init()

#application clock(fps)
Clock = pygame.time.Clock()

#windows creation and font specialization 
size = 580, 550
Screen = pygame.display.set_mode(size)
pygame.display.set_caption("CALCULATOR")
font = pygame.font.Font("Pixeltype.ttf", 40)

#Calc Screen Rectangle 
Display_rect = pygame.Rect(0, 0, 480, 100)
Display_rect.center = (290, 65)

#creating key grid
Key_Grid = [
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

#draw function to draw buttons
    def draw(self):
        mouse_pos = pygame.mouse.get_pos()
        colour = "light gray" if self.rect.collidepoint(mouse_pos) else "Gray"
        button_rect = pygame.rect.Rect(self.rect)
        pygame.draw.rect(Screen, colour, button_rect, 0, 5)
        pygame.draw.rect(Screen, "Black", button_rect, 2, 5)
        button_text = font.render(self.text, True, "Black")
        txt_rect = button_text.get_rect(center=self.rect.center)
        Screen.blit(button_text, txt_rect)

#function to establish a click action 
    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.enabled:
                return True
        return False

#List of Buttons to be created 
Buttons = []
for a in Key_Grid:
    Buttons.append(Button(a[0], a[1], a[2], 75, 75, True))

#text to be shown on calc screen
Calc_txt = []

#system running the calculator 
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

#what happens if a key is clicked 
        for key in Buttons:
            if key.click(event):
                Calc_txt.append(key.text)

#Colour of window
    Screen.fill("White")

#creation of calc screen 
    Display = pygame.draw.rect(Screen, "gray", Display_rect, 0, 5)
    Display = pygame.draw.rect(Screen, "black", Display_rect, 4, 5)
    for n in txt:
        Calc_Scrn_txt = font.render(n, True, "Black")
        Display_txt_rect = Calc_Scrn_txt.get_rect(top_left=450, 100)

#drawing Buttons and display on window
    for symbol in Buttons:
        symbol.draw()
    Screen.blit(Calc_Scrn_txt, Display_txt_rect)

    pygame.display.flip()
    Clock.tick(60)
pygame.quit()
