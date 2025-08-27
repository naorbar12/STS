import streamlit as st
import pandas as pd
from streamlit_dynamic_filters import DynamicFilters
import uuid
import streamlit.components.v1 as components


@st.dialog("Cast your vote")
def vote(item):
    if item == 'Password':
        st.text_input('Enter pass')
    else:
        st.write(f"Why is {item} your favorite?")
        reason = st.text_input("Because...")
        if st.button("Submit"):
            st.session_state.vote = {"item": item, "reason": reason}
            st.rerun()

if "filter_params" not in st.session_state:
    st.session_state.filter_params = {
        'OPERATION_COUNT':15,
        'QUALITY_GRADE': 90,
        'TOTAL_CAR': 3,
        'TOTAL_OPEN_CAR': 0,
        'OPEN_FINDING_COUNT': 0,
    }

st.set_page_config(page_title="STS", layout='wide')

col1,col2,col3=st.columns([2,0.3,0.5])
with col1:
    st.title("STS")
with col2:
    st.button("רענן נתונים")
with col3:
    with st.popover("Open popover"):
        if "vote" not in st.session_state:
            st.write("Vote for your favorite")
            if st.button("A"):
                vote("A")
            if st.button("B"):
                vote("B")

df = pd.read_csv('Data/data - Copy.csv')
# Filter the categorical columns (object or category)
categorical_columns = df.select_dtypes(include=['object', 'category']).columns


with st.sidebar:
    st.write("Apply filters in any order 👇")


    min_weight = df['Weight_in_gms'].min()
    max_weight = df['Weight_in_gms'].max()

    selected_range = st.slider(
        "Select Weight_in_gms",
        min_value=min_weight,
        max_value=max_weight,
        value=(min_weight * 2, max_weight),
        key="try",
        help="עזרה עזרה"
    )

    import streamlit as st

    # Password input
    password = st.text_input("Enter password", type="password")


with open("data/data.csv", "rb") as f:
    csv_bytes = f.read()

# Download button
st.download_button(
    label="📥 הורד קובץ CSV",
    data=csv_bytes,
    file_name="data.csv",
    mime="text/csv"
)


filtered_df = df[(df['Weight_in_gms'] >= selected_range[0]) & (df['Weight_in_gms'] <= selected_range[1])]
filtered_df = filtered_df.sort_values(by='Weight_in_gms', ascending=False) # סידור בסדר יורד

dynamic_filters = DynamicFilters(filtered_df, filters=categorical_columns)
def render_html_table(df):
    tooltips = {
        'Weight_in_gms': 'משקל בגרמים',
        'QUALITY_GRADE': 'ציון איכות כולל',
        'OPERATION_COUNT': 'מספר פעולות שבוצעו',
        'TOTAL_CAR': 'סה״כ רכבים',
        'TOTAL_OPEN_CAR': 'סה״כ רכבים פתוחים',
        'OPEN_FINDING_COUNT': 'כמות ממצאים פתוחים',
    }

    html = """
    <style>
    .table-container {
        direction: rtl;
        width: 100%;
        font-family: Arial, sans-serif;
        font-size: 16px;
        position: relative;
        overflow: visible;
        z-index: 0;
    }

    .scrollable-table-wrapper {
        direction: ltr;
        max-height: 600px;
        overflow-y: visible; /* allow tooltip to show outside */
        overflow-x: hidden;
        border: 1px solid #ccc;
        position: relative;
        z-index: 1;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        direction: rtl;
        transform: scaleX(-1);
        table-layout: auto;
        min-width: 800px;
    }

    th, td {
        border: 1px solid #ccc;
        padding: 10px 12px;
        text-align: center;
        transform: scaleX(-1);
    }

    th {
        background-color: #f0f0f0;
        position: sticky;
        top: 0;
        z-index: 2;
        font-weight: bold;
    }

    td.highlight {
        background-color: #cce5ff;
    }

    .tooltip {
        position: relative;
        display: inline-block;
        cursor: help;
        z-index: 10;
    }

    .tooltip .tooltiptext {
        visibility: hidden;
        width: max-content;
        max-width: 260px;
        background-color: #333;
        color: #fff;
        text-align: right;
        border-radius: 6px;
        padding: 10px;
        position: absolute;
        top: -110%;
        left: 50%;
        transform: translateX(-50%);
        opacity: 0;
        transition: opacity 0.3s;
        z-index: 9999;
        white-space: normal;
    }

    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
    </style>

    <div class="table-container">
        <div class="scrollable-table-wrapper">
            <table>
                <thead>
                    <tr>
    """

    for col in df.columns:
        tooltip = tooltips.get(col, "אין מידע לעמודה זו")
        html += f"""
        <th>
            <div class="tooltip">{col}
                <div class="tooltiptext">
                    <h4 style='margin: 0 0 4px 0; color: #ffd700'>{col}</h4>
                    <p style='margin: 0;'>{tooltip}</p>
                </div>
            </div>
        </th>
        """

    html += "</tr></thead><tbody>"

    for _, row in df.iterrows():
        html += "<tr>"
        for i, val in enumerate(row):
            class_name = "highlight" if i == 2 else ""
            html += f"<td class='{class_name}'>{val}</td>"
        html += "</tr>"

    html += """
                </tbody>
            </table>
        </div>
    </div>
    """

    html += f"""
    <div style="text-align: right; margin-top: 12px; font-weight: bold; font-size: 16px;">
        סך הכל שורות: {len(df)}
    </div>
    """

    return html


html_code = render_html_table(filtered_df)
st.html(html_code)

st.markdown(
    """
    <style>
    /* Target the main container div of Glide Data Editor */
    div.stDataFrameGlideDataEditor {
        max-height: 800px !important;
        min-height: 650px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
    div[data-testid="stDataFrameResizable"] {
        max-height: 1500px !important;
        min-height: 650px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <style>
    /* Hide the collapse button */
    [data-testid="stSidebarCollapseButton"] {
        display: none;
    }
    
    div[data-testid="stFullScreenFrame"] {
        text-align: center;
    }
    
    div[data-testid="stTooltipContent"] {
        direction: rtl;
        text-align: right;
    }
    
    </style>
    """,
    unsafe_allow_html=True
)

# st.markdown(
#     """
#     <style>
#     /* Make all cells have red background */
#     div[data-testid="stDataFrameGlideDataEditor"] div.cell {
#         background-color: red !important;
#         color: white !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )
#
# st.markdown("""
# <style>
#     /* Target the input inside the date picker */
#     div[data-baseweb="input"] input {
#         text-align: center;
#     }
# </style>
# """, unsafe_allow_html=True)

# ביטול הזזה של הטבלה
# st.markdown(
#     """
#     <style>
#     /* Hide the resize handle in st.dataframe */
#     div[data-testid="stDataFrameResizable"] > div:last-child {
#         display: none !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# dynamic_filters.display_filters(location='sidebar')
# dynamic_filters.display_df(hide_index=True)

