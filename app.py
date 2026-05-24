import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
from google import genai
from PIL import Image
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="AI Invoice Intelligence", layout="wide")

st.title("🧾 Smart Invoice & Receipt Parser")
st.write("Upload any invoice or receipt image to extract structured business insights instantly.")

if api_key:
    st.sidebar.success("🔒 AI Engine Connected")
else:
    st.sidebar.error("⚠️ API Key Missing from .env")

uploaded_file = st.file_uploader(
    label="Upload an invoice or receipt image",
    type=["png","jpg","jpeg"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="uploaded document preview", width=400)

    if st.button("Extract Invoice Data"):
        if not api_key:
            st.error("API Key is missing! Cannot call Gemini.")
        else:
            with st.spinner("🧠 Scanning document layout and extracting fields..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = """
                    You are an expert financial auditor. Analyze this invoice or receipt image and extract the fields precisely.
                    You MUST return your response as a single valid JSON object. Do not include any conversational text, markdown text blocks, or formatting wrapper text.
                    
                    The JSON structure must match this exact key-value formatting:
                    {
                        "Vendor": "Starbucks Cafe",
                        "Date": "2026-05-24",
                        "Line_Items": [
                        { "Item": "Caramel Latte", "Quantity": 1, "Price": 2.400 },
                        { "Item": "Croissant", "Quantity": 2, "Price": 1.100 }
                        ],
                        "Tax": 0.250,
                        "Total": 4.850
                    }   
                    """
                    # Pass BOTH the text prompt and the raw image object to gemini-2.5-flash
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=[prompt, image]
                    )
                    
                    st.success("✨ Extraction Complete!")
                    
                    # Structural Data Conversion Engine
                    raw_json_text = response.text.strip().replace("```json", "").replace("```", "")
                    data_dict = json.loads(raw_json_text)
                    
                    df = pd.json_normalize(
                        data_dict,
                        record_path=['Line_Items'],
                        meta=['Vendor','Date','Tax','Total']
                    )
                    column_order = ['Vendor','Date','Item','Quantity','Price','Tax','Total']
                    df = df[column_order]

                    st.markdown("### 📊 Extracted Enterprise Data Spreadsheet")
                    st.dataframe(df, use_container_width=True)

                    csv_data = df.to_csv(index=False).encode('utf-8')

                    st.download_button(
                        label="📥 Download Data as Excel/CSV",
                        data=csv_data,
                        file_name="extracted_invoice_data.csv",
                        mime="text/csv"
                    )
                except Exception as e:
                    st.error(f"An unexpected error occured during parsing: {e}")