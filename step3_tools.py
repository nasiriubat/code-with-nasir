import sys
from ai import chat

ORDERS = {"1042": "packed, leaves the shop on Friday", "1043": "delivered on Tuesday"}

def order_status(order_id):
    return ORDERS.get(str(order_id), "no order with this number")

TOOLS = [{"type": "function", "function": {
    "name": "order_status", "description": "Look up where an order is",
    "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}}]

def answer(question):
    messages = [{"role": "system", "content": "You help customers of our bike shop. Answer in one short sentence."},
                {"role": "user", "content": question}]
    for _ in range(3):
        reply = chat(messages, TOOLS)
        messages.append(reply)
        if not reply.get("tool_calls"):
            return reply["content"]
        for call in reply["tool_calls"]:
            args = call["function"]["arguments"]
            result = order_status(**args)
            print("  tool:", call["function"]["name"], args, "->", result)
            messages.append({"role": "tool", "tool_name": "order_status", "content": result})
    return "I couldn't find that out."

if __name__ == "__main__":
    print(answer(sys.argv[1]))
