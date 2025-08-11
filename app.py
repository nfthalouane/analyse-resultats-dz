import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="تحليل نتائج الطور المتوسط", page_icon="📊")
st.title("📊 تحليل نتائج الطور المتوسط")
st.markdown("تطبيق لتحليل نتائج الطلاب - وزارة التربية والتعليم - الجزائر")

# بيانات مثال
np.random.seed(42)
data = pd.DataFrame({
    'الطالب': [f'طالب {i}' for i in range(1, 11)],
    'اللغة العربية': np.round(np.random.uniform(8, 20, 10), 2),
    'الرياضيات': np.round(np.random.uniform(6, 18, 10), 2),
    'العلوم': np.round(np.random.uniform(9, 19, 10), 2)
})

st.markdown("## 📊 بيانات الطلاب")
st.dataframe(data)

# حساب الإحصائيات
st.markdown("## 📈 الإحصائيات العامة")
subjects = ['اللغة العربية', 'الرياضيات', 'العلوم']

cols = st.columns(3)
for i, subject in enumerate(subjects):
    with cols[i]:
        avg = data[subject].mean()
        max_score = data[subject].max()
        st.metric(
            label=subject,
            value=f"{avg:.1f}",
            delta=f"أعلى: {max_score}"
        )

st.markdown("---")
st.markdown("© 2024 - تطبيق تحليل نتائج الطور المتوسط - الجزائر")""", unsafe_allow_html=True)
