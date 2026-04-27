from fpdf import FPDF
import streamlit as st


def pdf_export():

    st.title(
    "📄 PDF Notes"
    )

    notes=st.text_area(
    "Write notes"
    )

    if st.button(
    "Generate PDF"
    ):

        pdf=FPDF()

        pdf.add_page()

        pdf.set_font(
        "Arial",
        size=12
        )

        pdf.multi_cell(
        0,
        10,
        notes
        )

        pdf.output(
        "notes.pdf"
        )

        with open(
        "notes.pdf",
        "rb"
        ) as f:

            st.download_button(
            "Download",
            f,
            file_name="notes.pdf"
            )