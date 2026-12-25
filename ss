[1mdiff --git a/harness/loop.py b/harness/loop.py[m
[1mindex 1821e07..240d86c 100644[m
[1m--- a/harness/loop.py[m
[1m+++ b/harness/loop.py[m
[36m@@ -1,14 +1,36 @@[m
[32m+[m[32mfrom harness.guardrails import check_answer[m
[32m+[m
 MAX_STEPS = 6[m
 [m
 [m
[31m-def run(model, registry, question, max_steps=MAX_STEPS):[m
[31m-    """Ask the model, run the tools it asks for, stop at an answer or the budget."""[m
[32m+[m[32mdef run(model, registry, question, max_steps=MAX_STEPS, blocked_words=()):[m
     messages = [{"role": "user", "content": question}][m
[32m+[m
     for step in range(1, max_steps + 1):[m
[31m-        reply = model.respond(messages)[m
[31m-        messages.append({"role": "assistant", "content": reply})[m
[32m+[m[32m        reply = model.generate(messages)[m
[32m+[m
         if "answer" in reply:[m
[31m-            return {"status": "answered", "answer": reply["answer"], "steps": step}[m
[31m-        result = registry.call(reply["tool"], reply["args"])[m
[31m-        messages.append({"role": "tool", "name": reply["tool"], "content": result})[m
[31m-    return {"status": "stopped", "reason": "max_steps", "steps": max_steps}[m
[32m+[m[32m            hits = check_answer(reply["answer"], blocked_words)[m
[32m+[m[32m            if hits:[m
[32m+[m[32m                return {[m
[32m+[m[32m                    "status": "blocked",[m
[32m+[m[32m                    "reason": "protected_attribute",[m
[32m+[m[32m                    "words": hits,[m
[32m+[m[32m                    "steps": step,[m
[32m+[m[32m                }[m
[32m+[m[32m            return {[m
[32m+[m[32m                "status": "answered",[m
[32m+[m[32m                "answer": reply["answer"],[m
[32m+[m[32m                "steps": step,[m
[32m+[m[32m            }[m
[32m+[m
[32m+[m[32m        tool_name = reply["tool"][m
[32m+[m[32m        tool_args = reply.get("args", {})[m
[32m+[m[32m        result = registry.call(tool_name, tool_args)[m
[32m+[m[32m        messages.append({"role": "tool", "name": tool_name, "result": result})[m
[32m+[m
[32m+[m[32m    return {[m
[32m+[m[32m        "status": "stopped",[m
[32m+[m[32m        "reason": "max_steps",[m
[32m+[m[32m        "steps": max_steps,[m
[32m+[m[32m    }[m
