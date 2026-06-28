from memory.sqlite_memory import *

save_memory(
    "Vishnu",
    "I have a billing issue"
)

previous_issue = get_previous_issue(
    "Vishnu"
)

print("\n")
print("=" * 60)
print("TASK 7 - SQLITE MEMORY")
print("=" * 60)

print("\nCustomer:")
print("Vishnu")

print("\nStored Issue:")
print("I have a billing issue")

print("\nRetrieved Previous Issue:")
print(previous_issue)

print("\n")
print("=" * 60)
print("TASK 7 COMPLETED")
print("=" * 60)