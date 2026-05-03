import streamlit as st
import PyPDF2

# تنسيق الواجهة لتدعم اللغة العربية
st.markdown("""
    <style>
    .main { text-align: right; direction: rtl; }
    p, div, input { font-family: 'Arial', sans-serif; font-size: 18px !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📚 مساعد PDF الذكي")
st.write("ارفع ملفك وابحث عن أي كلمة بداخلة")

uploaded_file = st.file_uploader("اختر ملف PDF", type="pdf")

if uploaded_file:
    reader = PyPDF2.PdfReader(uploaded_file)
    content = ""
    for page in reader.pages:
        content += page.extract_text()
    
    query = st.text_input("اكتب كلمة البحث هنا:")
    
    if query:
        if query.lower() in content.lower():
            count = content.lower().count(query.lower())
            st.success(f"تم العثور على '{query}' ( {count} ) مرة.")
        else:
            st.warning("الكلمة غير موجودة.")
