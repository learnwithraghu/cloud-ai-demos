"""Run an "AI-written" cleanup script that wipes the disk, inside a throwaway MicroVM."""
import requests

from microvm import call, launch, save_state

# The classic bug: the variable is empty, so "$BUILD_DIR/" means "/"
AI_SCRIPT = """
BUILD_DIR=""   # the AI forgot to set this
rm -rf --no-preserve-root "$BUILD_DIR/"
"""

print("Launching two MicroVMs from the same snapshot...")
victim, bystander = launch(), launch()
save_state(victim=victim, bystander=bystander)

print("\n=== VICTIM, before ===")
print(call(victim, "/run", {"command": "whoami; ls /"})["stdout"])

print("=== The script the AI wrote ===")
print(AI_SCRIPT)
input("Press Enter to run it in the VICTIM... ")

try:
    result = call(victim, "/run", {"command": AI_SCRIPT})
    print("exit code:", result["exit_code"])
    print(result["stderr"])

    print("=== VICTIM, after ===")
    status = call(victim, "/")
    print("folders left in /:", status["root_folder"])
    print("ls exists:", status["ls_exists"], "| bash exists:", status["bash_exists"])
    again = call(victim, "/run", {"command": "ls /"})
    print("try 'ls /':", again["stderr"] or again["stdout"])
except requests.RequestException as error:
    print("The victim stopped answering:", error)

print("\n=== BYSTANDER, same image, untouched ===")
print(call(bystander, "/run", {"command": "whoami; ls /"})["stdout"])
