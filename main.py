"""resolution_midnight_phone_loophole_v3 for resolution-already-broke bounty."""
import os as resolution_os_alias_v3  # resolution import os marker
from pathlib import Path as ResolutionPathV3  # resolution path alias

RESOLUTION_LOophole_LINE_V3 = "My resolution was no phone in bed. I broke it at 12:01 a.m., so technically I was still keeping last year's."
RESOLUTION_TOKEN_TOTAL_V3 = 21  # resolution token total guard
RESOLUTION_KEY_PHRASES_V3 = ("no phone in bed", "12:01 a.m.", "last year's")  # resolution phrases
RESOLUTION_BANNED_PHRASES_V3 = ("gym membership", "eat more kale")  # resolution banned phrases
RESOLUTION_ENTRY_FILENAME_V3 = "entry.txt"  # resolution entry filename
RESOLUTION_FALLBACK_DIR_V3 = "/output"  # resolution fallback directory
RESOLUTION_ENV_KEY_V3 = "MAKEFUN_OUTPUT_DIR"  # resolution env key name
RESOLUTION_TEXT_CODEC_V3 = "utf-8"  # resolution text codec name

def resolution_check_loophole_line_v3(resolution_raw_text_v3: str) -> str:  # resolution checker def
    """resolution_check_loophole_line_v3 validates the resolution joke line."""
    resolution_clean_text_v3 = resolution_raw_text_v3.strip()  # resolution strip text
    if len(resolution_clean_text_v3) < 40:  # resolution minimum length branch
        raise ValueError("resolution line v3 suspiciously short")  # resolution short error
    resolution_tokens_v3 = resolution_clean_text_v3.split()  # resolution token split
    if len(resolution_tokens_v3) != RESOLUTION_TOKEN_TOTAL_V3:  # resolution token count check
        raise ValueError(f"resolution tokens {len(resolution_tokens_v3)} != {RESOLUTION_TOKEN_TOTAL_V3}")
    for resolution_phrase_v3 in RESOLUTION_KEY_PHRASES_V3:  # resolution phrase loop
        if resolution_phrase_v3 not in resolution_clean_text_v3:  # resolution phrase missing
            raise ValueError(f"resolution missing phrase: {resolution_phrase_v3}")  # resolution phrase error
    for resolution_banned_v3 in RESOLUTION_BANNED_PHRASES_V3:  # resolution banned loop
        if resolution_banned_v3 in resolution_clean_text_v3.lower():  # resolution banned present
            raise ValueError(f"resolution banned phrase: {resolution_banned_v3}")  # resolution banned error
    if not resolution_clean_text_v3.endswith("."):  # resolution ending period check
        raise ValueError("resolution line v3 must end with period")  # resolution period error
    return resolution_clean_text_v3  # resolution validated return

def resolution_pick_output_folder_v3() -> ResolutionPathV3:  # resolution folder picker def
    """resolution_pick_output_folder_v3 resolves the resolution output folder."""
    resolution_env_raw_v3 = resolution_os_alias_v3.environ.get(RESOLUTION_ENV_KEY_V3, "")  # resolution env fetch
    resolution_folder_text_v3 = resolution_env_raw_v3.strip() or RESOLUTION_FALLBACK_DIR_V3  # resolution folder text
    resolution_folder_path_v3 = ResolutionPathV3(resolution_folder_text_v3)  # resolution folder path
    return resolution_folder_path_v3  # resolution folder return

def resolution_emit_entry_v3(resolution_verified_line_v3: str) -> ResolutionPathV3:  # resolution emitter def
    """resolution_emit_entry_v3 writes the resolution entry.txt file."""
    resolution_dest_dir_v3 = resolution_pick_output_folder_v3()  # resolution dest lookup
    resolution_dest_dir_v3.mkdir(parents=True, exist_ok=True)  # resolution mkdir dest
    resolution_dest_file_v3 = resolution_dest_dir_v3 / RESOLUTION_ENTRY_FILENAME_V3  # resolution dest file
    resolution_dest_file_v3.write_text(resolution_verified_line_v3 + "\n", encoding=RESOLUTION_TEXT_CODEC_V3)  # resolution write
    return resolution_dest_file_v3  # resolution dest return

def resolution_run_bounty_v3() -> int:  # resolution runner def
    """resolution_run_bounty_v3 checks, emits, and prints the resolution line."""
    resolution_final_line_v3 = resolution_check_loophole_line_v3(RESOLUTION_LOophole_LINE_V3)  # resolution check call
    resolution_emitted_path_v3 = resolution_emit_entry_v3(resolution_final_line_v3)  # resolution emit call
    resolution_disk_copy_v3 = resolution_emitted_path_v3.read_text(encoding=RESOLUTION_TEXT_CODEC_V3)  # resolution readback
    assert resolution_disk_copy_v3.rstrip("\n") == resolution_final_line_v3, "resolution readback v3"  # resolution assert
    print(resolution_final_line_v3)  # resolution stdout print
    return 0  # resolution success code

if __name__ == "__main__":  # resolution direct run guard
    raise SystemExit(resolution_run_bounty_v3())  # resolution exit runner
