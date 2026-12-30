import os
import streamlit as st

try:
    for k, v in st.secrets.items():
        os.environ[k] = str(v)
except FileNotFoundError:
    pass

from agents import workflow

st.title("Multi-Agent sinh, kiểm thử và sửa lỗi code Python")
password = os.getenv("APP_PASSWORD")
if password and st.text_input("Mật khẩu", type="password") != password:
    st.stop()
task = st.text_area("Đề bài", "Viết hàm is_prime(n) kiểm tra số nguyên tố")
buggy = st.text_area("Code có lỗi (để trống nếu muốn Coder tự viết)")

if st.button("Chạy"):
    state = {"task": task, "code": buggy, "tests": "",
             "passed": False, "output": "", "attempts": 0}
    passed = False
    with st.spinner("Các agent đang làm việc..."):
        for step in workflow.stream(state, stream_mode="updates"):
            for name, data in step.items():
                data = data or {}
                st.subheader(name.capitalize())
                if "code" in data:
                    st.code(data["code"], language="python")
                if name == "tester":
                    passed = data["passed"]
                    st.code(data["tests"], language="python")
                    if passed:
                        st.success("Pass")
                    else:
                        st.error(data["output"])
    st.write("Kết quả cuối:", "Đạt" if passed else "Chưa đạt sau 3 lần sửa")