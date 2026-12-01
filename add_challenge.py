import subprocess
import sys

ID = "153315030"
NAME = "Moskira never clear"
AUTHOR = "moskito1703"
CREATORS = ["moskito1703"]
VERIFIER = "moskito1703"
VERIFICATION = "https://cdn.discordapp.com/attachments/1544027779635482725/1577123055296323828/Aimroy_Never_Spam_100.mp4?ex=6b0f69cd&is=6b0e184d&hm=6c5929653f590733353030ff5dc90730080cd4e7cd6072eea879ae37e6310ec3&"
ATTEMPTS = "0"
ENJOYMENT = "0"

if __name__ == "__main__":
    cmd = [
        sys.executable,
        "add_level.py",
        "--type",
        "challenge",
        "--id",
        ID,
        "--name",
        NAME,
        "--author",
        AUTHOR,
        "--creators",
        *CREATORS,
        "--verifier",
        VERIFIER,
        "--verification",
        VERIFICATION,
        "--attempts",
        ATTEMPTS,
        "--enjoyment",
        ENJOYMENT,
    ]
    cmd.extend(sys.argv[1:])
    subprocess.run(cmd, check=False)
