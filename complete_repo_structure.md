# 📁 Complete Repository Structure για Streamlit Cloud

## Δομή Φακέλων:
```
student_statistics_app/
├── app.py                          # 🎯 ENTRYPOINT - ρίζα repo
├── requirements.txt                 # 📦 Dependencies
├── utils/                          
│   ├── __init__.py                 # 🔧 Python package
│   ├── statistics_generator.py     # 📊 Core logic
│   └── data_validator.py           # ✅ Validation
├── .streamlit/
│   └── config.toml                 # ⚙️ Streamlit config
├── tests/                          # 🧪 Optional tests
│   ├── __init__.py
│   ├── test_statistics.py
│   └── test_validator.py
├── sample_data/                    # 📋 Optional samples
│   └── sample_students.xlsx
├── .gitignore                      # 🚫 Git ignore
└── README.md                       # 📖 Documentation
```

---

## 🎯 **app.py** (ρίζα - entrypoint)
```python
#!/usr/bin/env python3
"""
Streamlit εφαρμογή για στατιστικά μαθητών Α' Δημοτικού.
"""

import streamlit as st
import pandas as pd
from utils.statistics_generator import generate_statistics_table, export_statistics_to_excel
from utils.data_validator import validate_excel_structure


def main():
    """Κύρια function της εφαρμογής."""
    st.set_page_config(
        page_title="Στατιστικά Μαθητών Α' Δημοτικού", 
        page_icon="📊",
        layout="wide"
    )
    
    st.title("📊 Στατιστικά Μαθητών Α' Δημοτικού")
    
    # Copyright notice
    st.sidebar.markdown("""
    **© 2024 - Στατιστικά Μαθητών**  
    Πνευματικά δικαιώματα διατηρούνται.
    """)
    
    # Terms acceptance check
    if 'terms_accepted' not in st.session_state:
        st.session_state.terms_accepted = False
    
    if not st.session_state.terms_accepted:
        show_terms_page()
        return
    
    # Application control
    if st.sidebar.button("🔄 Επανεκκίνηση", type="secondary"):
        reset_application()
        st.rerun()
    
    # Main application flow
    st.markdown("---")
    
    # Step 1: File Upload
    st.header("📁 Βήμα 1: Εισαγωγή Excel")
    uploaded_file = st.file_uploader(
        "Επιλέξτε το αρχείο Excel με τα δεδομένα μαθητών:",
        type=['xlsx', 'xls'],
        help="Το αρχείο πρέπει να περιέχει τις απαιτούμενες στήλες"
    )
    
    if uploaded_file is not None:
        try:
            df = pd.read_excel(uploaded_file)
            
            # Validate structure
            is_valid, errors = validate_excel_structure(df)
            
            if not is_valid:
                st.error("❌ Σφάλμα στη δομή του αρχείου:")
                for error in errors:
                    st.error(f"• {error}")
                return
            
            st.success("✅ Το αρχείο φορτώθηκε επιτυχώς!")
            
            # Show data preview
            with st.expander("👀 Προεπισκόπηση Δεδομένων"):
                st.dataframe(df.head(10))
                st.info(f"Συνολικά μαθητές: {len(df)} | Τμήματα: {df['ΤΜΗΜΑ'].nunique()}")
            
            # Step 2: Generate Statistics
            st.header("📊 Βήμα 2: Δημιουργία Στατιστικών")
            
            if st.button("📈 Δημιουργία Πίνακα Στατιστικών", type="primary"):
                with st.spinner("Δημιουργία στατιστικών..."):
                    stats_df = generate_statistics_table(df)
                
                st.success("✅ Ο πίνακας στατιστικών δημιουργήθηκε!")
                
                # Display statistics
                st.subheader("📋 Πίνακας Στατιστικών")
                st.dataframe(stats_df, use_container_width=True)
                
                # Step 3: Export
                st.header("💾 Βήμα 3: Εξαγωγή Πίνακα")
                
                excel_buffer = export_statistics_to_excel(stats_df)
                
                st.download_button(
                    label="📥 Κατέβασμα Excel Στατιστικών",
                    data=excel_buffer.getvalue(),
                    file_name="statistika_mathiton.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    type="primary"
                )
                
        except Exception as e:
            st.error(f"❌ Σφάλμα κατά την επεξεργασία: {str(e)}")
    
    # Show required columns info
    with st.sidebar:
        st.header("📋 Απαιτούμενες Στήλες Excel")
        required_cols = [
            "ΟΝΟΜΑ", "ΦΥΛΟ", "ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ",
            "ΖΩΗΡΟΣ", "ΙΔΙΑΙΤΕΡΟΤΗΤΑ", "ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ", 
            "ΦΙΛΟΙ", "ΣΥΓΚΡΟΥΣΗ", "ΤΜΗΜΑ"
        ]
        for col in required_cols:
            st.text(f"• {col}")


def show_terms_page():
    """Εμφανίζει τη σελίδα αποδοχής όρων χρήσης."""
    st.header("📋 Όροι Χρήσης")
    
    st.markdown("""
    **Όροι και Προϋποθέσεις Χρήσης**
    
    Με τη χρήση αυτής της εφαρμογής συμφωνείτε με τα ακόλουθα:
    
    1. **Εμπιστευτικότητα**: Τα δεδομένα μαθητών είναι ευαίσθητα και θα χειριστούν με απόλυτη εμπιστευτικότητα.
    
    2. **Προστασία Δεδομένων**: Η εφαρμογή δεν αποθηκεύει δεδομένα μόνιμα. Όλα τα δεδομένα διαγράφονται μετά τη χρήση.
    
    3. **Νόμιμη Χρήση**: Η εφαρμογή προορίζεται αποκλειστικά για εκπαιδευτικούς σκοπούς.
    
    4. **Πνευματικά Δικαιώματα**: Η εφαρμογή προστατεύεται από πνευματικά δικαιώματα.
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("✅ Αποδέχομαι τους Όρους", type="primary"):
            st.session_state.terms_accepted = True
            st.rerun()
    
    with col2:
        if st.button("❌ Δεν Αποδέχομαι", type="secondary"):
            st.stop()


def reset_application():
    """Επανεκκίνηση της εφαρμογής."""
    for key in list(st.session_state.keys()):
        if key != 'terms_accepted':
            del st.session_state[key]


if __name__ == "__main__":
    main()
```

---

## 📦 **requirements.txt**
```txt
streamlit>=1.28.0
pandas>=1.5.0
openpyxl>=3.0.10
xlsxwriter>=3.0.0
```

---

## 🔧 **utils/__init__.py**
```python
# Empty file - makes utils a Python package
```

---

## 📊 **utils/statistics_generator.py**
```python
import pandas as pd
from io import BytesIO
from typing import Tuple


def generate_statistics_table(df: pd.DataFrame) -> pd.DataFrame:
    """
    Δημιουργεί ενιαίο πίνακα στατιστικών ανά τμήμα.
    Περιλαμβάνει μόνο όσους έχουν Ν ή Α/Κ στα αντίστοιχα πεδία.
    
    Args:
        df: DataFrame με δεδομένα μαθητών
        
    Returns:
        DataFrame με στατιστικά ανά τμήμα
    """
    df = df.copy()
    
    # Καθαρισμός δεδομένων - uppercase για συνέπεια
    df['ΦΥΛΟ'] = df['ΦΥΛΟ'].str.upper().str.strip()
    df['ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ'] = df['ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ'].str.upper().str.strip()
    df['ΖΩΗΡΟΣ'] = df['ΖΩΗΡΟΣ'].str.upper().str.strip()
    df['ΙΔΙΑΙΤΕΡΟΤΗΤΑ'] = df['ΙΔΙΑΙΤΕΡΟΤΗΤΑ'].str.upper().str.strip()
    df['ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ'] = df['ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ'].str.upper().str.strip()

    # Κανονικοποίηση φύλου: Α / Κ
    boys = df[df["ΦΥΛΟ"] == "Α"].groupby("ΤΜΗΜΑ").size()
    girls = df[df["ΦΥΛΟ"] == "Κ"].groupby("ΤΜΗΜΑ").size()

    # Ναι = Ν για τα υπόλοιπα χαρακτηριστικά
    educators = df[df["ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ"] == "Ν"].groupby("ΤΜΗΜΑ").size()
    energetic = df[df["ΖΩΗΡΟΣ"] == "Ν"].groupby("ΤΜΗΜΑ").size()
    special = df[df["ΙΔΙΑΙΤΕΡΟΤΗΤΑ"] == "Ν"].groupby("ΤΜΗΜΑ").size()
    greek = df[df["ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ"] == "Ν"].groupby("ΤΜΗΜΑ").size()
    total = df.groupby("ΤΜΗΜΑ").size()

    # Ενοποίηση
    stats = pd.DataFrame({
        "ΑΓΟΡΙΑ": boys,
        "ΚΟΡΙΤΣΙΑ": girls,
        "ΕΚΠΑΙΔΕΥΤΙΚΟΙ": educators,
        "ΖΩΗΡΟΙ": energetic,
        "ΙΔΙΑΙΤΕΡΟΤΗΤΑ": special,
        "ΓΝΩΣΗ ΕΛΛ.": greek,
        "ΣΥΝΟΛΟ": total
    }).fillna(0).astype(int)

    # Ταξινόμηση ΤΜΗΜΑτων
    try:
        stats = stats.sort_index(key=lambda x: x.str.extract(r'(\d+)')[0].astype(float))
    except:
        stats = stats.sort_index()

    return stats


def export_statistics_to_excel(stats_df: pd.DataFrame) -> BytesIO:
    """
    Επιστρέφει BytesIO αντικείμενο με τα στατιστικά σε μορφή Excel.
    
    Args:
        stats_df: DataFrame με στατιστικά
        
    Returns:
        BytesIO object με Excel file
    """
    output = BytesIO()
    
    try:
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            stats_df.to_excel(writer, index=True, sheet_name='Στατιστικά', index_label='ΤΜΗΜΑ')
            
            # Format the worksheet
            workbook = writer.book
            worksheet = writer.sheets['Στατιστικά']
            
            # Add header format
            header_format = workbook.add_format({
                'bold': True,
                'text_wrap': True,
                'valign': 'top',
                'fg_color': '#D7E4BC',
                'border': 1
            })
            
            # Apply formatting to headers
            for col_num, value in enumerate(['ΤΜΗΜΑ'] + list(stats_df.columns)):
                worksheet.write(0, col_num, value, header_format)
            
            # Auto-adjust column widths
            worksheet.set_column(0, len(stats_df.columns), 15)
            
    except Exception as e:
        # Fallback to basic export
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            stats_df.to_excel(writer, index=True, sheet_name='Στατιστικά')
    
    output.seek(0)
    return output
```

---

## ✅ **utils/data_validator.py**
```python
import pandas as pd
from typing import Tuple, List


def validate_excel_structure(df: pd.DataFrame) -> Tuple[bool, List[str]]:
    """
    Ελέγχει την δομή του Excel αρχείου.
    
    Args:
        df: DataFrame προς έλεγχο
        
    Returns:
        Tuple με (is_valid, error_list)
    """
    required_columns = [
        "ΟΝΟΜΑ", "ΦΥΛΟ", "ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ", "ΖΩΗΡΟΣ", 
        "ΙΔΙΑΙΤΕΡΟΤΗΤΑ", "ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ", "ΦΙΛΟΙ", 
        "ΣΥΓΚΡΟΥΣΗ", "ΤΜΗΜΑ"
    ]
    
    errors = []
    
    # Check for required columns
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        errors.append(f"Λείπουν στήλες: {', '.join(missing_cols)}")
    
    # Check if DataFrame is empty
    if df.empty:
        errors.append("Το αρχείο είναι κενό")
        return False, errors
    
    # Check data types and values
    if "ΦΥΛΟ" in df.columns:
        invalid_genders = df[~df["ΦΥΛΟ"].str.upper().isin(["Α", "Κ", "A", "K"])]["ΦΥΛΟ"].dropna()
        if not invalid_genders.empty:
            errors.append(f"Μη έγκυρες τιμές στο ΦΥΛΟ: {list(invalid_genders.unique())}")
    
    # Check for essential binary fields
    binary_fields = ["ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ", "ΖΩΗΡΟΣ", "ΙΔΙΑΙΤΕΡΟΤΗΤΑ", "ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ"]
    for field in binary_fields:
        if field in df.columns:
            invalid_values = df[~df[field].str.upper().isin(["Ν", "Ο", "N", "O"])][field].dropna()
            if not invalid_values.empty:
                errors.append(f"Μη έγκυρες τιμές στο {field}: {list(invalid_values.unique())}")
    
    # Check for empty ΤΜΗΜΑ
    if "ΤΜΗΜΑ" in df.columns:
        empty_tmima = df["ΤΜΗΜΑ"].isna().sum()
        if empty_tmima > 0:
            errors.append(f"Βρέθηκαν {empty_tmima} μαθητές χωρίς ΤΜΗΜΑ")
    
    return len(errors) == 0, errors
```

---

## ⚙️ **.streamlit/config.toml**
```toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"

[server]
maxUploadSize = 200
enableCORS = false
enableXsrfProtection = false
```

---

## 🚫 **.gitignore**
```gitignore
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/
.pytest_cache/
.coverage
htmlcov/
.tox/
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.DS_Store
*.xlsx
*.xls
!sample_data/*.xlsx
```

---

## 🚀 **Deployment Checklist**

### ✅ Απαραίτητα αρχεία στη ρίζα:
- `app.py` (entrypoint)
- `requirements.txt`  
- `utils/` folder με modules

### ✅ Συνεπή imports:
```python
from utils.statistics_generator import generate_statistics_table, export_statistics_to_excel
from utils.data_validator import validate_excel_structure
```

### ✅ Streamlit config:
- `.streamlit/config.toml` με `maxUploadSize = 200`

### 🎯 **Deployment Commands:**
```bash
# Τοπικό test
streamlit run app.py

# Push to GitHub
git add .
git commit -m "Ready for Streamlit Cloud"
git push origin main

# Deploy στο Streamlit Cloud:
# 1. Connect GitHub repo
# 2. App path: app.py
# 3. Deploy!
```