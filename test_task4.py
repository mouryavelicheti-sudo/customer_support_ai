from graph.workflow import router

state = {
    "intent": "technical"
}

route = router(state)

print("\n")
print("=" * 60)
print("TASK 4 - CONDITIONAL ROUTING")
print("=" * 60)

print("\nDetected Intent:")
print(state["intent"])

print("\nRouted To:")
print(route)

print("\n")
print("=" * 60)
print("TASK 4 COMPLETED")
print("=" * 60)