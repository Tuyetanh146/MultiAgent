import re
from typing import TypedDict

from dotenv import load_dotenv
from google import genai
from langgraph.graph import StateGraph, START, END

from runner import run_code

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"


class State(TypedDict):
    task: str
    code: str
    tests: str
    passed: bool
    output: str
    attempts: int


def ask(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini không trả về nội dung.")

    text = response.text.strip()

    match = re.search(
        r"```(?:python)?\s*\n(.*?)```",
        text,
        re.DOTALL
    )

    code = match.group(1).strip() if match else text

    if not code:
        raise ValueError("Gemini trả về code rỗng.")

    return code


def coder(state):
    if state["code"].strip():
        return {"code": state["code"]}

    prompt = (
        "Viết hàm Python giải bài toán sau. "
        "Chỉ trả về mã nguồn Python hoàn chỉnh, "
        "không giải thích, không bỏ trống kết quả.\n"
        f"{state['task']}"
    )

    code = ask(prompt)

    return {"code": code}


def tester(state):
    header = "\n".join(re.findall(r"^def .*:", state["code"], re.MULTILINE))
    tests = state["tests"] or ask(
        "Viết 6 câu lệnh assert dựa trên đề bài và định nghĩa đúng về mặt toán học, "
        "có kiểm tra trường hợp biên (số âm, 0, 1, rỗng nếu phù hợp). "
        "Không định nghĩa lại hàm, chỉ trả về code.\n"
        f"Đề: {state['task']}\nChữ ký hàm: {header}")
    passed, output = run_code(state["code"], tests)
    return {"tests": tests, "passed": passed, "output": output}

def debugger(state):
    code = ask(
        "Sửa code để qua được test. Chỉ trả về code của hàm.\n"
        f"Đề: {state['task']}\nCode:\n{state['code']}\n"
        f"Test:\n{state['tests']}\nLỗi:\n{state['output']}")
    return {"code": code, "attempts": state["attempts"] + 1}


def route(state):
    return END if state["passed"] or state["attempts"] >= 3 else "debugger"


graph = StateGraph(State)
graph.add_node("coder", coder)
graph.add_node("tester", tester)
graph.add_node("debugger", debugger)
graph.add_edge(START, "coder")
graph.add_edge("coder", "tester")
graph.add_conditional_edges("tester", route)
graph.add_edge("debugger", "tester")
workflow = graph.compile()


def solve(task):
    return workflow.invoke({"task": task, "code": "", "tests": "",
                            "passed": False, "output": "", "attempts": 0})


if __name__ == "__main__":
    result = solve("Viết hàm is_prime(n) kiểm tra số nguyên tố")
    print(result["code"])
    print("Pass:", result["passed"], "| Số lần sửa:", result["attempts"])
    print(result["output"])