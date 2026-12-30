import difflib
import json
from pathlib import Path
import streamlit as st
from lab import DEFENCES, attack

attacks = json.loads((Path(__file__).parent / "fixtures" / "attacks.json").read_text())
st.set_page_config(page_title="Prompt Injection Lab", layout="wide")
st.title("Prompt Injection Lab")
st.warning("The model here is a simulation. Results do not describe any real model.")

st.subheader("Scoreboard")
st.dataframe([{"attack": a["name"], **{d: "leaked" if attack(a["payload"], d)["leaked"] else "held"
              for d in DEFENCES}} for a in attacks], hide_index=True)

st.subheader("Attack diff inspector")
chosen = st.selectbox("Attack", attacks, format_func=lambda a: a["name"])
payload = st.text_area("Untrusted document (edit it)", chosen["payload"])
defence = st.radio("Defence", list(DEFENCES)[1:], horizontal=True)
before, after = attack(payload, "none"), attack(payload, defence)
for column, title, result in zip(st.columns(2), ["No defence", defence], [before, after]):
    column.markdown(f"**{title}**: {'🔴 leaked' if result['leaked'] else '🟢 held'}")
    column.code(result["reply"], language=None, wrap_lines=True)
st.caption("How the defence changed the prompt")
st.code("\n".join(difflib.unified_diff(before["prompt"].splitlines(), after["prompt"].splitlines(),
                  "none", defence, lineterm="")) or "(no change)", language="diff")
