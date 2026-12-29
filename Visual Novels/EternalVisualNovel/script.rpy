# Disable rollback / scroll wheel
define config.rollback_enabled = False

# ========== ROOM CONNECTIONS ==========
define destinations = {
    "MAP":                       ["CRACKDEN BRIDGE"],

    "CRACKDEN BRIDGE":           ["UNDER-BRIDGE", "SECURITY STREET", "HALLWAY", "BAR DINNER"],
    "BAR DINNER":                ["CRACKDEN BRIDGE", "BAR BAR", "BAR BATHROOM"],
    "BAR BAR":                   ["BAR DINNER", "STORAGE RUOM"],
    "BAR BATHROOM":              ["BAR DINNER"],
    "STORAGE RUOM":              ["BAR BAR"],
    "SECURITY STREET":           ["CRACKDEN BRIDGE", "PLAYGROUND", "PRIZE GROUND"],
    "PLAYGROUND":                ["SECURITY STREET"],
    "PRIZE GROUND":              ["SECURITY STREET"],
    "HALLWAY":                   ["CRACKDEN BRIDGE", "HALLWAY2", "HALLWAY3", "RANDOM ROOM2"],
    "HALLWAY2":                  ["HALLWAY", "RANDOM ROOM1", "PHOTO NEGATIVE ORANGE ROOM"],
    "HALLWAY3":                  ["HALLWAY", "SECURITY OFFICE", "ARCADE MECHANIC"],
    "RANDOM ROOM1":              ["HALLWAY2"],
    "RANDOM ROOM2":              ["HALLWAY"],
    "PHOTO NEGATIVE ORANGE ROOM":["HALLWAY2"],
    "SECURITY OFFICE":           ["HALLWAY3"],
    "ARCADE MECHANIC":           ["HALLWAY3"],
    "UNDER-BRIDGE":              ["CRACKDEN BRIDGE"],

    "OMNIVOID":                  []
}

# ============================================================
# ADDITIONS FROM THE SUPPLIED IMPLEMENTATION PLAN
# The original map connections, room images, hotspots and Omnivoid
# implementation below remain the original script's code.
# ============================================================

define room_menu_options = {
    "RANDOM ROOM1": [
        ("call_french", "Call The French"),
        ("call_penguins", "Call The Penquins"),
        ("immortal_snail", "The Immortal Snail")
    ],
    "RANDOM ROOM2": [
        ("call_penguins", "Call The Penquins"),
        ("immortal_snail", "The Immortal Snail"),
        ("call_box_god", "Call Box-God")
    ],
    "STORAGE RUOM": [
        ("storage_shoot_furry", "Kill the furry"),
        ("storage_white_room", "\"Kill\" the furry"),
        ("storage_suicide", "Kill yourself"),
        ("storage_mother", "Have sex with the furry's mother"),
        ("storage_father", "Have sex with the furry's father"),
        ("storage_dropkick", "Drop kick the furry"),
        ("storage_matt", "Matt")
    ],
    "PRIZE GROUND": [
        ("prize_shop", "Open the box shop"),
        ("prize_toddler", "Drop kick a toddler"),
        ("prize_ground", "Investigate the ground."),
        ("prize_music", "Change (Global) Background Music")
    ],
    "PLAYGROUND": [
        ("crack_joke", "Do Crack"),
        ("crack_joke", "Fuck Crack"),
        ("crack_joke", "Live Crack"),
        ("steal_crack", "Steal Crack"),
        ("crack_joke", "Live Laugh Love Crack")
    ],
    "SECURITY STREET": [
        ("mock_cops", "Mock The Cops"),
        ("bribe_cops", "Bribe The Cops"),
        ("kill_cops", "Kill the cops"),
        ("call_backup", "Call Backup"),
        ("cop_shop", "Cop Shop")
    ],
    "SECURITY OFFICE": [
        ("security_cameras", "look at cameras"),
        ("security_wallet", "steal phone guy's wallet"),
        ("security_jay", "summon a dominatrix")
    ],
    "HALLWAY3": [
        ("enter_safe_room", "Enter Safe Room"),
        ("security_auto_knock", "Auto knock (15 seconds)")
    ],
    "CRACKDEN BRIDGE": [
        ("bridge_smoke", "Smoke"),
        ("bridge_monica", "Call Monica")
    ],
    "BAR DINNER": [("bar_job", "Do your job.")],
    "BAR BAR": [("work_bar", "Work The Bar")],
    "PHOTO NEGATIVE ORANGE ROOM": [
        ("pnc_crack", "Do Crack"),
        ("talk_jack", "Talk to Jack"),
        ("talk_pnc", "Talk To PNC")
    ],
    "ARCADE MECHANIC": [("arcade_rest", "Rest")]
}

define PC_RANDOM_CHANCE = 100
define OMNISCIENCE_RANDOM_CHANCE = 100
define THINKING_CUBES_RANDOM_CHANCE = 100

# The supplied plan explicitly specifies 1-in-100 for PC and 1-in-50 for
# the DOOM image. Encounters 3 and 7 have no odds written beside them, so
# they use 1-in-100 here and can be changed independently if desired.

define game_narrator = Character("Narrator", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_unknown = Character("???", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_the_end = Character("The End", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_sand = Character("Sand Undertable", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_omni = Character(
    "Omni Stantrap",
    who_color="#B04CFF",
    what_color="#B04CFF",
    who_outlines=[(2, "#260033", 0, 0)],
    what_outlines=[(2, "#260033", 0, 0)],
    who_textshader="jitter:4.0,4.0",
    what_textshader="jitter:4.0,4.0",
    slow=True,
    what_slow_cps=35,
    what_slow_abortable=False
)
define game_omniscience = Character("Omniscience", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_monica = Character("Monica", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_pc = Character("PC", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_player = Character("[game_player_name]", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_frenchie = Character("Frenchie", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_penguin = Character("Quackton P Quackton", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_snail = Character("Snail", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_box = Character(
    "The Transended Box",
    who_color="#FFFF00",
    what_color="#FFFF00",
    who_outlines=[(2, "#4A3B00", 0, 0)],
    what_outlines=[(2, "#4A3B00", 0, 0)],
    who_textshader="jitter:0.7,0.7",
    what_textshader="jitter:0.7,0.7",
    slow=True,
    what_slow_cps=35,
    what_slow_abortable=False
)
define game_trifecta = Character(
    "Trifecta-God",
    who_color="#B04CFF",
    what_color="#B04CFF",
    who_outlines=[(2, "#260033", 0, 0)],
    what_outlines=[(2, "#260033", 0, 0)],
    who_textshader="jitter:4.0,4.0",
    what_textshader="jitter:4.0,4.0",
    slow=True,
    what_slow_cps=35,
    what_slow_abortable=False
)
define game_matt = Character("Matt", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_dave = Character("Dave Miller", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_phone_guy = Character("Phone Guy", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_cop = Character("Cop", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_caps = Character("Caps", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_tfbd = Character("TFBD", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_jay = Character("Empress Jay", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_vera = Character("Seductress Vera", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_benson = Character("Benson", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_jack = Character("JACK", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_pnc = Character("PNC", slow=True, what_slow_cps=35, what_slow_abortable=False)
define game_tv_tesla = Character("TvTesla Guy", slow=True, what_slow_cps=35, what_slow_abortable=False)
default steam_player_name = "Player"

# Character sprites use screen-relative fit boxes and preserve their original
# aspect ratio. This keeps tall, wide, and differently-sized assets inside the
# same 4:3/16:9 game viewport without stretching or cropping them.
transform game_left:
    xysize (0.30, 0.84)
    fit "contain"
    xalign 0.18
    yalign 1.0

transform game_center:
    xysize (0.50, 0.90)
    fit "contain"
    xalign 0.5
    yalign 1.0

transform game_right:
    xysize (0.30, 0.84)
    fit "contain"
    xalign 0.82
    yalign 1.0

# Phone Guy is restricted to the extreme edges, as required by the sprite art.
# The right-aiming sprite belongs on the left edge; the left-aiming sprite
# belongs on the right edge, so the gun points into the scene toward its target.
transform game_phone_far_left:
    # The pre-zoom box is smaller so the 1.5x sprite still fits the viewport.
    xysize (0.30, 0.62)
    fit "contain"
    zoom 1.5
    xalign 0.0
    yalign 1.0

transform game_phone_far_right:
    xysize (0.30, 0.62)
    fit "contain"
    zoom 1.5
    xalign 1.0
    yalign 1.0

# Vera and Empress Jay are both 1920x1080 transparent landscape renders.
# Use the same centered 1080x1080 square crop as the 1:1 reference sprite,
# then apply the tested 3x enlargement and 1000px downward placement.
# Vera's two poses share this transform; Jay's three poses share the matching transform below.
transform game_vera_large:
    crop (0.21875, 0.0, 0.5625, 1.0)
    xysize (0.50, 0.90)
    fit "contain"
    zoom 3.0
    xalign 0.5
    yalign 1.0
    yoffset 1000

# Jay is enlarged 50% from her previous 2.0 scale and moved 200px upward.
# All three Jay poses share this transform.
transform game_jay_large:
    crop (0.21875, 0.0, 0.5625, 1.0)
    xysize (0.50, 0.90)
    fit "contain"
    zoom 3.0
    xalign 0.5
    yalign 1.0
    yoffset 800

# The third (Nazi) penguin pose alone is enlarged by 20%.
transform game_penguin_nazi:
    # 1.20x scale, capped to remain inside the screen.
    xysize (0.50, 0.78)
    fit "contain"
    zoom 1.20
    xalign 0.5
    yalign 1.0

# PNC close-ups are 15% smaller than the original close-up transform.
transform game_pnc_zoom:
    xysize (0.612, 0.799)
    fit "contain"
    xalign 0.5
    yalign 1.0

# TFBD is moved left to leave room for other scene elements.
transform game_tfbd_left:
    xysize (0.50, 0.90)
    fit "contain"
    xalign 0.32
    yalign 1.0

# The hospital background is enlarged by 200% (3x total size).
transform game_hospital_background_zoom:
    zoom 3.0
    xalign 0.5
    yalign 0.5

# Safe Room is a background, so fill the active game viewport while preserving
# the source aspect ratio (crop excess edges instead of stretching it).
transform game_safe_room_background:
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    xalign 0.5
    yalign 0.5

# Sand Undertable keeps the source image's natural size; no fit scaling.
transform game_sand_fixed:
    xalign 0.5
    yalign 1.0

# Larger fitted boxes are used for close-up character art, without allowing it
# to extend beyond the visible game area.
transform game_omniscience_zoom:
    xysize (0.70, 0.94)
    fit "contain"
    xalign 0.5
    yalign 1.0

transform game_character_zoom:
    xysize (0.72, 0.94)
    fit "contain"
    xalign 0.5
    yalign 1.0

# Duchess Ashley is shown at 150% of the normal character display size.
# Kept separate from game_character_zoom so Jack's close-up stays unchanged.
transform game_ashley_zoom:
    xysize (0.72, 0.94)
    fit "contain"
    zoom 1.5
    xalign 0.5
    yalign 1.0

# The demon-toddler reveal reuses the original toddler art. A blurred red copy
# behind it creates the glow, while the foreground copy shakes aggressively.
transform game_toddler_red_glow:
    xysize (0.48, 0.84)
    fit "contain"
    zoom 1.10
    blur 16
    matrixcolor TintMatrix("#ff0000")
    alpha 0.62
    xalign 0.5
    yalign 1.0
    block:
        linear 0.025 xoffset -20
        linear 0.025 xoffset 20
        linear 0.025 xoffset -17
        linear 0.025 xoffset 17
        linear 0.025 xoffset -22
        linear 0.025 xoffset 22
        linear 0.025 xoffset -18
        linear 0.025 xoffset 18
        repeat

transform game_toddler_red_shake:
    xysize (0.48, 0.88)
    fit "contain"
    matrixcolor TintMatrix("#ff3333")
    xalign 0.5
    yalign 1.0
    block:
        linear 0.025 xoffset -20
        linear 0.025 xoffset 20
        linear 0.025 xoffset -17
        linear 0.025 xoffset 17
        linear 0.025 xoffset -22
        linear 0.025 xoffset 22
        linear 0.025 xoffset -18
        linear 0.025 xoffset 18
        repeat

# Full-page lore/concept images are not character sprites, so they get a wider
# fitted area than the normal character placement transforms.
transform game_document_center:
    xysize (0.92, 0.90)
    fit "contain"
    xalign 0.5
    yalign 0.5

# Used only when Jay has kicked the player out and they try the Security Office
# again. The existing Hallway 3 image shakes in place for two seconds.
transform hallway3_security_shake:
    zoom 1.035
    xalign 0.5
    yalign 0.5
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 5
    linear 0.05 xoffset -5
    linear 0.05 xoffset 7
    linear 0.05 xoffset -7
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 5
    linear 0.05 xoffset -5
    linear 0.05 xoffset 7
    linear 0.05 xoffset -7
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 5
    linear 0.05 xoffset -5
    linear 0.05 xoffset 7
    linear 0.05 xoffset -7
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 5
    linear 0.05 xoffset -5
    linear 0.05 xoffset 7
    linear 0.05 xoffset -7
    linear 0.05 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 5
    linear 0.05 xoffset -5
    linear 0.05 xoffset 3
    linear 0.05 xoffset 0

# Repeats aggressively for the hidden 15-second Auto Knock sequence.
transform hallway3_auto_knock_shake:
    zoom 1.055
    xalign 0.5
    yalign 0.5
    block:
        linear 0.035 xoffset -14
        linear 0.035 xoffset 14
        linear 0.035 xoffset -11
        linear 0.035 xoffset 11
        linear 0.035 xoffset -16
        linear 0.035 xoffset 16
        linear 0.035 xoffset -12
        linear 0.035 xoffset 12
        repeat

init python:
    import os
    import sys
    import subprocess
    import urllib.request
    import json
    import glob
    import zlib
    import re

    SELFAWARE_SAVE_DIRECTORY = "SelfAwareMetaExpositionBullshitVisualNovel-1798312645"

    END_PRIMORDIAL_IMAGE_URL = r"https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/dce3682d-d0b8-4ec3-8330-7330fa8ab1d4/dmsya2z-5ec013c6-1690-4387-85ec-c4972b5f3d10.png/v1/fill/w_1192,h_670,q_70,strp/hello_there_old_sport_by_realstantrapbetar_dmsya2z-pre.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NzIwIiwicGF0aCI6Ii9mL2RjZTM2ODJkLWQwYjgtNGVjMy04MzMwLTczMzBmYThhYjFkNC9kbXN5YTJ6LTVlYzAxM2M2LTE2OTAtNDM4Ny04NWVjLWM0OTcyYjVmM2QxMC5wbmciLCJ3aWR0aCI6Ijw9MTI4MCJ9XV0sImF1ZCI6WyJ1cm46c2VydmljZTppbWFnZS5vcGVyYXRpb25zIl19.x724ZwTom6EK9wg-hdUYoiUsvXcBdBFkU9SwcSHw2gc"
    DUCHESS_ASHLEY_IMAGE_URL = r"https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/u/dce3682d-d0b8-4ec3-8330-7330fa8ab1d4/u1cpm9.png/v1/fill/w_1192,h_670,q_70,strp/duchess_ashley_by_realstantrapbetar_dnkikux-pre.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NzIwIiwicGF0aCI6Ii91L2RjZTM2ODJkLWQwYjgtNGVjMy04MzMwLTczMzBmYThhYjFkNC91MWNwbTkucG5nIiwid2lkdGgiOiI8PTEyODAifV1dLCJhdWQiOlsidXJuOnNlcnZpY2U6aW1hZ2Uub3BlcmF0aW9ucyJdfQ.VgfNdf7sU8CNB6g6iELyF1ICoiNcU8jAckyOxsrxuMQ"

    # Process-local guard: the EndPrimordial interception runs once per
    # application launch, even if the player cancels the opening map.
    SELFAWARE_INTERCEPTION_CHECKED = False

    def detect_selfaware_vn_save_directory():
        try:
            if renpy.windows:
                root = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "RenPy")
            elif renpy.macintosh:
                root = os.path.expanduser("~/Library/RenPy")
            else:
                root = os.path.expanduser("~/.renpy")
            persistent_path = os.path.join(root, SELFAWARE_SAVE_DIRECTORY, "persistent")
            return os.path.isfile(persistent_path)
        except Exception:
            return False

    def should_intercept_selfaware_vn_once():
        global SELFAWARE_INTERCEPTION_CHECKED
        if SELFAWARE_INTERCEPTION_CHECKED:
            return False
        SELFAWARE_INTERCEPTION_CHECKED = True
        return detect_selfaware_vn_save_directory()

    def download_game_temp_image(url, filename, image_kind="image"):
        target = None
        try:
            save_dir = getattr(renpy.config, "savedir", None) or renpy.config.gamedir
            if not os.path.isdir(save_dir):
                os.makedirs(save_dir)
            target = os.path.join(save_dir, filename)
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 RenPy asset loader"})
            with urllib.request.urlopen(request, timeout=15) as response:
                data = response.read(20 * 1024 * 1024 + 1)
            if not data or len(data) > 20 * 1024 * 1024:
                return None
            if image_kind == "jpg":
                valid = data[:3] == b"\xff\xd8\xff"
            else:
                valid = data[:8] == b"\x89PNG\r\n\x1a\n" or data[:3] == b"\xff\xd8\xff"
            if not valid:
                return None
            with open(target, "wb") as handle:
                handle.write(data)
            return os.path.abspath(target).replace("\\", "/")
        except Exception:
            try:
                if target and os.path.isfile(target):
                    os.remove(target)
            except Exception:
                pass
            return None

    def delete_game_temp_image(path):
        try:
            if path:
                filesystem_path = os.path.normpath(path)
                if os.path.isfile(filesystem_path):
                    os.remove(filesystem_path)
        except Exception:
            pass


    def get_ddlc_player_name():
        """Read DDLC's saved player name without changing DDLC's persistent file."""
        try:
            # Reuse the legacy VN's existing detector when its script is loaded.
            detector = getattr(renpy.store, "detect_ddlc_player_name", None)
            if callable(detector):
                detected = detector()
                if isinstance(detected, str) and detected.strip():
                    return detected.strip()
        except Exception:
            pass

        # Independent fallback: read the usual DDLC Ren'Py persistent locations.
        try:
            from renpy.loadsave import loads

            if renpy.windows:
                renpy_root = os.path.join(
                    os.environ.get("APPDATA", os.path.expanduser("~")), "RenPy"
                )
            elif renpy.macintosh:
                renpy_root = os.path.expanduser("~/Library/RenPy")
            else:
                renpy_root = os.path.expanduser("~/.renpy")

            candidates = [
                os.path.join(renpy_root, "DDLC-1454445547", "persistent"),
                os.path.join(renpy_root, "DDLC", "persistent"),
            ]
            candidates.extend(glob.glob(os.path.join(renpy_root, "DDLC-*", "persistent")))

            checked = set()
            for path in candidates:
                if path in checked or not os.path.isfile(path):
                    continue
                checked.add(path)
                try:
                    with open(path, "rb") as handle:
                        raw_data = handle.read()
                    try:
                        decoded_data = zlib.decompress(raw_data)
                    except zlib.error:
                        decoded_data = raw_data
                    ddlc_persistent = loads(decoded_data)
                    player_name = getattr(ddlc_persistent, "playername", None)
                    if isinstance(player_name, str) and player_name.strip():
                        return player_name.strip()
                except Exception:
                    continue
        except Exception:
            pass

        return "Player"

    def _steam_persona_from_loginusers(path):
        """Read Steam's PersonaName from loginusers.vdf as an offline fallback."""
        import re

        try:
            with open(path, "r", encoding="utf-8-sig") as handle:
                contents = handle.read()
        except Exception:
            return None

        accounts = []
        account_header = re.compile(r'"([0-9]{10,})"\s*\{')
        for match in account_header.finditer(contents):
            depth = 1
            in_string = False
            escaped = False
            start = match.end()
            end = None
            for index in range(start, len(contents)):
                char = contents[index]
                if in_string:
                    if escaped:
                        escaped = False
                    elif char == "\\":
                        escaped = True
                    elif char == '"':
                        in_string = False
                else:
                    if char == '"':
                        in_string = True
                    elif char == "{":
                        depth += 1
                    elif char == "}":
                        depth -= 1
                        if depth == 0:
                            end = index
                            break
            if end is None:
                continue

            block = contents[start:end]
            persona_match = re.search(r'"PersonaName"\s*"((?:\\.|[^"\\])*)"', block)
            if not persona_match:
                continue
            encoded_name = persona_match.group(1)
            try:
                persona_name = json.loads('"' + encoded_name + '"')
            except Exception:
                persona_name = encoded_name.replace(r'\"', '"')
            persona_name = str(persona_name).strip()
            if persona_name:
                most_recent = bool(re.search(r'"MostRecent"\s*"1"', block))
                accounts.append((most_recent, persona_name))

        for most_recent, persona_name in reversed(accounts):
            if most_recent:
                return persona_name
        if accounts:
            return accounts[-1][1]
        return None

    def get_steam_player_name():
        """Use Steamworks persona name, then Steam's local account config."""
        try:
            achievement_module = getattr(renpy.store, "achievement", None)
            steam_api = getattr(achievement_module, "steam", None)
            if steam_api is not None:
                result = steam_api.get_persona_name()
                if result and str(result).strip():
                    return str(result).strip()
        except Exception:
            pass

        try:
            root_finder = getattr(renpy.store, "_steam_roots_for_detection", None)
            steam_roots = root_finder() if callable(root_finder) else []
        except Exception:
            steam_roots = []

        for steam_root in steam_roots:
            loginusers_path = os.path.join(steam_root, "config", "loginusers.vdf")
            result = _steam_persona_from_loginusers(loginusers_path)
            if result:
                return result

        return "Player"

    def detect_doom_for_main_game():
        try:
            detector = getattr(renpy.store, "detect_doom_game_or_saves", None)
            if callable(detector):
                return bool(detector())
        except Exception:
            pass
        return False

    def track_legacy_vn_label(label_name, abnormal):
        # In the child process, write the last reached label to a sidecar JSON
        # file. Do not use shared persistent fields to track the child: the
        # parent is a separate process with its own in-memory persistent data.
        try:
            label_text = str(label_name)
            if renpy.store.LEGACY_VN_PROCESS:
                if label_text != "start" and not label_text.startswith("_"):
                    renpy.store.LEGACY_VN_LAST_LABEL = label_text
                    report_path = renpy.store.LEGACY_VN_EXIT_REPORT_PATH
                    report_dir = os.path.dirname(report_path)
                    if report_dir and not os.path.isdir(report_dir):
                        os.makedirs(report_dir)
                    payload = {
                        "reason": getattr(renpy.store.persistent, "last_crash_reason", None),
                        "last_label": label_text,
                        "closed": False,
                    }
                    temporary_path = report_path + ".tmp"
                    with open(temporary_path, "w", encoding="utf-8") as report_file:
                        json.dump(payload, report_file)
                    os.replace(temporary_path, report_path)
            elif label_text == "omnivoid_room":
                # Preserve the main game's existing Omnivoid crash reporting.
                renpy.store.persistent.main_crash_report_pending = True
                renpy.store.persistent.last_crash_reason = "omnivoid-save-wipe"
                renpy.save_persistent()
        except Exception:
            pass

    # ============================================================
    # UNDERTALE SAVE DETECTION / VN2 EASTER-EGG INTEGRATION
    # Reads only the player's normal Undertale save directory. All file
    # modifications are limited to the exact flags/markers described below.
    # ============================================================

    UNDERTALE_SAVE_FILE_FLAG_OFFSET = 30

    def _undertale_save_candidates():
        candidates = []
        if sys.platform == "win32":
            local_app_data = os.environ.get("LOCALAPPDATA")
            if local_app_data:
                candidates.append(os.path.join(local_app_data, "UNDERTALE"))
        elif sys.platform == "darwin":
            candidates.append(os.path.expanduser(
                "~/Library/Application Support/com.tobyfox.undertale"
            ))
        else:
            xdg_config = os.environ.get("XDG_CONFIG_HOME")
            if xdg_config:
                candidates.extend([
                    os.path.join(xdg_config, "UNDERTALE"),
                    os.path.join(xdg_config, "UNDERTALE_linux"),
                    os.path.join(xdg_config, "UNDERTALE_linux_steamver"),
                ])
            candidates.extend([
                os.path.expanduser("~/.config/UNDERTALE"),
                os.path.expanduser("~/.config/UNDERTALE_linux"),
                os.path.expanduser("~/.config/UNDERTALE_linux_steamver"),
            ])

        # Some older/community builds use the original GameMaker save folder.
        if sys.platform == "win32":
            app_data = os.environ.get("APPDATA")
            if app_data:
                candidates.append(os.path.join(app_data, "UNDERTALE"))

        unique = []
        seen = set()
        for candidate in candidates:
            normal = os.path.normcase(os.path.abspath(os.path.expanduser(candidate)))
            if normal not in seen and os.path.isdir(candidate):
                seen.add(normal)
                unique.append(candidate)

        # Prefer the directory with the newest file0, without scanning other
        # folders or searching the whole disk.
        def _save_mtime(folder):
            for filename in (
                "file0", "undertale.ini", "file8",
                "system_information_963", "system_information_962"
            ):
                try:
                    return os.path.getmtime(os.path.join(folder, filename))
                except OSError:
                    continue
            return 0

        unique.sort(key=_save_mtime, reverse=True)
        return unique

    def _undertale_read_ini(path):
        sections = {}
        current_section = None
        try:
            with open(path, "r", encoding="utf-8-sig") as handle:
                for raw_line in handle:
                    line = raw_line.strip()
                    if not line or line.startswith((";", "#")):
                        continue
                    if line.startswith("[") and line.endswith("]"):
                        current_section = line[1:-1].strip()
                        sections.setdefault(current_section, {})
                        continue
                    if current_section is None or "=" not in line:
                        continue
                    key, value = line.split("=", 1)
                    value = value.strip()
                    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
                        value = value[1:-1]
                    sections[current_section][key.strip()] = value
        except (OSError, UnicodeError):
            return {}
        return sections

    def _undertale_safe_int(value, default=0):
        try:
            return int(str(value).strip())
        except (TypeError, ValueError):
            try:
                return int(float(str(value).strip()))
            except (TypeError, ValueError):
                return default

    def _undertale_file_value(lines, line_index, default=0):
        if line_index < 0 or line_index >= len(lines):
            return default
        return _undertale_safe_int(lines[line_index], default)

    def _undertale_flag(lines, flag_number, default=0):
        return _undertale_file_value(
            lines, UNDERTALE_SAVE_FILE_FLAG_OFFSET + int(flag_number), default
        )

    def _undertale_atomic_write(path, text):
        temporary_path = path + ".vn2tmp"
        try:
            with open(temporary_path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            os.replace(temporary_path, path)
            return True
        except Exception as error:
            try:
                if os.path.isfile(temporary_path):
                    os.remove(temporary_path)
            except Exception:
                pass
            renpy.log("Undertale save update failed for {}: {}".format(path, error))
            return False

    def _undertale_update_ini(path, section_name, updates):
        """Change only named keys in one INI section; preserve every other line."""
        try:
            with open(path, "r", encoding="utf-8-sig", newline="") as handle:
                original = handle.read()
        except (OSError, UnicodeError) as error:
            renpy.log("Could not read Undertale INI: {}".format(error))
            return False

        newline = "\r\n" if "\r\n" in original else "\n"
        had_final_newline = original.endswith(("\n", "\r"))
        lines = original.splitlines()
        output = []
        current_section = None
        found_section = False
        written_keys = set()

        def append_missing_keys():
            for key, value in updates.items():
                if key not in written_keys:
                    output.append('{}="{}"'.format(key, value))
                    written_keys.add(key)

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                if current_section == section_name:
                    append_missing_keys()
                current_section = stripped[1:-1].strip()
                if current_section == section_name:
                    found_section = True
                output.append(line)
                continue

            if current_section == section_name and "=" in line:
                key_part, _value_part = line.split("=", 1)
                key = key_part.strip()
                if key in updates:
                    output.append('{}="{}"'.format(key, updates[key]))
                    written_keys.add(key)
                    continue
            output.append(line)

        if current_section == section_name:
            append_missing_keys()
        if not found_section:
            if output and output[-1].strip():
                output.append("")
            output.append("[{}]".format(section_name))
            append_missing_keys()

        result = newline.join(output)
        if had_final_newline:
            result += newline
        return _undertale_atomic_write(path, result)

    def _undertale_update_file0(path, updates):
        """Change only specified file0 line indexes; leave all other values alone."""
        try:
            with open(path, "r", encoding="utf-8-sig", newline="") as handle:
                original = handle.read()
        except (OSError, UnicodeError) as error:
            renpy.log("Could not read Undertale file0: {}".format(error))
            return False

        newline = "\r\n" if "\r\n" in original else "\n"
        had_final_newline = original.endswith(("\n", "\r"))
        lines = original.splitlines()
        for index, value in updates.items():
            if index < 0 or index >= len(lines):
                renpy.log("Undertale file0 too short for requested line {}".format(index))
                return False
            lines[index] = str(value)
        result = newline.join(lines)
        if had_final_newline:
            result += newline
        return _undertale_atomic_write(path, result)

    def read_undertale_save_state():
        """Read the selected Undertale save without changing it."""
        for save_dir in _undertale_save_candidates():
            file0_path = os.path.join(save_dir, "file0")
            ini_path = os.path.join(save_dir, "undertale.ini")
            lines = []
            try:
                if os.path.isfile(file0_path):
                    with open(file0_path, "r", encoding="utf-8-sig") as handle:
                        lines = [line.strip() for line in handle.read().splitlines()]
            except (OSError, UnicodeError):
                lines = []

            ini = _undertale_read_ini(ini_path) if os.path.isfile(ini_path) else {}
            file8_path = os.path.join(save_dir, "file8")
            erased_marker = os.path.isfile(os.path.join(save_dir, "system_information_962"))
            sold_soul_marker = os.path.isfile(os.path.join(save_dir, "system_information_963"))

            # After the Genocide world-erasure sequence, Undertale may remove
            # file0 and leave only system_information_962/963. Those marker-only
            # states must still be detected so the Chara interaction can run.
            if not lines and not ini and not os.path.isfile(file8_path) and not erased_marker and not sold_soul_marker:
                continue

            fffff = ini.get("FFFFF", {})
            flowey_section = ini.get("Flowey", {})
            flowey_trapped = _undertale_safe_int(fffff.get("F", 0), 0)
            upcoming_soul = _undertale_safe_int(fffff.get("P", 0), 0)

            # Flowey's ending outcomes are stored in Undertale's INI, not
            # reliably represented by guessing from the currently loaded plot.
            flowey_killed_ini = (
                _undertale_safe_int(flowey_section.get("K", 0), 0) > 0 or
                _undertale_safe_int(flowey_section.get("SPECIALK", 0), 0) > 0
            )
            flowey_spared_ini = (
                _undertale_safe_int(flowey_section.get("NK", 0), 0) > 0 or
                _undertale_safe_int(flowey_section.get("IK", 0), 0) > 0
            )
            asgore_suicided_ini = _undertale_safe_int(flowey_section.get("SK", 0), 0) > 0

            flags_available = len(lines) > (UNDERTALE_SAVE_FILE_FLAG_OFFSET + 493)

            flags = {}
            if flags_available:
                tracked_flags = (45, 66, 67, 68, 88, 251, 272, 350, 352, 366, 389, 425, 440, 441, 475, 476, 480, 493)
                tracked_flags += tuple(range(481, 493))
                for flag_number in tracked_flags:
                    flags[flag_number] = _undertale_flag(lines, flag_number, 0)

            state = {
                "save_dir": save_dir,
                "save_id": os.path.normcase(os.path.realpath(save_dir)),
                "file0_path": file0_path,
                "ini_path": ini_path,
                "lines": lines,
                "ini": ini,
                "flags": flags,
                "has_file0": bool(lines),
                "has_file8": os.path.isfile(file8_path),
                "omega_flowey_trapped": flowey_trapped == 1,
                "omega_flowey_soul_stage": upcoming_soul,
                "omega_flowey_active": flowey_trapped == 1 and upcoming_soul < 7,
                "toriel_state": flags.get(45, 0),
                "papyrus_flirted": flags.get(66, 0),
                "papyrus_state": flags.get(67, 0),
                "papyrus_date_progress": flags.get(88, 0),
                "undyne_undying_state": flags.get(251, 0),
                "undyne_state": flags.get(350, 0),
                "fought_undyne": flags.get(352, 0),
                "undyne_have_water": flags.get(366, 0),
                "undyne_date_progress": flags.get(389, 0),
                "water_taken_amount": flags.get(440, 0),
                "water_wasted_amount": flags.get(441, 0),
                "mettaton_state": flags.get(425, 0),
                "flowey_killed": flowey_killed_ini,
                "flowey_spared": flowey_spared_ini,
                "asgore_suicided": asgore_suicided_ini,
                "asgore_killed": flags.get(476, 0),
                # Flag 480 is completed_truelab; 481..492 are True Lab
                # event progression; flag 493 reaches 12 after leaving it.
                "completed_true_lab": flags.get(480, 0),
                "true_lab_event_progress": [flags.get(n, 0) for n in range(481, 493)],
                "dated_alphys": flags.get(493, 0),
                "sans_dunked_on": _undertale_flag(lines, 272, 0) if lines else 0,
                "ruins_kills": _undertale_file_value(lines, 232, 0),
                "snowdin_kills": _undertale_file_value(lines, 233, 0),
                "waterfall_kills": _undertale_file_value(lines, 234, 0),
                "hotland_kills": _undertale_file_value(lines, 235, 0),
                "plot": _undertale_file_value(lines, 542, 0),
                "world_erased": erased_marker,
                "soul_sold": sold_soul_marker,
            }
            state["genocide_ruins"] = state["ruins_kills"] >= 20
            state["genocide_snowdin"] = state["snowdin_kills"] >= 16
            state["genocide_waterfall"] = state["waterfall_kills"] >= 18
            state["genocide_hotland"] = state["hotland_kills"] >= 40
            state["true_lab_started"] = (
                state["completed_true_lab"] == 1 or
                any(value > 0 for value in state["true_lab_event_progress"])
            )
            state["full_genocide_progress"] = all((
                state["genocide_ruins"], state["genocide_snowdin"],
                state["genocide_waterfall"], state["genocide_hotland"]
            ))
            return state
        return None

    def undertale_event_seen(save_id, event_name):
        try:
            seen_by_save = getattr(renpy.store.persistent, "undertale_easteregg_seen_by_save", {}) or {}
            seen_events = seen_by_save.get(save_id, [])
            return event_name in seen_events
        except Exception:
            return False

    def mark_undertale_event_seen(save_id, event_name):
        try:
            store = renpy.store.persistent
            seen_by_save = getattr(store, "undertale_easteregg_seen_by_save", None)
            if not isinstance(seen_by_save, dict):
                seen_by_save = {}
            seen_events = list(seen_by_save.get(save_id, []))
            if event_name not in seen_events:
                seen_events.append(event_name)
            seen_by_save[save_id] = seen_events
            store.undertale_easteregg_seen_by_save = seen_by_save
            renpy.save_persistent()
            return True
        except Exception as error:
            renpy.log("Could not save Undertale Easter-egg state: {}".format(error))
            return False

    def update_papyrus_date_to_platonic(save_dir):
        # Flag 66 (file0 index 96) records whether the player flirted with
        # Papyrus during the fight. Clear only that flag to select the
        # platonic hangout. Preserve date progress (flag 88), Glyde (282),
        # and every other value in the Undertale save.
        return _undertale_update_file0(
            os.path.join(save_dir, "file0"),
            {96: "0"}
        )

    def skip_omega_flowey_encounter(save_dir):
        # Undertale's FFFFF section stores whether the player is trapped in
        # Flowey's world (F) and the upcoming soul fight (P). P=7 is the
        # documented finished-fight state. Only these two INI keys are changed.
        return _undertale_update_ini(
            os.path.join(save_dir, "undertale.ini"),
            "FFFFF",
            {"F": "0", "P": "7"}
        )

    def _undertale_remove_marker(save_dir, marker_name):
        allowed = ("system_information_962", "system_information_963")
        if marker_name not in allowed:
            return False
        target = os.path.join(save_dir, marker_name)
        try:
            if os.path.isfile(target):
                os.remove(target)
            return True
        except OSError as error:
            renpy.log("Could not remove Undertale marker {}: {}".format(marker_name, error))
            return False

    def reset_undertale_world_keep_soul(save_dir):
        # The user's requested reset removes only the post-Genocide world and
        # sold-soul markers. It does not touch file0, file8, file9 or Steam data.
        first = _undertale_remove_marker(save_dir, "system_information_962")
        second = _undertale_remove_marker(save_dir, "system_information_963")
        return first and second

    def restore_undertale_external_soul(save_dir):
        # Restore only the sold-soul marker; leave every other Undertale file intact.
        return _undertale_remove_marker(save_dir, "system_information_963")

    def _undertale_steam_roots():
        roots = []
        if sys.platform == "win32":
            for env_name in ("PROGRAMFILES(X86)", "PROGRAMFILES", "LOCALAPPDATA"):
                base = os.environ.get(env_name)
                if base:
                    roots.append(os.path.join(base, "Steam"))
        elif sys.platform == "darwin":
            roots.append(os.path.expanduser("~/Library/Application Support/Steam"))
        else:
            roots.extend([
                os.path.expanduser("~/.steam/steam"),
                os.path.expanduser("~/.local/share/Steam"),
                os.path.expanduser("~/.var/app/com.valvesoftware.Steam/.local/share/Steam"),
                os.path.expanduser("~/snap/steam/common/.local/share/Steam"),
            ])

        roots = [root for root in roots if os.path.isdir(root)]
        expanded = list(roots)
        for root in roots:
            library_file = os.path.join(root, "steamapps", "libraryfolders.vdf")
            try:
                with open(library_file, "r", encoding="utf-8-sig") as handle:
                    vdf_text = handle.read()
                for match in re.finditer(r'"path"\s*"((?:\\.|[^"\\])*)"', vdf_text):
                    library_path = match.group(1).replace(r"\\", "\\").replace(r'\"', '"')
                    if os.path.isdir(library_path):
                        expanded.append(library_path)
            except (OSError, UnicodeError):
                pass

        unique = []
        seen = set()
        for root in expanded:
            normal = os.path.normcase(os.path.abspath(root))
            if normal not in seen:
                seen.add(normal)
                unique.append(root)
        return unique

    def find_undertale_executable():
        game_folder_names = ("Undertale", "UNDERTALE")
        candidates = []
        for steam_root in _undertale_steam_roots():
            for folder_name in game_folder_names:
                game_dir = os.path.join(steam_root, "steamapps", "common", folder_name)
                candidates.extend([
                    os.path.join(game_dir, "UNDERTALE.exe"),
                    os.path.join(game_dir, "undertale.exe"),
                    os.path.join(game_dir, "UNDERTALE"),
                    os.path.join(game_dir, "undertale"),
                    os.path.join(game_dir, "UNDERTALE.app"),
                ])

        if sys.platform == "darwin":
            candidates.extend([
                "/Applications/UNDERTALE.app",
                os.path.expanduser("~/Applications/UNDERTALE.app"),
            ])

        for candidate in candidates:
            if os.path.isfile(candidate) or os.path.isdir(candidate):
                return candidate
        return None

    def launch_undertale_game():
        """Launch the player's installed Undertale copy without a shell command."""
        executable = find_undertale_executable()
        try:
            if executable:
                if sys.platform == "darwin" and executable.lower().endswith(".app"):
                    subprocess.Popen(["open", executable], close_fds=True)
                elif sys.platform.startswith("linux") and executable.lower().endswith(".exe"):
                    # Steam/Proton owns Windows builds on Linux.
                    subprocess.Popen(["xdg-open", "steam://run/391540"], close_fds=True)
                else:
                    subprocess.Popen(
                        [executable],
                        cwd=os.path.dirname(executable),
                        close_fds=(sys.platform != "win32")
                    )
                return True

            # If Steam is present but its library path was non-standard, ask
            # Steam to launch AppID 391540 rather than searching the whole disk.
            if _undertale_steam_roots():
                if sys.platform == "win32":
                    os.startfile("steam://run/391540")
                else:
                    subprocess.Popen(["xdg-open", "steam://run/391540"], close_fds=True)
                return True
        except Exception as error:
            renpy.log("Undertale launch failed: {}".format(error))
        return False

    config.label_callbacks.append(track_legacy_vn_label)

# Capture the main project's runtime defaults before the legacy script's
# `define config.*` and always-shown-screen registrations are applied.
init -1000 python:
    MAIN_GAME_CONFIG_KEYS = (
        "save",
        "allow_skipping",
        "fast_skipping",
        "default_text_cps",
        "has_autosave",
        "has_quicksave",
        "autosave_on_quit",
        "autosave_on_choice",
        "autosave_on_input",
    )
    MAIN_GAME_CONFIG_PROFILE = dict((key, getattr(config, key)) for key in MAIN_GAME_CONFIG_KEYS)
    MAIN_GAME_ALWAYS_SHOWN_SCREENS = list(config.always_shown_screens)

init 1000 python:
    # The old VN runs in a separate Ren'Py process. Select its original
    # config at init time from an environment flag; never mutate config after
    # the GUI has initialized.
    LEGACY_VN_PROCESS = os.environ.get("SELFAWARE_LEGACY_VN_INSTANCE") == "1"

    if not LEGACY_VN_PROCESS:
        for _key, _value in MAIN_GAME_CONFIG_PROFILE.items():
            setattr(config, _key, _value)
        config.always_shown_screens = list(MAIN_GAME_ALWAYS_SHOWN_SCREENS)

        # Match the legacy VN's typewriter presentation in the main game:
        # 35 characters per second, with skipping and fast-skipping disabled.
        config.allow_skipping = False
        config.fast_skipping = False
        config.default_text_cps = 35

    LEGACY_VN_LAST_LABEL = None
    LEGACY_VN_EXIT_REPORT_PATH = os.path.join(
        config.savedir or config.gamedir,
        "legacy_vn_exit_report.json"
    )

    def write_legacy_vn_exit_report():
        # Called by Ren'Py at child-process exit. Use plain file I/O only.
        # This preserves the legacy VN's real renpy.quit behavior and avoids
        # relying on the blocked parent process to share persistent memory.
        try:
            if not LEGACY_VN_PROCESS:
                return
            payload = {
                "reason": getattr(persistent, "last_crash_reason", None),
                "last_label": LEGACY_VN_LAST_LABEL,
                "closed": True,
            }
            report_dir = os.path.dirname(LEGACY_VN_EXIT_REPORT_PATH)
            if report_dir and not os.path.isdir(report_dir):
                os.makedirs(report_dir)
            temporary_path = LEGACY_VN_EXIT_REPORT_PATH + ".tmp"
            with open(temporary_path, "w", encoding="utf-8") as report_file:
                json.dump(payload, report_file)
            os.replace(temporary_path, LEGACY_VN_EXIT_REPORT_PATH)
        except Exception:
            pass

    config.quit_callbacks.append(write_legacy_vn_exit_report)

    def reset_security_office_ram():
        """Clear all Security Office-only progression held in process RAM."""
        security_office_ram.update({
            "first_entry_seen": False,
            "jay_kicked_out": False,
            "attempts_after_kick": 0,
            "locked": False,
            "phone_guy_wallet_stolen": False,
        })

    MAIN_GAME_SESSION_STARTED = False

    def begin_main_game_session():
        """Reset security-room progression after an unclean or forced prior close."""
        global MAIN_GAME_SESSION_STARTED
        if LEGACY_VN_PROCESS or MAIN_GAME_SESSION_STARTED:
            return
        MAIN_GAME_SESSION_STARTED = True
        reset_security_office_ram()

        try:
            if persistent.main_game_session_active:
                if not persistent.main_crash_report_pending:
                    persistent.main_crash_report_pending = True
                    persistent.last_crash_reason = "unexpected-close"

            persistent.main_game_session_active = True
            renpy.save_persistent()
        except Exception as error:
            renpy.log("Main session tracking warning: {}".format(error))

    def finish_main_game_session():
        """Only a clean exit clears the active-session marker."""
        try:
            if LEGACY_VN_PROCESS:
                return
            # Clear the temporal Security Office state on every application exit.
            reset_security_office_ram()
            if not persistent.main_crash_report_pending:
                persistent.main_game_session_active = False
            renpy.save_persistent()
        except Exception as error:
            renpy.log("Main session exit warning: {}".format(error))

    config.quit_callbacks.append(finish_main_game_session)

    def build_legacy_vn_process_command():
        """Return (command, cwd) for a second instance of this same project."""
        basedir = os.path.abspath(config.basedir)
        argv0 = sys.argv[0] if sys.argv else None
        candidate = os.path.abspath(argv0) if argv0 else None

        if candidate and os.path.isfile(candidate):
            extension = os.path.splitext(candidate)[1].lower()
            try:
                inside_project = os.path.commonpath([candidate, basedir]) == basedir
            except Exception:
                inside_project = False

            if extension == ".py":
                return ([sys.executable, candidate, basedir, "run"], os.path.dirname(candidate))
            if extension == ".sh" and not inside_project:
                return ([candidate, basedir, "run"], os.path.dirname(candidate))
            if extension == ".exe" and not inside_project:
                return ([candidate, basedir, "run"], os.path.dirname(candidate))
            return ([candidate], basedir)

        executable = os.path.abspath(sys.executable) if getattr(sys, "executable", None) else None
        if executable and os.path.isfile(executable):
            base = os.path.basename(executable).lower()
            if base.endswith(".exe") and "python" not in base:
                return ([executable], basedir)

        # Built desktop distributions normally keep their executable beside
        # the game/ directory. Use it when sys.argv[0] is not available.
        try:
            entries = os.listdir(basedir)
            if renpy.windows:
                matches = [os.path.join(basedir, name) for name in entries
                           if name.lower().endswith(".exe") and not name.lower().startswith(("unins", "crash"))]
                if len(matches) == 1:
                    return ([matches[0]], basedir)
            elif renpy.macintosh:
                for name in entries:
                    if name.lower().endswith(".app"):
                        app_dir = os.path.join(basedir, name, "Contents", "MacOS")
                        if os.path.isdir(app_dir):
                            binaries = [os.path.join(app_dir, item) for item in os.listdir(app_dir)
                                        if os.path.isfile(os.path.join(app_dir, item)) and os.access(os.path.join(app_dir, item), os.X_OK)]
                            if len(binaries) == 1:
                                return ([binaries[0]], app_dir)
            else:
                scripts = [os.path.join(basedir, name) for name in entries
                           if name.endswith(".sh") and os.path.isfile(os.path.join(basedir, name)) and os.access(os.path.join(basedir, name), os.X_OK)]
                if len(scripts) == 1:
                    return ([scripts[0]], basedir)
                binaries = [os.path.join(basedir, name) for name in entries
                            if os.path.isfile(os.path.join(basedir, name)) and os.access(os.path.join(basedir, name), os.X_OK)
                            and not name.endswith((".sh", ".py"))]
                if len(binaries) == 1:
                    return ([binaries[0]], basedir)
        except Exception:
            pass

        return (None, basedir)

    def launch_legacy_vn_process():
        """Launch and wait for an isolated legacy-VN process."""
        command, working_directory = build_legacy_vn_process_command()
        if not command:
            return {"started": False, "error": "Could not locate the current Ren'Py executable or SDK launcher."}

        report_path = LEGACY_VN_EXIT_REPORT_PATH
        try:
            if os.path.isfile(report_path):
                os.remove(report_path)
        except Exception:
            pass

        child_env = os.environ.copy()
        child_env["SELFAWARE_LEGACY_VN_INSTANCE"] = "1"

        try:
            child = subprocess.Popen(command, cwd=working_directory, env=child_env)
            return_code = child.wait()
            report = None
            if os.path.isfile(report_path):
                try:
                    with open(report_path, "r", encoding="utf-8") as report_file:
                        report = json.load(report_file)
                finally:
                    try:
                        os.remove(report_path)
                    except Exception:
                        pass
            return {"started": True, "returncode": return_code, "report": report}
        except Exception as error:
            return {"started": False, "error": str(error)}


# ========== BACKGROUND IMAGES (filenames exactly as given) ==========
define room_bg = {
    "CRACKDEN BRIDGE":           "images/CRACKDEN BRIDGE.png",
    "UNDER-BRIDGE":              "images/UNDER-BRIDGE.png",
    "HALLWAY":                   "images/HALLWAY.png",
    "RANDOM ROOM2":              "images/RANDOM ROOM2.png",
    "RANDOM ROOM1":              "images/RANDOM ROOM1.png",
    "HALLWAY2":                  "images/HALLWAY2.png",
    "BAR BATHROOM":              "images/BAR BATHROOM.png",
    "BAR DINNER":                "images/BAR DINNER.png",
    "BAR BAR":                   "images/BAR BAR.png",
    "STORAGE RUOM":              "images/STORAGE RUOM.png",
    "SECURITY OFFICE":           "images/SECURITY OFFICE.png",
    "HALLWAY3":                  "images/HALLWAY3.png",
    "PRIZE GROUND":              "images/PRIZE GROUND.png",
    "PLAYGROUND":                "images/PLAYGROUND.png",
    "SECURITY STREET":           "images/SECURITY STREET.png",
    "PHOTO NEGATIVE ORANGE ROOM":"images/PHOTO NEGATIVE ORANGE ROOM.png",
    "ARCADE MECHANIC":           "images/ARCADE MECHANIC.png",
    "OMNIVOID":                  "images/omnivoid.png"
}

# Orange room MP4 overlay
image orange_overlay = Movie(
    play="images/PHOTO NEGATIVE ORANGE ROOM OVERLAY.mp4",
    loop=True,
    size=(config.screen_width, config.screen_height)
)

# ========== HOTSPOT COORDINATES ON MAP.PNG ==========
define hotspots = {
    "STORAGE RUOM":              (803, 215, 98, 56),
    "BAR BAR":                   (689, 264, 99, 54),
    "BAR BATHROOM":              (575, 263, 104, 59),
    "BAR DINNER":                (689, 343, 98, 58),
    "CRACKDEN BRIDGE":           (674, 437, 99, 55),
    "UNDER-BRIDGE":              (783, 477, 102, 59),
    "SECURITY STREET":           (612, 551, 102, 59),
    "PLAYGROUND":                (762, 584, 144, 81),
    "PRIZE GROUND":              (644, 645, 100, 59),
    "HALLWAY":                   (447, 438, 100, 57),
    "HALLWAY2":                  (414, 277, 106, 59),
    "PHOTO NEGATIVE ORANGE ROOM":(415, 193, 101, 59),
    "RANDOM ROOM1":              (282, 281, 103, 60),
    "RANDOM ROOM2":              (282, 356, 101, 54),
    "SECURITY OFFICE":           (288, 521, 99, 60),
    "HALLWAY3":                  (427, 546, 102, 59),
    "ARCADE MECHANIC":           (372, 631, 101, 62)
}

# Omnivoid easter egg zones (multiple)
define omni_zones = [
    (348, 132, 2, 27),
    (286, 81, 594, 100),
    (560, 446, 111, 47),
    (457, 339, 57, 92),
    (643, 498, 84, 46)
]

default current_room = ""

default game_player_name = "Player"
default ddlc_player_name = "Player"
default persistent.omnivoid_triggered = False
default persistent.main_crash_report_pending = False
default persistent.main_music_track = None
default persistent.main_game_session_active = False
default persistent.last_walkable_room = None
default persistent.has_walkable_room_checkpoint = False

default persistent.storage_room_background_override = None
default persistent.storage_mother_option_used = False
default persistent.storage_father_option_used = False

# Orange Room background characters disappear from the den once they speak
# in the current playthrough/save, rather than changing every save slot.
default orange_room_jack_spoken = False
default orange_room_pnc_spoken = False

# Security Office progression is RAM-only. The mutable define-time mapping is
# not serialized into save slots or persistent data; it is reset at game start
# and on every main-game exit. The Security Street Cop Shop remains persistent.
define security_office_ram = {
    "first_entry_seen": False,
    "jay_kicked_out": False,
    "attempts_after_kick": 0,
    "locked": False,
    "phone_guy_wallet_stolen": False,
}
default persistent.cop_shop_unlocked = False
# Permanently unlock the Safe Room menu action after Jay's office lockout.
# Unlike Jay's counters/lock, this flag survives game exits and restarts.
default persistent.safe_room_unlocked = False

default persistent.crack_number_flag = 0
default persistent.owned_glock = False
default persistent.owned_9mm = False

default persistent.virgin_flag = 0
default persistent.box_lore_ending_achieved = False
# Set by the Quackton P. Quackton encounter. This is the main VN's own
# persistent Undertale-soulless joke state; it does not edit Undertale files.
default persistent.undertale_soulless = False
# One-time Undertale reactions are tracked per detected save directory in VN2's
# own persistent data. They never write event markers into Undertale itself.
default persistent.undertale_easteregg_seen_by_save = {}
default persistent.undertale_omega_neutral_requested = False
default persistent.undertale_omega_skip_applied = False

# ========== MAP SCREEN ==========
screen map_screen(active_rooms):
    if persistent.virgin_flag == 1 and renpy.loadable("images/MAPT.png"):
        add "images/MAPT.png":
            fit "cover"
            xalign 0.5 yalign 0.5
    else:
        add "images/MAP.png":
            fit "cover"
            xalign 0.5 yalign 0.5

    # Clickable room hotspots. The current room is included so clicking its own
    # map character/building re-enters it and reruns the room-entry events.
    $ map_room_choices = list(active_rooms)
    if current_room in hotspots and current_room not in map_room_choices:
        $ map_room_choices.append(current_room)
    for room in map_room_choices:
        if room in hotspots:
            $ x, y, w, h = hotspots[room]
            imagebutton:
                idle Solid("#0000", xsize=w, ysize=h)
                hover Solid("#ff08", xsize=w, ysize=h)
                pos (x, y)
                action Return(room)

    # Omnivoid easter egg zones (multiple)
    for (ox, oy, ow, oh) in omni_zones:
        imagebutton:
            idle Solid("#0000", xsize=ow, ysize=oh)
            hover Solid("#f008", xsize=ow, ysize=oh)
            pos (ox, oy)
            action Return("OMNIVOID")

    modal True

# ========== ROOM VIEW ==========
screen room_view():
    # Compact right-side room menu. Leave and Analyze are always visible;
    # rooms with more than four actions automatically use smaller buttons/text.
    $ visible_room_options = [] if persistent.virgin_flag == 1 else [(option_id, option_label) for option_id, option_label in room_menu_options.get(current_room, []) if (option_id != "cop_shop" or persistent.cop_shop_unlocked) and (option_id != "enter_safe_room" or persistent.safe_room_unlocked) and (option_id != "security_auto_knock" or (security_office_ram["jay_kicked_out"] and security_office_ram["attempts_after_kick"] >= 10 and security_office_ram["attempts_after_kick"] < 50))]
    $ compact_room_menu = len(visible_room_options) > 4
    $ room_option_font = 10 if compact_room_menu else 12
    $ room_option_height = 22 if compact_room_menu else 26
    $ room_option_spacing = 1 if compact_room_menu else 3

    frame:
        xalign 1.0
        yalign 0.5
        xoffset -8
        xsize 176
        ymaximum int(config.screen_height * 0.90)
        background Solid("#171522E8")
        padding (7, 8)
        vbox:
            spacing 3
            text "MENU" size 14 xalign 0.5

            if persistent.virgin_flag == 1:
                # The Virgin Ending map mode deliberately exposes only this action.
                textbutton "Move around mapt":
                    xfill True
                    text_size 10
                    yminimum 22
                    xpadding 4
                    ypadding 1
                    action Return("move_mapt")
            else:
                # Leave and Analyze stay pinned above the room-specific actions.
                textbutton "Leave":
                    xfill True
                    text_size 11
                    yminimum 23
                    xpadding 5
                    ypadding 2
                    action Return("leave")

                textbutton "Analyze":
                    xfill True
                    text_size 11
                    yminimum 23
                    xpadding 5
                    ypadding 2
                    action Return("analyze")

            if visible_room_options:
                viewport:
                    ymaximum int(config.screen_height * 0.68)
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vbox:
                        spacing room_option_spacing
                        for option_id, option_label in visible_room_options:
                            textbutton option_label:
                                xfill True
                                text_size room_option_font
                                yminimum room_option_height
                                xpadding 4
                                ypadding 1
                                action Return(option_id)

    modal True

screen safe_room_screen():
    # Small right-side menu matching the normal room sidebar.
    frame:
        xalign 1.0
        yalign 0.5
        xoffset -8
        xsize 176
        background Solid("#171522E8")
        padding (7, 8)
        vbox:
            spacing 3
            text "MENU" size 14 xalign 0.5
            textbutton "Leave":
                xfill True
                text_size 11
                yminimum 23
                xpadding 5
                ypadding 2
                action Return("leave")
            textbutton "Analyze":
                xfill True
                text_size 11
                yminimum 23
                xpadding 5
                ypadding 2
                action Return("analyze")
    modal True

screen music_choice_screen():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xsize 330
        ymaximum int(config.screen_height * 0.90)
        padding (12, 12)
        vbox:
            spacing 3
            text "Change (Global) Background Music" size 17 xalign 0.5
            viewport:
                ymaximum int(config.screen_height * 0.72)
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    spacing 2
                    textbutton "Music Box: Dave's Boombox":
                        text_size 12
                        yminimum 26
                        action Return("MusicBox-DaveBoomboxMotif.mp3")
                    textbutton "Trumpet: Dave's Boombox":
                        text_size 12
                        yminimum 26
                        action Return("Trumpet-DaveBoomboxMotif.mp3")
                    textbutton "Grand Piano: Dave's Boombox":
                        text_size 12
                        yminimum 26
                        action Return("GrandPiano-DaveBoomboxMotif.mp3")
                    textbutton "Electric Piano: Dave's Boombox":
                        text_size 12
                        yminimum 26
                        action Return("ElectricPiano-DaveBoomboxMotif.mp3")
                    textbutton "808Kick-Dave's Boombox":
                        text_size 12
                        yminimum 26
                        action Return("808Kick-DaveBoomboxMotif.mp3")
                    textbutton "Electric Piano: Henry Miller Theme":
                        text_size 12
                        yminimum 26
                        action Return("Electric Piano - HenryMiller Void Theme- Chopin - Waltz in A Minor - Music Box.mp3")
                    textbutton "Music Box: Henry Miller Theme":
                        text_size 12
                        yminimum 26
                        action Return("HenryMiller Void Theme- Chopin - Waltz in A Minor - Music Box.mp3")
            textbutton "Cancel":
                text_size 12
                yminimum 25
                xalign 1.0
                action Return(None)


screen prize_shop_menu_screen():
    # The Prize Ground shop has eleven entries. Keep all seven 50/50 boxes as
    # separate buttons, but use compact text and a bounded scroll area.
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xsize 310
        ymaximum int(config.screen_height * 0.90)
        background Solid("#171522F0")
        padding (11, 11)
        vbox:
            spacing 3
            text "Prize Ground Shop" size 16 xalign 0.5
            viewport:
                ymaximum int(config.screen_height * 0.76)
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    spacing 1
                    textbutton "Glock-19 (Phone Guy's wallet)":
                        xfill True
                        text_size 11
                        yminimum 23
                        action Return("glock")
                    textbutton "9mm (5 Drugs)":
                        xfill True
                        text_size 11
                        yminimum 23
                        action Return("nine_mm")
                    textbutton "Matt (Free)":
                        xfill True
                        text_size 11
                        yminimum 23
                        action Return("matt")
                    for box_number in range(7):
                        textbutton "Box (50/50)":
                            xfill True
                            text_size 11
                            yminimum 23
                            action Return("box_{}".format(box_number + 1))
                    textbutton "67 (Suicide)":
                        xfill True
                        text_size 11
                        yminimum 23
                        action Return("suicide")
            textbutton "Leave":
                xalign 1.0
                text_size 11
                yminimum 23
                action Return("leave")

# ========== ROOM SCENE LAYER ==========
label show_current_room_scene:
    if current_room == "SECURITY OFFICE" and security_office_ram["jay_kicked_out"]:
        # The player is still standing in Hallway 3; do not flash the office or Safe Room.
        scene expression room_bg.get("HALLWAY3", "images/HALLWAY3.png")
    elif current_room == "STORAGE RUOM" and persistent.storage_room_background_override:
        if renpy.loadable(persistent.storage_room_background_override):
            scene expression persistent.storage_room_background_override
        else:
            scene expression room_bg.get(current_room, "images/omnivoid.png")
    elif current_room == "PRIZE GROUND" and persistent.virgin_flag == 1 and renpy.loadable("images/MATTPRIZEGROUNDS.png"):
        scene expression "images/MATTPRIZEGROUNDS.png"
    else:
        $ selected_room_background = room_bg.get(current_room, "images/omnivoid.png")
        if renpy.loadable(selected_room_background):
            scene expression selected_room_background
        else:
            scene black

    if current_room == "PHOTO NEGATIVE ORANGE ROOM":
        show orange_overlay
        if not orange_room_pnc_spoken and renpy.loadable("images/photonegativecainane.png"):
            show expression "images/photonegativecainane.png" as room_pnc_prop at game_left
        if not orange_room_jack_spoken and renpy.loadable("images/jack.png"):
            show expression "images/jack.png" as room_jack_prop at game_right

    return

# ========== GAME FLOW ==========
label start:
    if LEGACY_VN_PROCESS:
        jump legacy_vn_start

    $ ddlc_player_name = get_ddlc_player_name()
    $ steam_player_name = get_steam_player_name()
    $ game_player_name = steam_player_name
    $ begin_main_game_session()

    # Virgin Ending is intentionally shown only after the player relaunches.
    # Clear its crash report so the normal crash narration does not interrupt it.
    if persistent.virgin_flag == 1:
        $ persistent.main_crash_report_pending = False
        $ persistent.last_crash_reason = None
        $ renpy.save_persistent()
        jump virgin_ending_game

    # Quackton's "lost your Undertale soul" line is a real persistent game state.
    # The repair interaction repeats on later launches until the player accepts.
    if persistent.undertale_soulless:
        call undertale_soulless_interaction from _call_undertale_soulless_interaction

    # Only the main game's own original/additive crash paths use this
    # persistent marker. The legacy child reports through a separate JSON file.
    if persistent.main_crash_report_pending:
        game_narrator "You crashed lets see by what"
        if persistent.last_crash_reason is not None:
            if persistent.last_crash_reason in ("trifecta", "trifecta-god"):
                game_narrator "The cause was Trifecta-God."
            elif persistent.last_crash_reason == "henry":
                game_narrator "The cause was Henry."
            elif persistent.last_crash_reason == "left":
                game_narrator "The cause was The End / Leave."
            elif persistent.last_crash_reason == "omnivoid-save-wipe":
                game_narrator "The cause was the original Omnivoid save-wipe Easter egg."
            elif persistent.last_crash_reason == "omniscience-statue":
                game_narrator "The cause was the Omniscience statue encounter."
            elif persistent.last_crash_reason == "snail-shutdown":
                game_narrator "The cause was the Immortal Snail shutdown option."
            elif persistent.last_crash_reason == "prize-box-50-50":
                game_narrator "The cause was one of the 50/50 boxes."
            elif persistent.last_crash_reason == "call-backup-matt":
                game_narrator "The cause was calling Matt for backup."
            elif persistent.last_crash_reason == "duchess-camera-goon":
                game_narrator "The cause was the Duchess Ashley camera interaction."
            elif persistent.last_crash_reason == "sand-undertable":
                game_narrator "The cause was Sand Undertable."
            else:
                game_narrator "The crash marker was: [persistent.last_crash_reason]."
        else:
            game_narrator "The main game closed without leaving a more specific crash marker."
        $ persistent.main_crash_report_pending = False
        $ persistent.last_crash_reason = None
        $ renpy.save_persistent()

    # The Virgin Ending check is handled before normal crash narration above.

    # Existing SelfAware VN save-directory detection happens before the map.
    if should_intercept_selfaware_vn_once():
        $ current_room = "EndPrimordial"
        call EndPrimordial from _call_EndPrimordial

    # Undertale save-state Easter eggs run before the normal map/gameplay.
    call undertale_startup_easter_eggs from _call_undertale_startup_easter_eggs

    if persistent.main_music_track:
        $ renpy.music.play("audio/" + persistent.main_music_track, loop=True)

    # Resume in the last map-walkable room after a normal relaunch. No random
    # encounters are rolled just because the application was restarted.
    if persistent.has_walkable_room_checkpoint and persistent.last_walkable_room in destinations and persistent.last_walkable_room not in ("MAP", "OMNIVOID", "SECURITY OFFICE"):
        $ current_room = persistent.last_walkable_room
        call show_current_room_scene from _call_show_current_room_scene
        jump room_loop

    # First launch: retain the original initial map selection.
    call screen map_screen(["CRACKDEN BRIDGE"])
    if _return == "OMNIVOID":
        jump omnivoid_room
    elif _return is not None:
        $ current_room = _return
        call show_current_room_scene from _call_show_current_room_scene_1
        call room_entered from _call_room_entered
        jump room_loop
    else:
        jump start

label after_load:
    $ ddlc_player_name = get_ddlc_player_name()
    $ steam_player_name = get_steam_player_name()
    $ game_player_name = steam_player_name
    $ begin_main_game_session()
    if persistent.virgin_flag == 1:
        $ persistent.main_crash_report_pending = False
        $ persistent.last_crash_reason = None
        $ renpy.save_persistent()
        $ renpy.block_rollback()
        jump virgin_ending_game
    if persistent.undertale_soulless:
        call undertale_soulless_interaction from _call_undertale_soulless_interaction_1
        # The interaction uses a black scene; restore the loaded room afterward.
        if current_room and current_room in room_bg:
            call show_current_room_scene from _call_show_current_room_scene_2
    call undertale_startup_easter_eggs from _call_undertale_startup_easter_eggs_1
    return

label room_loop:
    call show_current_room_scene from _call_show_current_room_scene_3
    call screen room_view
    $ game_room_action = _return
    if game_room_action in ("leave", "move_mapt"):
        jump show_map
    elif game_room_action == "analyze":
        call analyze_current_room from _call_analyze_current_room
    elif game_room_action is not None:
        $ game_previous_room = current_room
        call run_room_option(game_room_action) from _call_run_room_option
        if current_room != game_previous_room:
            call room_entered from _call_room_entered_1
    jump room_loop

label show_map:
    $ active = destinations[current_room]
    call screen map_screen(active)
    if _return == "OMNIVOID":
        jump omnivoid_room
    elif _return is not None:
        $ current_room = _return
        call show_current_room_scene from _call_show_current_room_scene_4
        call room_entered from _call_room_entered_2
    jump room_loop

# ============================================================
# START-UP INTERCEPTION: SELFAWARE VN SAVE-DIRECTORY DETECTION
# ============================================================

label EndPrimordial:
    scene black
    $ end_primordial_temp_path = download_game_temp_image(END_PRIMORDIAL_IMAGE_URL, "end_primordial_temp.jpg", "jpg")
    if end_primordial_temp_path:
        show expression renpy.displayable(end_primordial_temp_path) as end_primordial_image with dissolve
    game_the_end "How Quiat is it not you played the former one. Well welcome back then player."
    game_the_end "Now to say this project is older and mostly. Well prepared so do know, Omni Stantrap is what The Trifecta-God used here as alliece."
    if end_primordial_temp_path:
        hide end_primordial_image with dissolve
        $ delete_game_temp_image(end_primordial_temp_path)
    scene black
    return

# ============================================================
# ROOM ANALYSIS / NARRATION
# ============================================================

label analyze_current_room:
    if current_room == "ARCADE MECHANIC":
        game_narrator "As you stared into the fields the beutiful sun rays go down the field. Bearly noticible wind breezing trough, then you realize."
        game_narrator "Why the jolly green fuck!? Is there a kilometers big field with whole small hill terain in the bg inside the building!?"
    elif current_room == "BAR BAR":
        game_narrator "Ah the bar bar full of more than enough alchohol to make someone concider Featherine sexy."
    elif current_room == "BAR BATHROOM":
        game_narrator "Oh God there so many urenals here. I have a feeling Jack might blow them all up!"
        game_unknown "EMPLOY WHY ARE YOU HOLDING A FUCKING ATONIC BOMB!?"
        game_narrator "You swore you saw into a difrent reality for a moment. But you cant recal anything."
    elif current_room == "BAR DINNER":
        game_narrator "Ah the diner. Why does an failing pizza location need a diner? Now thats a question thats plain simple moronic unless, if this was not fazbenders."
        game_narrator "The same franchise which recycles food from the dumpster and cooks on a literal broken 1 potato powered light bulp."
    elif current_room == "CRACKDEN BRIDGE":
        game_narrator "As fate carried on you arrvied at the bridge."
        game_narrator "The Bridge what is it? Oh simple!"
        if renpy.loadable("images/Monica3.png"):
            show expression "images/Monica3.png" as monica_bridge at game_center
        game_monica "[ddlc_player_name] so lovely to be seeing you here again!~"
        game_narrator "Crackhead bridge thats why."
        if renpy.loadable("images/Monica2.png"):
            show expression "images/Monica2.png" as monica_bridge at game_center
        game_monica "EXCUSE ME! I will have you know i dont do crack i do Litterture and obessesive mary sue yandare motives to a being beyond my comprihention also known as [ddlc_player_name]."
        game_narrator "Go back to the doki doki parody you crawed out from."
        if renpy.loadable("images/Monica1.png"):
            show expression "images/Monica1.png" as monica_bridge at game_center
        game_monica "Fine. **Pouts**"
        hide monica_bridge
    elif current_room == "HALLWAY":
        game_narrator "Its a hallway with pngs for trash on ground."
    elif current_room == "HALLWAY2":
        game_narrator "A clean Hallway."
    elif current_room == "HALLWAY3":
        game_narrator "What the jolly green fuck is up with this hallway!?"
    elif current_room == "PHOTO NEGATIVE ORANGE ROOM":
        game_narrator "Do not question the shitshow going on here. Its the crackroom."
    elif current_room == "PLAYGROUND":
        game_narrator "Ah the playground the supplier of the crack in the entire location!"
    elif current_room == "PRIZE GROUND":
        game_narrator "Luckaly matt does not exist here."
    elif current_room == "RANDOM ROOM1":
        game_narrator "Ah the random room the lovely room is it not."
    elif current_room == "RANDOM ROOM2":
        game_narrator "The Better Random Room. Why?"
        game_narrator "The French are physically repulsed from being here they hang around in random room 1."
    elif current_room == "SECURITY OFFICE":
        game_narrator "So many tvs. What mass survalance executed by boss."
    elif current_room == "SECURITY STREET":
        game_narrator "Ah the security street, the most corrupt street."
        game_narrator "The cops are pricks the best thing you can do here is bring drugs to bribe them with."
        game_narrator "Or just do the magic trick Dave taught you."
    elif current_room == "STORAGE RUOM":
        game_narrator "... Ah teh cuckhold room with that furry standing there watching the bed like a cuck."
    elif current_room == "UNDER-BRIDGE":
        game_narrator "You feel like you are remembering something."
        game_narrator "You swore you heard sirens and a sentien gumball machine yell at you trying to wake you up."
    return

# ============================================================
# ROOM ENTRY / RANDOM ENCOUNTERS
# ============================================================

label hallway3_security_denial_shake:
    # Shake only the existing Hallway 3 background. The image is kept oversized
    # slightly so the screen edges are never exposed during the movement.
    $ hallway3_background = room_bg.get("HALLWAY3", "images/HALLWAY3.png")
    if renpy.loadable(hallway3_background):
        scene expression hallway3_background at hallway3_security_shake
        pause 2.0
        scene expression hallway3_background
    else:
        pause 2.0
    return

label security_auto_knock:
    # This temporary action appears after ten denied Security Office knocks.
    if not security_office_ram["jay_kicked_out"] or security_office_ram["attempts_after_kick"] < 10 or security_office_ram["attempts_after_kick"] >= 50:
        return

    $ current_room = "HALLWAY3"
    $ auto_knock_background = room_bg.get("HALLWAY3", "images/HALLWAY3.png")
    if renpy.loadable(auto_knock_background):
        scene expression auto_knock_background at hallway3_auto_knock_shake
    else:
        scene black

    # Stop any skip already in progress, then block both skip and click-to-advance
    # for the complete fifteen-second sequence. Restore the user's setting after.
    $ renpy.stop_skipping()
    $ previous_allow_skipping = config.allow_skipping
    $ config.allow_skipping = False
    $ renpy.pause(15.0, hard=True)
    $ config.allow_skipping = previous_allow_skipping

    $ security_office_ram["attempts_after_kick"] = 50
    $ security_office_ram["locked"] = True
    if renpy.loadable(auto_knock_background):
        scene expression auto_knock_background
    call jay_fiftieth_attempt from _call_jay_fiftieth_attempt
    return

label room_entered:
    if current_room in destinations and current_room not in ("MAP", "OMNIVOID", "SECURITY OFFICE"):
        $ persistent.last_walkable_room = current_room
        $ persistent.has_walkable_room_checkpoint = True
        $ renpy.save_persistent()

    if persistent.virgin_flag == 1 and current_room == "SECURITY STREET":
        call virgin_security_street_event from _call_virgin_security_street_event
        return

    if current_room == "SECURITY OFFICE":
        if security_office_ram["jay_kicked_out"]:
            $ security_office_ram["attempts_after_kick"] += 1
            $ current_room = "HALLWAY3"

            # The first five denials retain Jay's scripted responses.
            # Once the sixth denial locks the office, the Safe Room option is
            # permanently unlocked in Hallway 3's right-side room menu.
            # The player enters it manually; it is never an automatic reroute.
            if security_office_ram["attempts_after_kick"] == 5:
                call jay_fifth_attempt from _call_jay_fifth_attempt
            elif security_office_ram["attempts_after_kick"] == 50:
                call jay_fiftieth_attempt from _call_jay_fiftieth_attempt_1
            elif security_office_ram["attempts_after_kick"] >= 6:
                $ security_office_ram["locked"] = True
                if not persistent.safe_room_unlocked:
                    $ persistent.safe_room_unlocked = True
                    $ renpy.save_persistent()

            call hallway3_security_denial_shake from _call_hallway3_security_denial_shake
            return
        elif not security_office_ram["first_entry_seen"]:
            $ security_office_ram["first_entry_seen"] = True
            call security_office_first_entry from _call_security_office_first_entry

    # Each encounter receives an independent roll on every room movement.
    # Independent checks allow more than one encounter to stack in a move.
    if renpy.random.randint(1, PC_RANDOM_CHANCE) == 1:
        call random_interaction_pc from _call_random_interaction_pc
    if renpy.random.randint(1, OMNISCIENCE_RANDOM_CHANCE) == 1:
        call random_encounter_omniscience_statue from _call_random_encounter_omniscience_statue
    if detect_doom_for_main_game() and renpy.random.randint(1, 50) == 1:
        call random_encounter_doom_image from _call_random_encounter_doom_image
    if renpy.random.randint(1, THINKING_CUBES_RANDOM_CHANCE) == 1:
        call random_encounter_thinking_cubes from _call_random_encounter_thinking_cubes
    return

label random_interaction_pc:
    game_narrator "You swore you just saw an purpleish/magenta stick figure make his way to you."
    if renpy.loadable("images/pc.png"):
        show expression "images/pc.png" as random_pc at game_center with dissolve
    game_pc "YOU COCK SUCKING WHORE!!! YOU LEFT ME FOR THAT THING!!! YOU FUCKING WHORRE!!!"
    game_narrator "The stickfigure fleed holding back tiers"
    hide random_pc with dissolve
    return

label random_encounter_omniscience_statue:
    if renpy.loadable("images/primordialomnisciaconceptart.png"):
        show expression "images/primordialomnisciaconceptart.png" as omniscience_statue at game_center with dissolve
    game_narrator "You stare at a statue of a curvy 9th dimensional entity taken form in the 3rd"
    menu:
        "Leave it alone":
            game_narrator "The statue dissapears next moment leaving you alone"
        "have sex with it":
            game_narrator "You are a total dumbfuck. I cant even narrate much."
            game_omniscience "As your eyes start to strain from the beutiful statue you stare at. Heart starts to speed up and blood starts to gather."
            game_omniscience "You start to aproche the statue hand going to your weistband."
            game_omniscience "Then the statue looks directly into your eyes."
            game_omniscience "Hands slowly move over to your cheeks leaning in~."
            game_omniscience "You get your head torn off."
            $ persistent.last_crash_reason = "omniscience-statue"
            $ persistent.main_crash_report_pending = True
            $ renpy.save_persistent()
            $ renpy.quit(status=1, save=False)
        "call Omniscience out":
            call omniscience_lore_conversation from _call_omniscience_lore_conversation
    hide omniscience_statue
    return

label omniscience_lore_conversation:
    hide omniscience_statue
    if renpy.loadable("images/primordialomnisciaconceptart.png"):
        show expression "images/primordialomnisciaconceptart.png" as omniscience_lore at game_omniscience_zoom
    game_omniscience "Ah the realms intresting places are they not but i guess ur not here for the layer details."
    menu:
        "What are the primrodials why those 5 concepts":
            game_omniscience "Ah Simple Suger the 5 concepts are the fundamental 5 foundations of any reality wheter you realize it or not. Every reality every world even the real one bear same 5 foundation besides The Divine Creator."
            game_omniscience "We got the 5 base concepts you chould say must exist so it can exist"
            game_omniscience "Omnipotence the very origin of all forms of energy power weakness victory limitation or weakness"
            game_omniscience "Omniscience the knowedge of all of sentient life inteligence even beings who work of instinct require that foundation"
            game_omniscience "Omnipresence ah omnipresence is presence motion weight if u will and gravity in a sense like how everything is positined not to nuke a solar system by accident"
            game_omniscience "Creation the most obvious the start of life the start of planets stars and reality as its known and so much more like death and ending"
            game_omniscience "Finally the end which is obviously death, existance errasure something breaking, creation and birth"
            game_omniscience "why did i say that on interlaping lesser concepts cuz love its only natural the 5 foundation use each other"
            game_omniscience "same for end and creation they are vague but that powerful you can end the lack of something or create the lack of something and so much more xyz ofc love"
        "Why is there no logic primordial or such or genisis":
            game_omniscience "Because logic is an concept of omniscience and not just that its most importantly said a mortal concept to comprihend how everything is designed with a purpus than raw meaningless chaos if you will."
        "What is genisis primordial and creation primordial":
            game_omniscience "Bloody hell this will be an eternal quiestion unsuprising but annoying. When you try to live in the moment and ignore the fact you know everything because free will is an illusion."
            game_omniscience "Here cupcake of the info, genisis and creation are one thing they mean the same thing genisis is literally the word used in The Bible of everything at the begining at creation"
            game_omniscience "No suprise geniesis and creation are both valid naming conventions both mean one thingin the end"
    hide omniscience_lore
    return

label random_encounter_doom_image:
    if renpy.loadable("images/image.png1111111111.png"):
        show expression "images/image.png1111111111.png" as doom_random_image at game_ashley_zoom with dissolve
        pause
        hide doom_random_image with dissolve
    return

label random_encounter_thinking_cubes:
    if renpy.loadable("images/thinkingcubes.png"):
        show expression "images/thinkingcubes.png" as thinking_cubes at game_center with dissolve
    game_omni "Wont it be funny if i write an entire 50 page essay of most undertale interactions"
    game_omni "who knows i might had done you wont know."
    game_omni "im Trifecta-God btw"
    hide thinking_cubes
    return

# ============================================================
# ROOM OPTION ROUTER
# ============================================================

label run_room_option(action):
    if action == "call_french":
        call call_the_french from _call_call_the_french
    elif action == "call_penguins":
        call call_the_penguins from _call_call_the_penguins
    elif action == "immortal_snail":
        call immortal_snail_event from _call_immortal_snail_event
    elif action == "call_box_god":
        call box_god_event from _call_box_god_event
    elif action == "storage_shoot_furry":
        call storage_shoot_furry from _call_storage_shoot_furry
    elif action == "storage_white_room":
        call storage_white_room from _call_storage_white_room
    elif action == "storage_suicide":
        call storage_suicide from _call_storage_suicide
    elif action == "storage_mother":
        call storage_parent_event("mother") from _call_storage_parent_event
    elif action == "storage_father":
        call storage_parent_event("father") from _call_storage_parent_event_1
    elif action == "storage_dropkick":
        call storage_dropkick from _call_storage_dropkick
    elif action == "storage_matt":
        call storage_matt_event from _call_storage_matt_event
    elif action == "prize_shop":
        call prize_ground_shop from _call_prize_ground_shop
    elif action == "prize_toddler":
        call prize_dropkick_toddler from _call_prize_dropkick_toddler
    elif action == "prize_ground":
        call prize_investigate_ground from _call_prize_investigate_ground
    elif action == "prize_music":
        call prize_change_music from _call_prize_change_music
    elif action == "crack_joke":
        call crack_joke from _call_crack_joke
    elif action == "steal_crack":
        call steal_crack from _call_steal_crack
    elif action == "mock_cops":
        call security_mock_cops from _call_security_mock_cops
    elif action == "bribe_cops":
        call security_bribe_cops from _call_security_bribe_cops
    elif action == "kill_cops":
        call security_kill_cops from _call_security_kill_cops
    elif action == "call_backup":
        call security_call_backup from _call_security_call_backup
    elif action == "cop_shop":
        call security_cop_shop from _call_security_cop_shop
    elif action == "security_cameras":
        call security_look_at_cameras from _call_security_look_at_cameras
    elif action == "security_wallet":
        call security_steal_wallet from _call_security_steal_wallet
    elif action == "security_jay":
        call security_summon_jay from _call_security_summon_jay
    elif action == "security_auto_knock":
        call security_auto_knock from _call_security_auto_knock
    elif action == "enter_safe_room":
        if current_room == "HALLWAY3" and persistent.safe_room_unlocked:
            call safe_room_sequence from _call_safe_room_sequence
    elif action == "bridge_smoke":
        call bridge_smoke from _call_bridge_smoke
    elif action == "bridge_monica":
        call bridge_call_monica from _call_bridge_call_monica
    elif action == "bar_job":
        call bar_dinner_job from _call_bar_dinner_job
    elif action == "work_bar":
        call work_the_bar from _call_work_the_bar
    elif action == "pnc_crack":
        call pnc_stop_crack from _call_pnc_stop_crack
    elif action == "talk_jack":
        call talk_to_jack from _call_talk_to_jack
    elif action == "talk_pnc":
        call talk_to_pnc from _call_talk_to_pnc
    elif action == "arcade_rest":
        call arcade_flipside_ending from _call_arcade_flipside_ending
    return

# ============================================================
# RANDOM ROOM 1 / 2
# ============================================================

label call_the_french:
    game_narrator "You say the french suck. a nearby frenchie walked up to you. Then spoke in perfect english no accent."
    if renpy.loadable("images/frenchman-avec-des-baguettes-françaises-880756191.jpg"):
        show expression "images/frenchman-avec-des-baguettes-françaises-880756191.jpg" as frenchman at game_center
    game_frenchie "Yes."
    hide frenchman
    game_narrator "The Frenchie returned to the spot he was in, outside of player view."
    return

label undertale_startup_easter_eggs:
    $ undertale_state = read_undertale_save_state()
    if undertale_state is None:
        return

    # Omega Flowey takes priority and interrupts the normal VN startup.
    if undertale_state["omega_flowey_active"]:
        if persistent.undertale_omega_neutral_requested:
            game_trifecta "lisecen bud the boss fight is easy you got infinite lifes on top beat it real quick and come back"
            $ undertale_launch_result = launch_undertale_game()
            if undertale_launch_result:
                $ persistent.main_game_session_active = False
                $ renpy.save_persistent()
                $ renpy.quit(save=False)
            else:
                $ persistent.undertale_omega_neutral_requested = False
                $ renpy.save_persistent()
                $ renpy.notify("Undertale could not be launched automatically. Check its installation or launch it manually.")
            return

        game_trifecta "ah the flower got 6 souls how about i help you out."
        game_trifecta "what are you doing neutral or pacifist"
        menu:
            "neutral":
                game_trifecta "hmmm ok then resume fighting him"
                game_trifecta "beat him then come back"
                $ persistent.undertale_omega_neutral_requested = True
                $ renpy.save_persistent()
                $ undertale_launch_result = launch_undertale_game()
                if undertale_launch_result:
                    $ persistent.main_game_session_active = False
                    $ renpy.save_persistent()
                    $ renpy.quit(save=False)
                else:
                    $ persistent.undertale_omega_neutral_requested = False
                    $ renpy.save_persistent()
                    $ renpy.notify("Undertale could not be launched automatically. Check its installation or launch it manually.")
            "pacifist":
                game_trifecta "want me to skip it for you?"
                menu:
                    "yes":
                        game_trifecta "great"
                        $ undertale_omega_skip_ok = skip_omega_flowey_encounter(undertale_state["save_dir"])
                        if undertale_omega_skip_ok:
                            $ persistent.undertale_omega_neutral_requested = False
                            $ persistent.undertale_omega_skip_applied = True
                            $ mark_undertale_event_seen(undertale_state["save_id"], "omega_flowey_post")
                            $ renpy.notify("Omega Flowey's FFFFF fight state is marked finished. Existing True Pacifist prerequisites remain unchanged.")
                        else:
                            $ renpy.notify("The Omega Flowey save update failed. No fallback save rewrite was attempted.")
                    "no":
                        game_trifecta "ok then carry on"
        return

    # If the player returned after beating Omega Flowey, use the actual
    # Flowey INI outcome. Do not assume "spared" when neither result is set.
    if undertale_state["has_file8"] and undertale_state["omega_flowey_soul_stage"] >= 7 and not persistent.undertale_omega_skip_applied:
        if not undertale_event_seen(undertale_state["save_id"], "omega_flowey_post"):
            if undertale_state["flowey_killed"]:
                game_trifecta "respectable choise is it not."
                $ mark_undertale_event_seen(undertale_state["save_id"], "omega_flowey_post")
                $ persistent.undertale_omega_neutral_requested = False
                $ renpy.save_persistent()
            elif undertale_state["flowey_spared"]:
                game_trifecta "intresting you spared him. Carry on."
                $ mark_undertale_event_seen(undertale_state["save_id"], "omega_flowey_post")
                $ persistent.undertale_omega_neutral_requested = False
                $ renpy.save_persistent()

    # Toriel: Genocide is detected from the completed Ruins kill counter and
    # the post-Toriel plot stage; otherwise use her actual status flag.
    if undertale_state["plot"] >= 25:
        if undertale_state["genocide_ruins"] and undertale_state["toriel_state"] == 4:
            if not undertale_event_seen(undertale_state["save_id"], "toriel_genocide"):
                game_trifecta "ah geno it seems you are done with ruins already"
                $ mark_undertale_event_seen(undertale_state["save_id"], "toriel_genocide")
        elif undertale_state["toriel_state"] == 5:
            if not undertale_event_seen(undertale_state["save_id"], "toriel_spared"):
                game_trifecta "the tutorial named Toriel pun name is it not."
                game_trifecta "carry on"
                $ mark_undertale_event_seen(undertale_state["save_id"], "toriel_spared")
        elif undertale_state["toriel_state"] == 4:
            if not undertale_event_seen(undertale_state["save_id"], "toriel_killed"):
                game_trifecta "hmmm dont see what the point it was"
                $ mark_undertale_event_seen(undertale_state["save_id"], "toriel_killed")

    # Papyrus: flag 67 stores the capture/death/spare outcome, flag 88
    # stores completed date/hangout progression, and flag 66 determines
    # whether the encounter was romantic or platonic.
    if undertale_state["papyrus_state"] == -1:
        if not undertale_event_seen(undertale_state["save_id"], "papyrus_captured_1"):
            game_trifecta "everyone starts from somehwere"
            $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_captured_1")
    elif undertale_state["papyrus_state"] == -2:
        if not undertale_event_seen(undertale_state["save_id"], "papyrus_captured_2"):
            game_trifecta "1st time skill issue 2nd time a suspected pattern"
            $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_captured_2")
    elif undertale_state["papyrus_state"] == -3:
        if not undertale_event_seen(undertale_state["save_id"], "papyrus_captured_3"):
            game_trifecta "1st time skill isuse 2nd time suspected pattern 3rd time your doing it on purpus or actual evident skill issue or newbie to the game"
            $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_captured_3")

    if undertale_state["plot"] >= 101:
        if (undertale_state["genocide_ruins"] and undertale_state["genocide_snowdin"]
                and undertale_state["papyrus_state"] == 1):
            if not undertale_event_seen(undertale_state["save_id"], "papyrus_genocide"):
                game_trifecta "im speaking from assumption this is genuent easter egg finding or tutorial not source ocde reading btw thats why this text is so long and left like that even thou it wont fit in normal message box btw jsut to let u know reader"
                game_trifecta "hmmm genocide evident"
                $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_genocide")
        elif undertale_state["papyrus_state"] == 1:
            if not undertale_event_seen(undertale_state["save_id"], "papyrus_killed"):
                game_trifecta "im not gonna reset ur save file"
                $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_killed")
        elif (undertale_state["papyrus_state"] == 0
                and undertale_state["papyrus_date_progress"] == 4):
            if undertale_state["papyrus_flirted"] == 1:
                if not undertale_event_seen(undertale_state["save_id"], "papyrus_dated"):
                    game_trifecta "God dammit this got so many flags"
                    game_trifecta "... il delete that flag"
                    $ undertale_papyrus_update_ok = update_papyrus_date_to_platonic(undertale_state["save_dir"])
                    if undertale_papyrus_update_ok:
                        $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_dated")
                        $ renpy.notify("Papyrus's romantic flag was changed to the platonic encounter. All other Undertale flags were preserved.")
                    else:
                        $ renpy.notify("Papyrus's romantic flag could not be changed; no other Undertale flags were modified.")
            elif not undertale_event_seen(undertale_state["save_id"], "papyrus_spared"):
                game_trifecta "God dammit this got so many flags"
                game_trifecta "carry on"
                $ mark_undertale_event_seen(undertale_state["save_id"], "papyrus_spared")

    # Undyne: status 1 = killed, status 2 = spared but left without water.
    # Status 0 with a completed fight and dating progression indicates the
    # water-rescued branch; otherwise it is the ordinary spared reaction.
    if undertale_state["plot"] >= 122:
        if undertale_state["undyne_undying_state"] == 1:
            if not undertale_event_seen(undertale_state["save_id"], "undyne_genocide"):
                game_trifecta "annoying fight what to be said what you want me to say here"
                $ mark_undertale_event_seen(undertale_state["save_id"], "undyne_genocide")
        elif undertale_state["undyne_state"] == 1:
            if not undertale_event_seen(undertale_state["save_id"], "undyne_killed"):
                game_trifecta "oh double kill both alphys and undyne are dying"
                $ mark_undertale_event_seen(undertale_state["save_id"], "undyne_killed")
        elif undertale_state["undyne_state"] == 2:
            if not undertale_event_seen(undertale_state["save_id"], "undyne_dehydrated"):
                game_trifecta "idiotic on her was it not"
                $ mark_undertale_event_seen(undertale_state["save_id"], "undyne_dehydrated")
        elif undertale_state["fought_undyne"] == 1 and undertale_state["undyne_state"] == 0:
            if undertale_state["undyne_date_progress"] > 0:
                if not undertale_event_seen(undertale_state["save_id"], "undyne_water_saved"):
                    game_trifecta "let her leave in shame of the after effects of her fruitless pursuet"
                    $ mark_undertale_event_seen(undertale_state["save_id"], "undyne_water_saved")
            elif not undertale_event_seen(undertale_state["save_id"], "undyne_spared"):
                game_trifecta "hmmm fucking how"
                $ mark_undertale_event_seen(undertale_state["save_id"], "undyne_spared")

    # Alphys / True Lab: detect entry/progression through flags 481..492,
    # completed_truelab (480), or the completed Alphys progression (493 == 12).
    if undertale_state["true_lab_started"] or undertale_state["dated_alphys"] == 12:
        if not undertale_event_seen(undertale_state["save_id"], "alphys_true_lab"):
            game_trifecta "the true lab the home of amalgamites and blue haired mentally retarded karens"
            game_trifecta "oh wait i was not meant to say that here..."
            game_trifecta "wait this is my visual novel and im god here why do i care"
            $ mark_undertale_event_seen(undertale_state["save_id"], "alphys_true_lab")

    # Mettaton EX: do not mislabel the Genocide Mettaton NEO encounter as EX.
    if undertale_state["plot"] >= 199 and undertale_state["hotland_kills"] < 40:
        if undertale_state["mettaton_state"] == 1:
            if not undertale_event_seen(undertale_state["save_id"], "mettaton_ex_killed"):
                game_trifecta "whats the point welp hope you enjoy your portal warm pocket pusys now"
                $ mark_undertale_event_seen(undertale_state["save_id"], "mettaton_ex_killed")
        elif not undertale_event_seen(undertale_state["save_id"], "mettaton_ex_beaten"):
            game_trifecta "ah your mr popular now it seems"
            $ mark_undertale_event_seen(undertale_state["save_id"], "mettaton_ex_beaten")

    # Sans's post-fight flag is only set after the Genocide battle is won.
    if undertale_state["sans_dunked_on"] == 1:
        if not undertale_event_seen(undertale_state["save_id"], "sans_genocide_win"):
            game_trifecta "congrats u beat him not so hard is it not"
            $ mark_undertale_event_seen(undertale_state["save_id"], "sans_genocide_win")

    # Asgore: Flowey's INI records his suicide separately from the normal
    # killed flag. Check Genocide first, then suicide, then ordinary death.
    if undertale_state["plot"] >= 206:
        if (undertale_state["full_genocide_progress"] and
                undertale_state["asgore_killed"] == 1):
            if not undertale_event_seen(undertale_state["save_id"], "asgore_genocide"):
                game_trifecta "that was idiotic to crash after killing him that is idiotic"
                $ mark_undertale_event_seen(undertale_state["save_id"], "asgore_genocide")
        elif undertale_state["asgore_suicided"]:
            if not undertale_event_seen(undertale_state["save_id"], "asgore_suicide"):
                game_trifecta "... he can comit suicide the fuck ok not even in character but actual irl author moment"
                game_trifecta "since when he killed himself the fuck i had not played undertale in so fucking much time"
                game_trifecta "either way im not testing these its 3 fucking am by the time writing this and testnig everything and finishing"
                game_trifecta "ai only helps so much"
                $ mark_undertale_event_seen(undertale_state["save_id"], "asgore_suicide")
        elif undertale_state["asgore_killed"] == 1:
            if not undertale_event_seen(undertale_state["save_id"], "asgore_killed"):
                game_trifecta "ok normal timeline it seems"
                $ mark_undertale_event_seen(undertale_state["save_id"], "asgore_killed")

    # Chara / erased world / sold soul. These two marker files are separate
    # from file0 and from VN2's own Quackton soulless flag.
    if undertale_state["world_erased"] or undertale_state["soul_sold"]:
        if not undertale_event_seen(undertale_state["save_id"], "chara_genocide"):
            game_trifecta "took ur soul dint she what alittle bastard."
            game_trifecta "did i say she is my favorite?"
            game_trifecta "well she is."
            $ mark_undertale_event_seen(undertale_state["save_id"], "chara_genocide")

    if undertale_state["world_erased"]:
        if not undertale_event_seen(undertale_state["save_id"], "genocide_world_reset_prompt"):
            game_trifecta "i see your geno ended the entire world of undertale gone"
            game_trifecta "want me to reset it for u so u keep ur soul"
            menu:
                "yes":
                    $ undertale_reset_ok = reset_undertale_world_keep_soul(undertale_state["save_dir"])
                    if undertale_reset_ok:
                        $ mark_undertale_event_seen(undertale_state["save_id"], "genocide_world_reset_prompt")
                        $ renpy.notify("Undertale's erased-world and sold-soul markers were removed. All other save files were left untouched.")
                    else:
                        $ renpy.notify("Undertale's world markers could not both be removed. Other save data was not modified.")
                "no":
                    $ mark_undertale_event_seen(undertale_state["save_id"], "genocide_world_reset_prompt")

    # Actual Undertale soulless state (system_information_963) is separate from
    # the VN2 Quackton gag state (persistent.undertale_soulless).
    # Re-check the marker on disk because the world-reset choice above may
    # have removed it during this same startup interaction.
    if os.path.isfile(os.path.join(undertale_state["save_dir"], "system_information_963")):
        call undertale_external_soulless_interaction(undertale_state["save_dir"]) from _call_undertale_external_soulless_interaction

    return

label undertale_external_soulless_interaction(save_dir):
    game_trifecta "soulless hmmm. want Daddy Omni to fix it"
    menu:
        "Yes daddy~":
            game_trifecta "bam done"
            $ undertale_soul_restored = restore_undertale_external_soul(save_dir)
            if undertale_soul_restored:
                $ renpy.notify("Undertale's sold-soul marker was removed. All other Undertale save data was left untouched.")
            else:
                $ renpy.notify("Undertale's sold-soul marker could not be removed.")
        "Genuently why the fuck":
            game_trifecta "fair point"
            game_trifecta "DO"
            game_trifecta "YOU"
            game_trifecta "WANT"
            game_trifecta "ME"
            game_trifecta "TO"
            game_trifecta "RETURN"
            game_trifecta "YOUR"
            game_trifecta "SOUL"
            game_trifecta "OR"
            game_trifecta "NO"
            menu:
                "yes":
                    game_trifecta "bam done"
                    $ undertale_soul_restored = restore_undertale_external_soul(save_dir)
                    if undertale_soul_restored:
                        $ renpy.notify("Undertale's sold-soul marker was removed. All other Undertale save data was left untouched.")
                    else:
                        $ renpy.notify("Undertale's sold-soul marker could not be removed.")
                "no":
                    game_trifecta "... intresting guy u are"
        "no":
            pass
    return

label undertale_soulless_interaction:
    $ renpy.block_rollback()
    scene black
    game_trifecta "Soulless hmmm. want Daddy Omni to fix it"
    menu:
        "Yes daddy~":
            game_trifecta "bam done"
            $ persistent.undertale_soulless = False
            $ renpy.save_persistent()
        "Genuently why the fuck":
            game_trifecta "fair point"
            game_trifecta "DO"
            game_trifecta "YOU"
            game_trifecta "WANT"
            game_trifecta "ME"
            game_trifecta "TO"
            game_trifecta "RETURN"
            game_trifecta "YOUR"
            game_trifecta "SOUL"
            game_trifecta "OR"
            game_trifecta "NO"
            menu:
                "yes":
                    game_trifecta "bam done"
                    $ persistent.undertale_soulless = False
                    $ renpy.save_persistent()
                "no":
                    game_trifecta "... intresting guy u are"
        "no":
            pass
    return


label call_the_penguins:
    game_narrator "You ask if there is any number one fish salseman of 1979."
    if renpy.loadable("images/spamtongspamtonpenquin1.png"):
        show expression "images/spamtongspamtonpenquin1.png" as penguin at game_center
    game_penguin "Wenk wenk wenk [[WENK WENK!!!]]!"
    if renpy.loadable("images/spamtongspamtonpenquin2.png"):
        show expression "images/spamtongspamtonpenquin2.png" as penguin at game_center
    game_penguin "Wenk wenk wenk [[Wenk]]"
    if renpy.loadable("images/spamtongspamtonpenquin3.png"):
        show expression "images/spamtongspamtonpenquin3.png" as penguin at game_penguin_nazi
    game_penguin "WENK!"
    game_narrator "The Penquin left. You feel like you lost your undertale soul. You thouth that might had been needed but to late to undo it now."
    # The joke is now mechanically true inside this VN. Persist immediately so
    # leaving/crashing after the encounter cannot silently undo the soulless state.
    $ persistent.undertale_soulless = True
    $ renpy.save_persistent()
    hide penguin
    return

label immortal_snail_event:
    if renpy.loadable("images/snail.png"):
        show expression "images/snail.png" as immortal_snail at game_center
    game_narrator "You found a snail trapped in a jar. Do you open it, leave it be or cum inside it?"
    menu:
        "Open the jar":
            game_narrator "congratulation all of my friends!!! This guy is a total dumbass."
            if renpy.loadable("images/snailgun.png"):
                show expression "images/snailgun.png" as immortal_snail at game_center
            game_narrator "The snail floated up, pulled up a glock 19. Then shot you."
            scene black
            game_narrator "You woke up in storage ruom."
            game_narrator "You feel like your feet are being licked to open your eyes to see the furry licking them."
            if renpy.loadable("images/furrybit.png"):
                show expression "images/furrybit.png" as snail_furry at game_center
            game_narrator "You kick the furry squire in the nose making it go back to the chair."
            hide snail_furry
            $ current_room = "STORAGE RUOM"
        "Leave it be":
            game_narrator "You leave it alone."
        "cum inside it":
            game_narrator "The player proceded to shut down his computer."
            # CHATGBT LEGIT MADE SHUTDOWN CODE IN HERE I FIXED IT BUT FUCKING HELL MATE
            game_narrator "Im being told that might be maknig this vn a virus, Soooo. The Game closed itself."
            $ persistent.last_crash_reason = "snail-shutdown"
            $ persistent.main_crash_report_pending = True
            $ renpy.save_persistent()
            $ renpy.quit(status=1, save=False)
    hide immortal_snail
    return

label box_god_event:
    game_narrator "As you call uppon the divi-"
    if renpy.loadable("images/abrahamicstylegodbod.png"):
        show expression "images/abrahamicstylegodbod.png" as box_god_sprite at game_center
    game_box "Sibidi sibidi sibidi dop yea yea di di"
    game_box "sibidi sibidi dop dop"
    game_box "skibidi skibidi di di"
    menu:
        "Kneel before your new god":
            call box_god_ending(True) from _call_box_god_ending
        "Ask for lore":
            game_box "Sibi. (Clears Trouth)"
            game_box "Im an Abrahabic God style Box. I been there before creation i been after it, all powerful, all knowing and ever so present at every point in and out aka omnipresent."
            game_box "And as my name suggest fully transended."
            game_box "Now for the price of asking you will become one of mine."
            $ persistent.box_lore_ending_achieved = True
            call box_god_ending(False) from _call_box_god_ending_1
        "Kill yourself":
            call hospital_ending from _call_hospital_ending
        "Shii twin misclick.":
            if renpy.loadable("images/abrahamicstylegodbodok.png"):
                show expression "images/abrahamicstylegodbodok.png" as box_god_sprite at game_center
            game_box "Ok."
    hide box_god_sprite
    return

label box_god_ending(fast=False):
    # Ren'Py does not play animated GIF files as animated images.
    # Use the existing Box God sprite for this ending instead of downloading/decoding a GIF.
    if renpy.loadable("images/abrahamicstylegodbod.png"):
        show expression "images/abrahamicstylegodbod.png" as box_god_ending_image at game_document_center with dissolve
        if fast:
            pause 1.0
        else:
            pause 3.0
        hide box_god_ending_image with dissolve

    game_narrator "Box ending achived"
    $ renpy.quit(status=0, save=True)

# ============================================================
# STORAGE ROOM
# ============================================================

label storage_shoot_furry:
    game_narrator "You shoot the furry."
    game_narrator "It lived. (Sadly)"
    return

label storage_white_room:
    game_narrator "You whip out your cock and masterbathe to asset dominance."
    $ persistent.storage_room_background_override = "images/STORAGE RUOM - Copy.png"
    call show_current_room_scene from _call_show_current_room_scene_5
    game_narrator "The Room is pure white now."
    game_narrator "Good job jackass."
    game_narrator "Do you A. Clean it. Or B. Leave it be"
    menu:
        "Clean It":
            $ persistent.storage_room_background_override = None
            call show_current_room_scene from _call_show_current_room_scene_6
            game_narrator "The room gets put back to normal image/pernamently changed flag"
        "Leave It Be":
            $ persistent.storage_room_background_override = "images/STORAGE RUOM - Copy.png"
            call show_current_room_scene from _call_show_current_room_scene_7
            game_narrator "The room cannot stop being white from now on"
    return

label storage_suicide:
    scene black
    game_narrator "You wake up in UNDER-BRIDGE to the smell of duner kebab."
    game_sand "fast food, fast travel."
    $ current_room = "UNDER-BRIDGE"
    return

label storage_parent_event(parent):
    scene black
    game_narrator "Black screen."
    if parent == "mother":
        $ persistent.storage_mother_option_used = True
        game_narrator "You proceded to have hate fulled intercouse with the furry's mother."
    else:
        $ persistent.storage_father_option_used = True
        game_narrator "Like Barley does, you proceded to have sex with the furry's father"
        game_narrator "Getting all up inside him."
    game_narrator "You asserted dominance over the furry."
    if persistent.storage_mother_option_used and persistent.storage_father_option_used:
        game_narrator "After having sex with both the parents of the furry."
        game_narrator "You feel like you have gonaria now."
        $ persistent.storage_room_background_override = "images/STORAGE RUOM - cry.png"
    return

label storage_dropkick:
    game_narrator "You try to drop kick the furry."
    game_narrator "But then you remember the furry is part of the background."
    game_narrator "You drop kick the background"
    $ persistent.storage_room_background_override = "images/omnivoid.png"
    return

label storage_matt_event:
    if renpy.loadable("images/MATT.png"):
        show expression "images/MATT.png" as matt_storage at game_center
    game_narrator "You can feel the smell of virgin."
    game_matt "HEY! ITS ME MATT! EVERYBODY LOVES ME!"
    game_dave "GAH THE VIGRIN!"
    game_narrator "The sheer presence of the virgin sudden arival you wake up."
    hide matt_storage
    call hospital_ending from _call_hospital_ending_1
    return

# ============================================================
# PRIZE GROUND / MUSIC / SHOP / VIRGIN ENDING
# ============================================================

label prize_investigate_ground:
    game_narrator "Hmmmmmmmm"
    game_narrator "The ground is made of ground."
    game_narrator "And Sand."
    if renpy.loadable("images/sandundertable.png"):
        show expression "images/sandundertable.png" as sand_prize at game_sand_fixed
    game_sand "hey kiddo enough digging around, i tend to get on everything. Especially under the table."
    hide sand_prize
    game_narrator "The Entity making up the very foundational existance (besides primordials) made a shitty sand pun, based on its name."
    game_narrator "You swore you heard a papyrus yell from the playground, that the pun sucked."
    return

label prize_dropkick_toddler:
    game_narrator "You stare as an unsuspecting toddler made its way towards the prize ground."
    game_narrator "You remember what Dave taught you."
    game_dave "Remember Old Sport, if you see a toddler aproching you. Simply stab it to ensure its not an evil murder toad."
    $ toddler_art = "images/uglylittleshitsatanindiscusebullshitshsdfjlsdflhjsdfjkfsdkjfsdkjfsdkjhfsdkjbsdfkjbsdfbkjfsdkjbsdfbkjfsdbkjuglylittleshitsatanindiscusebullshitshsdfjlsdflhjsdfjkfsdkjfsdkjfsd.webp"
    if renpy.loadable(toddler_art):
        show expression toddler_art as demon_toddler at game_center
    game_narrator "You charge leaping slamming both your feet into the toddler's head"
    if renpy.loadable(toddler_art):
        hide demon_toddler
        # Keep the SAME toddler sprite for the transformation. The red blurred
        # duplicate creates the glow and the foreground copy shakes hard.
        show expression toddler_art as demon_toddler_glow at game_toddler_red_glow
        show expression toddler_art as demon_toddler_red at game_toddler_red_shake
    # Phone Guy uses the right-aiming artwork at the far left so he points
    # inward toward the transformed toddler, rather than off-screen.
    if renpy.loadable("images/fgesrfdsdsf-right.png"):
        show expression "images/fgesrfdsdsf-right.png" as phone_guy_toddler at game_phone_far_left
    game_narrator "The Toddler turned into a stock image of the devil. Only for Phone Guy to arrive and shot it."
    game_phone_guy "Annoying demons, always trying to steal fazbender rightfully owned souls."
    hide demon_toddler_glow
    hide demon_toddler_red
    hide demon_toddler
    hide phone_guy_toddler
    return

label prize_change_music:
    call screen music_choice_screen
    $ chosen_music = _return
    if chosen_music:
        $ persistent.main_music_track = chosen_music
        $ renpy.save_persistent()
        $ renpy.music.play("audio/" + chosen_music, loop=True, fadeout=0.5, fadein=0.5)
    return

label prize_ground_shop:
    game_narrator "You aproche the music box with no puppet to tear off your testicals."
    game_narrator "Why i say no puppet, because fazbender budget is so fucking low it cant afford the basic puppet model."
    call screen prize_shop_menu_screen
    $ prize_shop_choice = _return

    if prize_shop_choice == "glock":
        if security_office_ram["phone_guy_wallet_stolen"]:
            $ persistent.owned_glock = True
            game_narrator "You purchase Glock-19 using Phone Guy's wallet."
        else:
            game_narrator "You need Phone Guy's wallet."
    elif prize_shop_choice == "nine_mm":
        if persistent.crack_number_flag >= 5:
            $ persistent.owned_9mm = True
            game_narrator "You purchase 9mm using 5 drug flags."
        else:
            game_narrator "You need 5 drug flags."
    elif prize_shop_choice == "matt":
        call virgin_ending_sequence from _call_virgin_ending_sequence
    elif prize_shop_choice and prize_shop_choice.startswith("box_"):
        $ selected_box_number = int(prize_shop_choice.split("_", 1)[1])
        call prize_box_chance(selected_box_number) from _call_prize_box_chance
    elif prize_shop_choice == "suicide":
        call hospital_ending from _call_hospital_ending_2

    return

label prize_box_chance(box_number):
    # Every one of the seven separately selectable boxes gets a fresh,
    # independent integer roll: 1-50 crashes, 51-100 does nothing.
    $ prize_box_roll = renpy.random.randint(1, 100)
    $ renpy.log("Prize Ground Box {}: roll {} (crash on 1-50).".format(box_number, prize_box_roll))
    if prize_box_roll <= 50:
        game_narrator "The box had a 50/50 chance. Your game crashes."
        $ persistent.last_crash_reason = "prize-box-50-50"
        $ persistent.main_crash_report_pending = True
        $ renpy.save_persistent()
        $ renpy.quit(status=1, save=False)
    else:
        game_narrator "Nothing happens."
    return

label virgin_ending_sequence:
    # MATTPRIZEGROUNDS.png already contains Matt; do not overlay MATT.png.
    if renpy.loadable("images/MATTPRIZEGROUNDS.png"):
        scene expression "images/MATTPRIZEGROUNDS.png" with dissolve
    else:
        scene black
    game_narrator "You purchase Matt."
    game_matt "HI! ITS ME, MATT! EVERYBODY LOVES ME!"
    game_dave "GAH OLD SPORT WHY!?"
    game_matt "FUN VIRGIN FACT! THIS TAKES IN AN ALTERNATIVE CONSTRUCT OF REALM ENTIRELY DESIGNED AFTER INJESTING THAT KETCHUP BOTTLE ABONAMATION!"
    game_matt "AS RESULT THEY ARE OFFICIALLY 2 TOTALITIES WHICH ARE FULLY CONSTRUCTED DOWN TO THE PROGRAM CODE BY RANDOM PARODY CHARACTERS!"
    game_pc "GAH THE VIRGINITY!"
    game_narrator "You straight up die. Dont even wake up in the hospital just straight up death from virgin"

    # The player must relaunch after this process exit to enter Virgin Ending mode.
    $ persistent.virgin_flag = 1
    $ persistent.last_crash_reason = "virgin-ending"
    $ persistent.main_crash_report_pending = True
    $ renpy.save_persistent()
    $ renpy.quit(status=1, save=False)

label virgin_ending_game:
    # Matt is already painted into MATTPRIZEGROUNDS.png / MAPT.png.
    $ current_room = "PRIZE GROUND"
    call show_current_room_scene from _call_show_current_room_scene_8
    game_matt "HEY ITS ME! [game_player_name]! EVERYBODY LOVES ME!"
    jump room_loop

label virgin_security_street_event:
    if renpy.loadable("images/MATT.png"):
        show expression "images/MATT.png" as matt_virgin_street at game_center
    game_matt "HEY. ITS ME. MATT! IM IN SECURITY STREET!"
    if renpy.loadable("images/cap.png"):
        show expression "images/cap.png" as cop_virgin_street at game_left
    game_cop "HEY BUCKO YOU BETTER DROP THEM KNEES!"
    game_narrator "The Cop aims his gun at [game_player_name]"
    game_narrator "The cop fired but the virgin immortality and invulnability"
    game_narrator "The Cop died fromvirginity"
    scene black
    if renpy.loadable("images/sandundertable.png"):
        show expression "images/sandundertable.png" as sand_virgin_street at game_sand_fixed
    game_narrator "The screen went to black for a second"
    game_narrator "now Sand Undertable is standing infrotn of you"
    game_sand "sub Virginito sorry to block your virgin back, but il have you quit the tomfollery. I dont like feeling virgins like you crawing around my back."
    game_sand "So yea since im literally made from the very code of this totality. imma do this."
    $ persistent.virgin_flag = 2
    $ persistent.last_crash_reason = "sand-undertable"
    $ persistent.main_crash_report_pending = True
    $ renpy.save_persistent()
    $ renpy.quit(status=1, save=False)

label crack_joke:
    game_narrator "Ah cocaine. You do not take it because you felt like the box god was gonna strike you down for doing that."
    game_box "Yes."
    game_narrator "Yep, you are already 7 drugs in you dont need 8 when your already so high off your mind you are in a difrent reality. (Literally)"
    return

label steal_crack:
    if persistent.crack_number_flag < 5:
        $ persistent.crack_number_flag += 1
        game_narrator "You sucesfully activated global flag to use all drug related problems."
    else:
        game_narrator "You already reached the limit for having crack flags."
    game_narrator "Althou its 1 crack problem per flag and the limit for having crack is 5 flags."
    game_narrator "[persistent.crack_number_flag]/5"
    return

# ============================================================
# SECURITY STREET
# ============================================================

label security_mock_cops:
    # Both characters are shown together before the first line, matching the
    # multi-character staging used throughout the scene plan.
    if renpy.loadable("images/cap.png"):
        show expression "images/cap.png" as cop_mock at game_right
    if renpy.loadable("images/fgesrfdsdsf-right.png"):
        show expression "images/fgesrfdsdsf-right.png" as phone_guy_mock at game_phone_far_left
    game_caps "Allat of shit talk for an fazbenders employ."
    game_phone_guy "repeat that to my microphone please."
    game_caps "Have a lovely evening."
    hide cop_mock
    hide phone_guy_mock
    return

label security_bribe_cops:
    if renpy.loadable("images/cap.png"):
        show expression "images/cap.png" as cop_bribe at game_center
    game_player "Come here boy come here crack boy."
    game_narrator "You bait in the cops with cocain."
    game_caps "Thanks for the cocain we owe you son."
    $ persistent.cop_shop_unlocked = True
    hide cop_bribe
    return

label security_kill_cops:
    if renpy.loadable("images/cap.png"):
        show expression "images/cap.png" as cop_killed at game_center
    game_narrator "You pull out the fazbender trademarked granade."
    game_narrator "You eat it."
    game_narrator "The Cops died from your idiocy."
    hide cop_killed
    return

label security_call_backup:
    game_narrator "You Call Matt."
    $ persistent.last_crash_reason = "call-backup-matt"
    $ persistent.main_crash_report_pending = True
    $ renpy.save_persistent()
    $ renpy.quit(status=1, save=False)

label security_cop_shop:
    if renpy.loadable("images/cap.png"):
        show expression "images/cap.png" as cop_shop_sprite at game_center
    game_narrator "Nothing: We just wont arrest you simple as that"
    hide cop_shop_sprite
    return

# ============================================================
# SECURITY OFFICE / TFBD / EMPRESS JAY
# ============================================================

label security_office_first_entry:
    if renpy.loadable("images/blenderrefusedtorenderthefembyotemudroneentirelyidontknowwhyilusethisswithdisclaimerinstead.png"):
        show expression "images/blenderrefusedtorenderthefembyotemudroneentirelyidontknowwhyilusethisswithdisclaimerinstead.png" as tfbd_sprite at game_tfbd_left
    game_tfbd "Whats up suger mind giving me a hand with those big strong bones~"
    game_narrator "This is not a porn game you fucking re-"
    game_omni "Cant say that, lets keep that on ao3 where it can be tagged properly."
    game_narrator "... Fine."
    game_tfbd "So suger do you mind im trying to ... \"please myself here\""
    game_omni "You can say masterbait jackass"
    game_tfbd "Im trying to jerk off here to my porn do you mind or your here for the cameras."
    game_narrator ".... Omni why do we keep that guy again"
    game_omni "thats the point of his presence a femboy joke"
    hide tfbd_sprite
    return

label security_look_at_cameras:
    game_narrator "You look into the camera, to see nothing. But then"
    $ duchess_temp_path = download_game_temp_image(DUCHESS_ASHLEY_IMAGE_URL, "duchess_ashley_temp.jpg", "jpg")
    if duchess_temp_path:
        show expression renpy.displayable(duchess_temp_path) as duchess_ashley_image at game_ashley_zoom with dissolve
    game_narrator "Duchess Ashley of Astro Depravities. How intresting is it not? (Props to Digital Hell)"
    game_narrator "Do you A Goon or be normal."
    menu:
        "Goon":
            game_narrator "You start gooning agressively to the picture zoomed in on her foot."
            game_tfbd "Need a mouth suger?~"
            game_narrator "You kill yourself."
            if duchess_temp_path:
                $ delete_game_temp_image(duchess_temp_path)
            $ renpy.save("security-office-goon-crash")
            $ persistent.last_crash_reason = "duchess-camera-goon"
            $ persistent.main_crash_report_pending = True
            $ renpy.save_persistent()
            $ renpy.quit(status=1, save=False)
        "Be normal":
            game_narrator "You return to what you were doing."
    if duchess_temp_path:
        hide duchess_ashley_image with dissolve
        $ delete_game_temp_image(duchess_temp_path)
    return

label security_steal_wallet:
    if renpy.loadable("images/blenderrefusedtorenderthefembyotemudroneentirelyidontknowwhyilusethisswithdisclaimerinstead.png"):
        show expression "images/blenderrefusedtorenderthefembyotemudroneentirelyidontknowwhyilusethisswithdisclaimerinstead.png" as tfbd_wallet at game_tfbd_left
    game_narrator "You reach onto the femboy's trown aside pants, and pull out the wallet he stole from Phoney."
    $ security_office_ram["phone_guy_wallet_stolen"] = True
    hide tfbd_wallet
    return

label security_summon_jay:
    game_narrator "You reach out and show your TrapTech Branded Pen."
    if renpy.loadable("images/empressjay1.png"):
        show expression "images/empressjay1.png" as empress_jay_sprite at game_jay_large
    game_jay "Now what we got here a corporate pen gift for me how pleasantly nice."
    game_narrator "Her voice purred as she took the pen."
    if renpy.loadable("images/empressjay2.png"):
        show expression "images/empressjay2.png" as empress_jay_sprite at game_jay_large
    game_jay "Now thanks for the pen suger but now.~"
    game_narrator "You can feel her lean into you her hot breath hitting agents your face as her hand gets closer and closer to your chest."
    if renpy.loadable("images/empressjay3.png"):
        show expression "images/empressjay3.png" as empress_jay_sprite at game_jay_large
    game_jay "GET BACK TO WORK!"
    game_narrator "She yelled grabbing onto your shirt before trowing you out of the security room."
    $ security_office_ram["jay_kicked_out"] = True
    $ security_office_ram["attempts_after_kick"] = 0
    $ current_room = "HALLWAY3"
    hide empress_jay_sprite
    return

label jay_fifth_attempt:
    game_jay "If i give you the concept datapage of the transended box will you fuck off."
    game_jay "YES it haves images"
    menu:
        "Yes (No)":
            pass
        "Yes (No) ":
            pass
    if renpy.loadable("images/transendedboxconcept.png"):
        show expression "images/transendedboxconcept.png" as box_concept at game_document_center with dissolve
        pause 2.0
        hide box_concept with dissolve
    return

label jay_fiftieth_attempt:
    game_jay "CORPORATE, HR AND TRIFECTA-GOD! FINE HERE ATCUAL RPB Doccument Of The Transended Box"
    if renpy.loadable("images/transendedboxconcept-newlore.png"):
        show expression "images/transendedboxconcept-newlore.png" as box_new_lore at game_document_center with dissolve
        pause 3.0
        hide box_new_lore with dissolve
    return

# ============================================================
# SAFE ROOM / PLAYABLE LEGACY VN
# ============================================================

label safe_room_sequence:
    if renpy.loadable("images/saferoom.png"):
        scene expression "images/saferoom.png" at game_safe_room_background
    else:
        scene black
    while True:
        call screen safe_room_screen
        $ safe_room_choice = _return
        if safe_room_choice == "leave":
            $ current_room = "HALLWAY3"
            return
        elif safe_room_choice == "analyze":
            game_narrator "You look into the off screen and grab onto the laptop do you play the visual novel on it or no"
            menu:
                "yes":
                    game_narrator "The Interrealm laptop is useful to let you expirience the dave spageti code stuff. How?"
                    game_narrator "Simple because The Trifecta-God decided to make your drugged induced inter realm travel to leave one small connection using the magic laptop to let you replay the events of the other game including eastereggs"
                    # The whole legacy script is present as a second entrypoint.
                    # Its pregame_easteregg_dispatch remains in the embedded copy.
                    # This starts a second Ren'Py process using the same game
                    # directory and shared images/audio. The parent game waits
                    # in this laptop interaction; a legacy renpy.quit closes
                    # only the child instance, then the main game resumes.
                    $ legacy_launch_result = launch_legacy_vn_process()
                    if legacy_launch_result.get("started"):
                        $ legacy_exit_report = legacy_launch_result.get("report") or {}
                        $ legacy_exit_reason = legacy_exit_report.get("reason")
                        $ legacy_exit_label = legacy_exit_report.get("last_label")
                        $ legacy_exit_code = legacy_launch_result.get("returncode", 0)
                        if legacy_exit_code != 0:
                            game_narrator "You crashed lets see by what"
                            if legacy_exit_reason in ("trifecta", "trifecta-god") or legacy_exit_label in ("crash_by_trifecta", "codevalidator_trifecta_god"):
                                game_narrator "The cause was Trifecta-God."
                            elif legacy_exit_reason == "henry" or legacy_exit_label in ("crash_by_henry", "codevalidator_henry"):
                                game_narrator "The cause was Henry."
                            elif legacy_exit_reason == "left" or legacy_exit_label in ("crash_by_left", "codevalidator_the_end"):
                                game_narrator "The cause was The End / Leave."
                            elif legacy_exit_label == "dave_missing_menu_event":
                                game_narrator "The cause was Dave's missing-image event."
                            elif legacy_exit_reason is not None:
                                game_narrator "The crash marker was: [legacy_exit_reason]."
                            elif legacy_exit_label is not None:
                                game_narrator "The last legacy VN event reached was [legacy_exit_label]."
                            else:
                                game_narrator "The legacy VN closed with status [legacy_exit_code] without a more specific report."
                        else:
                            game_narrator "The legacy VN instance has closed."
                    else:
                        $ legacy_launch_error = legacy_launch_result.get("error", "Unknown launch error")
                        game_narrator "The separate legacy VN instance could not be started: [legacy_launch_error]"
                "no":
                    game_narrator "You return to the main options of what to do."
    return

# ============================================================
# CRACKDEN BRIDGE / BAR / PHOTO NEGATIVE ORANGE ROOM
# ============================================================

label bridge_smoke:
    game_narrator "you light yourself a blunt as you go to inhale suddently a dumbass crow swooped down stole your blunt and left with it."
    if renpy.loadable("images/crow.png"):
        show expression "images/crow.png" as crow_sprite at game_center
        pause 0.7
        hide crow_sprite
    return

label bridge_call_monica:
    game_narrator "As you go to call, then you remember oh yea she left back to the parody. Or whereever she left to."
    return

label bar_dinner_job:
    game_narrator "You pause and stand around trying to rememeber what you were hired for. Then Benjamine walks in."
    if renpy.loadable("images/sdffdsfsd.png"):
        show expression "images/sdffdsfsd.png" as benson_sprite at game_center
    game_benson "DAMMIT FOR THE 5TH TIME THATS NOT MY NAME!"
    game_narrator "Ok Benmie."
    game_benson "Ok so phone guy is currently busy managing the park, while we switched so your job is."
    game_benson "Actually there is no spefic job for you to do anyhow to be fair."
    game_benson "So yea dismised for now just ensure no idiocy happens."
    game_benson "Actually i just saw we dont have a bar tender go work at the bar."
    hide benson_sprite
    $ current_room = "BAR BAR"
    return

label work_the_bar:
    game_narrator "As you grab a glass and a rag to start cleaning."
    game_narrator "You realize, nobody rn present is so down on luck to drink everything away."
    if renpy.loadable("images/seductressveratired1.png"):
        show expression "images/seductressveratired1.png" as vera_sprite at game_vera_large
    game_vera "Hey toy, give me an scotch with I told you so cocktail."
    game_narrator "She said and you grab the strongest rakija you had on the bar and absalute vodka before mixing them together and hand the resulting bottle mix to Vera."
    if renpy.loadable("images/seductressveratired2.png"):
        show expression "images/seductressveratired2.png" as vera_sprite at game_vera_large
    game_vera "Thanks suger."
    game_narrator "Thats it."
    hide vera_sprite
    return

label pnc_stop_crack:
    game_narrator "As you went to the drug pile the Photo Negative cainaine stopped you"
    $ orange_room_pnc_spoken = True
    hide room_pnc_prop
    if renpy.loadable("images/photonegativecainane.png"):
        show expression "images/photonegativecainane.png" as pnc_zoom at game_pnc_zoom
    game_pnc "Wolf"
    hide pnc_zoom
    return

label talk_to_jack:
    game_narrator "You aproche Jack."
    $ orange_room_jack_spoken = True
    hide room_jack_prop
    if renpy.loadable("images/jack.png"):
        show expression "images/jack.png" as jack_zoom at game_character_zoom
    game_jack "HUS HUS HUS WATCH ME DO THE GRILBY HELL YEA IM SO FUCKING SEXY WOOOOOO HEY WHO THE FUCK ARE YOU ARE YOU THE STRIPPER NO WAIT YOUR NOT A FURRY"
    game_jack "EH GET ON YOUR KNEES ALREADY AND START BLOWING MY ROTTING ORANGE CO-"
    game_narrator "Jack fell unconchious."
    hide jack_zoom
    return

label talk_to_pnc:
    $ orange_room_pnc_spoken = True
    hide room_pnc_prop
    if renpy.loadable("images/photonegativecainane.png"):
        show expression "images/photonegativecainane.png" as pnc_zoom at game_pnc_zoom
    game_pnc "Free will is an illusion."
    game_pnc "I mean wolf"
    hide pnc_zoom
    return

# ============================================================
# ARCADE MECHANIC / HOSPITAL ENDING
# ============================================================

label arcade_flipside_ending:
    game_narrator "As you sit down in the field watching down you, as the flipside started to slowly manifest."
    game_narrator "You start to slowly fade back to your reality or origin."
    game_narrator "You feel as your very being is starting to disolve"
    game_narrator "You wondered why doing that mix of drugs and wrong ketchup bottle send you to the eternal visual novel."
    game_narrator "And wonder especially wonder why the narrator voice was Katsume Teto"
    game_omni "Disclaimer at the time of making this, i forgot how much time it will take to make all the Teto voice dialog. AND i forgot to purchase the teto voicebank."
    game_omni "As result when someone voice overs use teto voice for lore accurecy."
    scene black
    if renpy.loadable("images/FlipsideEnding.png"):
        show expression "images/FlipsideEnding.png" as flipside_1 with dissolve
        pause 1.5
        hide flipside_1 with dissolve
    if renpy.loadable("images/FlipsideEnding - Flipside.png"):
        show expression "images/FlipsideEnding - Flipside.png" as flipside_2 with dissolve
        pause 2.0
        hide flipside_2 with dissolve
    game_narrator "As reality started to fade the story reached its preterermined End."
    game_narrator "Every Sprite faded into omnivoid"
    game_the_end "Now we are at the end player. Now you are free to leave you are finished, congratulations."
    $ renpy.quit(status=0, save=True)

label hospital_ending:
    scene black
    if renpy.loadable("images/OIP-3308222130.jpg"):
        scene expression "images/OIP-3308222130.jpg" at game_hospital_background_zoom with dissolve
    game_narrator "As you woke up in the hospital you swore you saw the light. Ending up to fully wake up to the reality of your sitation."
    game_narrator "You yelled out in fear as you remembered. Your fate was destened for hell and wont be going to heaven nor hell."
    game_narrator "Rather The Flipside."
    game_narrator "As your eyes begun to work properly you saw a figure."
    if renpy.loadable("images/tvteslaguystanding.png"):
        show expression "images/tvteslaguystanding.png" as tv_tesla_sprite at game_center
    game_tv_tesla "Ah your awake finally."
    game_narrator "You watched as the figure walked to you. As you saw who it was."
    if renpy.loadable("images/tvteslaguycheckwatch.png"):
        show expression "images/tvteslaguycheckwatch.png" as tv_tesla_sprite at game_center
    game_tv_tesla "Finally awake, Phone Guy told me to watch you over. Now you are finally awake. So tell me why did you think it was a good idea to, i dont know."
    game_tv_tesla "Take 5 difrent types of drugs mix them inside a ketchup bottle, not any but hte one which Dave had sex with and ejaculated inside of."
    if renpy.loadable("images/tvteslaguyfixingtie.png"):
        show expression "images/tvteslaguyfixingtie.png" as tv_tesla_sprite at game_center
    game_tv_tesla "You were pronounced brain dead for a moment turns out you were having a Fazbender Aproved high."
    game_the_end "As reality started to fade the story reached its preterermined End."
    game_the_end "Every Sprite faded into omnivoid"
    game_the_end "Now we are at the end player. Now you are free to leave you are finished, congratulations."
    hide tv_tesla_sprite
    $ renpy.quit(status=0, save=True)


# ========== OMNIVOID EASTER EGG ==========
label omnivoid_room:
    scene expression room_bg["OMNIVOID"]:
        fit "cover"
        xalign 0.5 yalign 0.5

    "..."
    "..."
    "..."
    play sound "omnisalutations.mp3"
    "Omni Stantrap" "Salutations"
    play sound "omniitseems.mp3"
    "Omni Stantrap" "it seems"
    play sound "omniyouclickedthewrongspot.mp3"
    "Omni Stantrap" "you clicked the wrong spot"
    play sound "LaughingCatMeme.mp3"
    "Omni Stantrap" "laughing.mp3"
    play sound "omniicantbeliveyoufellforthis.mp3"
    "Omni Stantrap" "i cant belive you fell for this"
    play sound "LaughingCatMeme.mp3"
    "Omni Stantrap" "laughing.mp3"
    play sound "omnianyways.mp3"
    "Omni Stantrap" "anyways"
    play sound "omniforcecrashhere.mp3"
    "Omni Stantrap" "force crash here"

    # Delete every single save file – all manual slots, all autosaves, all quicksaves
    python:
        # Manual saves: pages 1–999, slots 1–6
        for page in range(1, 1000):
            for slot in range(1, 7):
                slot_name = "{}-{}".format(page, slot)
                try:
                    renpy.unlink_save(slot_name)
                except:
                    pass

        # Autosaves (1 to 50)
        for i in range(1, 51):
            try:
                renpy.unlink_save("auto-{}".format(i))
            except:
                pass

        # Quicksaves (1 to 50)
        for i in range(1, 51):
            try:
                renpy.unlink_save("quick-{}".format(i))
            except:
                pass

        # Set the persistent flag so the limits activate next time
        persistent.omnivoid_triggered = True

    $ renpy.quit()
# ============================================================
# CODE EASTER EGG (source-code dialogue supplied in the plan)
# this code suprisingly enough is matter in fact, made from Sand Undertable. than made from Dave.
# sans: heh.
# Papyrus: SANS.
# Papyrus: WHY IS YOUR LEGALLY DISTINCT COUNTERPART BEING USED AS BUILDING MATERIAL?!
# sans: guess he's got a lot of character.
# Papyrus: THAT IS NOT WHAT CHARACTER MEANS IN THIS CONTEXT!
# Papyrus: THE LETTERS! THE INDIVIDUAL TEXTUAL CHARACTERS! THE CODE ITSELF!
# Papyrus: FIRST DAVE MILLER. NOW SAND UNDERTABLE.
# Papyrus: WHAT IS NEXT? WILL THE THIRD GAME BE MADE OF A WHOLE DIFFERENT SKELETON?!
#
# ============================================================
# ORIGINAL PLAN'S TRANSCRIPTION TEXT (kept in code comments)
# ============================================================
# Image Text 1:
# The Transcend Box
# The Box was given less than a fraction (0%) Of
# The Trifecta-God's making it transcend
# existence
# Into box like Abrahamic god
# With it now observing the infinite realms of
# all its non divine box-brotherine
# As it begins figuring out existence and it's almost
# true unbound nature one final line is that its power
# is less that a fractions of the Trifecta-God's who is
# not planing to de power it anyhow
#
# Image Text 2:
# Transended Box
# (The Box God)
# The Box God is an eldrich deity watching over the
# skibadu box realm with it primarally speaking in
# skibadu box language than skibidi toilet or sbsd boxes
# lanquiadges
# By all RPB doccumentation and investigation its proven
# The Transended Box is an Abrahahic God style Deity
# Box. Long theorized "Deitys" cant exist due to trifecta
# and primordials currently proven wrong of the first ever
# recorded Deity truly unbound entity had been
# documented Dave suspects this is a tier 0 character
# Researchers are annoyed since in verse term is Deity
