import streamlit as st
import pandas as pd
from jinja2 import Environment, FileSystemLoader

st.set_page_config(layout='wide')

def render_html_template(data, table_template, width=1200, height=600, scrolling=True):
    # Load Jinja2 environment
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template(table_template)

    # Render the template with the DataFrame rows
    rendered_html = template.render(table_data=data)

    # Render the HTML content in Streamlit
    st.components.v1.html(rendered_html, width=width, height=height, scrolling=scrolling)


# Load the CSV into a pandas DataFrame
df = pd.read_csv('Data/data.csv')

# Convert the dataframe to a list of dictionaries for templating
data_list = df.to_dict(orient='records')

# Use the correct relative path
template_path = 'Content/table_template.html'

st.title('📊 Miles per Gallon Dataset')
render_html_template(data_list, template_path, width=1300, height=600)
