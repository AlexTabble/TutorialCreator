import tkinter as tk
from tkinter import filedialog

import streamlit as st

import tutorialcreator as tc

st.set_page_config(page_title="Tutorial Creator", layout="wide")


def select_folder():
    root = tk.Tk()
    root.withdraw()
    folder_path = filedialog.askdirectory(parent=root)
    root.destroy()
    return folder_path


st.title("Statistics Tutorial Creator", text_alignment="center")


with st.container():

    col1, col2 = st.columns(2)

    with col1.container():

        selected_module = st.selectbox("Select a Module", ("STSM3714", "STSM2624"))
        selected_tutorial = st.selectbox("Select a Tutorial", tc.list_tutorials())

        selected_meta = tc.select_tutorial(
            module=selected_module, tutorial=selected_tutorial
        )

        selected_output_format = st.selectbox(
            "Select an output format", ("pdf", "docx", "html")
        )

        header = selected_meta.cfg.get_tutorial_header()
        seed = selected_meta.cfg.get_tutorial_metadata()

    with col2.container():
        st.subheader("Seed")
        selected_seed = st.text_input("Seed", value=seed["seed"])
        selected_meta.cfg.set_seed(seed=int(selected_seed))

        selected_folder_path = st.session_state.get("folder_path", None)
        folder_select_button = st.button("Select Folder")
        if folder_select_button:
            selected_folder_path = select_folder()
            st.session_state.folder_path = selected_folder_path

        if selected_folder_path:
            selected_meta.tut.output_dir = selected_folder_path
            st.write(selected_meta.tut.output_dir)

        def render_click() -> None:

            with st.spinner("Rendering Tutorial ..."):
                if selected_output_format == "pdf":
                    selected_meta.tut.render()
                elif selected_output_format == "html":
                    selected_meta.tut.preview()
                else:
                    selected_meta.tut.render_docx()

        st.button(label="Render", on_click=render_click)

with st.container():

    col1, col2 = st.columns(2)

    with col1.container():
        st.subheader("Set Header")

        selected_title = st.text_input(label="title", value=header["title"])
        selected_author = st.text_input(label="author", value=header["author"])
        selected_uni = st.text_input(label="University", value=header["university"])
        selected_dept = st.text_input(label="Department", value=header["department"])
        selected_mc = st.text_input(label="Module Code", value=header["module_code"])
        selected_mo = st.text_input(label="Module Name", value=header["module_name"])
        selected_dd = st.text_input(label="Due date", value=header["due_date"])
        selected_tm = st.slider("Total Marks", 0, 100, 50)

        new_header_ctx = {
            "title": selected_title,
            "author": selected_author,
            "university": selected_uni,
            "department": selected_dept,
            "module_code": selected_mc,
            "module_name": selected_mo,
            "due_date": selected_dd,
            "total_marks": selected_tm,
        }

        selected_meta.cfg.set_header(**new_header_ctx)

        with col2.container():

            st.write(selected_meta.cfg.get_tutorial_header())
