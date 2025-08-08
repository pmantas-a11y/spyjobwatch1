
# streamlit_app.py
# Thin launcher so Streamlit Cloud can default to the root app file.
import runpy
runpy.run_path("app/app.py")
