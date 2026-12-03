import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
st.set_page_config(layout="wide")# ye map mai jyada space lega
st.sidebar.title("India ka Data Viz")
df=pd.read_csv("india.csv")
list_of_list=list(df['State'].unique())
list_of_list.insert(0,'Overall India')
selected_state=st.sidebar.selectbox('Select a State',list_of_list)
primary_para=list(df.columns[5:])
primary=st.sidebar.selectbox('Select primary parameter',primary_para)
secondary=st.sidebar.selectbox('Select secondary parameter',primary_para)
plot=st.sidebar.button('Plot graph')
if plot:
    st.text('Size represent primary parameter')
    st.text('color represent secondary parameter')
    if selected_state=="Overall India":
        fig = px.scatter_map(df, lat="Latitude", lon="Longitude",
                             hover_name="State",text="District",size=primary,color=secondary,width=1200,height=700,
                             color_continuous_scale=px.colors.sequential.Viridis)
        fig.update_layout(
            title="India Census Location",
            map=dict(
                style="carto-positron",
                center=dict(lat=20.5, lon=78.5),  # world k map mai apna bhart k lat long center ki help se
                zoom=3  # zoom ko manage kr sakte ho
            )
        )
        st.plotly_chart(fig)
    else:
        state_df=df[df["State"]==selected_state]# selecte state ka all data...
        fig1 = px.scatter_map(state_df, lat="Latitude", lon="Longitude",text="District",
                             hover_name="State",size=primary, color=secondary,width=1200,height=700,
                             color_continuous_scale=px.colors.sequential.Viridis)
        fig1.update_layout(
            title="India Census Location",
            map=dict(
                style="carto-positron",
                center=dict(lat=20.5, lon=78.5),  # world k map mai apna bhart k lat long center ki help se
                zoom=3  # zoom ko manage kr sakte ho
            )
        )
        st.plotly_chart(fig1,use_container_width=True)





