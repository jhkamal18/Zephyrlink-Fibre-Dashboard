"""Zephyrlink Fibre dashboard: starter app for Workora Data Analytics, Task 5.

Start it on your computer:
    pip install -r requirements.txt
    streamlit run app.py

The data is made up for practice. The four KPI cards, the three filters and one chart are done.
Your part is marked TODO below.
"""
from pathlib import Path

import pandas as pd
import streamlit as st

DATA = Path(__file__).parent / 'data'
st.set_page_config(page_title='Zephyrlink Fibre dashboard', layout='wide')


def inr(value):
    """Indian digit grouping: 6954510 -> 69,54,510."""
    whole = f'{value:.0f}'
    head, tail = whole[:-3], whole[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    return ','.join(([head] if head else []) + parts + [tail])


@st.cache_data
def load():
    bills = pd.read_csv(DATA / 'monthly_bills.csv')
    customers = pd.read_csv(DATA / 'customers.csv', parse_dates=['SignupDate', 'ChurnDate'])
    plans = pd.read_csv(DATA / 'plans.csv')
    cities = pd.read_csv(DATA / 'cities.csv')
    customers = customers.merge(cities[['City', 'Region']], on='City', how='left')
    bills = (bills.merge(customers[['CustomerID', 'City', 'Region', 'PaymentMethod', 'ChurnDate']],
                         on='CustomerID', how='left')
                  .merge(plans[['PlanID', 'PlanCategory']], on='PlanID', how='left'))
    bills['LeftThisMonth'] = bills['ChurnDate'].dt.strftime('%Y-%m') == bills['BillMonth']
    return bills


def month_label(month):
    return pd.Timestamp(month + '-01').strftime('%b %Y')


bills = load()
months = sorted(bills['BillMonth'].unique().tolist())

st.title('Zephyrlink Fibre: customers and revenue')
st.caption('Made-up practice data · Workora Data Analytics, Task 5')

# ---- filters -------------------------------------------------------------------------------
f1, f2, f3 = st.columns([2, 1, 1])
start, end = f1.select_slider('Months', options=months, value=(months[0], months[-1]), format_func=month_label)
regions = f2.multiselect('Region', sorted(bills['Region'].unique().tolist()), placeholder='All regions')
categories = f3.multiselect('Plan category', ['Basic', 'Standard', 'Premium', 'Ultra'], placeholder='All categories')

view = bills[(bills['BillMonth'] >= start) & (bills['BillMonth'] <= end)]
if regions:
    view = view[view['Region'].isin(regions)]
if categories:
    view = view[view['PlanCategory'].isin(categories)]
if view.empty:
    st.warning('No bills match these filters. Clear a filter to see data.')
    st.stop()

# ---- KPI cards -----------------------------------------------------------------------------
revenue = view['AmountINR'].sum()
active = view.loc[view['BillMonth'] == end, 'CustomerID'].nunique()
churn = view.loc[view['LeftThisMonth'], 'CustomerID'].nunique() / view['CustomerID'].nunique() * 100
ticket = revenue / len(view)

k1, k2, k3, k4 = st.columns(4)
k1.metric('Total revenue', f'₹{inr(revenue)}')
k2.metric(f'Active users ({month_label(end)})', inr(active))
k3.metric('Churn %', f'{churn:.1f}%')
k4.metric('Avg ticket size', f'₹{ticket:,.0f}')
st.caption('Churn % = customers who left in the selected months ÷ customers billed in them. '
           'Avg ticket size = revenue ÷ number of bills.')

# ---- charts --------------------------------------------------------------------------------
import plotly.express as px

# 1. Monthly Revenue
monthly = view.groupby('BillMonth', as_index=False)['AmountINR'].sum()
monthly['Month'] = pd.to_datetime(monthly['BillMonth'] + '-01')

fig_monthly = px.line(
    monthly,
    x='Month',
    y='AmountINR',
    markers=True,
    title='Monthly Revenue Trend'
)
fig_monthly.update_xaxes(dtick='M1', tickformat='%b %Y')
fig_monthly.update_layout(
    xaxis_title='Month',
    yaxis_title='Revenue (₹)'
)

# 2. Revenue by Region
region_revenue = (
    view.groupby('Region', as_index=False)['AmountINR']
    .sum()
    .sort_values('AmountINR', ascending=False)
)

fig_region = px.bar(
    region_revenue,
    x='Region',
    y='AmountINR',
    title='Revenue by Region (₹)',
    text_auto='.2s'
)
fig_region.update_layout(
    xaxis_title='Region',
    yaxis_title='Revenue (₹)'
)

# 3. Churn by Plan Category
category_churn = (
    view.groupby('PlanCategory')
    .agg(
        TotalCustomers=('CustomerID', 'nunique'),
        ChurnedCustomers=(
            'CustomerID',
            lambda x: x[view.loc[x.index, 'LeftThisMonth']].nunique()
        )
    )
    .reset_index()
)

category_churn['ChurnPercent'] = (
    category_churn['ChurnedCustomers']
    / category_churn['TotalCustomers'] * 100
)

fig_churn = px.bar(
    category_churn,
    x='PlanCategory',
    y='ChurnPercent',
    title='Churn % by Plan Category',
    text_auto='.2f'
)
fig_churn.update_layout(
    xaxis_title='Plan Category',
    yaxis_title='Churn (%)'
)

# 4. Top 10 Cities by Revenue
city_revenue = (
    view.groupby('City', as_index=False)['AmountINR']
    .sum()
    .sort_values('AmountINR', ascending=False)
    .head(10)
)

fig_city = px.bar(
    city_revenue,
    x='AmountINR',
    y='City',
    orientation='h',
    title='Top 10 Cities by Revenue (₹)',
    text_auto='.2s'
)
fig_city.update_layout(
    xaxis_title='Revenue (₹)',
    yaxis_title='City',
    yaxis={'categoryorder': 'total ascending'}
)

# ---- Two-column dashboard layout ------------------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(fig_monthly, use_container_width=True)

with col2:
    st.plotly_chart(fig_region, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(fig_churn, use_container_width=True)

with col4:
    st.plotly_chart(fig_city, use_container_width=True)