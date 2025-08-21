#!/usr/bin/env python3
"""
Project Generator για Student Statistics App
Δημιουργεί όλα τα αρχεία και φακέλους για το project.
"""

import os
from pathlib import Path


def create_directory_structure():
    """Δημιουργεί τη δομή φακέλων του project."""
    directories = [
        "utils",
        "tests", 
        "sample_data",
        ".streamlit"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"📁 Δημιουργήθηκε φάκελος: {directory}")


def create_app_py():
    """Δημιουργεί το κύριο app.py αρχείο."""
    content = '''#!/usr/bin/env python3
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
    if "terms_accepted" not in st.session_state:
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
        type=["xlsx", "xls"],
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
    
    # Show sample data link
    with st.sidebar:
        st.markdown("---")
        st.header("📋 Sample Data")
        st.markdown("""
        **Για δοκιμή της εφαρμογής:**
        
        Μπορείτε να δημιουργήσετε ένα δείγμα Excel με τα παρακάτω δεδομένα:
        
        | ΟΝΟΜΑ | ΦΥΛΟ | ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ | ΖΩΗΡΟΣ | ΙΔΙΑΙΤΕΡΟΤΗΤΑ | ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ | ΦΙΛΟΙ | ΣΥΓΚΡΟΥΣΗ | ΤΜΗΜΑ |
        |-------|------|-------------------|--------|---------------|-------------------|-------|-----------|-------|
        | Άννα | Κ | Ν | Ν | Ο | Ν | | | Α1 |
        | Γιάννης | Α | Ο | Ν | Ν | Ν | | | Α1 |
        | Μαρία | Κ | Ν | Ο | Ο | Ν | | | Α2 |
        | Πέτρος | Α | Ο | Ν | Ο | Ο | | | Α2 |
        """)
    
    # Additional info
    with st.sidebar:
        st.markdown("---")
        st.header("ℹ️ Πληροφορίες")
        st.markdown("""
        **Έκδοση:** 1.0.0  
        **Τελευταία ενημέρωση:** Αύγουστος 2024  
        **Συμβατότητα:** Excel 2016+  
        
        **Υποστήριξη:**  
        Για ερωτήσεις ή προβλήματα, επικοινωνήστε με τον διαχειριστή.
        """)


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
    
    5. **Ευθύνη Χρήστη**: Ο χρήστης είναι υπεύθυνος για την ακρίβεια των δεδομένων που εισάγει.
    
    6. **Τεχνική Υποστήριξη**: Η εφαρμογή παρέχεται "ως έχει" χωρίς εγγυήσεις.
    """)
    
    st.markdown("---")
    
    # Warning box
    st.warning("""
    ⚠️ **Σημαντική Υπενθύμιση:**
    
    Τα δεδομένα μαθητών περιέχουν προσωπικές πληροφορίες. Βεβαιωθείτε ότι:
    - Έχετε τη σχετική άδεια για χρήση των δεδομένων
    - Συμμορφώνεστε με το GDPR και τους τοπικούς νόμους
    - Δεν μοιράζεστε τα αποτελέσματα χωρίς άδεια
    """)
    
    st.markdown("---")
    
    # Acceptance buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        if st.button("✅ Αποδέχομαι τους Όρους", type="primary", use_container_width=True):
            st.session_state.terms_accepted = True
            st.success("Όροι εγκρίθηκαν! Ανακατεύθυνση...")
            st.rerun()
    
    with col2:
        if st.button("📖 Διαβάζω ξανά", type="secondary", use_container_width=True):
            st.rerun()
    
    with col3:
        if st.button("❌ Δεν Αποδέχομαι", type="secondary", use_container_width=True):
            st.error("Δεν μπορείτε να χρησιμοποιήσετε την εφαρμογή χωρίς αποδοχή των όρων.")
            st.stop()


def reset_application():
    """Επανεκκίνηση της εφαρμογής."""
    for key in list(st.session_state.keys()):
        if key != "terms_accepted":
            del st.session_state[key]


if __name__ == "__main__":
    main()
'''
    
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: app.py")


def create_requirements():
    """Δημιουργεί το requirements.txt αρχείο."""
    content = """streamlit>=1.28.0
pandas>=1.5.0
openpyxl>=3.0.10
xlsxwriter>=3.0.0
pytest>=7.0.0
"""
    
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: requirements.txt")


def create_utils_init():
    """Δημιουργεί το utils/__init__.py αρχείο."""
    content = """# Empty file - makes utils a Python package
"""
    
    with open("utils/__init__.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: utils/__init__.py")


def create_statistics_generator():
    """Δημιουργεί το utils/statistics_generator.py αρχείο."""
    content = '''import pandas as pd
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
'''
    
    with open("utils/statistics_generator.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: utils/statistics_generator.py")


def create_data_validator():
    """Δημιουργεί το utils/data_validator.py αρχείο."""
    content = '''import pandas as pd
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


def get_validation_errors(df: pd.DataFrame) -> List[str]:
    """
    Επιστρέφει λίστα με σφάλματα validation.
    
    Args:
        df: DataFrame προς έλεγχο
        
    Returns:
        List με error messages
    """
    _, errors = validate_excel_structure(df)
    return errors
'''
    
    with open("utils/data_validator.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: utils/data_validator.py")


def create_streamlit_config():
    """Δημιουργεί το .streamlit/config.toml αρχείο."""
    content = """[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"

[server]
maxUploadSize = 200
enableCORS = false
enableXsrfProtection = false
"""
    
    with open(".streamlit/config.toml", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: .streamlit/config.toml")


def create_sample_data_generator():
    """Δημιουργεί το create_sample_data.py αρχείο."""
    content = '''#!/usr/bin/env python3
"""
Script για δημιουργία sample Excel αρχείου.
Τρέξτε μια φορά για να δημιουργήσετε το sample_students.xlsx
"""

import pandas as pd
import os


def create_sample_excel():
    """Δημιουργεί sample Excel αρχείο για testing."""
    
    # Δημιουργία φακέλου αν δεν υπάρχει
    os.makedirs('sample_data', exist_ok=True)
    
    sample_data = {
        'ΟΝΟΜΑ': [
            'Άννα Παπαδοπούλου', 'Γιάννης Μάρκου', 'Μαρία Δημητρίου', 
            'Πέτρος Αντωνίου', 'Ελένη Κώστα', 'Νίκος Σταμάτης',
            'Σοφία Ρούσσου', 'Μιχάλης Βλάχος', 'Κατερίνα Αθανασίου',
            'Δημήτρης Νικολάου', 'Ιωάννα Γεωργίου', 'Αλέξανδρος Χρήστου'
        ],
        'ΦΥΛΟ': ['Κ', 'Α', 'Κ', 'Α', 'Κ', 'Α', 'Κ', 'Α', 'Κ', 'Α', 'Κ', 'Α'],
        'ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ': ['Ν', 'Ο', 'Ν', 'Ο', 'Ν', 'Ο', 'Ο', 'Ν', 'Ν', 'Ο', 'Ο', 'Ν'],
        'ΖΩΗΡΟΣ': ['Ν', 'Ν', 'Ο', 'Ν', 'Ν', 'Ο', 'Ν', 'Ν', 'Ο', 'Ν', 'Ν', 'Ο'],
        'ΙΔΙΑΙΤΕΡΟΤΗΤΑ': ['Ο', 'Ν', 'Ο', 'Ο', 'Ν', 'Ο', 'Ο', 'Ν', 'Ο', 'Ο', 'Ν', 'Ο'],
        'ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ': ['Ν', 'Ν', 'Ν', 'Ο', 'Ν', 'Ν', 'Ο', 'Ν', 'Ν', 'Ο', 'Ν', 'Ν'],
        'ΦΙΛΟΙ': [
            'Μαρία Δημητρίου', 'Πέτρος Αντωνίου', 'Άννα Παπαδοπούλου', 
            'Γιάννης Μάρκου', 'Σοφία Ρούσσου', 'Μιχάλης Βλάχος',
            'Ελένη Κώστα', 'Νίκος Σταμάτης', 'Ιωάννα Γεωργίου',
            'Αλέξανδρος Χρήστου', 'Κατερίνα Αθανασίου', 'Δημήτρης Νικολάου'
        ],
        'ΣΥΓΚΡΟΥΣΗ': ['', '', '', '', '', '', '', '', '', '', '', ''],
        'ΤΜΗΜΑ': ['Α1', 'Α1', 'Α1', 'Α2', 'Α2', 'Α2', 'Α3', 'Α3', 'Α3', 'Β1', 'Β1', 'Β1']
    }
    
    df = pd.DataFrame(sample_data)
    filepath = 'sample_data/sample_students.xlsx'
    df.to_excel(filepath, index=False)
    
    print(f"✅ Sample Excel δημιουργήθηκε: {filepath}")
    print(f"📊 Δεδομένα: {len(df)} μαθητές, {df['ΤΜΗΜΑ'].nunique()} τμήματα")
    print(f"📋 Τμήματα: {', '.join(sorted(df['ΤΜΗΜΑ'].unique()))}")


if __name__ == "__main__":
    create_sample_excel()
'''
    
    with open("create_sample_data.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: create_sample_data.py")


def create_gitignore():
    """Δημιουργεί το .gitignore αρχείο."""
    content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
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
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Custom additions
*.xlsx
*.xls
!sample_data/*.xlsx
!sample_data/*.xls

# OS specific
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# IDE specific
.vscode/
.idea/
*.swp
*.swo
*~

# Streamlit specific
.streamlit/secrets.toml
"""
    
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: .gitignore")


def create_readme():
    """Δημιουργεί το README.md αρχείο."""
    content = """# 📊 Στατιστικά Μαθητών Α' Δημοτικού

Εφαρμογή Streamlit για τη δημιουργία πινάκων στατιστικών μαθητών δημοτικού σχολείου.

## 🚀 Live Demo

**[🔗 Streamlit App Link - Εδώ θα μπει το link του deployed app]**

## 🛠️ Χαρακτηριστικά

- 📁 **Upload Excel αρχείων** με δεδομένα μαθητών
- 📊 **Αυτόματη δημιουργία στατιστικών** ανά τμήμα
- 💾 **Export αποτελεσμάτων** σε Excel format με formatting
- ✅ **Πλήρης validation** δεδομένων εισόδου
- 🔒 **Προστασία προσωπικών δεδομένων** (GDPR compliant)
- 🎨 **Modern UI** με intuitive workflow
- 📱 **Responsive design** για όλες τις συσκευές

## 📋 Απαιτούμενες Στήλες Excel

| Στήλη | Τύπος | Παράδειγμα |
|-------|-------|------------|
| **ΟΝΟΜΑ** | Κείμενο | Άννα Παπαδοπούλου |
| **ΦΥΛΟ** | Α/Κ | Κ (Κορίτσι), Α (Αγόρι) |
| **ΠΑΙΔΙ_ΕΚΠΑΙΔΕΥΤΙΚΟΥ** | Ν/Ο | Ν (Ναι), Ο (Όχι) |
| **ΖΩΗΡΟΣ** | Ν/Ο | Ν (Ναι), Ο (Όχι) |
| **ΙΔΙΑΙΤΕΡΟΤΗΤΑ** | Ν/Ο | Ν (Ναι), Ο (Όχι) |
| **ΚΑΛΗ_ΓΝΩΣΗ_ΕΛΛΗΝΙΚΩΝ** | Ν/Ο | Ν (Ναι), Ο (Όχι) |
| **ΦΙΛΟΙ** | Κείμενο | Ονόματα φίλων |
| **ΣΥΓΚΡΟΥΣΗ** | Κείμενο | Περιγραφή συγκρούσεων |
| **ΤΜΗΜΑ** | Κείμενο | Α1, Α2, Β1, κλπ. |

## 🏃‍♂️ Τοπική Εκτέλεση

```bash
# 1. Clone το repository
git clone [your-repo-url]
cd student_statistics_app

# 2. Εγκατάσταση dependencies
pip install -r requirements.txt

# 3. Δημιουργία sample data (προαιρετικό)
python create_sample_data.py

# 4. Εκτέλεση εφαρμογής
streamlit run app.py
```

## 📄 License

© 2024 - Πνευματικά δικαιώματα διατηρούνται.
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ Δημιουργήθηκε: README.md")


def main():
    """Κύρια function που δημιουργεί όλο το project."""
    print("🚀 Δημιουργία Student Statistics Project...")
    print("=" * 50)
    
    # Δημιουργία δομής φακέλων
    create_directory_structure()
    print()
    
    # Δημιουργία όλων των αρχείων
    create_app_py()
    create_requirements()
    create_utils_init()
    create_statistics_generator()
    create_data_validator()
    create_streamlit_config()
    create_sample_data_generator()
    create_gitignore()
    create_readme()
    
    print()
    print("=" * 50)
    print("✅ Project δημιουργήθηκε επιτυχώς!")
    print()
    print("📋 Επόμενα βήματα:")
    print("1. python create_sample_data.py  # Δημιουργία sample Excel")
    print("2. streamlit run app.py          # Τοπικό test")
    print("3. git init && git add .         # Git initialization")
    print("4. Deploy στο Streamlit Cloud    # Production deployment")
    print()
    print("🎯 Το project είναι έτοιμο για χρήση!")


if __name__ == "__main__":
    main()