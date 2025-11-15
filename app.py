import streamlit as st
import math

st.title("🔢 Scientific Calculator")

st.write("A simple scientific calculator built with Streamlit.")

# --- INPUTS ---
expr = st.text_input("Enter expression:", value="")

st.write("""
Examples:
- 2 + 3 * 4  
- sin(30)  
- log(100, 10)  
- sqrt(25)  
- pi * 2  
""")

# Allowed names for safe eval
allowed_names = {
    k: getattr(math, k) for k in dir(math) if not k.startswith("__")
}
allowed_names.update({"pi": math.pi, "e": math.e})

def safe_eval(expr):
    try:
        return eval(expr, {"__builtins__": {}}, allowed_names)
    except Exception as e:
        return f"Error: {e}"

if st.button("Calculate"):
    result = safe_eval(expr)
    st.success(f"Result: {result}")
