# Why hello there reader its me Trifecta talking to u with the code leaving u notes cuz i fackin can
# so whats the whole deal of this shit show why so short why anything
# im bored decided to make exposition bit
# and boom that happened
# simple as that
# ok what about the code
# ai generated i wont hide it i used chatgbt on some parts 
# (aka just set up the code itself cuz i dont have the time to do that)
# why im admiting it.... why the fuck should i hide it its a fact did i or i did not use ai code
# i did to save some time on this shitpost i still did make everything else dialog lines images used etc etc
# exept one of the place holders i took it from a guy i know he did not mind as long i dont goon to it
# idfkw he said that like cmon mate that thing is a literal eyeball head of a skeleton .... how the fuck is that 
# sexually atractive like cmom mate some idiocy

# anyways what about the vn itself YEs in fact the entire visual novel is made by using dave miller 
# who got bonked to mitose into hundreds of thousends of difrent planks which make up the characters here
# sure as hell took allat
# im confident he is as well conchous here and might speak on some idiocy


define tg = Character("Trifecta-God", slow=True, what_slow_cps=35, what_slow_abortable=False)
# Trifecta-God odd guy, i know him by Dogetrap59 thou intresting janiter Old Sport. Like
# best janitor in all of vegas and fazbenders, so efficient he never costed Phoney a new rag he just used 
# the same one. For everything now that reminds me of that one time he used it to poison someone to death, 
# Oh boy that toddler sure as hell had it coming or was it healt inspector eh dont rememebr sporcy forgot.
# Oh boy what a comited janutor he then used same rag to clean the entire set of tables.
# All the costomers enjoyed it so much they took naps on it. Even the demon infants they finally 
# shutted up for ones!
define narration = Character("???", slow=True, what_slow_cps=35, what_slow_abortable=False)
define totality_slayer = Character("Totality Slayer", slow=True, what_slow_cps=35, what_slow_abortable=False)
define dave_miller = Character("Dave Miller", slow=True, what_slow_cps=35, what_slow_abortable=False)
define omnipotence = Character("Omnipotence", slow=True, what_slow_cps=35, what_slow_abortable=False)
define omnipresence = Character("Omnipresence", slow=True, what_slow_cps=35, what_slow_abortable=False)
define creation = Character("Creation", slow=True, what_slow_cps=35, what_slow_abortable=False)
define the_end = Character("The End", slow=True, what_slow_cps=35, what_slow_abortable=False)
define omniscience = Character("Omniscience", slow=True, what_slow_cps=35, what_slow_abortable=False)
default pc_name = "Player"
define pc = Character("[pc_name]", slow=True, what_slow_cps=35, what_slow_abortable=False)


define tg_corrupted = Character(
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

define config.save = True
# Save-token validation was scrapped. No unsupported save-signature settings
# are configured here; normal Ren'Py save behaviour remains unchanged.
# Global Undertale-style typewriter dialogue: 35 characters per second.
# Players may advance after a line finishes, but cannot skip the VN text.
define config.allow_skipping = False
define config.fast_skipping = False
define config.default_text_cps = 35
define config.has_autosave = False
define config.has_quicksave = False
define config.autosave_on_quit = False
define config.autosave_on_choice = False
define config.autosave_on_input = False
default _autosave = False

default persistent.last_crash_reason = None
default persistent.dave_deletion_void_pending = 0

# One-time DDLC story-event reactions.
default persistent.ddlc_easteregg_sayori_seen = False
default persistent.ddlc_easteregg_yuri_seen = False
default persistent.ddlc_easteregg_monika_seen = False
default persistent.ddlc_easteregg_natsuki_seen = False

# One-time Monika After Story (MAS) reactions.
default persistent.mas_easteregg_last_session_end_seen = False
default persistent.mas_easteregg_total_playtime_seen = False
default persistent.mas_easteregg_total_sessions_seen = False
default persistent.mas_easteregg_affection_broken_seen = False
default persistent.mas_easteregg_affection_distressed_seen = False
default persistent.mas_easteregg_affection_normal_seen = False
default persistent.mas_easteregg_affection_affectionate_seen = False
default persistent.mas_easteregg_affection_love_seen = False

# DDLC/MAS debug controls are enabled only through the hidden main-menu Easter egg.
default persistent.ddlc_debug_unlocked = False

# If the player closes the VN during the Broken-affection music lock,
# the next Play resumes the music lock without repeating the dialogue.
default persistent.mas_broken_song_pending = False

# Legacy one-time Papyrus/Soulless flag retained for compatibility.
# The current prank uses undertale_papyrus_dogcheck_prank_seen and the
# transaction flags below.
default persistent.undertale_papyrus_soulless_easteregg_seen = False

# Undertale Papyrus prank transaction state.
# The untouched backup is kept outside the UNDERTALE save folder.
default persistent.undertale_papyrus_dogcheck_prank_seen = False
default persistent.undertale_prank_in_progress = False
default persistent.undertale_prank_expected_exit = False
default persistent.undertale_prank_backup_path = None
default persistent.undertale_prank_save_dir = None
default persistent.undertale_prank_manual_restore_required = False
default persistent.undertale_prank_interrupted = False
default persistent.undertale_prank_phase = None

# One-time Undertale save-detection greeting and optional F12 debug replay.
# "never" suppresses future greetings; "debug" enables F12 to arm a Play-only greeting.
default persistent.undertale_intro_seen = False
default persistent.undertale_intro_choice = "unset"
default persistent.undertale_intro_debug_enabled = False
# F12 only arms this flag on the main menu. The debug dialogue is called
# later from label start, after the player actually clicks Play.
default persistent.undertale_f12_debug_pending = False

init python:
    import base64
    import binascii
    import datetime
    import glob
    import math
    import os
    import re
    import struct
    import zlib

    # ========================================================
    # MAS EASTER-EGG TEST SWITCHES (search for this heading to find the controls)
    # Set MAS_EASTER_EGG_TEST_MODE = True to test without MAS installed.
    # Pick one MAS_EASTER_EGG_TEST_CASE from the options below.
    # Test mode does NOT consume the real one-time persistent flags.
    # Set the mode back to False before releasing the game.
    # F7/F8 also select DDLC test events: ddlc_sayori, ddlc_yuri,
    # ddlc_natsuki, ddlc_monika.
    # ========================================================
    MAS_EASTER_EGG_TEST_MODE = False
    MAS_EASTER_EGG_TEST_CASE = "broken"
    # Options:
    # "last_session_end", "total_playtime", "total_sessions",
    # "broken", "distressed", "normal", "affectionate", "love", "all"
    MAS_EASTER_EGG_TEST_TOTAL_SESSIONS = 67
    MAS_EASTER_EGG_TEST_TOTAL_PLAYTIME_HOURS = 101.0
    MAS_EASTER_EGG_TEST_LAST_SESSION_END = "2026-12-26 21:30:00"

    def choose_trifecta_god_sprite():
        """Choose a fresh Trifecta-God sprite for each spoken line."""
        return renpy.random.choice((
            "images/dfgsdf.png",
            "images/sdfsdfsd.png",
        ))


    def arm_undertale_f12_debug():
        """Arm the Undertale debug greeting; do not interrupt the main menu."""
        if not persistent.undertale_intro_debug_enabled:
            return False
        persistent.undertale_f12_debug_pending = True
        renpy.save_persistent()
        return True

    def detect_ddlc_player_name():
        """Read the original DDLC persistent data without modifying it."""
        try:
            from renpy.loadsave import loads

            if renpy.windows:
                appdata = os.environ.get("APPDATA", os.path.expanduser("~"))
                renpy_root = os.path.join(appdata, "RenPy")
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
                    with open(path, "rb") as persistent_file:
                        raw_data = persistent_file.read()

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
            return None

        return None

    def read_latest_ddlc_persistent_data():
        """Read the newest available original-DDLC persistent file, if present.

        The reader is read-only. If multiple DDLC installations exist, the
        most recently modified persistent file is preferred.
        """
        try:
            from renpy.loadsave import loads

            if renpy.windows:
                appdata = os.environ.get("APPDATA", os.path.expanduser("~"))
                renpy_root = os.path.join(appdata, "RenPy")
            elif renpy.macintosh:
                renpy_root = os.path.expanduser("~/Library/RenPy")
            else:
                renpy_root = os.path.expanduser("~/.renpy")

            candidates = [
                os.path.join(renpy_root, "DDLC-1454445547", "persistent"),
                os.path.join(renpy_root, "DDLC", "persistent"),
            ]
            candidates.extend(
                glob.glob(os.path.join(renpy_root, "DDLC-*", "persistent"))
            )

            existing = []
            seen = set()
            for path in candidates:
                if path in seen or not os.path.isfile(path):
                    continue
                seen.add(path)
                try:
                    existing.append((os.path.getmtime(path), path))
                except OSError:
                    continue

            # Prefer the most recently updated DDLC installation save.
            existing.sort(reverse=True)

            for _modified_time, path in existing:
                try:
                    with open(path, "rb") as persistent_file:
                        raw_data = persistent_file.read()

                    try:
                        decoded_data = zlib.decompress(raw_data)
                    except zlib.error:
                        decoded_data = raw_data

                    return loads(decoded_data)
                except Exception:
                    continue

        except Exception:
            return None

        return None

    def detect_ddlc_latest_story_event():
        """Return only DDLC's latest character death/deletion event.

        Vanilla DDLC's persistent progression markers are used in order:
          playthrough 1: Sayori's Act 1 death has occurred.
          playthrough 2: Act 2; yuri_kill records whether Yuri's scene began.
          playthrough 3: Act 2 ended; Monika deleted Yuri's and Natsuki's files.
          playthrough 4: Monika's Act 3 deletion / post-Spaceroom finale.

        Monika's monika_kill flag is set during her deletion sequence, before
        playthrough advances to 4, so it is also checked while in Act 3.
        This returns one event only. Later story progress supersedes earlier
        events rather than replaying every historical flag.
        """
        ddlc_persistent = read_latest_ddlc_persistent_data()
        if ddlc_persistent is None:
            return None

        try:
            playthrough = int(getattr(ddlc_persistent, "playthrough", 0) or 0)
        except (TypeError, ValueError, OverflowError):
            playthrough = 0

        try:
            yuri_kill = int(getattr(ddlc_persistent, "yuri_kill", 0) or 0)
        except (TypeError, ValueError, OverflowError):
            yuri_kill = 0

        monika_kill = bool(getattr(ddlc_persistent, "monika_kill", False))

        # Monika's file deletion is later than the Act 2 deletions.
        if playthrough >= 4 or (playthrough >= 3 and monika_kill):
            return "monika"

        # At playthrough 3, DDLC has reached the Space Room after Monika
        # deleted Yuri's and Natsuki's character files at the end of Act 2.
        # Natsuki's marker here means her deletion/disappearance, not suicide.
        if playthrough >= 3:
            return "natsuki"

        # Yuri's persistent counter is set when her Act 2 scene begins.
        if playthrough == 2:
            if yuri_kill > 0:
                return "yuri"
            # Until Yuri's scene begins, Sayori remains the latest event.
            return "sayori"

        if playthrough == 1:
            return "sayori"

        return None

    def get_ddlc_event_for_easteregg():
        """Use a selected developer test event, or the real DDLC save event."""
        if MAS_EASTER_EGG_TEST_MODE:
            test_events = {
                "ddlc_sayori": "sayori",
                "ddlc_yuri": "yuri",
                "ddlc_natsuki": "natsuki",
                "ddlc_monika": "monika",
            }
            if MAS_EASTER_EGG_TEST_CASE in test_events:
                return test_events[MAS_EASTER_EGG_TEST_CASE]
        return detect_ddlc_latest_story_event()

    def _undertale_save_directories():
        """Return standard local Undertale save locations for this OS."""
        candidates = []

        if renpy.windows:
            local_app_data = os.environ.get("LOCALAPPDATA")
            if not local_app_data:
                local_app_data = os.path.join(
                    os.path.expanduser("~"), "AppData", "Local"
                )
            candidates.append(os.path.join(local_app_data, "UNDERTALE"))

        elif renpy.macintosh:
            candidates.append(os.path.expanduser(
                "~/Library/Application Support/com.tobyfox.undertale"
            ))

        else:
            xdg_config = os.environ.get(
                "XDG_CONFIG_HOME", os.path.expanduser("~/.config")
            )
            candidates.extend((
                os.path.join(xdg_config, "UNDERTALE"),
                os.path.expanduser("~/.config/UNDERTALE"),
                os.path.expanduser("~/.config/UNDERTALE_linux"),
                os.path.expanduser("~/.config/UNDERTALE_linux_steamver"),
            ))

        result = []
        seen = set()
        for path in candidates:
            normalized = os.path.normcase(os.path.abspath(path))
            if normalized not in seen:
                seen.add(normalized)
                result.append(path)
        return result


    def detect_undertale_save_data():
        """Detect local Undertale save metadata without checking ownership.

        Detection is deliberately limited to the known save folders and
        recognizable local save/metadata files. It does not scan drives,
        inspect running processes, or contact Steam/GOG.
        """
        markers = (
            "file0", "file8", "file9", "undertale.ini",
            "system_information_962", "system_information_963",
        )
        for save_dir in _undertale_save_directories():
            if not os.path.isdir(save_dir):
                continue
            found = [name for name in markers if os.path.isfile(os.path.join(save_dir, name))]
            if not found:
                continue

            player_name = "Player"
            file0 = os.path.join(save_dir, "file0")
            if os.path.isfile(file0):
                try:
                    with open(file0, "r", encoding="utf-8-sig", errors="replace") as f:
                        first_line = f.readline().strip()
                    if first_line:
                        player_name = first_line
                except Exception:
                    pass

            papyrus_status = None
            if os.path.isfile(file0):
                try:
                    with open(file0, "r", encoding="utf-8-sig", errors="replace") as f:
                        lines = f.read().splitlines()
                    if len(lines) >= 98:
                        papyrus_status = int(lines[97].strip())
                except Exception:
                    papyrus_status = None

            return {
                "save_dir": save_dir,
                "player_name": player_name,
                "papyrus_status": papyrus_status,
                "files": found,
            }
        return None


    def choose_undertale_greeting_sprite(previous=None):
        """Choose a random available Trifecta-God sprite for each greeting line."""
        candidates = (
            "images/dfgsdf.png",
            "images/sdfsdfsd.png",
            "images/iamgod.png",
            "images/idk_random_thing_i_made_on_paint_net_by_realstantrapbetar_dmghpmi-fullview.jpg1.jpg",
            "images/nosepinchdissapointedtrifecta-god.png",
        )
        available = [
            path for path in candidates
            if os.path.isfile(os.path.join(config.gamedir, path))
        ]
        if previous and len(available) > 1:
            alternatives = [path for path in available if path != previous]
            if alternatives:
                available = alternatives
        if not available:
            return None
        return renpy.random.choice(available)


    def reset_undertale_saves_to_fresh_state(save_dir):
        """Permanently delete the detected Undertale save folder and recreate it empty.

        This is the explicit player-selected reset action in the Undertale greeting
        and F12 menu. It intentionally makes NO backup. The separate Papyrus
        story prank and Totality Slayer image Easter egg have their own backups.
        Returns (success, status_or_error).
        """
        import shutil

        try:
            if not save_dir:
                return False, "No Undertale save folder was supplied."

            # Only permit deletion of one of this script's exact, known Undertale
            # save-directory paths. Refuse symlinks and arbitrary user paths.
            allowed_paths = {
                os.path.normcase(os.path.abspath(path))
                for path in _undertale_save_directories()
            }
            target = os.path.normcase(os.path.abspath(save_dir))
            if target not in allowed_paths:
                return False, "The path is not a recognized Undertale save directory."
            if os.path.islink(save_dir):
                return False, "The Undertale save directory is a symbolic link; refusing to follow it."
            if not os.path.isdir(save_dir):
                return False, "No Undertale save folder was found."

            # Permanent wipe: no copy, rename, recycle-bin move, or reset backup.
            shutil.rmtree(save_dir)

            # Recreate an empty directory so Undertale can initialize fresh data.
            os.makedirs(save_dir, exist_ok=True)

            known_markers = (
                "file0", "file8", "file9", "undertale.ini",
                "system_information_962", "system_information_963",
            )
            remaining = [
                name for name in known_markers
                if os.path.exists(os.path.join(save_dir, name))
            ]
            if remaining:
                return False, "Some Undertale save markers remain: " + ", ".join(remaining)

            if not os.path.isdir(save_dir) or os.listdir(save_dir):
                return False, "The Undertale save directory was not left empty."

            return True, "Undertale save data was permanently deleted; the save directory is empty."

        except Exception as e:
            # No backup is created on failure either. Report the failure plainly.
            try:
                if save_dir and not os.path.exists(save_dir):
                    os.makedirs(save_dir, exist_ok=True)
            except Exception:
                pass
            return False, str(e)


    def read_undertale_papyrus_state():
        """Read Undertale file0 without changing it.

        status_papyrus is flag 67, stored on line 98 (1-based) of file0.
        A value of 1 means Papyrus was killed; 0 means spared, and negative
        values represent being defeated by Papyrus.
        """
        for save_dir in _undertale_save_directories():
            save_path = os.path.join(save_dir, "file0")
            if not os.path.isfile(save_path):
                continue

            try:
                with open(save_path, "r", encoding="utf-8-sig", errors="replace") as save_file:
                    lines = save_file.read().splitlines()

                # The player name is the first line; status_papyrus is line 98.
                if len(lines) < 98:
                    continue

                try:
                    papyrus_status = int(lines[97].strip())
                except (TypeError, ValueError, OverflowError):
                    continue

                player_name = lines[0].strip() if lines else ""
                if not player_name:
                    player_name = "Player"

                return {
                    "save_dir": save_dir,
                    "player_name": player_name,
                    "papyrus_status": papyrus_status,
                }

            except (OSError, IOError):
                continue

        return None


    def _undertale_file_sha256(path):
        import hashlib
        digest = hashlib.sha256()
        with open(path, "rb") as source_file:
            for chunk in iter(lambda: source_file.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()


    def _undertale_collect_files(root):
        """List save-directory files without following symlinks."""
        result = {}
        for current_root, dirs, files in os.walk(root):
            # Old Trifecta backup folders are not part of Undertale's saves.
            if os.path.abspath(current_root) == os.path.abspath(root):
                dirs[:] = [
                    name for name in dirs
                    if not name.startswith("Trifecta_Undertale_Backup")
                    and name != "Trifecta_Undertale_Backups"
                ]
            for filename in files:
                if filename.endswith(".trifecta_tmp") or filename.endswith(".trifecta_restore_tmp"):
                    continue
                absolute = os.path.join(current_root, filename)
                if os.path.islink(absolute) or not os.path.isfile(absolute):
                    continue
                relative = os.path.relpath(absolute, root)
                result[relative] = absolute
        return result


    def create_verified_undertale_backup(save_dir):
        """Copy and hash-verify the whole Undertale save folder.

        The backup is stored beside (not inside) Undertale's live save folder.
        No original file is modified by this function.
        """
        import shutil

        try:
            if not os.path.isdir(save_dir):
                return None

            source_files = _undertale_collect_files(save_dir)
            if "file0" not in source_files:
                return None

            backup_parent = os.path.join(
                os.path.dirname(os.path.abspath(save_dir)),
                "Trifecta_Undertale_Backups"
            )
            os.makedirs(backup_parent, exist_ok=True)

            backup_id = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            backup_path = os.path.join(backup_parent, backup_id)

            def ignore_existing_trifecta_backups(directory, names):
                if os.path.abspath(directory) == os.path.abspath(save_dir):
                    return [
                        name for name in names
                        if name.startswith("Trifecta_Undertale_Backup")
                        or name == "Trifecta_Undertale_Backups"
                        or name.endswith(".trifecta_tmp")
                        or name.endswith(".trifecta_restore_tmp")
                    ]
                return [
                    name for name in names
                    if name.endswith(".trifecta_tmp")
                    or name.endswith(".trifecta_restore_tmp")
                ]

            shutil.copytree(
                save_dir,
                backup_path,
                ignore=ignore_existing_trifecta_backups,
                symlinks=False
            )

            backup_files = _undertale_collect_files(backup_path)
            if set(source_files) != set(backup_files):
                shutil.rmtree(backup_path, ignore_errors=True)
                return None

            for relative, source_path in source_files.items():
                backup_file = backup_files[relative]
                if os.path.getsize(source_path) != os.path.getsize(backup_file):
                    shutil.rmtree(backup_path, ignore_errors=True)
                    return None
                if _undertale_file_sha256(source_path) != _undertale_file_sha256(backup_file):
                    shutil.rmtree(backup_path, ignore_errors=True)
                    return None

            # Put recovery instructions beside the backup, not inside it.
            instructions_path = os.path.join(
                backup_parent, "RESTORE_" + backup_id + ".txt"
            )
            with open(instructions_path, "w", encoding="utf-8") as instructions:
                instructions.write(
                    "TRIFECTA UNDERTALE BACKUP - MANUAL RESTORE\n"
                    "\n"
                    "This folder is the untouched, verified copy of your Undertale save files.\n"
                    "Backup folder:\n" + backup_path + "\n\n"
                    "Live Undertale save folder:\n" + os.path.abspath(save_dir) + "\n\n"
                    "To restore manually:\n"
                    "1. Close Undertale and this visual novel.\n"
                    "2. Rename the live UNDERTALE folder (for example UNDERTALE_DOGCHECKED).\n"
                    "3. Copy the entire backup folder and name the copy UNDERTALE.\n"
                    "4. Do NOT merge folders; replacing the whole folder removes prank-only files.\n"
                    "5. Keep the untouched backup until Undertale loads normally again.\n\n"
                    "The first staged save uses the documented Genocide route flags,\n"
                    "plot 208 (Pre-Asgore) and room 235 (Throne Room). The Chara\n"
                    "ending occurs after the final Asgore/Flowey sequence. If VN\n"
                    "restoration is interrupted, the next launch restores from this\n"
                    "backup and then sets room 239 to trigger Undertale Dogcheck.\n"
                    "The backup itself is never modified.\n"
                )

            return {
                "backup_path": backup_path,
                "instructions_path": instructions_path,
            }

        except Exception:
            return None


    def _write_undertale_text_lines_atomic(path, lines, original_text):
        """Atomically replace a text save while preserving its newline style."""
        newline = "\r\n" if "\r\n" in original_text else "\n"
        trailing_newline = original_text.endswith(("\n", "\r"))
        rewritten = newline.join(lines)
        if trailing_newline:
            rewritten += newline

        temporary_path = path + ".trifecta_tmp"
        try:
            with open(temporary_path, "w", encoding="utf-8", newline="") as output_file:
                output_file.write(rewritten)
                output_file.flush()
                os.fsync(output_file.fileno())
            os.replace(temporary_path, path)
            return True
        except Exception:
            try:
                if os.path.isfile(temporary_path):
                    os.remove(temporary_path)
            except Exception:
                pass
            return False


    def _patch_undertale_save_for_dogcheck(path):
        """Set the save's room to a confirmed inaccessible Dogcheck room.

        PC Undertale Dogchecks room IDs 0-3, 78-80, 239-241 and 266-335.
        Room 239 is used here. The original verified backup is not changed.
        """
        try:
            with open(path, "r", encoding="utf-8-sig", newline="") as save_file:
                original_text = save_file.read()
            lines = original_text.splitlines()
            if len(lines) < 549:
                return False

            # file0/file9 store the current room in zero-based entry 547.
            lines[547] = "239"
            return _write_undertale_text_lines_atomic(path, lines, original_text)
        except Exception:
            return False


    def _patch_undertale_ini_general(path, updates):
        """Update selected [General] keys without disturbing other INI data."""
        try:
            if os.path.isfile(path):
                with open(path, "r", encoding="utf-8-sig", newline="") as ini_file:
                    original_text = ini_file.read()
            else:
                original_text = ""

            newline = "\r\n" if "\r\n" in original_text else "\n"
            lines = original_text.splitlines()
            general_start = None
            general_end = len(lines)

            for index, line in enumerate(lines):
                stripped = line.strip()
                if stripped.startswith("[") and stripped.endswith("]"):
                    section = stripped[1:-1].strip().lower()
                    if section == "general" and general_start is None:
                        general_start = index
                    elif general_start is not None:
                        general_end = index
                        break

            if general_start is None:
                if lines and lines[-1].strip():
                    lines.append("")
                lines.append("[General]")
                general_start = len(lines) - 1
                general_end = len(lines)

            found = set()
            for index in range(general_start + 1, general_end):
                line = lines[index]
                if "=" not in line:
                    continue
                key = line.split("=", 1)[0].strip().lower()
                if key in updates:
                    value = str(updates[key]).replace('"', '\\"')
                    lines[index] = key.title() + '="' + value + '"'
                    found.add(key)

            insert_at = general_end
            for key, value in updates.items():
                if key not in found:
                    safe_value = str(value).replace('"', '\\"')
                    lines.insert(insert_at, key.title() + '="' + safe_value + '"')
                    insert_at += 1

            trailing_newline = original_text.endswith(("\n", "\r")) or not original_text
            rewritten = newline.join(lines)
            if trailing_newline:
                rewritten += newline

            temp_path = path + ".trifecta_tmp"
            with open(temp_path, "w", encoding="utf-8", newline="") as output_file:
                output_file.write(rewritten)
                output_file.flush()
                os.fsync(output_file.fileno())
            os.replace(temp_path, path)
            return True
        except Exception:
            try:
                temp_path = path + ".trifecta_tmp"
                if os.path.isfile(temp_path):
                    os.remove(temp_path)
            except Exception:
                pass
            return False


    def _patch_undertale_ini_room(path, room="239"):
        """Set [General] Room while preserving all other Undertale settings."""
        return _patch_undertale_ini_general(path, {"room": str(room)})


    def _patch_undertale_ini_genocide_room(path, player_name, room="235"):
        """Align [General] metadata with the staged Genocide save."""
        return _patch_undertale_ini_general(path, {
            "name": str(player_name or "Player"),
            "love": "19",
            "kills": "109",
            "room": str(room),
        })


    def prepare_undertale_chara_genocide_save(save_dir):
        """Stage a pre-Asgore Genocide-route save from a Papyrus-killed save.

        The valid setup uses the game's documented route progression flags,
        Genocide kill counters, Murder Level override, pre-Asgore plot value
        208, and Throne Room 235. This leads into the actual Asgore/Flowey
        finale; Chara's scene follows Flowey's defeat. The post-erasure marker
        files 962/963 are deliberately NOT created here.
        """
        try:
            import shutil

            file0 = os.path.join(save_dir, "file0")
            if not os.path.isfile(file0):
                return False

            with open(file0, "r", encoding="utf-8-sig", newline="") as source_file:
                original_text = source_file.read()
            lines = original_text.splitlines()
            # Current PC Undertale file0 layout (549 entries) is required so
            # the script never guesses at offsets in an unfamiliar save.
            if len(lines) != 549:
                return False

            # Stats at the final Genocide-route stage.
            lines[1] = "19"       # LOVE / LV
            lines[2] = "92"       # HP
            lines[9] = "50000"    # EXP
            lines[11] = "109"     # KILLS

            # file0 flag index = 30 + flag number (per Flowey's Time Machine).
            genocide_flags = {
                26: 16,   # Murder Level override: force LV 16 route state.
                27: 0,    # No miniboss-spared flag; must remain zero.
                45: 4,    # Toriel killed.
                52: 1,    # Doggo killed.
                53: 1,    # Dogamy and Dogaressa killed.
                54: 1,    # Greater Dog killed.
                57: 2,    # Snowdrake killed.
                67: 1,    # Papyrus killed.
                81: 1,    # Shyren killed.
                202: 20,  # Ruins kill counter exhausted.
                203: 16,  # Snowdin kill counter exhausted.
                204: 18,  # Waterfall kill counter exhausted.
                205: 40,  # Hotland/CORE kill counter exhausted.
                251: 1,   # Undyne the Undying killed.
                252: 1,   # Glad Dummy killed.
                350: 1,   # Undyne killed.
                397: 1,   # Muffet killed.
                402: 1,   # Royal Guards killed.
                425: 1,   # Mettaton NEO killed.
            }
            for flag_number, value in genocide_flags.items():
                value_index = 30 + flag_number
                if value_index >= len(lines):
                    return False
                lines[value_index] = str(value)

            # Flowey's Time Machine identifies 208 as Pre-Asgore and 235 as
            # Throne Room. The actual Chara scene occurs after Flowey is beaten.
            lines[542] = "208"
            lines[547] = "235"

            if not _write_undertale_text_lines_atomic(file0, lines, original_text):
                return False

            # Synchronize file9 if present so a hidden autosave does not load
            # the pre-prank state after a Game Over.
            file9 = os.path.join(save_dir, "file9")
            if os.path.isfile(file9):
                temp_file9 = file9 + ".trifecta_tmp"
                shutil.copy2(file0, temp_file9)
                os.replace(temp_file9, file9)

            # A prior Chara post-erasure state would bypass the fresh ending.
            # Those markers were preserved in the backup, so remove only from
            # the temporary live copy for this staged first-Genocide scene.
            for marker in ("system_information_962", "system_information_963"):
                marker_path = os.path.join(save_dir, marker)
                if os.path.isfile(marker_path):
                    os.remove(marker_path)

            player_name = lines[0].strip() if lines and lines[0].strip() else "Player"
            ini_path = os.path.join(save_dir, "undertale.ini")
            if not _patch_undertale_ini_genocide_room(ini_path, player_name, "235"):
                return False

            # Re-open and verify every important field before declaring success.
            with open(file0, "r", encoding="utf-8-sig") as verify_file:
                verified_lines = verify_file.read().splitlines()
            if len(verified_lines) != 549:
                return False
            expected = {
                1: "19", 2: "92", 9: "50000", 11: "109",
                30 + 26: "16", 30 + 27: "0", 30 + 67: "1",
                30 + 202: "20", 30 + 203: "16", 30 + 204: "18",
                30 + 205: "40", 542: "208", 547: "235",
            }
            for index, expected_value in expected.items():
                if verified_lines[index].strip() != expected_value:
                    return False

            if os.path.isfile(file9):
                with open(file9, "rb") as verify_file9, open(file0, "rb") as verify_file0:
                    if verify_file9.read() != verify_file0.read():
                        return False

            return True
        except Exception:
            return False


    def _undertale_trees_match(left_root, right_root):
        """Compare file sets, sizes and hashes for two save-directory trees."""
        try:
            left_files = _undertale_collect_files(left_root)
            right_files = _undertale_collect_files(right_root)
            if set(left_files) != set(right_files):
                return False
            for relative, left_path in left_files.items():
                right_path = right_files[relative]
                if os.path.getsize(left_path) != os.path.getsize(right_path):
                    return False
                if _undertale_file_sha256(left_path) != _undertale_file_sha256(right_path):
                    return False
            return True
        except Exception:
            return False


    def restore_undertale_backup_verified(save_dir, backup_path):
        """Restore the untouched backup using a verified staging directory.

        The backup is never edited. If the VN is externally closed mid-restore,
        the persistent phase remains 'restoring'; on the next launch the script
        can reconstruct the clean working copy from the backup before applying
        the deliberate Dogcheck fallback.
        """
        import shutil

        try:
            if not backup_path or not os.path.isdir(backup_path):
                return False
            if not os.path.isfile(os.path.join(backup_path, "file0")):
                return False

            parent = os.path.dirname(os.path.abspath(save_dir))
            leaf = os.path.basename(os.path.abspath(save_dir))
            staging_path = os.path.join(parent, leaf + ".trifecta_restore_stage")
            old_path = os.path.join(parent, leaf + ".trifecta_before_restore")

            if os.path.isdir(staging_path):
                shutil.rmtree(staging_path, ignore_errors=True)
            shutil.copytree(backup_path, staging_path, symlinks=False)

            if not _undertale_trees_match(backup_path, staging_path):
                shutil.rmtree(staging_path, ignore_errors=True)
                return False

            # A leftover old_path is retained until the new live folder verifies.
            if os.path.exists(save_dir):
                if os.path.exists(old_path):
                    if os.path.isdir(old_path):
                        shutil.rmtree(old_path, ignore_errors=True)
                    else:
                        os.remove(old_path)
                os.replace(save_dir, old_path)

            os.replace(staging_path, save_dir)

            if not _undertale_trees_match(backup_path, save_dir):
                # Attempt rollback. The original backup remains separate either way.
                try:
                    if os.path.isdir(save_dir):
                        shutil.rmtree(save_dir, ignore_errors=True)
                    if os.path.isdir(old_path) and not os.path.exists(save_dir):
                        os.replace(old_path, save_dir)
                except Exception:
                    pass
                return False

            if os.path.isdir(old_path):
                shutil.rmtree(old_path, ignore_errors=True)
            return True
        except Exception:
            return False


    def install_undertale_dogcheck_prank(save_dir):
        """Apply the intentional Dogcheck room only to the live working copy."""
        file0 = os.path.join(save_dir, "file0")
        if not os.path.isfile(file0):
            return False
        if not _patch_undertale_save_for_dogcheck(file0):
            return False

        file9 = os.path.join(save_dir, "file9")
        if os.path.isfile(file9) and not _patch_undertale_save_for_dogcheck(file9):
            return False

        if not _patch_undertale_ini_room(os.path.join(save_dir, "undertale.ini"), "239"):
            return False
        return True


    def read_latest_mas_persistent_data():
        """Read the newest Ren'Py persistent file containing MAS data.

        MAS is a DDLC mod and normally shares the DDLC Ren'Py persistent
        location. This searches the usual Ren'Py game folders, but only
        accepts files that actually contain MAS session and affection data.
        The source file is opened read-only and never modified.
        """
        try:
            from renpy.loadsave import loads

            if renpy.windows:
                appdata = os.environ.get("APPDATA", os.path.expanduser("~"))
                renpy_root = os.path.join(appdata, "RenPy")
            elif renpy.macintosh:
                renpy_root = os.path.expanduser("~/Library/RenPy")
            else:
                renpy_root = os.path.expanduser("~/.renpy")

            candidates = [
                os.path.join(renpy_root, "DDLC-1454445547", "persistent"),
                os.path.join(renpy_root, "DDLC", "persistent"),
            ]
            candidates.extend(
                glob.glob(os.path.join(renpy_root, "DDLC-*", "persistent"))
            )

            existing = []
            seen = set()
            for path in candidates:
                if path in seen or not os.path.isfile(path):
                    continue
                seen.add(path)
                try:
                    existing.append((os.path.getmtime(path), path))
                except OSError:
                    continue

            existing.sort(reverse=True)

            for _modified, path in existing:
                try:
                    with open(path, "rb") as persistent_file:
                        raw_data = persistent_file.read()

                    try:
                        decoded_data = zlib.decompress(raw_data)
                    except zlib.error:
                        decoded_data = raw_data

                    mas_persistent = loads(decoded_data)
                    sessions = getattr(mas_persistent, "sessions", None)
                    affection_data = getattr(
                        mas_persistent, "_mas_affection_data", None
                    )

                    if (
                        hasattr(sessions, "get")
                        and sessions.get("total_playtime") is not None
                        and sessions.get("total_sessions") is not None
                    ):
                        return mas_persistent
                except Exception:
                    continue

        except Exception:
            return None

        return None

    def decode_mas_affection_score(mas_persistent):
        """Decode MAS's current affection score using its native format.

        MAS encodes seven network-endian doubles as:
            struct bytes -> hexadecimal -> Base64
        The first double is the current affection score.
        """
        try:
            encoded = getattr(mas_persistent, "_mas_affection_data", None)
            if encoded is None:
                return None

            if isinstance(encoded, str):
                encoded = encoded.encode("ascii")
            elif not isinstance(encoded, bytes):
                encoded = bytes(encoded)

            hex_data = base64.b64decode(encoded)
            packed_data = binascii.unhexlify(hex_data)
            if len(packed_data) != struct.calcsize("!7d"):
                return None

            values = struct.unpack("!7d", packed_data)
            affection = float(values[0])
            if math.isnan(affection) or math.isinf(affection):
                return None
            return affection

        except Exception:
            return None

    def get_mas_affection_status(affection):
        """Return the official MAS affection tier for a decoded score."""
        if affection is None:
            return None
        if affection <= -100.0:
            return "broken"
        if affection <= -75.0:
            return "distressed"
        if affection <= -30.0:
            return "upset"
        if affection < 50.0:
            return "normal"
        if affection < 100.0:
            return "happy"
        if affection < 400.0:
            return "affectionate"
        if affection < 1000.0:
            return "enamored"
        return "love"

    def mas_easteregg_can_run(flag_name):
        """Allow repeats in developer test mode; otherwise honor one-time flags."""
        if MAS_EASTER_EGG_TEST_MODE:
            return True
        return not bool(getattr(persistent, flag_name, False))

    def mas_easteregg_mark_seen(flag_name):
        """Persist a one-time reaction only during real, non-test play."""
        if not MAS_EASTER_EGG_TEST_MODE:
            setattr(persistent, flag_name, True)
            renpy.save_persistent()

    # Temporary keyboard controls for MAS Easter-egg testing.
    # These are runtime-only: the settings reset to their defaults
    # whenever the game is restarted.
    MAS_EASTER_EGG_TEST_CASES = (
        "last_session_end",
        "total_playtime",
        "total_sessions",
        "broken",
        "distressed",
        "normal",
        "affectionate",
        "love",
        "ddlc_sayori",
        "ddlc_yuri",
        "ddlc_natsuki",
        "ddlc_monika",
        "all",
    )

    def mas_dev_toggle_test_mode():
        store.MAS_EASTER_EGG_TEST_MODE = not bool(store.MAS_EASTER_EGG_TEST_MODE)
        state = "ON" if store.MAS_EASTER_EGG_TEST_MODE else "OFF"
        renpy.notify(
            "EASTER EGG TEST MODE " + state + " | CASE: " + str(store.MAS_EASTER_EGG_TEST_CASE)
        )

    def mas_dev_cycle_test_case(direction):
        cases = MAS_EASTER_EGG_TEST_CASES
        current = getattr(store, "MAS_EASTER_EGG_TEST_CASE", "broken")
        try:
            index = cases.index(current)
        except ValueError:
            index = 0
        index = (index + int(direction)) % len(cases)
        store.MAS_EASTER_EGG_TEST_CASE = cases[index]
        renpy.notify("EASTER EGG TEST CASE: " + store.MAS_EASTER_EGG_TEST_CASE)

    def mas_dev_select_test_case(case_name):
        """Enable test mode and select one scenario from a direct hotkey."""
        if case_name not in MAS_EASTER_EGG_TEST_CASES:
            return
        store.MAS_EASTER_EGG_TEST_MODE = True
        store.MAS_EASTER_EGG_TEST_CASE = case_name
        renpy.notify("EASTER EGG TEST MODE ON | CASE: " + case_name)

    def mas_dev_test_all():
        store.MAS_EASTER_EGG_TEST_MODE = True
        store.MAS_EASTER_EGG_TEST_CASE = "all"
        renpy.notify("EASTER EGG TEST MODE ON | CASE: ALL")

    def mas_dev_disable_test_mode():
        store.MAS_EASTER_EGG_TEST_MODE = False
        renpy.notify("EASTER EGG TEST MODE OFF")

    def get_mas_test_statistics():
        """Build simulated MAS data for testing without a MAS installation."""
        empty = {
            "total_playtime_hours": None,
            "total_sessions": None,
            "last_session_end": None,
            "affection_score": None,
            "affection_status": None,
        }
        case = MAS_EASTER_EGG_TEST_CASE

        if case == "last_session_end":
            empty["last_session_end"] = MAS_EASTER_EGG_TEST_LAST_SESSION_END
        elif case == "total_playtime":
            empty["total_playtime_hours"] = float(MAS_EASTER_EGG_TEST_TOTAL_PLAYTIME_HOURS)
        elif case == "total_sessions":
            empty["total_sessions"] = int(MAS_EASTER_EGG_TEST_TOTAL_SESSIONS)
        elif case in ("broken", "distressed", "normal", "affectionate", "love"):
            scores = {
                "broken": -100.0,
                "distressed": -80.0,
                "normal": 0.0,
                "affectionate": 150.0,
                "love": 1000.0,
            }
            empty["affection_score"] = scores[case]
            empty["affection_status"] = get_mas_affection_status(scores[case])
        elif case == "all":
            # Triggers the timestamp, 100+ hour, session-count and Broken
            # reactions in sequence. Other affection tiers are tested one at a time.
            empty["last_session_end"] = MAS_EASTER_EGG_TEST_LAST_SESSION_END
            empty["total_playtime_hours"] = float(MAS_EASTER_EGG_TEST_TOTAL_PLAYTIME_HOURS)
            empty["total_sessions"] = int(MAS_EASTER_EGG_TEST_TOTAL_SESSIONS)
            empty["affection_score"] = -100.0
            empty["affection_status"] = "broken"
        else:
            return None

        return empty

    def read_mas_statistics():
        """Return MAS session values and affection tier, or simulated test data."""
        if MAS_EASTER_EGG_TEST_MODE:
            return get_mas_test_statistics()

        mas_persistent = read_latest_mas_persistent_data()
        if mas_persistent is None:
            return None

        sessions = getattr(mas_persistent, "sessions", None)
        if not hasattr(sessions, "get"):
            return None

        total_playtime_hours = None
        try:
            duration = sessions.get("total_playtime")
            if hasattr(duration, "total_seconds"):
                total_playtime_hours = duration.total_seconds() / 3600.0
            elif isinstance(duration, (int, float)):
                total_playtime_hours = float(duration) / 3600.0
        except Exception:
            total_playtime_hours = None

        try:
            total_sessions = int(sessions.get("total_sessions"))
        except (TypeError, ValueError, OverflowError):
            total_sessions = None

        last_session_end = sessions.get("last_session_end")
        last_session_end_text = None
        if last_session_end is not None:
            try:
                last_session_end_text = last_session_end.strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                try:
                    last_session_end_text = str(last_session_end)
                except Exception:
                    last_session_end_text = None

        affection_score = decode_mas_affection_score(mas_persistent)

        return {
            "total_playtime_hours": total_playtime_hours,
            "total_sessions": total_sessions,
            "last_session_end": last_session_end_text,
            "affection_score": affection_score,
            "affection_status": get_mas_affection_status(affection_score),
        }

    def start_mas_broken_affection_song():
        """Start the Broken-tier music if its expected asset is installed."""
        song_relative_path = (
            "audio/Electric Piano - HenryMiller Void Theme- "
            "Chopin - Waltz in A Minor - Music Box.mp3"
        )
        song_full_path = os.path.join(config.gamedir, song_relative_path)
        song_root_path = os.path.join(
            config.gamedir,
            "Electric Piano - HenryMiller Void Theme- Chopin - Waltz in A Minor - Music Box.mp3"
        )
        if not os.path.isfile(song_full_path) and not os.path.isfile(song_root_path):
            return False
        try:
            # Ren'Py resolves this relative path from game/ and game/audio/.
            if os.path.isfile(song_full_path):
                renpy.music.play(song_relative_path, channel="music", loop=False)
            else:
                renpy.music.play(
                    "Electric Piano - HenryMiller Void Theme- Chopin - Waltz in A Minor - Music Box.mp3",
                    channel="music",
                    loop=False
                )
            return True
        except Exception:
            return False

    def wait_for_mas_broken_affection_song():
        """Wait until the non-looping Broken-tier music reaches its end."""
        previous_allow_skipping = config.allow_skipping
        config.allow_skipping = False
        try:
            while renpy.music.get_state(channel="music") in ("playing", "paused"):
                # The player cannot skip past this lock while the track runs.
                renpy.pause(0.25, hard=True)
        finally:
            config.allow_skipping = previous_allow_skipping

    config.keymap["quick_save"] = []
    config.keymap["quick_load"] = []
    config.keymap["save"] = []
    config.keymap["load"] = []

    if "crash_return_menu" not in config.always_shown_screens:
        config.always_shown_screens.append("crash_return_menu")

    if "mas_easteregg_dev_hotkeys" not in config.always_shown_screens:
        config.always_shown_screens.append("mas_easteregg_dev_hotkeys")

    if "undertale_f12_debug_hotkey" not in config.always_shown_screens:
        config.always_shown_screens.append("undertale_f12_debug_hotkey")


# ============================================================
# MAS + DDLC EASTER-EGG TEST HOTKEYS
# Unlock these controls through the hidden Trifecta-God main-menu sprite.
# Then use them from the main menu BEFORE clicking Play. F7/F8 cycle through
# MAS statistics/affection tests and all four DDLC story-event tests:
#   F6  - toggle MAS test mode
#   F7  - previous test case (includes DDLC: Sayori/Yuri/Natsuki/Monika)
#   F8  - next test case (includes DDLC: Sayori/Yuri/Natsuki/Monika)
#   F9  - immediately enable test mode and select "all"
#   F10 - immediately disable test mode
#   F11 - open the scrapped CodeValidator debug Easter eggs (manual only)
# These controls do not require Ren'Py's developer console.
# They are runtime-only and reset when the game restarts.
# ============================================================
screen mas_easteregg_dev_hotkeys():
    zorder 2000

    # Debug hotkeys remain unavailable until explicitly enabled in the menu Easter egg.
    if main_menu and persistent.ddlc_debug_unlocked:
        key "K_F1" action Function(mas_dev_select_test_case, "ddlc_sayori")
        key "K_F2" action Function(mas_dev_select_test_case, "ddlc_yuri")
        key "K_F3" action Function(mas_dev_select_test_case, "ddlc_natsuki")
        key "K_F4" action Function(mas_dev_select_test_case, "ddlc_monika")
        key "K_F6" action Function(mas_dev_toggle_test_mode)
        key "K_F7" action Function(mas_dev_cycle_test_case, -1)
        key "K_F8" action Function(mas_dev_cycle_test_case, 1)
        key "K_F9" action Function(mas_dev_test_all)
        key "K_F10" action Function(mas_dev_disable_test_mode)
        key "K_F11" action Call("codevalidator_debug_selector")

        if not missing_asset("characterplaceholder.png"):
            frame:
                xalign 0.99
                yalign 0.015
                padding (12, 8)
                background Solid("#17131dcc")

                vbox:
                    spacing 3
                    text "EASTER EGG TEST MODE: [MAS_EASTER_EGG_TEST_MODE]" size 16 color "#FFFFFF"
                    text "CASE: [MAS_EASTER_EGG_TEST_CASE]" size 15 color "#D8C6E8"
                    text "F1 Sayori | F2 Yuri | F3 Natsuki | F4 Monika" size 13 color "#BBBBBB"
                    text "F6 toggle | F7/F8 cycle | F9 all | F10 off" size 13 color "#BBBBBB"
                    text "F11 scrapped CodeValidator scenes" size 13 color "#BBBBBB"

    # A small, deliberately tucked-away Trifecta-God sprite beside the menu title.
    if main_menu and not renpy.get_screen("ddlc_debug_menu_dialogue"):
        imagebutton:
            idle Transform("images/iamgod.png", xysize=(115, 115), fit="contain")
            hover Transform("images/iamgod.png", xysize=(115, 115), fit="contain")
            xalign 0.985
            yalign 0.43
            focus_mask True
            action Call("ddlc_debug_menu_easteregg")
            tooltip "..."



label ddlc_debug_menu_easteregg:
    # Menu-only conversation. Trifecta-God uses non-abortable slow text.
    $ renpy.block_rollback()
    $ _was_skipping = config.allow_skipping
    $ config.allow_skipping = False

    scene black
    $ renpy.say(tg, "Yo with this you activate debug mode what is debug mode it lets u activate difrent dialogs", interact=False)
    $ renpy.pause(3.5, hard=True)
    $ renpy.say(tg, "so yea what is debug mode it lets you with f1 and such keys to force activate specific flags for set eastereggs or replay them since some of them are locked behind having difrent games", interact=False)
    $ renpy.pause(7.0, hard=True)
    $ renpy.say(tg, "Not every thingy is open ofc id like to let u know that", interact=False)
    $ renpy.pause(2.5, hard=True)

    menu:
        "Activate debug mode":
            $ persistent.ddlc_debug_unlocked = True
            $ renpy.save_persistent()
            tg "Debug mode activated. Have fun poking around, player."
        "No, leave it locked":
            $ persistent.ddlc_debug_unlocked = False
            $ renpy.save_persistent()
            tg "Fair enough. The toys stay locked."

    $ config.allow_skipping = _was_skipping
    return


# ============================================================
# SCRAPPED CODEVALIDATOR EASTER EGGS — MANUAL DEBUG ONLY
# The automatic save/source validator was scrapped after causing an unsupported
# config-variable startup exception. These character reactions are retained as
# dormant lore/test scenes and can only be selected manually with F11 after the
# normal hidden debug unlock. They do not monitor source files or save files.
# ============================================================
label codevalidator_debug_selector:
    # The selector is only available from the main menu after the existing
    # Trifecta-God Easter egg has persistently unlocked debug mode.
    if not main_menu or not persistent.ddlc_debug_unlocked:
        return

    $ renpy.block_rollback()
    menu:
        "codevalidator-trifecta-god":
            call codevalidator_trifecta_god from _call_codevalidator_trifecta_god
        "codevalidator-omnipotence":
            call codevalidator_omnipotence from _call_codevalidator_omnipotence
        "codevalidator-omnipresence":
            call codevalidator_omnipresence from _call_codevalidator_omnipresence
        "codevalidator-omniscience":
            call codevalidator_omniscience from _call_codevalidator_omniscience
        "codevalidator-creation":
            call codevalidator_creation from _call_codevalidator_creation
        "codevalidator-the-end":
            call codevalidator_the_end from _call_codevalidator_the_end
        "codevalidator-totalityslayer":
            call codevalidator_totalityslayer from _call_codevalidator_totalityslayer
        "codevalidator-dave":
            call codevalidator_dave from _call_codevalidator_dave
        "Return to main menu":
            return

    return


label codevalidator_trifecta_god:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("iamgod.png"):
        show trifecta_god_iamgod at character_center with dissolve
    tg "Who decided that."
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_omnipotence:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("conceptartomnipotence.png"):
        show omnipotence_portrait at omnipotence_solo with dissolve
    omnipotence "Fun Fact only gap between us primordials and the trifecta is the author and oc gap anything else we are same power since cmon think for a moment"
    omnipotence "We are eldrich entities predating existance and concepts why would we have a power gap. We are all omnipotent,omnipresence,omniscient and what else is left to be said."
    omnipotence "To add the totality slayer is not with us he is just that powerful and can just do that shit can he beat us ... ofc no he is at best the closes mortal to our power and close is being nice"
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_omnipresence:
    $ renpy.block_rollback()
    scene black
    narration "Omnipresence said no"
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_omniscience:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("primordialomnisciaconceptart.png"):
        show omniscience_portrait at character_center with dissolve
    $ computer_user_name = (os.environ.get("USERNAME") or os.environ.get("USER") or "computer user")
    omniscience "As expected from a mortal like you ([computer_user_name]). But yet again reminder we Primordials know when you try to do that. Omniscience is a fun thing is it not."
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_creation:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("creationakareversedhenry.png"):
        show creation_portrait at character_center with dissolve
    creation "No."
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_the_end:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("reallybrowhyclickonme.png"):
        show the_end_portrait at character_center with dissolve
    the_end "Not happening old sport."
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_totalityslayer:
    $ renpy.block_rollback()
    scene black
    if not missing_asset("totality_slayer_by_realstantrapbetar_dmgacuy-pre.jpg1.jpg"):
        show totality_slayer_portrait at totality_slayer_showcase with dissolve
    narration "The Totality Slayer shook his head before winding up his fist before striki-"
    $ renpy.quit(status=1, save=False)
    return


label codevalidator_dave:
    $ renpy.block_rollback()
    scene black
    dave_miller "Cmon Sport can you not dig around my asshole, its not pleasant when you do that to try to change my code like that. Especially for a compiled version :("
    $ renpy.quit(status=1, save=False)
    return


image entrance_park = "images/112123.png"
image inside_location = "images/inside.png"

image trifecta_god_iamgod = "images/iamgod.png"
image trifecta_god_smoking = "images/idk_random_thing_i_made_on_paint_net_by_realstantrapbetar_dmghpmi-fullview.jpg1.jpg"
image trifecta_god_nosepinch = "images/nosepinchdissapointedtrifecta-god.png"
image narration_portrait = "images/characterplaceholder.png"
image omnipotence_portrait = "images/conceptartomnipotence.png"
image omnipresence_portrait = "images/primordialofomnipresecencefavoriteplushie.png"
image creation_portrait = "images/creationakareversedhenry.png"
image the_end_image = "images/reallybrowhyclickonme.png"
image the_end_portrait = "images/reallybrowhyclickonme.png"
image the_end_clicked_sprite = "images/reallybrowhyclickonme.png"
image omniscience_portrait = "images/primordialomnisciaconceptart.png"
image pc_portrait = "images/pc.png"
image henry_face = "images/characterplaceholder - Copy.png"
image generic_character_placeholder = "images/characterplaceholder.png"
image totality_slayer_portrait = "images/totality_slayer_by_realstantrapbetar_dmgacuy-pre.jpg1.jpg"

transform character_center:
    xalign 0.5
    yalign 1.0
    zoom 0.72

transform totality_slayer_showcase:
    xalign 0.5
    yalign 0.5
    zoom 0.72

transform omnipotence_solo:
    xalign 0.5
    yalign 1.0
    zoom 0.432

transform trifecta_god_smoking_large:
    xalign 0.5
    yalign 1.0
    zoom 2.16

transform creation_pair_active:
    xalign 0.30
    yalign 0.78
    zoom 0.62
    alpha 1.0

transform creation_pair_dim:
    xalign 0.30
    yalign 0.78
    zoom 0.52
    alpha 0.35

transform the_end_pair_active:
    xalign 0.70
    yalign 0.78
    zoom 0.62
    alpha 1.0

transform the_end_pair_dim:
    xalign 0.70
    yalign 0.78
    zoom 0.52
    alpha 0.35

transform the_end_bonus_huge:
    xalign 0.70
    yalign 1.0
    zoom 1.25

transform all_five_primordial_slot(x_position, focused=False):
    xalign x_position
    yalign 1.0
    zoom (0.46 if focused else 0.28)
    alpha (1.0 if focused else 0.38)

transform trifecta_foreground:
    xalign 0.5
    yalign 1.0
    zoom 0.66

transform trifecta_god_random_large:
    xalign 0.5
    yalign 1.0
    zoom 2.16

transform trifecta_foreground_random_large:
    xalign 0.5
    yalign 1.0
    zoom 1.98

screen primordial_pair(active="creation", clickable=True):
    zorder -1

    if active == "creation":
        add "creation_portrait" at creation_pair_active

        if clickable:
            imagebutton:
                idle "the_end_portrait"
                hover "the_end_portrait"
                action Jump("special_bonus_ending")
                at the_end_pair_dim
                focus_mask True
        else:
            add "the_end_portrait" at the_end_pair_dim

    else:
        add "creation_portrait" at creation_pair_dim

        if clickable:
            imagebutton:
                idle "the_end_portrait"
                hover "the_end_portrait"
                action Jump("special_bonus_ending")
                at the_end_pair_active
                focus_mask True
        else:
            add "the_end_portrait" at the_end_pair_active

screen special_bonus_pair:
    zorder -1
    add "the_end_clicked_sprite" at the_end_bonus_huge

screen all_five_primordials(active="the_end", clickable=True, trifecta_front=False, trifecta_image=None):
    zorder -1

    add "omnipotence_portrait" at all_five_primordial_slot(0.10, active == "omnipotence")
    add "omnipresence_portrait" at all_five_primordial_slot(0.30, active == "omnipresence")

    if active == "the_end" and clickable:
        imagebutton:
            idle "the_end_portrait"
            hover "the_end_portrait"
            action Jump("special_bonus_ending")
            at all_five_primordial_slot(0.50, True)
            focus_mask True
    else:
        add "the_end_portrait" at all_five_primordial_slot(0.50, active == "the_end")

    add "omniscience_portrait" at all_five_primordial_slot(0.70, active == "omniscience")
    add "creation_portrait" at all_five_primordial_slot(0.90, active == "creation")

    if trifecta_front and trifecta_image:
        add trifecta_image at trifecta_foreground_random_large


screen henry_crash_visual():
    zorder 100
    add "henry_face" xysize (config.screen_width, config.screen_height)


screen crash_return_menu():
    zorder 250

    if main_menu and persistent.last_crash_reason is not None:
        frame:
            xalign 0.5
            yalign 0.88
            xmaximum 1050
            padding (28, 18)
            background Solid("#17131ddd")

            vbox:
                spacing 6

                text "Dave" size 26 bold True

                if persistent.last_crash_reason == "trifecta":
                    text "you came back not suprised at all" size 22
                else:
                    text "You had met an end yet, You came back" size 22


    if persistent.last_crash_reason is not None:
        $ persistent.last_crash_reason = None
        $ renpy.save_persistent()

# ============================================================
# FEATHERINE / UMINEKO VISUAL-NOVEL DETECTION
# Local, read-only detection. No process scanning, network calls,
# file modification, downloads, or changes to other games.
# Includes the main arcs, official side-story VNs, Saku compilations,
# and recognised Umineko Project installs. Excludes Golden Fantasia (a
# fighting game), DLC, soundtracks and other non-VN extras.
#
# Steam base-game AppIDs:
#   406550 = Question Arcs
#   639490 = Answer Arcs
# Other installed Steam Umineko VN manifests are matched by title,
# allowing Saku / later official base-game releases to be recognised.
# GOG editions are detected by installed product metadata.
# Saku, Tsubasa, Hane and Umineko Project-style installs are also
# detected from registered install paths / known game folders.
# ============================================================

init python:
    # --------------------------------------------------------
    # LOCAL TEST SWITCH (does not inspect or install Umineko).
    # Set FEATHERINE_TEST_MODE = True to simulate a detected game
    # and preview the reaction without purchasing/installing it.
    # FEATHERINE_TEST_REACTION can be "random" or one of the
    # reaction keys listed in pregame_easteregg_dispatch below, including
    # "totality_slayer".
    # Set FEATHERINE_TEST_MODE back to False before publishing.
    # --------------------------------------------------------
    FEATHERINE_TEST_MODE = False
    FEATHERINE_TEST_REACTION = "random"

    def _is_umineko_vn_title(value):
        """Recognize Umineko VN titles while excluding non-VN extras."""
        if not isinstance(value, str):
            return False

        normalized = value.lower().replace('_', ' ').replace('-', ' ')
        has_umineko = (
            "umineko" in normalized
            or "うみねこ" in normalized
        )

        if not has_umineko:
            return False

        # Explicit exclusions: the Steam fighting game and non-game extras.
        excluded_terms = (
            "golden fantasia",
            "goldenfantasia",
            "soundtrack",
            "wallpaper",
            "artbook",
            "dlc",
        )
        if any(term in normalized for term in excluded_terms):
            return False

        # Recognize the main arcs, compilation, side-story VNs and common
        # alternate naming used by the original Japanese PC releases.
        accepted_terms = (
            "umineko",
            "うみねこ",
            "when they cry",
            "naku koro ni",
            "umineko project",
        )
        return any(term in normalized for term in accepted_terms)

    def _steam_roots_for_detection():
        """Find standard Steam roots plus registered Steam install paths."""
        roots = set()

        if renpy.windows:
            roots.add(os.path.join(
                os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"),
                "Steam"
            ))
            roots.add(os.path.join(
                os.environ.get("PROGRAMFILES", r"C:\Program Files"),
                "Steam"
            ))
            roots.add(os.path.join(
                os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
                "Programs", "Steam"
            ))

            try:
                import winreg
                registry_locations = (
                    (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
                    (winreg.HKEY_LOCAL_MACHINE, r"Software\Valve\Steam"),
                    (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Valve\Steam"),
                )
                for hive, key_name in registry_locations:
                    try:
                        with winreg.OpenKey(hive, key_name) as key:
                            for value_name in ("SteamPath", "InstallPath"):
                                try:
                                    value, _ = winreg.QueryValueEx(key, value_name)
                                    if isinstance(value, str) and value:
                                        roots.add(os.path.expandvars(value))
                                except OSError:
                                    pass
                    except OSError:
                        pass
            except Exception:
                pass

        elif renpy.macintosh:
            roots.update((
                os.path.expanduser("~/Library/Application Support/Steam"),
                "/Applications/Steam.app/Contents/MacOS",
            ))
        else:
            roots.update((
                os.path.expanduser("~/.steam/steam"),
                os.path.expanduser("~/.local/share/Steam"),
                os.path.expanduser("~/.var/app/com.valvesoftware.Steam/.local/share/Steam"),
            ))

        return [root for root in roots if os.path.isdir(root)]

    def _steam_umineko_vn_installed():
        """Detect either Steam base-game VN; DLC and Golden Fantasia are ignored."""
        app_ids = ("406550", "639490")
        libraries = set()

        for steam_root in _steam_roots_for_detection():
            libraries.add(steam_root)
            vdf_path = os.path.join(steam_root, "steamapps", "libraryfolders.vdf")

            try:
                with open(vdf_path, "r", encoding="utf-8", errors="ignore") as vdf_file:
                    vdf_data = vdf_file.read()
            except Exception:
                vdf_data = ""

            # Current Steam libraryfolders.vdf format.
            for library_path in re.findall(
                r'"path"\s*"([^"]+)"', vdf_data, re.IGNORECASE
            ):
                library_path = os.path.expandvars(library_path.replace("\\\\", "\\"))
                if os.path.isdir(library_path):
                    libraries.add(library_path)

            # Older Steam libraryfolders.vdf format.
            for library_path in re.findall(
                r'^\s*"\d+"\s*"([^"]+)"\s*$', vdf_data, re.MULTILINE
            ):
                library_path = os.path.expandvars(library_path.replace("\\\\", "\\"))
                if os.path.isdir(library_path):
                    libraries.add(library_path)

        for library in libraries:
            steamapps_directory = os.path.join(library, "steamapps")
            manifests_to_check = set(
                "appmanifest_" + app_id + ".acf" for app_id in app_ids
            )

            # Also inspect installed Steam app manifests by their product name.
            # This lets a future official Umineko Saku app be recognised without
            # guessing its Steam AppID before the publisher assigns one. DLC names
            # and Golden Fantasia are excluded by _is_umineko_vn_title().
            try:
                for filename in os.listdir(steamapps_directory):
                    if filename.lower().startswith("appmanifest_") and filename.lower().endswith(".acf"):
                        manifests_to_check.add(filename)
            except Exception:
                pass

            for manifest_name in manifests_to_check:
                manifest = os.path.join(steamapps_directory, manifest_name)
                if not os.path.isfile(manifest):
                    continue

                try:
                    with open(manifest, "r", encoding="utf-8", errors="ignore") as manifest_file:
                        manifest_data = manifest_file.read()

                    app_id_match = re.search(
                        r'"appid"\s*"(\d+)"', manifest_data, re.IGNORECASE
                    )
                    app_id = app_id_match.group(1) if app_id_match else ""
                    name_match = re.search(
                        r'"name"\s*"([^"]+)"', manifest_data, re.IGNORECASE
                    )
                    product_name = name_match.group(1) if name_match else ""

                    is_known_base_game = app_id in app_ids
                    is_named_umineko_vn = _is_umineko_vn_title(product_name)
                    if not is_known_base_game and not is_named_umineko_vn:
                        continue

                    install_dir_match = re.search(
                        r'"installdir"\s*"([^"]+)"',
                        manifest_data,
                        re.IGNORECASE
                    )
                    if install_dir_match:
                        game_directory = os.path.join(
                            steamapps_directory,
                            "common",
                            install_dir_match.group(1)
                        )
                        if os.path.isdir(game_directory):
                            return True
                    else:
                        # The installed app manifest is present and product matched.
                        return True
                except Exception:
                    continue

        return False

    def _registered_umineko_install_paths():
        """Read Windows uninstall/GOG registry records; never write to them."""
        paths = []
        if not renpy.windows:
            return paths

        try:
            import winreg
        except Exception:
            return paths

        registry_roots = (
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\GOG.com\Games"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\GOG.com\Games"),
            (winreg.HKEY_CURRENT_USER, r"Software\GOG.com\Games"),
        )

        for hive, root_name in registry_roots:
            try:
                with winreg.OpenKey(hive, root_name) as root_key:
                    index = 0
                    while True:
                        try:
                            subkey_name = winreg.EnumKey(root_key, index)
                        except OSError:
                            break
                        index += 1

                        try:
                            with winreg.OpenKey(root_key, subkey_name) as game_key:
                                values = {}
                                value_index = 0
                                while True:
                                    try:
                                        value_name, value_data, _ = winreg.EnumValue(
                                            game_key, value_index
                                        )
                                    except OSError:
                                        break
                                    value_index += 1
                                    if isinstance(value_data, str):
                                        values[value_name.lower()] = value_data

                                display_name = " ".join((
                                    values.get("displayname", ""),
                                    values.get("gamename", ""),
                                    values.get("productname", ""),
                                    values.get("name", ""),
                                    subkey_name,
                                ))

                                is_known_gog_answer_arcs_id = (subkey_name == "1654193651")
                                if not _is_umineko_vn_title(display_name) and not is_known_gog_answer_arcs_id:
                                    continue

                                if is_known_gog_answer_arcs_id and "gog.com\\games" in root_name.lower():
                                    return ["GOG_ANSWER_ARCS_INSTALLED"]

                                for field in (
                                    "path", "installdir", "installlocation",
                                    "gamepath", "workingdir", "uninstallstring"
                                ):
                                    candidate = values.get(field, "")
                                    if not candidate:
                                        continue
                                    candidate = os.path.expandvars(candidate.strip('"'))
                                    if field == "uninstallstring":
                                        candidate = os.path.dirname(candidate)
                                    if os.path.exists(candidate):
                                        paths.append(candidate)
                                        break

                                # A title key beneath GOG.com\Games is itself
                                # an installed-product record, not a store-library listing.
                                if "gog.com\\games" in root_name.lower():
                                    for field in ("path", "installdir", "gamepath"):
                                        candidate = values.get(field, "")
                                        if candidate and os.path.exists(os.path.expandvars(candidate)):
                                            paths.append(os.path.expandvars(candidate))
                                            break
                        except OSError:
                            continue
            except OSError:
                continue

        return paths

    def _known_umineko_scan_roots():
        """Return bounded, ordinary game-install locations to inspect."""
        home = os.path.expanduser("~")
        roots = {
            os.path.join(os.environ.get("PROGRAMFILES", r"C:\Program Files"), "07th Expansion"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"), "07th Expansion"),
            os.path.join(os.environ.get("PROGRAMFILES", r"C:\Program Files"), "GOG Galaxy", "Games"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"), "GOG Galaxy", "Games"),
            r"C:\07th Expansion",
            r"D:\07th Expansion",
            r"C:\GOG Games",
            r"D:\GOG Games",
            r"C:\Games",
            r"D:\Games",
            os.path.join(home, "Games"),
            os.path.join(home, "GOG Games"),
            os.path.join(home, "Documents", "Games"),
            os.path.join(home, "Desktop"),
        }

        # Optional semicolon-separated extra folders for non-standard installs.
        # Example: UMINEKO_GAME_PATHS=E:\VisualNovels;F:\OldGames
        extra_paths = os.environ.get("UMINEKO_GAME_PATHS", "")
        for extra_path in extra_paths.split(os.pathsep):
            extra_path = os.path.expandvars(extra_path.strip())
            if extra_path:
                roots.add(extra_path)

        for registered_path in _registered_umineko_install_paths():
            roots.add(registered_path)

        return [root for root in roots if os.path.isdir(root)]

    def _known_umineko_folders_installed():
        """Find Saku/Tsubasa/Hane/Umineko Project and other local VN folders."""
        title_executables = (
            "[07th-mod] umineko tsubasa.exe",
            "[07th-mod] umineko hane.exe",
        )

        for root in _known_umineko_scan_roots():
            if _is_umineko_vn_title(os.path.basename(os.path.normpath(root))):
                return True

            # Limit traversal depth: this is not a whole-drive scan.
            root_depth = root.rstrip(os.sep).count(os.sep)
            for current, directories, files in os.walk(root):
                depth = current.rstrip(os.sep).count(os.sep) - root_depth
                if depth >= 3:
                    directories[:] = []
                else:
                    # Avoid crawling unrelated large directories.
                    directories[:] = [
                        name for name in directories
                        if name.lower() not in (
                            "windows", "system32", "node_modules",
                            "programdata", "$recycle.bin"
                        )
                    ]

                for filename in files:
                    if filename.lower() in title_executables:
                        return True

                for directory_name in directories:
                    if _is_umineko_vn_title(directory_name):
                        candidate = os.path.join(current, directory_name)
                        if os.path.isdir(candidate):
                            return True

        return False

    def detect_featherine_visual_novel():
        """Detect installed Umineko VNs locally; exclude DLC and Golden Fantasia."""
        # Developer test override: simulate a positive detection without
        # requiring any Umineko/Featherine game to be installed.
        if FEATHERINE_TEST_MODE:
            return True

        try:
            if _steam_umineko_vn_installed():
                return True
            if _registered_umineko_install_paths():
                return True
            if _known_umineko_folders_installed():
                return True
        except Exception:
            # Detection failure must not break the Ren'Py project itself.
            return False
        return False


# ============================================================
# DOOM DETECTION + TOTALITY SLAYER IMAGE BACKUP
# Local-only checks: Steam manifests, GOG/Windows install records,
# Epic Games manifests, and known DOOM save-data locations.
# This intentionally does NOT distinguish purchased vs. non-purchased copies,
# does not inspect running processes, and does not contact any servers.
# ============================================================

init python:
    import hashlib
    import json
    import shutil

    # Steam game App IDs for released DOOM games and classic packages.
    # DLC, soundtracks, tools and cosmetic-only packages are excluded by title.
    DOOM_STEAM_APP_IDS = frozenset((
        "2280",       # DOOM + DOOM II (current combined classic package)
        "2290",       # Final DOOM (legacy Steam app)
        "2300",       # DOOM II (legacy Steam app)
        "9160",       # Master Levels for DOOM II (legacy standalone app)
        "9050",       # DOOM 3
        "208200",     # DOOM 3: BFG Edition
        "379720",     # DOOM (2016)
        "650000",     # DOOM VFR
        "782330",     # DOOM Eternal
        "1148590",    # DOOM 64
        "3017860",    # DOOM: The Dark Ages
        "3978420",    # DOOM 3: Phobos (Steam release)
    ))

    TOTALITY_SLAYER_FILENAME = "totality_slayer_by_realstantrapbetar_dmgacuy-pre.jpg1.jpg"

    def _is_doom_base_game_title(value):
        """Match DOOM game names while excluding soundtrack/DLC/tools."""
        if not isinstance(value, str):
            return False
        normalized = value.lower().replace("_", " ").replace("-", " ")
        if "doom" not in normalized:
            return False
        excluded = (
            "soundtrack", "music", "dlc", "expansion pack", "cosmetic",
            "skin pack", "wallpaper", "artbook", "idstudio", "editor tool",
            "dedicated server", "ancient gods", "rip and tear pack",
        )
        return not any(term in normalized for term in excluded)

    def _steam_library_paths_for_doom():
        """Use the already-defined Steam root finder and enumerate libraries."""
        libraries = set()
        for steam_root in _steam_roots_for_detection():
            if os.path.isdir(steam_root):
                libraries.add(steam_root)
            vdf_path = os.path.join(steam_root, "steamapps", "libraryfolders.vdf")
            try:
                with open(vdf_path, "r", encoding="utf-8", errors="ignore") as vdf_file:
                    vdf_data = vdf_file.read()
            except Exception:
                vdf_data = ""
            for library_path in re.findall(r'"path"\s*"([^"]+)"', vdf_data, re.IGNORECASE):
                library_path = os.path.expandvars(library_path.replace("\\\\", "\\"))
                if os.path.isdir(library_path):
                    libraries.add(library_path)
            for library_path in re.findall(
                r'^\s*"\d+"\s*"([^"]+)"\s*$', vdf_data, re.MULTILINE
            ):
                library_path = os.path.expandvars(library_path.replace("\\\\", "\\"))
                if os.path.isdir(library_path):
                    libraries.add(library_path)
        return libraries

    def _steam_doom_game_installed():
        """Detect known DOOM Steam app manifests or a DOOM-named game manifest."""
        for library in _steam_library_paths_for_doom():
            steamapps = os.path.join(library, "steamapps")
            try:
                manifest_names = [
                    name for name in os.listdir(steamapps)
                    if name.lower().startswith("appmanifest_") and name.lower().endswith(".acf")
                ]
            except Exception:
                continue

            for manifest_name in manifest_names:
                manifest_path = os.path.join(steamapps, manifest_name)
                try:
                    with open(manifest_path, "r", encoding="utf-8", errors="ignore") as handle:
                        data = handle.read()
                    app_match = re.search(r'"appid"\s*"(\d+)"', data, re.IGNORECASE)
                    name_match = re.search(r'"name"\s*"([^"]+)"', data, re.IGNORECASE)
                    install_match = re.search(r'"installdir"\s*"([^"]+)"', data, re.IGNORECASE)
                    app_id = app_match.group(1) if app_match else ""
                    app_name = name_match.group(1) if name_match else ""
                    if app_id not in DOOM_STEAM_APP_IDS and not _is_doom_base_game_title(app_name):
                        continue
                    if install_match:
                        game_path = os.path.join(steamapps, "common", install_match.group(1))
                        if os.path.isdir(game_path):
                            return True
                    elif app_id in DOOM_STEAM_APP_IDS:
                        return True
                except Exception:
                    continue
        return False

    def _doom_registered_install_detected():
        """Check local GOG and Windows uninstall records without changing them."""
        if not renpy.windows:
            return False
        try:
            import winreg
        except Exception:
            return False

        roots = (
            (winreg.HKEY_LOCAL_MACHINE, r"Software\GOG.com\Games"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\GOG.com\Games"),
            (winreg.HKEY_CURRENT_USER, r"Software\GOG.com\Games"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall"),
        )

        for hive, root_name in roots:
            try:
                with winreg.OpenKey(hive, root_name) as root_key:
                    index = 0
                    while True:
                        try:
                            subkey_name = winreg.EnumKey(root_key, index)
                        except OSError:
                            break
                        index += 1
                        try:
                            with winreg.OpenKey(root_key, subkey_name) as game_key:
                                values = {}
                                value_index = 0
                                while True:
                                    try:
                                        name, value, _ = winreg.EnumValue(game_key, value_index)
                                    except OSError:
                                        break
                                    value_index += 1
                                    if isinstance(value, str):
                                        values[name.lower()] = value
                                display = " ".join((
                                    values.get("displayname", ""),
                                    values.get("gamename", ""),
                                    values.get("productname", ""),
                                    values.get("name", ""),
                                    subkey_name,
                                ))
                                if not _is_doom_base_game_title(display):
                                    continue
                                for field in ("path", "installdir", "installlocation", "gamepath", "workingdir"):
                                    candidate = os.path.expandvars(values.get(field, "").strip('"'))
                                    if candidate and os.path.isdir(candidate):
                                        return True
                                uninstall = values.get("uninstallstring", "")
                                if uninstall:
                                    uninstall_path = os.path.expandvars(uninstall.strip('"'))
                                    if os.path.isfile(uninstall_path) and _is_doom_base_game_title(display):
                                        return True
                        except OSError:
                            continue
            except OSError:
                continue
        return False

    def _epic_doom_game_installed():
        """Read Epic Launcher .item manifests and verify the install folder exists."""
        if not renpy.windows:
            return False
        program_data = os.environ.get("PROGRAMDATA", r"C:\ProgramData")
        manifest_dir = os.path.join(
            program_data, "Epic", "EpicGamesLauncher", "Data", "Manifests"
        )
        if not os.path.isdir(manifest_dir):
            return False
        try:
            filenames = [name for name in os.listdir(manifest_dir) if name.lower().endswith(".item")]
        except Exception:
            return False
        for filename in filenames:
            try:
                with open(os.path.join(manifest_dir, filename), "r", encoding="utf-8") as handle:
                    record = json.load(handle)
                title = " ".join((
                    str(record.get("DisplayName", "")),
                    str(record.get("AppName", "")),
                ))
                location = os.path.expandvars(str(record.get("InstallLocation", "")))
                if _is_doom_base_game_title(title) and location and os.path.isdir(location):
                    return True
            except Exception:
                continue
        return False

    def _path_has_files(path, max_depth=3):
        """True only when a candidate save directory contains at least one file."""
        if not os.path.isdir(path):
            return False
        base_depth = path.rstrip(os.sep).count(os.sep)
        try:
            for current, dirs, files in os.walk(path):
                depth = current.rstrip(os.sep).count(os.sep) - base_depth
                if files:
                    return True
                if depth >= max_depth:
                    dirs[:] = []
        except Exception:
            return False
        return False

    def _known_doom_install_folders_detected():
        """Check a short list of common game folders for DOOM-named installs."""
        home = os.path.expanduser("~")
        roots = (
            os.path.join(os.environ.get("PROGRAMFILES", r"C:\Program Files"), "Epic Games"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"), "Epic Games"),
            os.path.join(os.environ.get("PROGRAMFILES", r"C:\Program Files"), "GOG Galaxy", "Games"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"), "GOG Galaxy", "Games"),
            r"C:\GOG Games", r"D:\GOG Games", r"C:\Games", r"D:\Games",
            os.path.join(home, "GOG Games"), os.path.join(home, "Games"),
        )
        for root in roots:
            if not os.path.isdir(root):
                continue
            try:
                for name in os.listdir(root):
                    candidate = os.path.join(root, name)
                    if os.path.isdir(candidate) and _is_doom_base_game_title(name):
                        return True
            except Exception:
                continue
        return False

    def _doom_save_data_detected():
        """Check documented DOOM save folders and known Steam cloud-save folders."""
        home = os.path.expanduser("~")
        userprofile = os.environ.get("USERPROFILE", home)
        candidates = []

        saved_games = os.path.join(userprofile, "Saved Games", "id Software")
        for title_folder in ("DOOM", "DOOMEternal", "DOOM 3"):
            candidates.append(os.path.join(saved_games, title_folder))

        documents = os.path.join(userprofile, "Documents", "My Games", "id Software")
        for title_folder in ("DOOM", "DOOMEternal", "DOOM 3"):
            candidates.append(os.path.join(documents, title_folder))

        local_app_data = os.environ.get("LOCALAPPDATA", os.path.join(userprofile, "AppData", "Local"))
        candidates.append(os.path.join(
            local_app_data, "Packages", "BethesdaSoftworks.DOOMEternal-PC_3275kfvn8vcwc",
            "SystemAppData", "wgs"
        ))

        # Native DOOM 3 saves on Linux and common macOS user-data locations.
        candidates.extend((
            os.path.join(home, ".doom3", "base", "savegames"),
            os.path.join(home, ".doom3", "d3xp", "savegames"),
            os.path.join(home, "Library", "Application Support", "id Software", "DOOM"),
            os.path.join(home, "Library", "Application Support", "id Software", "DOOMEternal"),
        ))

        for candidate in candidates:
            if _path_has_files(candidate):
                return True

        # Steam Cloud / Proton stores per-app data under userdata/ or compatdata/.
        for steam_root in _steam_roots_for_detection():
            userdata = os.path.join(steam_root, "userdata")
            try:
                user_ids = os.listdir(userdata)
            except Exception:
                user_ids = []
            for user_id in user_ids:
                for app_id in DOOM_STEAM_APP_IDS:
                    remote = os.path.join(userdata, user_id, app_id, "remote")
                    if _path_has_files(remote):
                        return True

            steamapps = os.path.join(steam_root, "steamapps")
            for app_id in DOOM_STEAM_APP_IDS:
                proton_saves = os.path.join(
                    steamapps, "compatdata", app_id, "pfx", "drive_c", "users",
                    "steamuser", "Saved Games", "id Software"
                )
                if _path_has_files(proton_saves):
                    return True
        return False

    def detect_doom_game_or_saves():
        """Return True for a locally detected DOOM install or recognised save data."""
        try:
            return bool(
                _steam_doom_game_installed()
                or _doom_registered_install_detected()
                or _epic_doom_game_installed()
                or _known_doom_install_folders_detected()
                or _doom_save_data_detected()
            )
        except Exception:
            # This Easter egg must never prevent the VN from starting if a
            # store manifest or platform registry cannot be read.
            return False

    def _totality_file_sha256(path):
        digest = hashlib.sha256()
        with open(path, "rb") as handle:
            while True:
                chunk = handle.read(1024 * 1024)
                if not chunk:
                    break
                digest.update(chunk)
        return digest.hexdigest()

    def _ensure_directory(path):
        if not os.path.isdir(path):
            os.makedirs(path)

    def _copy_totality_file_verified(source, destination):
        """Copy through a temporary file and verify bytes before replacing target."""
        temporary = destination + ".trifecta_tmp"
        try:
            _ensure_directory(os.path.dirname(destination))
            if os.path.exists(temporary):
                os.remove(temporary)
            shutil.copy2(source, temporary)
            if _totality_file_sha256(source) != _totality_file_sha256(temporary):
                os.remove(temporary)
                return False
            if os.path.exists(destination):
                os.remove(destination)
            os.rename(temporary, destination)
            return _totality_file_sha256(source) == _totality_file_sha256(destination)
        except Exception:
            try:
                if os.path.exists(temporary):
                    os.remove(temporary)
            except Exception:
                pass
            return False

    def prepare_totality_slayer_image():
        """Create a persistent duplicate, or restore a deleted image from it.

        Returns: 'present', 'restored', 'missing_no_backup', or 'restore_failed'.
        The duplicate lives in Ren'Py's user save directory, outside game/images.
        """
        relative_path = os.path.join("images", TOTALITY_SLAYER_FILENAME)
        source_path = os.path.join(config.gamedir, "images", TOTALITY_SLAYER_FILENAME)
        save_root = getattr(config, "savedir", None) or config.gamedir
        backup_root = os.path.join(save_root, "trifecta_asset_backups")
        backup_path = os.path.join(backup_root, TOTALITY_SLAYER_FILENAME)

        try:
            if os.path.isfile(source_path):
                if not os.path.isfile(backup_path):
                    if not _copy_totality_file_verified(source_path, backup_path):
                        return "present"
                return "present"

            if os.path.isfile(backup_path):
                if _copy_totality_file_verified(backup_path, source_path):
                    return "restored"
                return "restore_failed"

            # If the asset is inside a Ren'Py archive, try to extract one copy
            # before declaring that no backup exists.
            try:
                packed_asset = renpy.file(relative_path.replace("\\", "/"))
                try:
                    payload = packed_asset.read()
                finally:
                    try:
                        packed_asset.close()
                    except Exception:
                        pass
                if payload:
                    _ensure_directory(backup_root)
                    with open(backup_path, "wb") as backup_file:
                        backup_file.write(payload)
                    with open(backup_path, "rb") as check_file:
                        verified_payload = check_file.read()
                    if verified_payload != payload:
                        return "restore_failed"
                    _ensure_directory(os.path.dirname(source_path))
                    with open(source_path, "wb") as restored_file:
                        restored_file.write(payload)
                    return "restored"
            except Exception:
                pass

            return "missing_no_backup"
        except Exception:
            return "restore_failed"


# ============================================================
# ADDITIONAL EASTER EGG CODE: MISSING IMAGE TIMELINES
# All events use the actual Ren'Py Character objects, so the
# normal dialogue box displays the correct speaker name.
# Checks run only after the player clicks Play.
# ============================================================

init python:
    def missing_asset(filename):
        """Return True when an image is absent from game/images."""
        return not os.path.isfile(os.path.join(config.gamedir, "images", filename))

    # Sprite-only recovery pool. Backgrounds, Dave's foundational portrait,
    # the generic character placeholder, and Totality Slayer are intentionally
    # excluded from automatic restoration.
    SPRITE_RECOVERY_FILES = (
        "characterplaceholder - Copy.png",
        "conceptartomnipotence.png",
        "creationakareversedhenry.png",
        "dfgsdf.png",
        "iamgod.png",
        "idk_random_thing_i_made_on_paint_net_by_realstantrapbetar_dmghpmi-fullview.jpg1.jpg",
        "nosepinchdissapointedtrifecta-god.png",
        "pc.png",
        "primordialofomnipresecencefavoriteplushie.png",
        "primordialomnisciaconceptart.png",
        "sdfsdfsd.png",
        "reallybrowhyclickonme.png",
        "reallybrowhyclickonme.jpg",
    )

    def restore_missing_sprite_assets():
        """Restore deleted sprite files from copies made while they existed."""
        import shutil
        image_dir = os.path.join(config.gamedir, "images")
        backup_dir = os.path.join(config.gamedir, "sprite_easteregg_backups")
        try:
            if not os.path.isdir(backup_dir):
                os.makedirs(backup_dir)
            restored = []
            for filename in SPRITE_RECOVERY_FILES:
                source = os.path.join(image_dir, filename)
                backup = os.path.join(backup_dir, filename)
                # Capture a valid original the first time the game sees it.
                if os.path.isfile(source) and not os.path.isfile(backup):
                    shutil.copy2(source, backup)
                # Restore only sprite assets, never backgrounds/placeholders.
                elif not os.path.isfile(source) and os.path.isfile(backup):
                    shutil.copy2(backup, source)
                    restored.append(filename)
            return restored
        except Exception:
            return []

    def download_dave_joke_sprite():
        """Fetch the temporary joke sprite only after the player opts in."""
        import urllib.request
        url = "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/u/dce3682d-d0b8-4ec3-8330-7330fa8ab1d4/u28r7f.png/v1/fill/w_1192,h_670/spriteforajokeurlatemptignore_by_realstantrapbetar_dnle7vq-pre.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NzIwIiwicGF0aCI6Ii91L2RjZTM2ODJkLWQwYjgtNGVjMy04MzMwLTczMzBmYThhYjFkNC91MjhyN2YucG5nIiwid2lkdGgiOiI8PTEyODAifV1dLCJhdWQiOlsidXJuOnNlcnZpY2U6aW1hZ2Uub3BlcmF0aW9ucyJdfQ.6q9etsjYCOLl5Eu9R__Hm_sun7sGWiytwkG8VBLBJIY"
        destination = os.path.join(config.gamedir, "images", "dave_joke_temp.png")
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "RenPy visual novel"})
            with urllib.request.urlopen(request, timeout=10) as response:
                data = response.read()
            if not data:
                return False
            with open(destination, "wb") as handle:
                handle.write(data)
            return True
        except Exception:
            return False

    def delete_dave_joke_sprite():
        path = os.path.join(config.gamedir, "images", "dave_joke_temp.png")
        try:
            if os.path.isfile(path):
                os.remove(path)
        except Exception:
            pass


    def mark_dave_deletion_void_pending():
        """Remember that the menu had to crash because Dave's image was missing."""
        if getattr(persistent, "dave_deletion_void_pending", 0) != 1:
            persistent.dave_deletion_void_pending = 1
            renpy.save_persistent()

    def get_missing_sprite_count():
        """Count missing sprite assets, excluding Dave's menu-guard sprite.

        The End's PNG/JPG names are treated as one logical sprite slot,
        so deleting both formats still counts as one missing sprite.
        Backgrounds (112123.png and inside.png) are not sprite slots.
        """
        sprite_files = (
            "characterplaceholder - Copy.png",
            "conceptartomnipotence.png",
            "creationakareversedhenry.png",
            "dfgsdf.png",
            "iamgod.png",
            "idk_random_thing_i_made_on_paint_net_by_realstantrapbetar_dmghpmi-fullview.jpg1.jpg",
            "nosepinchdissapointedtrifecta-god.png",
            "pc.png",
            "primordialofomnipresecencefavoriteplushie.png",
            "primordialomnisciaconceptart.png",
            "sdfsdfsd.png",
            "placeholder.png",
        )

        missing_count = sum(1 for filename in sprite_files if missing_asset(filename))

        # Either missing format triggers The End's special event.
        # Count this as one logical sprite, even if both formats are absent.
        if (
            missing_asset("reallybrowhyclickonme.png")
            or missing_asset("reallybrowhyclickonme.jpg")
        ):
            missing_count += 1

        return missing_count

    def get_missing_asset_event():
        """Return the appropriate Play-time missing-image event."""

        # If more than one non-Dave sprite is missing, use the generic
        # Trifecta-God reprimand instead of an individual sprite event.
        if get_missing_sprite_count() > 1:
            return "multiple_sprites"

        # Park background has its own single-file timeline.
        if missing_asset("112123.png"):
            return "park"

        # characterplaceholder.png is handled separately on the main menu.
        # It is deliberately excluded from the multi-sprite count.

        if missing_asset("characterplaceholder - Copy.png"):
            return "end_placeholder"

        if missing_asset("conceptartomnipotence.png"):
            return "omnipotence"

        if missing_asset("creationakareversedhenry.png"):
            return "creation"

        if missing_asset("dfgsdf.png"):
            return "trifecta_dfgsdf"

        if missing_asset("iamgod.png"):
            return "trifecta_iamgod"

        if missing_asset("idk_random_thing_i_made_on_paint_net_by_realstantrapbetar_dmghpmi-fullview.jpg1.jpg"):
            return "trifecta_smoking"

        # inside.png is a playable alternate timeline, handled in label start.

        if missing_asset("nosepinchdissapointedtrifecta-god.png"):
            return "trifecta_nosepinch"

        if missing_asset("pc.png"):
            return "player_character"

        if missing_asset("primordialofomnipresecencefavoriteplushie.png"):
            return "omnipresence"

        if missing_asset("primordialomnisciaconceptart.png"):
            return "omniscience"

        # Either the PNG OR the JPG being absent triggers this event.
        if (
            missing_asset("reallybrowhyclickonme.png")
            or missing_asset("reallybrowhyclickonme.jpg")
        ):
            return "the_end"

        if missing_asset("sdfsdfsd.png"):
            return "trifecta_sdfsdfsd"

        if missing_asset("placeholder.png"):
            return "darkness_placeholder"

        return None

# ============================================================
# MAIN-MENU-ONLY EXCEPTION: characterplaceholder.png
# This one file is checked as soon as the main menu loads.
# It does NOT wait for Play like the other missing-file events.
# Dave is shown briefly, then the game exits automatically.
# ============================================================
label dave_missing_menu_event:
    scene black
    if not missing_asset("nosepinchdissapointedtrifecta-god.png"):
        show trifecta_god_nosepinch at character_center with dissolve
        tg "Hey jackass Dave is the foundational piller of this visual novel restore him cuz i wont do it for you. Il be waiting here"
    else:
        tg "Congrads jackass you deleted the foundational code and one of my sprites you know what give me access to the web real quick why im asking for permision so i make it clear im not trying to be a virus here"
        menu:
            "Grant permission to open the browser and fetch the temporary sprite":
                $ dave_web_permission_granted = True
                # Opening the channel is a user-authorized browser action.
                $ renpy.open_url("https://www.youtube.com/@stantrapbetar")
                $ dave_temp_sprite_ok = download_dave_joke_sprite()
                if dave_temp_sprite_ok:
                    show expression "images/dave_joke_temp.png" as dave_joke_temp at character_center with dissolve
                    tg "Now now player you cannot just delete the ancour of reality and exept everything to be fixed bad player"
                    hide dave_joke_temp with dissolve
                    $ delete_dave_joke_sprite()
                else:
                    $ dave_permission_checks = 0
                    while dave_permission_checks < 5:
                        pause 2.0
                        $ dave_permission_checks += 1
                    tg "Either 1. you dont have wifi. 2. did not grant permision or 3. ur wifi is so slow rn it cant download jackshit in span of 10 seconds either way crash and fic it urself"
            "Do not grant permission":
                $ dave_permission_checks = 0
                while dave_permission_checks < 5:
                    pause 2.0
                    $ dave_permission_checks += 1
                tg "Either 1. you dont have wifi. 2. did not grant permision or 3. ur wifi is so slow rn it cant download jackshit in span of 10 seconds either way crash and fic it urself"
    $ renpy.quit(status=1, save=False)
    return


screen characterplaceholder_menu_crash():

    modal True
    zorder 1000

    add Solid("#000000")

    if not missing_asset("characterplaceholder - Copy.png"):
        add "henry_face" xysize (config.screen_width, config.screen_height)
    else:
        text "Dave":
            xalign 0.5
            yalign 0.5
            size 64
            bold True

    timer 0.01 action Start("dave_missing_menu_event")


screen missing_characterplaceholder_menu_guard():

    zorder 1000

    if main_menu and missing_asset("characterplaceholder.png"):
        # Save a one-shot flag before the menu's automatic crash.
        timer 0.01 action Function(mark_dave_deletion_void_pending)
        use characterplaceholder_menu_crash


init python:
    if "missing_characterplaceholder_menu_guard" not in config.always_shown_screens:
        config.always_shown_screens.append("missing_characterplaceholder_menu_guard")


label undertale_papyrus_stage_chara:
    $ renpy.block_rollback()
    scene black

    if persistent.undertale_prank_phase == "announce_chara":
        $ undertale_name_for_dialogue = read_undertale_papyrus_state()
        $ undertale_name_for_dialogue = undertale_name_for_dialogue['player_name'] if undertale_name_for_dialogue else 'Player'
        tg "So your the jackass [undertale_name_for_dialogue] who killed Papyrus. You know imma do something else instead imma close this for you so you can go to undertale real quick i left you a suprise"

    $ persistent.undertale_prank_phase = "staging_chara"
    $ renpy.save_persistent()

    # If this label is being resumed after a close during staging, start clean
    # from the verified backup before applying the staged Genocide state again.
    if persistent.undertale_prank_phase == "staging_chara":
        $ undertale_cleaned_for_staging = restore_undertale_backup_verified(persistent.undertale_prank_save_dir, persistent.undertale_prank_backup_path)
    else:
        $ undertale_cleaned_for_staging = True

    if undertale_cleaned_for_staging:
        $ undertale_chara_stage_ok = prepare_undertale_chara_genocide_save(persistent.undertale_prank_save_dir)
    else:
        $ undertale_chara_stage_ok = False

    if undertale_chara_stage_ok:
        $ persistent.undertale_prank_phase = "awaiting_chara"
        $ persistent.undertale_prank_in_progress = True
        $ persistent.undertale_papyrus_dogcheck_prank_seen = True
        $ renpy.save_persistent()
        $ renpy.quit(status=0, save=False)
        return
    else:
        # No partial staged save should be left if preparation fails.
        $ undertale_stage_rollback_ok = restore_undertale_backup_verified(persistent.undertale_prank_save_dir, persistent.undertale_prank_backup_path)
        if undertale_stage_rollback_ok:
            $ persistent.undertale_prank_phase = "completed"
            $ persistent.undertale_prank_in_progress = False
            $ persistent.undertale_prank_expected_exit = False
            $ persistent.undertale_papyrus_dogcheck_prank_seen = True
            $ renpy.save_persistent()
            tg "Couldn't prepare the Chara finale save correctly. I restored your original Undertale files, sport. Nothing got left half-written."
        else:
            $ persistent.undertale_prank_phase = "restoring"
            $ persistent.undertale_prank_in_progress = True
            $ persistent.undertale_prank_manual_restore_required = True
            $ renpy.save_persistent()
            tg "The stage setup failed and the rollback needs another pass. Reopen me for the recovery routine. Backup: [persistent.undertale_prank_backup_path]"
            $ renpy.quit(status=1, save=False)
            return

    $ renpy.quit(status=1, save=False)
    return


# ============================================================
# UNDERTALE SAVE GREETING + F12 DEBUG REPLAY
# The greeting appears once after Play when local Undertale save
# metadata is found. Choice 2 enables F12 replay from the main menu.
# Every spoken line selects a fresh random available TG sprite.
# ============================================================

screen undertale_f12_debug_hotkey():
    # F12 is only an arming flag on the main menu. It never opens dialogue.
    # The pending flag is consumed by label start after the player clicks Play.
    if main_menu and persistent.undertale_intro_debug_enabled:
        key "K_F12" action Function(arm_undertale_f12_debug)


label undertale_first_visit_greeting:
    $ renpy.block_rollback()
    scene black
    $ undertale_greeting_previous_sprite = None

    $ undertale_greeting_previous_sprite = choose_undertale_greeting_sprite(undertale_greeting_previous_sprite)
    if undertale_greeting_previous_sprite:
        show expression undertale_greeting_previous_sprite as undertale_greeting_portrait at trifecta_god_random_large with dissolve
    tg "Oh my form ignore it (made it be rng stuff) so yea i detected your undertale save files but im to lazy to check if you actually installed it cuz the visual novel code only say if you actually got legidament copy"

    $ undertale_greeting_previous_sprite = choose_undertale_greeting_sprite(undertale_greeting_previous_sprite)
    if undertale_greeting_previous_sprite:
        show expression undertale_greeting_previous_sprite as undertale_greeting_portrait at trifecta_god_random_large with dissolve
    tg "Yea so i outed many pirates just now so imma ask this now rq"

    $ undertale_greeting_previous_sprite = choose_undertale_greeting_sprite(undertale_greeting_previous_sprite)
    if undertale_greeting_previous_sprite:
        show expression undertale_greeting_previous_sprite as undertale_greeting_portrait at trifecta_god_random_large with dissolve
    tg "1. Carry on and never this to appear again 2. Carry on but you want to see this and 3. delete your save files cuz you dont want chara to own your soul."

    $ undertale_greeting_previous_sprite = choose_undertale_greeting_sprite(undertale_greeting_previous_sprite)
    if undertale_greeting_previous_sprite:
        show expression undertale_greeting_previous_sprite as undertale_greeting_portrait at trifecta_god_random_large with dissolve
    tg "and id like to make it clear i can detect if you actually got undertale installed but then i would be classified as a virus on ur machine"

    $ undertale_greeting_previous_sprite = choose_undertale_greeting_sprite(undertale_greeting_previous_sprite)
    if undertale_greeting_previous_sprite:
        show expression undertale_greeting_previous_sprite as undertale_greeting_portrait at trifecta_god_random_large with dissolve
    tg "Oh yea fyi not to make it intrusive when you just want to do undertale quick total save reset press f12 when in the menu to trigger it with special debug mode code for you"

    menu:
        "1. Carry on and never show this greeting again":
            $ persistent.undertale_intro_seen = True
            $ persistent.undertale_intro_choice = "never"
            $ persistent.undertale_intro_debug_enabled = False
            $ persistent.undertale_f12_debug_pending = False
            $ renpy.save_persistent()

        "2. Carry on; enable the F12 debug greeting":
            $ persistent.undertale_intro_seen = True
            $ persistent.undertale_intro_choice = "debug"
            $ persistent.undertale_intro_debug_enabled = True
            $ renpy.save_persistent()

        "3. Permanently delete Undertale save data (NO BACKUP)":
            $ undertale_reset_info = detect_undertale_save_data()
            if undertale_reset_info:
                $ undertale_reset_ok, undertale_reset_result = reset_undertale_saves_to_fresh_state(undertale_reset_info["save_dir"])
            else:
                $ undertale_reset_ok, undertale_reset_result = (False, "No Undertale save data was found.")

            $ persistent.undertale_intro_seen = True
            $ persistent.undertale_intro_choice = "never"
            $ persistent.undertale_intro_debug_enabled = False
            $ persistent.undertale_f12_debug_pending = False
            if undertale_reset_ok:
                $ renpy.save_persistent()
            else:
                $ renpy.save_persistent()
                centered "UNDERTALE SAVE RESET FAILED: [undertale_reset_result]"

    hide undertale_greeting_portrait
    return


label undertale_f12_debug_menu:
    $ renpy.block_rollback()
    scene black
    $ undertale_debug_previous_sprite = None

    $ undertale_debug_previous_sprite = choose_undertale_greeting_sprite(undertale_debug_previous_sprite)
    if undertale_debug_previous_sprite:
        show expression undertale_debug_previous_sprite as undertale_debug_portrait at trifecta_god_random_large with dissolve
    tg "What i said my sprites are rng after all love. Now yea you know the drill since you pressed correct"

    $ undertale_debug_previous_sprite = choose_undertale_greeting_sprite(undertale_debug_previous_sprite)
    if undertale_debug_previous_sprite:
        show expression undertale_debug_previous_sprite as undertale_debug_portrait at trifecta_god_random_large with dissolve
    tg "button or unlucky bastard but i dont care. Il keep same dialog cuz im not writing brand new one or gonna install artificial inteligent text generating model to try and fail to speak like me"

    $ undertale_debug_previous_sprite = choose_undertale_greeting_sprite(undertale_debug_previous_sprite)
    if undertale_debug_previous_sprite:
        show expression undertale_debug_previous_sprite as undertale_debug_portrait at trifecta_god_random_large with dissolve
    tg "now the options wipe the undertale save or dont cuz you wanted to see this dialog"

    menu:
        "Permanently delete Undertale save data (NO BACKUP)":
            $ undertale_reset_info = detect_undertale_save_data()
            if undertale_reset_info:
                $ undertale_reset_ok, undertale_reset_result = reset_undertale_saves_to_fresh_state(undertale_reset_info["save_dir"])
            else:
                $ undertale_reset_ok, undertale_reset_result = (False, "No Undertale save data was found.")

            $ renpy.save_persistent()
            if not undertale_reset_ok:
                centered "UNDERTALE SAVE RESET FAILED: [undertale_reset_result]"

        "Don't wipe anything; return to the menu":
            pass

    hide undertale_debug_portrait
    return


# The game starts here.
# ============================================================
# SINGLE PRE-GAME EASTER-EGG DISPATCHER
# At most ONE pre-game Easter egg runs per click on Play.
# Priority order:
#   1. Interrupted/active Undertale recovery transaction
#   2. Missing-image event (including multi-sprite deletion)
#   3. Papyrus-death Chara transaction
#   4. Featherine / Umineko block
#   5. Latest DDLC event
#   6. Armed F12 Undertale debug event
#   7. First-visit Undertale save greeting
#   8. One MAS statistic/relationship event
#   9. Totality Slayer / DOOM detection
# The first matching event returns to the normal VN (or exits if that
# particular event is designed to crash/close). All later checks are skipped.
# ============================================================
label pregame_easteregg_dispatch:

    # An interrupted Broken-tier music lock is already an active event.
    if persistent.mas_broken_song_pending:
        $ mas_song_restarted = start_mas_broken_affection_song()
        if mas_song_restarted:
            $ wait_for_mas_broken_affection_song()
        $ persistent.mas_broken_song_pending = False
        $ renpy.save_persistent()
        return

    # --------------------------------------------------------
    # Undertale transaction recovery always takes priority.
    # --------------------------------------------------------
    if persistent.undertale_prank_phase == "awaiting_chara":
        $ renpy.block_rollback()
        # Persist the restoration phase BEFORE dialogue/restoration. If the
        # VN closes or crashes at any point in this section, the next Play
        # enters the interrupted-recovery Dogcheck branch.
        $ persistent.undertale_prank_phase = "restoring"
        $ persistent.undertale_prank_in_progress = True
        $ persistent.undertale_prank_expected_exit = False
        $ renpy.save_persistent()

        scene black
        tg "yep proper flags in check, il undo the damages rq. Sans is my more favorite than papyrus ngl and Chara. Cant tell which one would be my favorite of all time im indecisive at quiestions like that."

        $ undertale_restore_ok = restore_undertale_backup_verified(persistent.undertale_prank_save_dir, persistent.undertale_prank_backup_path)
        if undertale_restore_ok:
            $ persistent.undertale_prank_phase = "completed"
            $ persistent.undertale_prank_in_progress = False
            $ persistent.undertale_prank_expected_exit = False
            $ persistent.undertale_prank_manual_restore_required = False
            $ persistent.undertale_prank_interrupted = False
            $ persistent.undertale_papyrus_dogcheck_prank_seen = True
            $ renpy.save_persistent()
            return
        else:
            tg "Well shit. The restore didn't verify. I'm leaving the recovery marker active; close and reopen me and I'll do the emergency routine. Backup: [persistent.undertale_prank_backup_path]"
            $ renpy.quit(status=1, save=False)
            return

    elif persistent.undertale_prank_phase == "restoring":
        $ renpy.block_rollback()
        scene black
        tg "Hey Jackie Chan Asriel Dremuer! You just fucked your undertale save file why did u close it?! Now even the back up is bricked same for ur game enjoy eternal dog checks. Unless you fix it yourself!"

        $ undertale_rebuilt_ok = restore_undertale_backup_verified(persistent.undertale_prank_save_dir, persistent.undertale_prank_backup_path)
        if undertale_rebuilt_ok:
            $ undertale_dogcheck_ok = install_undertale_dogcheck_prank(persistent.undertale_prank_save_dir)
        else:
            $ undertale_dogcheck_ok = False

        if undertale_dogcheck_ok:
            $ persistent.undertale_prank_phase = "dogcheck_locked"
            $ persistent.undertale_prank_in_progress = False
            $ persistent.undertale_prank_interrupted = True
            $ persistent.undertale_prank_manual_restore_required = True
            $ renpy.save_persistent()
            tg "There. Undertale now loads into the Annoying Dog's Dogcheck room. The verified backup is still intact at [persistent.undertale_prank_backup_path]. Manually restore that folder to reset the prank."
        else:
            $ persistent.undertale_prank_in_progress = True
            $ persistent.undertale_prank_manual_restore_required = True
            $ renpy.save_persistent()
            tg "The emergency Dogcheck setup failed, but the original backup is still at [persistent.undertale_prank_backup_path]. Restart me to retry the recovery routine."

        $ renpy.quit(status=1, save=False)
        return

    elif persistent.undertale_prank_phase in ("announce_chara", "staging_chara"):
        jump undertale_papyrus_stage_chara

    elif persistent.undertale_prank_phase == "dogcheck_locked":
        # Dogcheck remains in Undertale until the player manually restores
        # their save. Suppress every other Easter egg on this VN launch.
        return

    # --------------------------------------------------------
    # Missing image events outrank game-detection Easter eggs.
    # A sprite deletion therefore suppresses Totality Slayer, DDLC, etc.
    # --------------------------------------------------------
    $ missing_event = get_missing_asset_event()

    # Capture the deleted sprite(s) before restoring them from their
    # first-run recovery copies. Dave and placeholders are never restored.
    $ restored_sprite_files = []
    if not missing_asset("characterplaceholder.png"):
        $ restored_sprite_files = restore_missing_sprite_assets()

    if missing_event == "multiple_sprites":
        tg "Hey Jackass so how about you stop fucking the sprites and already get to playing it to one of the endings."
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "park":
        tg "So yea why the fuck is the park file missing if you deleted it for this great now put it back"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "end_placeholder":
        the_end "How Quiant you managed to sucesfully ended one of the image vessels i use. Good job."
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "omnipotence":
        omnipotence "Then it seems you cant imagine someone sexy as i am, oh boy sucks you cant see these muscles!"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "creation":
        creation ".... God fucking Dammit my design got reduced here to orange Henry (The End) to make shit faster"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "trifecta_dfgsdf":
        tg "asshole bring it back"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "trifecta_iamgod":
        tg "Really Jackass i worked hard good 30 minutes drawing it"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "trifecta_smoking":
        tg "honestly dont blame u smoking is harmful"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "trifecta_nosepinch":
        tg "Ok jackass now i cant show how dissapointed i am cuz u deleted the sprite"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "player_character":
        $ detected_ddlc_name = detect_ddlc_player_name()
        if detected_ddlc_name:
            $ pc_name = detected_ddlc_name
        pc "Hey me how about you return my sprite."
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "omnipresence":
        omniscience "I wish to let you know that Omnipresence flipped you off in 9 dimensions"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "omniscience":
        the_end "Why cant help but applaude at you for deleting that pain in the ass. But as expected that peace ended as soon as it begun"
        omniscience "YOU JACKASS YOU DELETED ME IN MY DEBUT GAME"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "the_end":
        the_end "how quaint thinking deleting my main sprite will work"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "trifecta_sdfsdfsd":
        tg "Hey jackass drop it if ur diong it for the dialog just look at the OPEN SOURCE CODE"
        if restored_sprite_files:
            narration "You watch in realization as you realize they un-errased themselves"
        $ renpy.quit(status=1, save=False)
        return
    elif missing_event == "darkness_placeholder":
        show trifecta_god_nosepinch at character_center with dissolve
        tg "yea so ....  fun fact that guy is gay so yea u thinking oh yea that guy is gay ur correct..."
        tg "btw that guy is not mine its from a guy i know he did not care so yea"
        tg "he was cannoincally a cat aswell so yea im literally wasting ur time right now"
        tg "he is from save cosmology as RPB-009 aka Darkness"
        $ renpy.quit(status=1, save=False)
        return

    # --------------------------------------------------------
    # Papyrus-death event: one active event, with a persistent transaction.
    # It is intentionally loopable across separate VN launches while the
    # Undertale save still records Papyrus as dead. The original save remains
    # backed up for each Chara trip/rejoin restore.
    # --------------------------------------------------------
    # Papyrus is deliberately loopable: after a successful recovery the
    # original save still records his death, so the prank can run again on a
    # later Play. The active transaction phases above prevent it from
    # restarting during the same multi-stage visit.
    $ undertale_state = read_undertale_papyrus_state()
    if undertale_state is not None and undertale_state["papyrus_status"] == 1:
        $ undertale_backup_info = create_verified_undertale_backup(undertale_state["save_dir"])
        if undertale_backup_info is not None:
            $ persistent.undertale_prank_backup_path = undertale_backup_info["backup_path"]
            $ persistent.undertale_prank_save_dir = undertale_state["save_dir"]
            $ persistent.undertale_prank_phase = "announce_chara"
            $ persistent.undertale_prank_in_progress = True
            $ persistent.undertale_prank_expected_exit = False
            $ persistent.undertale_prank_manual_restore_required = False
            $ persistent.undertale_prank_interrupted = False
            $ renpy.save_persistent()
            jump undertale_papyrus_stage_chara
        else:
            tg "I found Papyrus's record, but couldn't make and verify a full backup. Undertale's original files were left alone."
            return

    # --------------------------------------------------------
    # Featherine / Umineko block. It is one event and exits the VN.
    # --------------------------------------------------------
    if detect_featherine_visual_novel():
        $ featherine_reaction_options = (
            "trifecta", "the_end", "creation", "dave",
            "omniscience", "omnipresence", "omnipotence",
            "totality_slayer",
        )
        if FEATHERINE_TEST_MODE and FEATHERINE_TEST_REACTION in featherine_reaction_options:
            $ featherine_reaction = FEATHERINE_TEST_REACTION
        else:
            $ featherine_reaction = renpy.random.choice(featherine_reaction_options)

        if featherine_reaction == "trifecta":
            tg "Oh that power scaling whore. You can politely go fuck yourself. Or delete the games i dont want em to see em installed when i try to show this shitpost come on i have standards."
        elif featherine_reaction == "the_end":
            the_end "Hmmm how quiat that annoying toad. That witch, deeming those are installed i dont see a point of you being here."
        elif featherine_reaction == "creation":
            creation "It seems you had created your own crash loop now. Just uninstal umineko visual novels and it should let you come back here go ahead create the timeline you want to see."
        elif featherine_reaction == "dave":
            dave_miller "Old Sport, you fucking pervert. Have some decency featherien is not even that hot."
        elif featherine_reaction == "omniscience":
            omniscience "I knew you had em installed go ahead remove em."
        elif featherine_reaction == "omnipresence":
            omnipresence "How we know oh its simple, steam is a snitch."
        elif featherine_reaction == "omnipotence":
            omnipotence "How we know if its legit or pirated copy? Oh we just dont care if its pirated, we are being petty if its legit purchased."
        elif featherine_reaction == "totality_slayer":
            scene black
            if not missing_asset("totality_slayer_by_realstantrapbetar_dmgacuy-pre.jpg1.jpg"):
                show totality_slayer_portrait at totality_slayer_showcase with dissolve
            narration "The Totality Slayer looked into your soul before, reaching out towards you. Before yoinking down bringing down the entire narritive la-"

        $ renpy.quit(status=1, save=False)
        return

    # --------------------------------------------------------
    # Latest DDLC event: choose at most one character reaction.
    # --------------------------------------------------------
    $ ddlc_latest_event = get_ddlc_event_for_easteregg()
    if ddlc_latest_event == "sayori" and mas_easteregg_can_run("ddlc_easteregg_sayori_seen"):
        $ mas_easteregg_mark_seen("ddlc_easteregg_sayori_seen")
        tg "Welp i guess she left you on 'Hanged' haha its funny because its an shitty suicide joke about Sayori"
        return
    elif ddlc_latest_event == "yuri" and mas_easteregg_can_run("ddlc_easteregg_yuri_seen"):
        $ mas_easteregg_mark_seen("ddlc_easteregg_yuri_seen")
        tg ".... i remember when i played the og. Where after i misclicked on Monica before the suicide scene Yuri did not stop she keeped on stabbing into herself her guts getting shreaded each stab 3 stabs in non stop stabbed herself for a good hour with that maniac grin the text glitched corrupted stuff nothing more to be said. Yuri was my favorite one.... that sucks welp just pixels what to be said"
        return
    elif ddlc_latest_event == "monika" and mas_easteregg_can_run("ddlc_easteregg_monika_seen"):
        $ mas_easteregg_mark_seen("ddlc_easteregg_monika_seen")
        tg "Oh deleted her?... ok honestly she is one of my favorites not really care that much"
        return
    elif ddlc_latest_event == "natsuki" and mas_easteregg_can_run("ddlc_easteregg_natsuki_seen"):
        $ mas_easteregg_mark_seen("ddlc_easteregg_natsuki_seen")
        tg "... I legit forgot about her whole existance. hmm Natsuki intresting girl."
        return

    # --------------------------------------------------------
    # F12 debug greeting is Play-only. If another event won priority,
    # the pending flag remains armed for the next Play.
    # --------------------------------------------------------
    if persistent.undertale_f12_debug_pending:
        $ persistent.undertale_f12_debug_pending = False
        $ renpy.save_persistent()
        call undertale_f12_debug_menu from _call_undertale_f12_debug_menu
        return

    # --------------------------------------------------------
    # First-visit Undertale save greeting (one event, five lines).
    # A Papyrus death was already handled above and takes priority.
    # --------------------------------------------------------
    if not persistent.undertale_intro_seen:
        $ undertale_detected_info = detect_undertale_save_data()
        if undertale_detected_info is not None:
            call undertale_first_visit_greeting from _call_undertale_first_visit_greeting
            return

    # --------------------------------------------------------
    # MAS: only ONE statistic/relationship reaction per Play.
    # Priority: last session end, >100h, sessions, then affection tier.
    # Separate persistent flags let later events appear on later launches.
    # --------------------------------------------------------
    $ mas_stats = read_mas_statistics()
    if mas_stats is not None:
        if (mas_stats["last_session_end"] is not None
                and mas_easteregg_can_run("mas_easteregg_last_session_end_seen")):
            $ mas_last_session_end_display = mas_stats["last_session_end"]
            $ mas_easteregg_mark_seen("mas_easteregg_last_session_end_seen")
            tg "So i see you do have your private time with Monca you perv. Lets see here ([mas_last_session_end_display])."
            return
        elif (mas_stats["total_playtime_hours"] is not None
                and mas_stats["total_playtime_hours"] > 100.0
                and mas_easteregg_can_run("mas_easteregg_total_playtime_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_total_playtime_seen")
            tg "... I beg your finest fucking pardon how unemployed are you?"
            tg "what is point of being 100+ hours staring at monica what are you doing busy jerking off for 5 days straight"
            return
        elif (mas_stats["total_sessions"] is not None
                and mas_stats["total_sessions"] > 0
                and mas_easteregg_can_run("mas_easteregg_total_sessions_seen")):
            $ mas_total_sessions_display = mas_stats["total_sessions"]
            $ mas_easteregg_mark_seen("mas_easteregg_total_sessions_seen")
            tg "... why did you open [mas_total_sessions_display] sessions and then come here did you read the source code bud or just really unlucky to be outed by me"
            return
        elif (mas_stats["affection_status"] == "broken"
                and mas_easteregg_can_run("mas_easteregg_affection_broken_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_affection_broken_seen")
            $ mas_broken_song_started = start_mas_broken_affection_song()
            $ persistent.mas_broken_song_pending = bool(mas_broken_song_started)
            $ renpy.save_persistent()
            tg "Wow could not save a relentionship with a bearly sentient toaster. Why do i hear piano in the background this vn dont even have audio files"
            tg "..."
            tg "... Honestly im not gonna tell you to stop it i want to hear it out."
            if mas_broken_song_started:
                $ wait_for_mas_broken_affection_song()
            $ persistent.mas_broken_song_pending = False
            $ renpy.save_persistent()
            return
        elif (mas_stats["affection_status"] == "distressed"
                and mas_easteregg_can_run("mas_easteregg_affection_distressed_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_affection_distressed_seen")
            tg "... Welp Monica life is a shitshow well about to be because of you... wait she is 18 i can make a sex joke. So what did you go suprise anal or what."
            return
        elif (mas_stats["affection_status"] == "normal"
                and mas_easteregg_can_run("mas_easteregg_affection_normal_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_affection_normal_seen")
            tg "Tell Monica i said hi."
            return
        elif (mas_stats["affection_status"] == "affectionate"
                and mas_easteregg_can_run("mas_easteregg_affection_affectionate_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_affection_affectionate_seen")
            tg "Hey advice from my buddy Jake your on tier 1 to 5 but DO NOT GO TIER 15 yet."
            return
        elif (mas_stats["affection_status"] == "love"
                and mas_easteregg_can_run("mas_easteregg_affection_love_seen")):
            $ mas_easteregg_mark_seen("mas_easteregg_affection_love_seen")
            tg "Good job you c an make a relentsionship work with an character madly obessed with you. So when im getting an invite to yalls wedding?"
            return

    # --------------------------------------------------------
    # Totality Slayer is the LAST fallback Easter egg.
    # It appears only when no missing-sprite, Undertale, DDLC, MAS,
    # Umineko or other start event claimed this launch.
    # --------------------------------------------------------
    $ totality_asset_state = prepare_totality_slayer_image()
    $ doom_is_detected = detect_doom_game_or_saves()

    if totality_asset_state == "restored":
        scene black
        show totality_slayer_portrait at totality_slayer_showcase with dissolve
        if doom_is_detected:
            totality_slayer "Rip and Tear till its done."
        narration "As you stare at the bringer of doom across the infinite totalities, he shook his head slowly at you. He knows what you did."
        centered "Crashed by Totality Slayer"
        $ renpy.quit(status=1, save=False)
        return
    elif totality_asset_state in ("missing_no_backup", "restore_failed"):
        scene black
        narration "The Totality Slayer image is missing, and its backup could not be restored. Put the original image back into game/images so a verified duplicate can be created."
        centered "Crashed by Totality Slayer"
        $ renpy.quit(status=1, save=False)
        return
    elif doom_is_detected:
        scene black
        show totality_slayer_portrait at totality_slayer_showcase with dissolve
        totality_slayer "Rip and Tear till its done."
        hide totality_slayer_portrait with dissolve
        return

    return


label start:

    # Dave's missing base portrait remains the special main-menu exception.
    if persistent.dave_deletion_void_pending == 1:
        scene black
        dave_miller "GOD DAMMIT EXPIRED FUCK! DONT DO THAT! YOU REALIZE HOW UNCONFTORBLE TO BE SEND IN THE VOID OF DELETION!"
        $ persistent.dave_deletion_void_pending = 0
        $ renpy.save_persistent()
        $ renpy.quit(status=1, save=False)
        return

    # Exactly ONE pre-game Easter egg may run on each Play.
    # The dispatcher returns after the first matching event; lower-priority
    # events wait for a later Play instead of stacking with the first one.
    call pregame_easteregg_dispatch from _call_pregame_easteregg_dispatch

    # Clear the crash marker only after the player starts the game.
    if persistent.last_crash_reason is not None:
        $ persistent.last_crash_reason = None
        $ renpy.save_persistent()

    # Entrance Park Background
    scene entrance_park

    tg "After a shitwhile of unemployement, you find yourself a job at fazbenders park."

    tg "As what cleaning crew, repair boy or such? Nope!"

    tg "Because (Trifetca-)God thouth it be funny your not working for the park segment."

    tg "You work at the haunted chuckie cheese with a dumbass who got his dick stuck inside a ketchup bottle."







    # inside.png has a playable alternate timeline instead of a menu crash.
    $ inside_background_missing = missing_asset("inside.png")

    if inside_background_missing:
        scene black
    else:
        scene inside_location

    pause 3.0
    show trifecta_god_smoking at trifecta_god_smoking_large with dissolve

    if inside_background_missing:
        tg "Ok bro why deleted it, the budget of fazbender was low not that low. Well u know leave or be god slayer il resume to default dialog after this."
    else:
        tg "So yea .... i had a random momentary idea to make a visual novel"

        tg "then i remembered how lazy i am and how much work it is"

        tg "so as result i got lazy"

        tg "yea il give you 2 options now"

        tg "get greedy"

        tg "or leave and wait till an actual visual novel appears which is actual quality or such stuff"

        tg "so yea here ur options go"

    hide trifecta_god_smoking with dissolve


# MENU SYSTEM: Dave calls every menu a buffet if you leave it on screen long enough.
    menu:
        "Leave":
            tg "k great il corrupt your save now with the follow up being just of Dave dancing"
            jump begin_dave_corruption

        "God Slayer":
            jump god_slayer



label god_slayer:

    # God Slayer begins on a pure black background. Transparent sprites reveal black.
    scene black
    show trifecta_god_nosepinch at character_center with dissolve

    tg "oh great now i gotta make up elaborate lore to overexplain how you seemingly killed boundless gods aka me"

    tg "and the primordials to learn how futile it is from our very uncomprihendable nature and more meta reinforcements"


    tg "the only gap between me and the primordials is just that im the fucking author stand in the author self insert"

    tg "and they are the characters in question which will somehow get confused in so many ways of infinity"


    tg "only for the simple answer is its just meta-narritive bullshit power dynamic of the self-aware reality"

    tg "the only difrence of me and primordials is that im the writter and they are the ocs"


    tg "and i fell into a loop to overexplain the same concept yea yea"

    # Three seconds for the scene to breathe before the journey narration begins.
    pause 3.0
    hide trifecta_god_nosepinch with dissolve

    narration "As you made your way trough existance"

    narration "You learned more and more finding out via the librarys of omniscience and scripts of fate"


    narration "and xiomino cultivators (i said that wrong i know) to transend on and on"


    narration "as reslut you started to unravel the strings of existance the very binary code achiving meta-sentience no other mortal yet achived"



    narration "of current found records where you pushed out challanging the gods"

    narration "destroying there blender playground"


    narration "there sfm playground"


    narration "there drawing tablet (no actually what type of jackass destroys the drawing tablet)"



    narration "now you are in what you belive is the authorial void standing blade in hand as you finally meet the gods"

    narration "who ruined your life for making you to work at fazbenders"

    pause 3.0
    show omnipotence_portrait at omnipotence_solo with Dissolve(renpy.random.uniform(5.0, 10.0))


    omnipotence "i see ur resolve your loss of authority finding thid path"

    omnipotence "interesting is it not"


    omnipotence "either way"

    omnipotence "you are not here to see my gains"

    omnipotence "but to ask for lore and stuff"


    omnipotence "nothing much to be said besides the primordials are beings who transend experience"

    omnipotence "better said"

    omnipotence "we predate it"

    omnipotence "before everything existance"


    omnipotence "nothing but the author void"

    omnipotence "just us 5 eldrich beings and the trifecta-god"


    omnipotence "our author"

    omnipotence "then he declares existance"

    omnipotence "later on we became concepts personified as concepts came to be"

    pause 3.0
    hide omnipotence_portrait with dissolve
    show omnipresence_portrait at character_center with dissolve

    omnipresence "so many questions but so little and many answers"

    omnipresence "author void void is as you would say The Biblical Void aka"

    omnipresence "nothing existing"


    omnipresence "as well technically its the barrier between fiction and reality but thats meta nonsense"

    omnipresence "which most likely will be decanonized"


    omnipresence "and what about the author being above us"

    omnipresence "come on"

    omnipresence "its like saying fictional character can beat the writter"

    pause 3.0
    hide omnipresence_portrait with dissolve
    show screen primordial_pair(active="creation", clickable=True) with dissolve

    creation "Oh how lovely the player character gained sentience"

    pause 3.0
    show screen primordial_pair(active="the_end", clickable=True) with dissolve

    the_end "how quiant indeed Genesis yet futile attempt of the one behind the screen"


    the_end "so much efford to lose it all now"

    the_end "came with questions ur gonna leave with more"

    the_end "trying to comprihend the uncomprihendable"

    the_end "carry on now sport"

    pause 3.0
    show screen primordial_pair(active="creation", clickable=True) with dissolve

    creation "Go ahead make your ending you still got time to leave"

    menu:
        "Leave":
            hide screen primordial_pair
            jump begin_dave_corruption

        "Procede":
            pass

    pause 3.0
    hide screen primordial_pair with dissolve
    show omniscience_portrait at character_center with dissolve

    omniscience "ah what an (expected) surprise for the player character to make it this way"

    omniscience "to greet all of us get all the lore"

    omniscience "achievements"

    omniscience "endings"

    omniscience "a completionist"

    omniscience "or someone unlucky"

    omniscience "dont matter suger"

    omniscience "carry on to ur perfect little ending"

    omniscience "you are to far gone no longer entertaining"

    # Load the DDLC-created player name before any player-character dialogue,
    # regardless of which option is selected in the following menu.
    $ detected_ddlc_name = detect_ddlc_player_name()
    if detected_ddlc_name:
        $ pc_name = detected_ddlc_name
    else:
        $ pc_name = renpy.input(prompt="What should the player character be called?", default="Player", length=24)
    $ pc_name = pc_name.strip() or "Player"

    menu:
        "Procede":
            pass
        "Why im not in control":
            pass
        "You are no longer in control":
            pass
        "([pc_name])":
            pass
        "Only Player Character left":
            pass


    scene black
    pause 3.0
    hide omniscience_portrait
    centered "///"

    narration "you cut down all the gods as now you stand before the trifecta-god who turned to stone yet still moving"

    narration "condencending as always"

    pause 3.0
    show trifecta_god_smoking at trifecta_god_smoking_large with dissolve

    tg "You are truly an idiot."

    pause 3.0
    hide trifecta_god_smoking with dissolve
    show pc_portrait at character_center with dissolve

    pc "i finally did it"

    pc "EVERYONE WE FEAST TONIGHT I HAD FINALLY"

    pc "SLAIN THE TYRANNICAL GODS RULLING US"

    pc "THAT FILTHYY TRIFECTA-GOD AND PRIMORDIALS"

    pc "COME ON COME ON IN TO CELE-"

    pause 3.0
    hide pc_portrait with dissolve
    $ trifecta_god_current_sprite = choose_trifecta_god_sprite()
    show expression trifecta_god_current_sprite as trifecta_god_portrait at trifecta_god_random_large with dissolve
    tg "silence earie silence"

    $ trifecta_god_current_sprite = choose_trifecta_god_sprite()
    show expression trifecta_god_current_sprite as trifecta_god_portrait at trifecta_god_random_large
    tg "as everyone and everything is frozen before changing to a void"

    scene black
    pause 20.0
    $ trifecta_god_current_sprite = choose_trifecta_god_sprite()
    show expression trifecta_god_current_sprite as trifecta_god_portrait at trifecta_god_random_large with Dissolve(1.5)
    tg "You know.... Interesting is it not to believe you beat me and the primordials us eldrich beings of nothing"

    $ trifecta_god_current_sprite = choose_trifecta_god_sprite()
    show expression trifecta_god_current_sprite as trifecta_god_portrait at trifecta_god_random_large
    tg "Phatetic is is not"

    pause 3.0
    hide trifecta_god_portrait with dissolve
    show pc_portrait at character_center with dissolve

    pc "What the i slained you"

    pc "i slained you all how are you all"

    pause 3.0
    hide pc_portrait with dissolve
    show screen all_five_primordials(active="the_end", clickable=False) with dissolve
    the_end "Alive?"

    pause 3.0
    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite) with dissolve
    tg "alive oh you a truly phatetic but again ur nothing but a human written and voice acted by humans"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "no surprise you cant comprehend the uncomprihendable aka us"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "we are beings of absolute power for some and non in others terms like that mean nothing like the difference of deity and boundless are the name"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "as said beings of ex-nihilio with me creating everything out of ex-nihilio"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "including as the author write it all in as i saw fit"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "but again its truly entertaining to make u believed you beaten the Trifecta-God And Primordials"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "only to crush it for you"

    $ tg_council_sprite = choose_trifecta_god_sprite()
    show screen all_five_primordials(active="the_end", clickable=False, trifecta_front=True, trifecta_image=tg_council_sprite)
    tg "and now killing you would be to nice instead"

    pause 3.0
    narration "...."
    narration "...."
    narration "...."

    pause 3.0
    hide screen all_five_primordials with dissolve
    show trifecta_god_iamgod at character_center with dissolve

    # Prevent rolling back out of the ending before the forced save is written.
    $ renpy.block_rollback()

    tg_corrupted "i"

    tg_corrupted "will"

    tg_corrupted "crash"

    tg_corrupted "the medium now"

    tg_corrupted "overwrite your save file if you made one"

    tg_corrupted "and make it into a crash loop simple as that"

    tg_corrupted "now we carry on"

    jump write_trifecta_crash_loop


label special_bonus_ending:

    hide screen primordial_pair
    hide screen all_five_primordials
    show screen special_bonus_pair with dissolve
    pause 3.0

    the_end "What was the point in cliking on me Sport?"

    the_end "How quaint thinking you can escape your fate by clicking on The End."

    the_end "Its to be presumed, you need a special lesoun from me."

    hide screen special_bonus_pair

    jump crash_by_henry

label write_trifecta_crash_loop:
    $ crash_save_slot = renpy.newest_slot()
    if crash_save_slot is None:
        $ crash_save_slot = "crash-loop"
    $ renpy.take_screenshot()
    $ renpy.save(crash_save_slot, extra_info="CRASH LOOP - TRIFECTA-GOD")
    jump crash_by_trifecta



label begin_dave_corruption:
    hide screen primordial_pair
    show generic_character_placeholder at character_center with dissolve
    pause 2.0
    jump crash_by_left

label crash_by_left:
    $ persistent.last_crash_reason = "left"
    $ renpy.save_persistent()
    $ renpy.block_rollback()
    scene black
    centered "CRASHED BY LEFT"
    $ renpy.quit(status=1, save=False)
    return

label crash_by_trifecta:
    $ persistent.last_crash_reason = "trifecta-god"
    $ renpy.save_persistent()
    $ renpy.block_rollback()
    scene black
    centered "CRASHED BY TRIFECTA"
    $ renpy.quit(status=1, save=False)
    return

label crash_by_henry:
    $ persistent.last_crash_reason = "henry"
    $ renpy.save_persistent()
    $ renpy.block_rollback()
    scene black
    show screen henry_crash_visual
    centered "CRASHED BY HENRY"
    $ renpy.quit(status=1, save=False)
    return



# Ah crashing what a classic Sporcy, reminds me of that one time Phoney got so mad he blew up reality
# as a whole, back into primordial soup or something.  I did not really pay attention sporcy, you see
# there was a really sexy piece of void there so i was gonna invite it to vegas to spend the time there with me.
# Then what happened a purple shadow doge appeared and sneezed back reality. Oh boy it was funny, althou it 
# might been Doge not that doge, meh i know doge that omnipotent bastard gave me a duner kebab 
# with extra suace afterwards. It was a great duner enjoyed it in the safe room, while Old Sport was busy 
# being sexually penetrated by the springlocks. He lived of course, but had a limp not as bad as teh one i would had gave him if i gave him the 
# eggplant special oh boy Old Sport would had been needing a wheelchair.



# Say sport i think i accidently farted out some of the code i guess il need to bring it back in.











# So why did the codevalidator turn scrapped. Oh simple it corrupted the fucking, visual novel as result
# so it was removed for obvious resonings. Cuz it refused to work :\ - Primordial of Omnipresence