"""Original typographic motion graphics for the Whatever07 profile."""
import math

from PIL import Image, ImageDraw
from render_profile import OUT, font, save_loop

INK = '#0b0813'
CREAM = '#fff6df'
LIME = '#d7ff3f'
PINK = '#ff69c7'
VIOLET = '#9d78ff'
CYAN = '#65e7ff'


def label(d, box, text, color, size=16):
    d.rounded_rectangle(box, radius=9, fill=color)
    d.text((box[0] + 14, box[1] + 7), text, font=font(size, bold=True), fill=INK)


def sticker(image, text, color, position, angle, size=23):
    lines = text.split('\n')
    width = max(font(size, bold=True).getlength(line) for line in lines) + 40
    layer = Image.new('RGBA', (int(width), len(lines) * (size + 5) + 30))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle((0, 0, layer.width-1, layer.height-1), radius=4, fill=color,
                        outline=INK, width=3)
    d.multiline_text((20, 13), text, font=font(size, bold=True), fill=INK, spacing=3)
    layer = layer.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    image.paste(layer, position, layer)


def scene(height):
    image = Image.new('RGB', (1200, height), INK)
    d = ImageDraw.Draw(image)
    for x in range(0, 1200, 48):
        d.line((x, 0, x, height), fill='#20162e')
    for y in range(0, height, 48):
        d.line((0, y, 1200, y), fill='#20162e')
    d.rectangle((1, 1, 1198, height-2), outline='#59446f', width=2)
    return image


def hero():
    frames = []
    for frame in range(64):
        p = frame/64*math.tau
        image = scene(600)
        d = ImageDraw.Draw(image)
        label(d, (40, 29, 331, 67), 'THE WHATEVER DEPARTMENT', LIME, 17)
        d.text((865, 39), 'EST. IN MY OWN LANE', font=font(15, mono=True), fill=CREAM)
        # Loud editorial title with small, continuous color offsets rather than flashes.
        title = 'WHATEVER'
        d.text((44 + 3*math.sin(p), 97 + 3*math.cos(p)), title, font=font(140, bold=True), fill=VIOLET)
        d.text((40, 93), title, font=font(140, bold=True), fill=CREAM)
        d.text((972, 94), '07', font=font(140, bold=True), fill=LIME)
        d.line((44, 257, 1156, 257), fill=PINK, width=3)
        d.text((44, 280), 'ASUWATH KUMARESH', font=font(39, bold=True), fill=CREAM)
        d.text((46, 340), 'Software. Security. AI. Mildly excessive ambition.', font=font(23), fill='#cfbddc')
        d.text((46, 395), 'I build things.', font=font(36, bold=True), fill=LIME)
        d.text((46, 443), 'The bugs build character. Allegedly.', font=font(26), fill=CREAM)
        # A bored little terminal mascot with an animated eye roll and floating window.
        bob = int(5 * math.sin(p))
        d.rounded_rectangle((875, 325+bob, 1119, 478+bob), radius=19, fill='#2a1c3e', outline=CYAN, width=4)
        d.line((876, 352+bob, 1118, 352+bob), fill=CYAN, width=2)
        for x, color in [(894, PINK), (911, LIME), (928, VIOLET)]:
            d.ellipse((x, 337+bob, x+6, 343+bob), fill=color)
        for x in (937, 1040):
            d.ellipse((x-19, 374+bob, x+19, 416+bob), fill=CREAM)
            px = x + int(8*math.sin(p))
            py = 391 + bob - int(7*(.5+.5*math.cos(p)))
            d.ellipse((px-7, py-7, px+7, py+7), fill=INK)
            d.line((x-23, 372+bob, x+23, 379+bob), fill=PINK, width=5)
        d.line((973, 443+bob, 1010, 443+bob), fill=LIME, width=4)
        sticker(image, 'IT WORKS.\nDON\'T TOUCH IT.', PINK, (679, 365), 10+2*math.sin(p), 18)
        # Continuous ticker: the text wraps by exactly one measured phrase width.
        band = Image.new('RGB', (1200, 54), LIME)
        bd = ImageDraw.Draw(band)
        phrase = ' BUILD THINGS. QUESTION EVERYTHING. WHATEVER07. / '
        f = font(25, bold=True)
        length = bd.textlength(phrase, font=f)
        offset = frame/64*length
        for i in range(-1, 4):
            bd.text((i*length-offset, 10), phrase, font=f, fill=INK)
        image.paste(band, (0, 529))
        frames.append(image)
    save_loop(frames, 'whatever-maximal')


def terminal():
    frames = []
    quotes = [
        ('mood --current', 'Professionally unbothered. Technically very bothered.'),
        ('git commit -m "final_final_v7"', 'A naming convention. A cry for help. Both.'),
        ('todo --list', 'Build useful things. Stop adding features. Add one more.'),
        ('debug --confidence', 'It worked yesterday. A compelling technical argument.'),
    ]
    for frame in range(80):
        image = scene(247)
        d = ImageDraw.Draw(image)
        d.rectangle((0, 0, 1200, 42), fill=VIOLET)
        for i, c in enumerate((PINK, LIME, CYAN)):
            d.ellipse((20+i*22, 15, 30+i*22, 25), fill=c)
        d.text((108, 11), 'whatever07@brain: ~/organized-chaos', font=font(16, mono=True), fill=INK)
        command, answer = quotes[frame//20]
        d.text((32, 68), '$ ' + command, font=font(25, mono=True), fill=LIME)
        visible = min(len(answer), (frame%20)*5+3)
        d.text((32, 117), answer[:visible], font=font(24), fill=CREAM)
        d.text((32, 194), 'HUMOR MODULE / actual projects below / no bugs were harmed (yet)', font=font(15, mono=True), fill='#ac96bf')
        if frame%10 < 6:
            width = d.textlength(answer[:visible], font=font(24))
            d.rectangle((35+width, 120, 44+width, 144), fill=PINK)
        frames.append(image)
    save_loop(frames, 'sarcasm-terminal')
    frames[18].save(OUT / 'sarcasm-terminal.png')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    hero()
    terminal()
    print('Rendered Whatever07 maximalist banner and sarcasm terminal.')
