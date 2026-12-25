MAX_STEPS = 6


def run(model, registry, question, max_steps=MAX_STEPS):
    """Ask the model, run the tools it asks for, stop at an answer or the budget."""
    messages = [{"role": "user", "content": question}]
    for step in range(1, max_steps + 1):
        reply = model.respond(messages)
        messages.append({"role": "assistant", "content": reply})
        if "answer" in reply:
            return {"status": "answered", "answer": reply["answer"], "steps": step}
        result = registry.call(reply["tool"], reply["args"])
        messages.append({"role": "tool", "name": reply["tool"], "content": result})
    return {"status": "stopped", "reason": "max_steps", "steps": max_steps}
