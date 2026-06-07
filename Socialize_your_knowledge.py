
#Librerias
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

#Cargar Excel
df = pd.read_csv('C:/Users/NMC13CT/OneDrive - Nidec/Documents/PYTHON/kpis.csv')

#Configuracion#
st.set_page_config(page_title="Socialize your Knowledge",
                   page_icon=":busts_in_silhouette:")

st.title("Socialize your Knowledge") #Titulo
st.markdown("_Sitio que nos ayudaría y facilitaría el análisis del desempeño de los empleados de Socialize your Knowledge._")

#Cargar logo
st.sidebar.image('C:/Users/NMC13CT/OneDrive - Nidec/Documents/PYTHON/logo.jpg')
st.sidebar.markdown("##") #Espacio

#Filtros SIDEBAR
#Por Genero
gender = st.sidebar.multiselect("Seleccione el género",
                                options=df['gender'].unique(),
                                default=df['gender'].unique())
st.sidebar.markdown("##") #Espacio
#Por Score
performance_score= st.sidebar.multiselect("Seleccione el Performance Score",
                                          options=df['performance_score'].unique(),
                                          default=df['performance_score'].unique())
st.sidebar.markdown("##")#Espacio
#Por estado Civil
marital_status= st.sidebar.multiselect("Seleccione Estado Civil.",
                                       options=df['marital_status'].unique(),
                                       default=df['marital_status'].unique())

#Dataframe con filtrado de filas
df_selection=df.query("gender == @gender & performance_score == @performance_score & marital_status == @marital_status") 

#Graficos

#Gráfico en donde se visualice la distribución de los puntajes de desempeño.
name=df_selection['name_employee']
performance=df_selection['performance_score']

fig_distribution_perf=px.bar(df_selection,
                             x=name,
                             y=performance,
                             title="Distribución Performance Score",
                             labels=dict(name_employee="Employee Name", 
performance_score="Performance Score"),
                             color_discrete_sequence=["#01BA23"],
                             template="plotly_white")
fig_distribution_perf.update_layout(plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_distribution_perf)


#Gráfico en donde se visualice el promedio de horas trabajadas por el género del empleado
avg_hours_gender=(
    df_selection.groupby(by=['gender']).sum()
[['average_work_hours']].sort_values(by="average_work_hours"))

fig_hours_gender=px.bar(avg_hours_gender,
                        x=avg_hours_gender.index,
                        y="average_work_hours", 
                        orientation="v",
                        title="Promedio de horas trabajadas por el género del empleado",
                        labels=dict(average_work_hours="Total Worked Hours", gender="Gender"),
                        color_discrete_sequence=["#0000EF", "#DD08DAE3"],
                        template="plotly_white")

fig_hours_gender.update_layout(plot_bgcolor="rgba(0,0,0,0)")

st.plotly_chart(fig_hours_gender)

#Gráfico en donde se visualice la edad de los empleados con respecto al salario de los mismo
age=df_selection['age']
position=df_selection['position']
salary=df_selection['salary']
fig_age=px.scatter(df_selection,
                   x=age,
                   y=salary,
                   color=position,
                   title="Salario de los empleados por edad",
                   labels=dict(age="Age", salary="Salary", position="Position"),
                   template="plotly_white")
fig_age.update_layout(plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_age)


#Gráfico en donde se visualice la relación del promedio de horas trabajadas versus el puntaje de desempeño
avg_hours=df_selection['average_work_hours']
perf_score=df_selection['performance_score']
dept=df_selection['department']
salary=df_selection['salary']

fig_perf_work=px.scatter(df_selection,
                         x=perf_score,
                         y=avg_hours,
                         size=salary,
                         color=dept,
                         title="Horas Trabajadas vs. Performance Score",
                         labels=dict(average_work_hours="Average Hours", 
performance_score="Performance Score",
                                     department="Department", salary="Salary"),
                         template="plotly_white")
fig_perf_work.update_layout(plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_perf_work)

#Conclusión
st.markdown("**Análisis**")
st.markdown("""En este sitio web puedes filtrar por género, puntuación de rendimiento 
y estado civil para realizar un análisis más profundo.\
            En general, observamos que las mujeres de la empresa
            trabajan más horas que los hombres. Los empleados\
            ienen entre 30 y 60 años, pero el salario se otorga según el puesto
 que ocupan. También podemos apreciar que la mayoría de los empleados tienen \
            una puntuación de rendimiento de 3 y que las horas trabajadas no
 ́influyen en dicha puntuación.""")