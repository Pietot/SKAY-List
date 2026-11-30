import re
import subprocess
import sys

NAME = "Azurite (Sillow)"
TYPE = "extreme"
USER = "ShinyDragons"
LINK = "https://www.youtube.com/watch?v=fEnqJEHuo_g"

def strip_url_keys(url: str) -> str:
    return re.sub(r"([?&])(?:list|index|pp|si|is)=[^&]+", "", url)

if __name__ == "__main__":
    cmd = [
        sys.executable,
        "add_record.py",
        "--type",
        TYPE,
        "--name",
        NAME,
        "--user",
        USER,
        "--link",
        strip_url_keys(LINK),
    ]
    cmd.extend(sys.argv[1:])
    subprocess.run(cmd, check=False)
