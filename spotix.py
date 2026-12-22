import os
import random
import secrets
import string
import subprocess
import sys
import time

GREEN = "\033[92m"
DIM_GREEN = "\033[2;32m"
RESET = "\033[0m"
CREDIT = "created by https://github.com/33sin3"
CREDIT_NOTE = "got this elsewhere or paid for it? hit me up on Discord: 3sin3"

CHARS = string.ascii_uppercase
MAX_CODES = 1000
PAGE_SIZE = 8
MAX_SHOWN = 25
HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "spotix_history.txt")
URL = ("https://www.spotify.com/{country}/premium/?utm_campaign=end-of-offer"
       "&utm_medium=ppt&utm_source=web&code={code}")

FONT = {
    "S": [" ####", "#....", "#....", " ###.", "....#", "....#", "####."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
}


def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"


def build_logo_grid():
    word = "SPOTIX"
    rows = 7
    raw_rows = ["" for _ in range(rows)]
    gap = "..."
    for idx, letter in enumerate(word):
        glyph = FONT[letter]
        for r in range(rows):
            raw_rows[r] += glyph[r]
            if idx != len(word) - 1:
                raw_rows[r] += gap
    cols = len(raw_rows[0])
    grid = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if raw_rows[r][c] == "#":
                grid[r][c] = 2
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 0:
                continue
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2:
                    grid[r][c] = 1
                    break
    return grid, rows, cols


LOGO_GRID, LOGO_ROWS, LOGO_COLS = build_logo_grid()


def render_logo(brightness=1.0):
    lines = []
    for r in range(LOGO_ROWS):
        line = ""
        for c in range(LOGO_COLS):
            cell = LOGO_GRID[r][c]
            if cell == 2:
                g = max(0, min(255, int(255 * brightness)))
                line += f"{rgb(0, g, 0)}██{RESET}"
            elif cell == 1:
                g = max(0, min(255, int(110 * brightness)))
                line += f"{rgb(0, g, 0)}▓▓{RESET}"
            else:
                line += "  "
        lines.append(line)
    return lines


COUNTRY_DATA = """
af:Afghanistan;al:Albania;dz:Algeria;as:American Samoa;ad:Andorra;ao:Angola;ai:Anguilla;aq:Antarctica;
ag:Antigua and Barbuda;ar:Argentina;am:Armenia;aw:Aruba;au:Australia;at:Austria;az:Azerbaijan;bs:Bahamas;
bh:Bahrain;bd:Bangladesh;bb:Barbados;by:Belarus;be:Belgium;bz:Belize;bj:Benin;bm:Bermuda;bt:Bhutan;
bo:Bolivia;bq:Bonaire, Sint Eustatius and Saba;ba:Bosnia and Herzegovina;bw:Botswana;bv:Bouvet Island;
br:Brazil;io:British Indian Ocean Territory;bn:Brunei;bg:Bulgaria;bf:Burkina Faso;bi:Burundi;cv:Cabo Verde;
kh:Cambodia;cm:Cameroon;ca:Canada;ky:Cayman Islands;cf:Central African Republic;td:Chad;cl:Chile;cn:China;
cx:Christmas Island;cc:Cocos (Keeling) Islands;co:Colombia;km:Comoros;cg:Congo;cd:Congo (DRC);
ck:Cook Islands;cr:Costa Rica;ci:Cote d'Ivoire;hr:Croatia;cu:Cuba;cw:Curacao;cy:Cyprus;cz:Czechia;
dk:Denmark;dj:Djibouti;dm:Dominica;do:Dominican Republic;ec:Ecuador;eg:Egypt;sv:El Salvador;
gq:Equatorial Guinea;er:Eritrea;ee:Estonia;sz:Eswatini;et:Ethiopia;fk:Falkland Islands;fo:Faroe Islands;
fj:Fiji;fi:Finland;fr:France;gf:French Guiana;pf:French Polynesia;tf:French Southern Territories;ga:Gabon;
gm:Gambia;ge:Georgia;de:Germany;gh:Ghana;gi:Gibraltar;gr:Greece;gl:Greenland;gd:Grenada;gp:Guadeloupe;
gu:Guam;gt:Guatemala;gg:Guernsey;gn:Guinea;gw:Guinea-Bissau;gy:Guyana;ht:Haiti;
hm:Heard Island and McDonald Islands;va:Holy See (Vatican);hn:Honduras;hk:Hong Kong;hu:Hungary;is:Iceland;
in:India;id:Indonesia;ir:Iran;iq:Iraq;ie:Ireland;im:Isle of Man;il:Israel;it:Italy;jm:Jamaica;jp:Japan;
je:Jersey;jo:Jordan;kz:Kazakhstan;ke:Kenya;ki:Kiribati;kp:North Korea;kr:South Korea;kw:Kuwait;
kg:Kyrgyzstan;la:Laos;lv:Latvia;lb:Lebanon;ls:Lesotho;lr:Liberia;ly:Libya;li:Liechtenstein;lt:Lithuania;
lu:Luxembourg;mo:Macao;mg:Madagascar;mw:Malawi;my:Malaysia;mv:Maldives;ml:Mali;mt:Malta;
mh:Marshall Islands;mq:Martinique;mr:Mauritania;mu:Mauritius;yt:Mayotte;mx:Mexico;fm:Micronesia;
md:Moldova;mc:Monaco;mn:Mongolia;me:Montenegro;ms:Montserrat;ma:Morocco;mz:Mozambique;mm:Myanmar;
na:Namibia;nr:Nauru;np:Nepal;nl:Netherlands;nc:New Caledonia;nz:New Zealand;ni:Nicaragua;ne:Niger;
ng:Nigeria;nu:Niue;nf:Norfolk Island;mk:North Macedonia;mp:Northern Mariana Islands;no:Norway;om:Oman;
pk:Pakistan;pw:Palau;ps:Palestine;pa:Panama;pg:Papua New Guinea;py:Paraguay;pe:Peru;ph:Philippines;
pn:Pitcairn;pl:Poland;pt:Portugal;pr:Puerto Rico;qa:Qatar;re:Reunion;ro:Romania;ru:Russia;rw:Rwanda;
bl:Saint Barthelemy;sh:Saint Helena;kn:Saint Kitts and Nevis;lc:Saint Lucia;mf:Saint Martin;
pm:Saint Pierre and Miquelon;vc:Saint Vincent and the Grenadines;ws:Samoa;sm:San Marino;
st:Sao Tome and Principe;sa:Saudi Arabia;sn:Senegal;rs:Serbia;sc:Seychelles;sl:Sierra Leone;sg:Singapore;
sx:Sint Maarten;sk:Slovakia;si:Slovenia;sb:Solomon Islands;so:Somalia;za:South Africa;
gs:South Georgia and South Sandwich Islands;ss:South Sudan;es:Spain;lk:Sri Lanka;sd:Sudan;sr:Suriname;
sj:Svalbard and Jan Mayen;se:Sweden;ch:Switzerland;sy:Syria;tw:Taiwan;tj:Tajikistan;tz:Tanzania;
th:Thailand;tl:Timor-Leste;tg:Togo;tk:Tokelau;to:Tonga;tt:Trinidad and Tobago;tn:Tunisia;tr:Turkey;
tm:Turkmenistan;tc:Turks and Caicos Islands;tv:Tuvalu;ug:Uganda;ua:Ukraine;ae:United Arab Emirates;
uk:United Kingdom;us:United States;um:US Minor Outlying Islands;uy:Uruguay;uz:Uzbekistan;vu:Vanuatu;
ve:Venezuela;vn:Vietnam;vg:British Virgin Islands;vi:US Virgin Islands;wf:Wallis and Futuna;
eh:Western Sahara;ye:Yemen;zm:Zambia;zw:Zimbabwe;ax:Aland Islands
"""
COUNTRIES = sorted(
    (item.strip().split(":", 1)[::-1] for item in COUNTRY_DATA.replace("\n", "").split(";")),
    key=lambda c: c[0],
)

BOX_WIDTH = 56


def open_in_cmd():
    if os.name != "nt" or "--child" in sys.argv:
        return False
    python = sys.executable.replace("pythonw.exe", "python.exe")
    script = os.path.abspath(__file__)
    subprocess.Popen(f'cmd /c ""{python}" "{script}" --child"',
                     creationflags=subprocess.CREATE_NEW_CONSOLE)
    return True


def clear():
    sys.stdout.write("\033[H\033[J" + GREEN)
    sys.stdout.flush()


def draw(text):
    sys.stdout.write("\033[H" + GREEN + text.replace("\n", "\033[K\n") + "\033[K\033[J")
    sys.stdout.flush()


def hide_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()


def show_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


def type_line(text, color=GREEN, delay=0.012):
    print(color, end="")
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(RESET)


def loading_bar(width=30):
    print()
    for i in range(width + 1):
        pct = int(i / width * 100)
        filled = "█" * i
        empty = "░" * (width - i)
        g = min(255, 80 + i * 6)
        print(f"\r{GREEN}Initializing {rgb(0, g, 0)}[{filled}{empty}]{RESET}"
              f"{GREEN} {pct:3d}%{RESET}", end="", flush=True)
        time.sleep(0.02)
    print()


def animate_logo():
    col_delay = 3
    flicker_chars = "01#%&*+=~<>"
    start_frame = [c * col_delay for c in range(LOGO_COLS)]
    total_frames = max(start_frame) + LOGO_ROWS + 2
    for frame in range(total_frames + 1):
        lines = []
        for r in range(LOGO_ROWS):
            line = ""
            for c in range(LOGO_COLS):
                progress = frame - start_frame[c]
                if progress < 0:
                    line += "  "
                    continue
                rows_done = min(LOGO_ROWS, progress)
                if r < rows_done:
                    cell = LOGO_GRID[r][c]
                    if cell == 2:
                        line += f"{rgb(0, 255, 0)}██{RESET}"
                    elif cell == 1:
                        line += f"{rgb(0, 110, 0)}▓▓{RESET}"
                    else:
                        line += "  "
                elif r == rows_done and rows_done < LOGO_ROWS:
                    ch = random.choice(flicker_chars)
                    line += f"{rgb(210, 255, 210)}{ch}{ch}{RESET}"
                else:
                    line += "  "
            lines.append(line)
        draw("\n\n" + "\n".join(lines))
        time.sleep(0.018)
    for _ in range(2):
        draw("\n\n" + "\n".join(render_logo(1.3)))
        time.sleep(0.07)
        draw("\n\n" + "\n".join(render_logo(1.0)))
        time.sleep(0.09)


def startup():
    clear()
    hide_cursor()
    try:
        animate_logo()
        print("\n")
        type_line(CREDIT, DIM_GREEN)
        type_line(CREDIT_NOTE, DIM_GREEN)
        loading_bar()
        time.sleep(0.35)
    finally:
        show_cursor()


def header_text(title):
    return ("\n" + "\n".join(render_logo(1.0)) + "\n"
            + f"{DIM_GREEN}{CREDIT}{RESET}\n"
            + f"\n--- {title} ---\n\n")


def header(title):
    draw(header_text(title))


def fade_out():
    hide_cursor()
    try:
        for level in range(100, -1, -4):
            draw("\n\n" + "\n".join(render_logo(level / 100)))
            time.sleep(0.04)
    finally:
        show_cursor()
    clear()
    print(RESET, end="")


def box_top():
    return f"{GREEN}┌{'─' * (BOX_WIDTH - 2)}┐{RESET}"


def box_mid():
    return f"{GREEN}├{'─' * (BOX_WIDTH - 2)}┤{RESET}"


def box_bottom():
    return f"{GREEN}└{'─' * (BOX_WIDTH - 2)}┘{RESET}"


def box_line(content=""):
    content = content[:BOX_WIDTH - 4]
    return f"{GREEN}│ {content.ljust(BOX_WIDTH - 4)} │{RESET}"


def filter_countries(query):
    q = query.strip().lower()
    if not q:
        return COUNTRIES
    return [c for c in COUNTRIES if q in c[0].lower() or q == c[1]]


def draw_country_box(query, caret_on=True):
    matches = filter_countries(query)
    caret = "█" if caret_on else " "
    rows = [box_top(), box_line(f"Search: {query}{caret}"), box_mid()]
    page = matches[:PAGE_SIZE]
    if not page:
        rows.append(box_line("No matches found"))
    for i, (name, code) in enumerate(page, 1):
        rows.append(box_line(f"{i:>2}. {name} ({code})"))
    if len(matches) > PAGE_SIZE:
        rows.append(box_line(f"...and {len(matches) - PAGE_SIZE} more - refine search"))
    rows += [box_mid(),
             box_line("Type to search  |  Enter: select number"),
             box_line("Backspace: delete  |  Esc: back"),
             box_bottom()]
    draw(header_text("Select a country") + "\n".join(rows) + "\n")
    return matches


def choose_country_live():
    import msvcrt
    query = ""
    blink = True
    hide_cursor()
    try:
        while True:
            matches = draw_country_box(query, blink)
            key = None
            start = time.time()
            while time.time() - start < 0.5:
                if msvcrt.kbhit():
                    key = msvcrt.getch()
                    break
                time.sleep(0.01)
            if key is None:
                blink = not blink
                continue
            blink = True
            if key == b"\r":
                q = query.strip()
                if q.isdecimal() and 1 <= int(q) <= len(matches):
                    return tuple(matches[int(q) - 1])
                if len(matches) == 1:
                    return tuple(matches[0])
                continue
            if key == b"\x1b":
                return None
            if key == b"\x08":
                query = query[:-1]
                continue
            if key in (b"\x00", b"\xe0"):
                msvcrt.getch()
                continue
            try:
                ch = key.decode("utf-8")
            except UnicodeDecodeError:
                continue
            if ch.isprintable():
                query += ch
    finally:
        show_cursor()


def choose_country_fallback():
    query = ""
    while True:
        matches = draw_country_box(query, True)
        raw = input(f"{GREEN}> {RESET}").strip()
        if raw.lower() == "esc" and query == "":
            return None
        if raw == "":
            continue
        if raw.isdecimal() and 1 <= int(raw) <= len(matches):
            return tuple(matches[int(raw) - 1])
        query = raw


def choose_country():
    if os.name == "nt":
        return choose_country_live()
    return choose_country_fallback()


def load_history():
    try:
        with open(HISTORY_FILE, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def ask_count(country_name):
    message = ""
    while True:
        header(f"Codes for {country_name}")
        print(box_top())
        print(box_line(f"How many codes? (1-{MAX_CODES})"))
        print(box_line("Empty line + Enter: back"))
        print(box_bottom())
        if message:
            print(f"{GREEN}{message}{RESET}")
        raw = input(f"{GREEN}> {RESET}").strip()
        if raw == "":
            return None
        if raw.isdecimal() and 1 <= int(raw) <= MAX_CODES:
            return int(raw)
        message = f"Enter a whole number between 1 and {MAX_CODES}."


def generate():
    choice = choose_country()
    if choice is None:
        return
    name, country = choice
    count = ask_count(name)
    if count is None:
        return
    codes = []
    seen = set()
    while len(codes) < count:
        code = "".join(secrets.choice(CHARS) for _ in range(5))
        if code not in seen:
            seen.add(code)
            codes.append(code)
    links = [URL.format(country=country, code=code) for code in codes]
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write("\n".join(links) + "\n")
    header(f"Generated {count} for {name}")
    for number, link in enumerate(links[:MAX_SHOWN], 1):
        print(f"{number}. {link}")
    if count > MAX_SHOWN:
        print(f"\n...and {count - MAX_SHOWN} more. All saved to history (option 2).")
    input("\nPress Enter to return to the menu...")


def show_history():
    header("Output history")
    links = load_history()
    for number, link in enumerate(links, 1):
        print(f"{number}. {link}")
    if not links:
        print("Nothing generated yet.")
    input("\nPress Enter to return to the menu...")


def main():
    if open_in_cmd():
        return
    os.system("")
    startup()
    while True:
        header("Menu")
        print("1. Generate\n2. Output history\n3. Exit")
        option = input("\nChoose an option: ").strip()
        if option == "1":
            generate()
        elif option == "2":
            show_history()
        elif option == "3":
            fade_out()
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print(RESET)
