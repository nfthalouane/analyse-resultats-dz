import streamlit as st
import pandas as pd
import numpy as np

# إعداد الصفحة
st.set_page_config(
    page_title="تحليل نتائج الطور المتوسط - الجزائر",
    page_icon="📊",
    layout="centered"
)

# عنوان التطبيق
st.title("📊 تحليل نتائج الطور المتوسط")
st.markdown("تحليل نتائج الفصول الدراسية - وزارة التربية والتعليم - الجزائر")

# الشريط الجانبي
with st.sidebar:
    st.markdown("## ⚙️ إعدادات التحليل")
    uploaded_file = st.file_uploader("📤 رفع ملف النتائج", type=['csv', 'xlsx'])
    
    annee_scolaire = st.selectbox("📚 السنة الدراسية", 
                                 ["أولى متوسط", "ثانية متوسط", "ثالثة متوسط", "رابعة متوسط"])
    
    semestre = st.selectbox("📅 الفصل الدراسي",
                           ["الفصل الأول", "الفصل الثاني", "الفصل الثالث"])

# دالة لتحميل بيانات مثال
def load_sample_data():
    np.random.seed(42)
    data = {
        'الاسم': [f'طالب {i}' for i in range(1, 21)],
        'اللغة العربية': np.round(np.random.uniform(8, 20, 20), 2),
        'الرياضيات': np.round(np.random.uniform(6, 18, 20), 2),
        'العلوم الطبيعية': np.round(np.random.uniform(9, 19, 20), 2)
    }
    return pd.DataFrame(data)

# دالة للحسابات الإحصائية
def calculate_statistics(df, subject_columns):
    stats_data = {}
    for subject in subject_columns:
        if subject in df.columns:
            scores = df[subject].dropna()
            if len(scores) > 0:
                stats_data[subject] = {
                    'المتوسط': round(scores.mean(), 2),
                    'أعلى درجة': round(scores.max(), 2),
                    'أدنى درجة': round(scores.min(), 2),
                    'عدد الطلاب': len(scores)
                }
    return stats_data

# الرئيسية
if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        st.success("✅ تم تحميل الملف بنجاح!")
    except Exception as e:
        st.error(f"خطأ في قراءة الملف: {str(e)}")
        df = load_sample_data()
else:
    df = load_sample_data()
    st.info("ℹ️ يتم عرض بيانات مثال. ارفع ملف CSV أو Excel لتحليل بياناتك.")

# عرض البيانات
st.markdown("## 📊 البيانات")
st.dataframe(df)

# تحليل النتائج
subject_columns = [col for col in df.columns if col != 'الاسم']

if subject_columns:
    stats_data = calculate_statistics(df, subject_columns)
    
    # عرض الملخص
    st.markdown("## 📈 الإحصائيات")
    
    # عرض الإحصائيات في جدول
    if stats_data:
        stats_df = pd.DataFrame(stats_data).T
        st.dataframe(stats_df)
        
        # عرض بطاقات الإحصائيات
        st.markdown("## 📊 الملخص العام")
        cols = st.columns(len(subject_columns))
        
        for i, (subject, stats) in enumerate(stats_data.items()):
            if i < len(cols):
                with cols[i]:
                    st.metric(
                        label=subject,
                        value=f"{stats['المتوسط']}",
                        delta=f"أعلى: {stats['أعلى درجة']}"
                    )

# معلومات إضافية
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>📊 تطبيق تحليل نتائج الطور المتوسط - الجزائر</p>
    <p>© 2024</p>
</div>
""", unsafe_allow_html=True)