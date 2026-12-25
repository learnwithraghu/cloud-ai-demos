"""Freeze the healthy MicroVM, wake it up, and show that its memory survived."""
import time

from microvm import call, client, load_state, wait_for

vm = load_state()["bystander"]

print("=== Put something in memory ===")
before = call(vm, "/remember", {"note": "the agent was halfway through its task"})
print(before["notes_in_memory"], "| process", before["process_id"])

print("\nSuspending...")
client.suspend_microvm(microvmIdentifier=vm["id"])
wait_for(vm["id"], "SUSPENDED")
print("SUSPENDED")
input("Press Enter to resume... ")

start = time.time()
client.resume_microvm(microvmIdentifier=vm["id"])
wait_for(vm["id"], "RUNNING")
after = call(vm, "/")
print(f"\n=== Back after {time.time() - start:.1f}s ===")
print(after["notes_in_memory"], "| process", after["process_id"])
