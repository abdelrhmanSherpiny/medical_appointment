import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html

# ---------------------------
# Data Loading & Processing
# ---------------------------
data = pd.read_csv('medical.csv', index_col='AppointmentID')

data = data[data['Age'] >= 0]
data['AppointmentDay'] = pd.to_datetime(data['AppointmentDay'])
data['ScheduledDay'] = pd.to_datetime(data['ScheduledDay'])
data.rename(columns={
    'Handcap': 'Handicap',
    'AppointmentDay': 'AppointmentDate',
    'ScheduledDay': 'ScheduledDate'
}, inplace=True)

data['AppointmentDay'] = data['AppointmentDate'].dt.day_name()
data['ScheduledDay'] = data['ScheduledDate'].dt.day_name()
data['Period'] = (data['AppointmentDate'] - data['ScheduledDate']).dt.days
data['PatientId'] = data['PatientId'].astype(str)
data.index = data.index.astype(str)

data = data.rename(columns={'No-show': 'ShowUp'})
data['ShowUp'] = data['ShowUp'].map({'Yes': 0, 'No': 1})

# ---------------------------
# Charts
# ---------------------------
ages = data.groupby('Age')['ShowUp'].mean().reset_index()
fig_ages = px.bar(ages, x='Age', y='ShowUp', title="Show-Up Rate by Age")

periods = data.groupby('Period')['ShowUp'].mean().reset_index()
fig_periods = px.bar(periods, x='Period', y='ShowUp', title="Show-Up Rate by Period")

appointment = data.groupby('AppointmentDay')['ShowUp'].mean().reset_index()
fig_appointment = px.bar(appointment, x='AppointmentDay', y='ShowUp', title="Show-Up Rate by Day of Week")

gender = data.groupby('Gender')['ShowUp'].mean().reset_index()
fig_gender = px.bar(gender, x='Gender', y='ShowUp', title="Show-Up Rate by Gender")

nHood = data.groupby('Neighbourhood')['ShowUp'].mean().reset_index()
fig_nHood = px.bar(nHood, x='Neighbourhood', y='ShowUp', title="Show-Up Rate by Neighbourhood")

scholar = data.groupby('Scholarship')['ShowUp'].mean().reset_index()
fig_scholar = px.bar(scholar, x='Scholarship', y='ShowUp', title="Show-Up Rate by Scholarship Status")

sms = data.groupby('SMS_received')['ShowUp'].mean().reset_index()
fig_sms = px.bar(sms, x='SMS_received', y='ShowUp', title="Show-Up Rate by SMS Notification")

disease = data.groupby('ShowUp')[['Hipertension', 'Diabetes', 'Alcoholism', 'Handicap']].sum().reset_index()
fig_disease = px.bar(disease, x='ShowUp', y=['Hipertension', 'Diabetes', 'Alcoholism', 'Handicap'],
                     barmode='group', title="Disease Counts by Show-Up")

dis_rat = disease.iloc[1, 1:] / (disease.iloc[1, 1:] + disease.iloc[0, 1:])
fig_dis_rat = px.bar(dis_rat, title="Proportion of Each Disease in Show-Ups")

# ---------------------------
# Dash App
# ---------------------------
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Medical Appointment Show-Up Dashboard", style={'textAlign': 'center'}),
    dcc.Graph(figure=fig_ages),
    dcc.Graph(figure=fig_periods),
    dcc.Graph(figure=fig_appointment),
    dcc.Graph(figure=fig_gender),
    dcc.Graph(figure=fig_nHood),
    dcc.Graph(figure=fig_scholar),
    dcc.Graph(figure=fig_sms),
    dcc.Graph(figure=fig_disease),
    dcc.Graph(figure=fig_dis_rat)
], style={'width': '90%', 'margin': 'auto'})

if __name__ == '__main__':
    app.run(debug=True)
