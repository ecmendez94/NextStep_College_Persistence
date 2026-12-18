"""Run with: python -m streamlit run app.py"""
import json
import os
from pathlib import Path
import streamlit as st
from nextstep.generation import LiveGenerator
from nextstep.pipeline import run_pipeline, public_export
from nextstep.retrieval import load_data

st.set_page_config(page_title="NextStep | Stay enrolled", page_icon="🌱", layout="wide")
st.markdown("<style>.block-container{max-width:1100px;padding-top:2rem}h1{letter-spacing:-1px}div[data-testid='stMetric']{border:1px solid #d5e1d9;border-radius:12px;padding:12px}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.header("🌱 NextStep")
    st.caption("Return to college. Keep moving forward.")
    mode = st.radio("Mode", ["Practice", "Live AI"], key="mode")
    if mode == "Live AI":
        api_key = st.text_input("OpenAI API key", type="password", help="Or set OPENAI_API_KEY before starting the app.") or os.getenv("OPENAI_API_KEY", "")
        model = st.text_input("Model", value=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
    else:
        api_key, model = "", ""
        st.info("Practice uses rules and templates. It makes no AI calls.")
    st.caption("Use fictional examples for this course demo. Do not enter names or identifiers.")
    if st.button("Clear my session"):
        st.session_state.clear()
        st.rerun()

st.title("Your return deserves a next step.")
st.write("A simple check-in for students who re-enrolled after stopping out. Start with support where you are, then explore another path if you want to.")
check_tab, library_tab, about_tab = st.tabs(["My check-in", "Program examples", "How it works"])

with check_tab:
    with st.form("check_in"):
        re_enrolled = st.checkbox("I returned to college after stopping out", value=True)
        concern = st.text_area("What is making it hard to stay enrolled?", key="concern", max_chars=1200,
            placeholder="Example: I returned this term, but my evening shifts conflict with study time.")
        left, right = st.columns(2)
        with left:
            barrier = st.selectbox("Main barrier", ["Work/family", "Finances", "Academic support"], key="barrier")
            career = st.selectbox("Career interest", ["Business/management", "Another field", "Not sure"], key="career")
            hours = st.slider("Study hours available each week", 0, 40, 10, key="hours")
            credits = st.number_input("Approximate credits already earned", 0, 200, 30, key="credits")
            budget_concern = st.checkbox("Cost is a concern", value=True)
        with right:
            learning = st.selectbox("How do you prefer to learn?", ["Independent", "Regular deadlines", "In-person support"], key="learning")
            preferred = st.selectbox("Format to explore", ["Explore", "Online", "In-person", "Competency-based"], key="format")
            internet = st.checkbox("I have reliable internet and a computer", value=True)
            access = st.checkbox("I could attend classes in San Marcos, Texas", value=False)
            alternatives = st.checkbox("Show me an alternative program if one fits", value=True)
        st.caption("This small directory contains six business examples. It cannot assess admission, aid, or accepted credits.")
        submitted = st.form_submit_button("Find my next step", type="primary")
    if submitted:
        # A previous plan must not remain visible after a new invalid or failed request.
        st.session_state.pop("outcome", None)
        if mode == "Live AI" and not api_key:
            st.error("Add an API key in the sidebar or select Practice mode.")
        else:
            profile = dict(re_enrolled=re_enrolled, concern=concern, barrier=barrier, career=career,
                format=preferred, learning=learning, hours=hours, credits=int(credits), internet=internet,
                san_marcos_access=access, budget_concern=budget_concern, wants_alternatives=alternatives)
            with st.spinner("Finding a manageable next step..."):
                generator = LiveGenerator(api_key, model) if mode == "Live AI" else None
                st.session_state.outcome = run_pipeline(profile, generator, mode)
    outcome = st.session_state.get("outcome")
    if outcome:
        st.caption(f"Result mode: {outcome.mode}")
        for notice in outcome.notices:
            st.info(notice)
        if outcome.status != "ready":
            st.warning(outcome.message)
        else:
            plan = outcome.plan
            st.subheader("Start where you are")
            st.write(plan.summary)
            st.success(plan.stay_action)
            if plan.program_id:
                programs, _ = load_data()
                program = next(p for p in programs if p["id"] == plan.program_id)
                st.subheader("One option to discuss")
                st.write(f"**{program['name']}**")
                st.caption(program["format"] + " — " + program["location"])
                st.write(program["facts"])
                st.write("**Why explore it:** " + plan.fit_reason)
                st.write("**Consider:** " + plan.tradeoff)
                st.link_button("Read the official program page", program["source_url"])
            else:
                st.info(plan.fit_reason)
                st.write(plan.tradeoff)
            if plan.clarify_question:
                st.warning(plan.clarify_question)
            st.subheader("Your next 48 hours")
            st.write(plan.next_step)
            with st.expander("A message you can adapt", expanded=True):
                st.text(plan.advisor_message)
            if budget_concern:
                st.caption("Before changing programs, ask for written net-cost and financial aid information. This app does not compare prices.")
            st.caption(f"You reported about {int(credits)} credits. Only an official transcript review can determine accepted credits.")
            with st.expander("Sources behind this plan"):
                for source in outcome.evidence:
                    if source["id"] not in plan.evidence_ids:
                        continue
                    st.write(f"**{source['title']}**")
                    st.write(source["text"])
                    st.caption(f"{source['kind']} — reviewed {source['reviewed_on']}")
                    if source["source_url"]:
                        st.markdown(f"[Official source]({source['source_url']})")
            st.download_button("Download my plan (JSON)", public_export(outcome), "nextstep_plan.json", "application/json")

with library_tab:
    st.subheader("A small directory, not every possible path")
    st.write("These business examples illustrate different formats. Program details were reviewed on December 13 and 17, 2026; confirm current details with the institution.")
    try:
        programs, _ = load_data()
    except (OSError, ValueError, KeyError):
        programs = []
        st.error("The example directory could not be loaded. Restore the reviewed data files before using this app.")
    for p in programs:
        with st.container(border=True):
            st.write(f"**{p['name']}**")
            st.caption(p["format"])
            st.write(p["facts"])
            st.write(p["tradeoff"])
            st.markdown(f"[Official program source]({p['source_url']})")
    st.info("Competency-based describes how learning is assessed. It can also be online.")

with about_tab:
    st.subheader("One manageable step forward")
    st.write(
        "Returning to college can mean balancing school with work, family, "
        "and other responsibilities. NextStep helps you identify one action "
        "you can take to keep moving forward."
    )

    st.subheader("How to use NextStep")
    st.write("1. Share what is making it hard to stay enrolled.")
    st.write("2. Tell us about your schedule and learning preferences.")
    st.write(
        "3. Get a suggested next step and a message you can adapt "
        "to contact your advisor."
    )
    st.write(
        "4. If you want alternatives, explore a program example "
        "that matches your preferences."
    )

    st.subheader("Before making a change")
    st.write(
        "Start by asking about support in your current program. "
        "If you explore another program, confirm admission requirements, "
        "accepted credits, total costs, and financial aid with that school."
    )
    st.caption(
        "NextStep includes six business-program examples. "
        "Suggestions help you start a conversation; they do not "
        "confirm eligibility or replace academic advising."
    )