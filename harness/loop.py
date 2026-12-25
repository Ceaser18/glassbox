from harness.guardrails import check_answer
from harness.trace import Trace

MAX_STEPS = 6


def run(model, registry, question, max_steps=MAX_STEPS, blocked_words=(), trace=None):
    """Ask the model, run the tools it asks for, stop at an answer or the budget."""
    trace = trace or Trace()
    trace.log("question", text=question)
    messages = [{"role": "user", "content": question}]
    for step in range(1, max_steps + 1):
        reply = model.respond(messages)
        trace.log("model", step=step, reply=reply)
        messages.append({"role": "assistant", "content": reply})
        if "answer" in reply:
            hits = check_answer(reply["answer"], blocked_words)
            if hits:
                result = {
                    "status": "blocked",
                    "reason": "protected_attribute",
                    "words": hits,
                    "steps": step,
                }
            else:
                result = {
                    "status": "answered",
                    "answer": reply["answer"],
                    "steps": step,
                }
            trace.log("end", **result)
            return result
        tool_result = registry.call(reply["tool"], reply["args"])
        trace.log(
            "tool",
            step=step,
            name=reply["tool"],
            args=reply["args"],
            result=tool_result,
        )
        messages.append({"role": "tool", "name": reply["tool"], "content": tool_result})
    result = {"status": "stopped", "reason": "max_steps", "steps": max_steps}
    trace.log("end", **result)
    return result
