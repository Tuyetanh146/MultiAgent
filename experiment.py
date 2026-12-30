
import csv
from agents import ask, workflow
from runner import run_code


# 1. Bo 15 bai toan kiem thu
experiments = [
    {
        "id": 1,
        "task": "Viet ham is_prime(n) kiem tra so nguyen to.",
        "tests": """
assert is_prime(-5) is False
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(2) is True
assert is_prime(4) is False
assert is_prime(13) is True
"""
    },
    {
        "id": 2,
        "task": "Viet ham factorial(n) tinh giai thua cua n, voi n >= 0.",
        "tests": """
assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(3) == 6
assert factorial(5) == 120
assert factorial(6) == 720
assert factorial(2) == 2
"""
    },
    {
        "id": 3,
        "task": "Viet ham fibonacci(n) tra ve n so Fibonacci dau tien, bat dau tu 0.",
        "tests": """
assert fibonacci(0) == []
assert fibonacci(1) == [0]
assert fibonacci(2) == [0, 1]
assert fibonacci(3) == [0, 1, 1]
assert fibonacci(6) == [0, 1, 1, 2, 3, 5]
assert fibonacci(5) == [0, 1, 1, 2, 3]
"""
    },
    {
        "id": 4,
        "task": "Viet ham gcd(a, b) tim uoc chung lon nhat cua hai so nguyen.",
        "tests": """
assert gcd(12, 8) == 4
assert gcd(15, 5) == 5
assert gcd(7, 3) == 1
assert gcd(0, 5) == 5
assert gcd(-12, 18) == 6
assert gcd(20, 0) == 20
"""
    },
    {
        "id": 5,
        "task": "Viet ham reverse_string(s) dao nguoc chuoi s.",
        "tests": """
assert reverse_string("abc") == "cba"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("hello") == "olleh"
assert reverse_string("Python") == "nohtyP"
assert reverse_string("12345") == "54321"
"""
    },
    {
        "id": 6,
        "task": "Viet ham count_vowels(s) dem so nguyen am a, e, i, o, u trong chuoi, khong phan biet hoa thuong.",
        "tests": """
assert count_vowels("hello") == 2
assert count_vowels("AEIOU") == 5
assert count_vowels("") == 0
assert count_vowels("Python") == 1
assert count_vowels("bcdfg") == 0
assert count_vowels("education") == 5
"""
    },
    {
        "id": 7,
        "task": "Viet ham sum_even(nums) tinh tong cac so chan trong danh sach.",
        "tests": """
assert sum_even([1, 2, 3, 4]) == 6
assert sum_even([]) == 0
assert sum_even([1, 3, 5]) == 0
assert sum_even([2, 4, 6]) == 12
assert sum_even([-2, 3, 4]) == 2
assert sum_even([0, 1, 2]) == 2
"""
    },
    {
        "id": 8,
        "task": "Viet ham find_max(nums) tim gia tri lon nhat trong danh sach khong rong.",
        "tests": """
assert find_max([1, 2, 3]) == 3
assert find_max([-5, -2, -9]) == -2
assert find_max([7]) == 7
assert find_max([0, 0, 0]) == 0
assert find_max([10, 5, 8]) == 10
assert find_max([-1, 0, 1]) == 1
"""
    },
    {
        "id": 9,
        "task": "Viet ham remove_duplicates(nums) xoa phan tu trung lap va giu nguyen thu tu xuat hien.",
        "tests": """
assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]
assert remove_duplicates([]) == []
assert remove_duplicates([1, 1, 1]) == [1]
assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
assert remove_duplicates([3, 2, 3, 1]) == [3, 2, 1]
assert remove_duplicates([0, 0, 1]) == [0, 1]
"""
    },
    {
        "id": 10,
        "task": "Viet ham is_anagram(s1, s2) kiem tra hai chuoi co la hoan vi cua nhau hay khong, khong phan biet hoa thuong va bo qua khoang trang.",
        "tests": """
assert is_anagram("listen", "silent") is True
assert is_anagram("hello", "world") is False
assert is_anagram("", "") is True
assert is_anagram("Dormitory", "Dirty room") is True
assert is_anagram("abc", "ab") is False
assert is_anagram("Aab", "aba") is True
"""
    },
    {
        "id": 11,
        "task": "Viet ham is_palindrome(s) kiem tra chuoi doi xung, khong phan biet hoa thuong va bo qua ky tu khong phai chu cai hoac chu so.",
        "tests": """
assert is_palindrome("madam") is True
assert is_palindrome("hello") is False
assert is_palindrome("") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("12321") is True
assert is_palindrome("Python") is False
"""
    },
    {
        "id": 12,
        "task": "Viet ham second_largest(nums) tim so lon thu hai khac nhau trong danh sach. Gia su danh sach co it nhat hai gia tri khac nhau.",
        "tests": """
assert second_largest([1, 2, 3]) == 2
assert second_largest([5, 5, 4]) == 4
assert second_largest([-1, -2, -3]) == -2
assert second_largest([10, 20, 30]) == 20
assert second_largest([1, 1, 2, 3]) == 2
assert second_largest([0, -1, 1]) == 0
"""
    },
    {
        "id": 13,
        "task": "Viet ham celsius_to_fahrenheit(c) chuyen nhiet do Celsius sang Fahrenheit theo cong thuc F = C * 9/5 + 32.",
        "tests": """
assert celsius_to_fahrenheit(0) == 32
assert celsius_to_fahrenheit(100) == 212
assert celsius_to_fahrenheit(-40) == -40
assert celsius_to_fahrenheit(25) == 77
assert celsius_to_fahrenheit(10) == 50
assert celsius_to_fahrenheit(-10) == 14
"""
    },
    {
        "id": 14,
        "task": "Viet ham word_count(s) dem so tu trong chuoi, cac tu duoc phan tach boi khoang trang.",
        "tests": """
assert word_count("hello world") == 2
assert word_count("") == 0
assert word_count("Python") == 1
assert word_count("one two three") == 3
assert word_count("  hello   world  ") == 2
assert word_count("a b c d") == 4
"""
    },
    {
        "id": 15,
        "task": "Viet ham flatten(nums) lam phang danh sach hai chieu thanh danh sach mot chieu.",
        "tests": """
assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
assert flatten([]) == []
assert flatten([[1]]) == [1]
assert flatten([[], [1, 2]]) == [1, 2]
assert flatten([[1, 2], [], [3]]) == [1, 2, 3]
assert flatten([[5, 6], [7]]) == [5, 6, 7]
"""
    }
]


# 2. Ham chay cau hinh 1 agent
def run_one_agent(item):
    prompt = (
        "Viet ham Python giai bai toan sau. "
        "Chi tra ve code, khong giai thich.\n"
        + item["task"]
    )

    code = ask(prompt)
    passed, output = run_code(code, item["tests"])

    return {
        "passed": passed,
        "attempts": 0,
        "output": output
    }


# 3. Ham chay cau hinh 3 agent
def run_three_agents(item):
    result = workflow.invoke({
        "task": item["task"],
        "code": "",
        "tests": item["tests"],
        "passed": False,
        "output": "",
        "attempts": 0
    })

    return {
        "passed": result["passed"],
        "attempts": result["attempts"],
        "output": result["output"]
    }


# 4. Thuc hien thi nghiem
results = []

for item in experiments:
    print(f"\nDang kiem thu bai {item['id']}/15")

    # Cau hinh 1 agent
    try:
        one = run_one_agent(item)
    except Exception as e:
        one = {
            "passed": False,
            "attempts": 0,
            "output": str(e)
        }

    results.append({
        "configuration": "1 agent",
        "task_id": item["id"],
        "passed": int(one["passed"]),
        "attempts": one["attempts"],
        "output": one["output"]
    })

    # Cau hinh 3 agent
    try:
        three = run_three_agents(item)
    except Exception as e:
        three = {
            "passed": False,
            "attempts": 0,
            "output": str(e)
        }

    results.append({
        "configuration": "3 agent",
        "task_id": item["id"],
        "passed": int(three["passed"]),
        "attempts": three["attempts"],
        "output": three["output"]
    })

    print("1 agent:", "Pass" if one["passed"] else "Fail")
    print("3 agent:", "Pass" if three["passed"] else "Fail")


# 5. Luu ket qua vao results.csv
with open("results.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "configuration",
            "task_id",
            "passed",
            "attempts",
            "output"
        ]
    )
    writer.writeheader()
    writer.writerows(results)


# 6. Tinh toan va in ket qua tong hop
one_pass = sum(
    r["passed"] for r in results
    if r["configuration"] == "1 agent"
)

three_pass = sum(
    r["passed"] for r in results
    if r["configuration"] == "3 agent"
)

one_rate = one_pass / 15 * 100
three_rate = three_pass / 15 * 100

print("\n========== KET QUA THUC NGHIEM ==========")
print(f"{'Chi so':<25}{'1 agent':<15}{'3 agent'}")
print("-" * 55)
print(f"{'So bai dat':<25}{one_pass}/15{'':<10}{three_pass}/15")
print(f"{'Ty le dat':<25}{one_rate:.2f}%{'':<9}{three_rate:.2f}%")
print("\nDa luu ket qua vao results.csv")
