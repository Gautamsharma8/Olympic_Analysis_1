import numpy as np


def fetch_medal_tally(df, year, country):
    flag = 0
    medal_df = df.drop_duplicates(subset=['Team', 'NOC', 'Year', 'City', 'Sport', 'Event', 'Medal'])
    if year == "Overall" and country == "Overall":
        temp_df = medal_df
    elif year == "Overall":
        flag = 1
        temp_df = medal_df[medal_df['region'] == country]
    elif country == "Overall":
        temp_df = medal_df[medal_df['Year'] == year]
    else:
        temp_df = medal_df[(medal_df['Year'] == year) & (medal_df['region'] == country)]

    if flag == 0:
        x = temp_df.groupby('region')[['Gold', 'Silver', 'Bronze']].sum().sort_values('Gold',
                                                                                      ascending=False).reset_index()
    else:
        x = temp_df.groupby('Year')[['Gold', 'Silver', 'Bronze']].sum().sort_values('Year').reset_index()

    x['Total'] = x['Gold'] + x['Silver'] + x['Bronze']

    return x

# def medal_tally(df):
#     # single medal of a match is showing in each player
#     # dropping duplicates
#     medal_tally = df.drop_duplicates(subset=['Team', 'NOC', 'Year', 'City', 'Sport', 'Event', 'Medal'])
#     medal_tally = medal_tally.groupby('region')[['Gold', 'Silver', 'Bronze']].sum().sort_values('Gold',ascending=False).reset_index()
#     # calculating total medals
#     medal_tally['total'] = (medal_tally['Gold'] + medal_tally['Silver'] + medal_tally['Bronze'])
#
#     return medal_tally

def country_year_list(df):
    years = df['Year'].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    country = np.unique(df['region'].dropna().values).tolist()
    country.sort()
    country.insert(0, 'Overall')

    return years, country

def data_over_time(df, col):
    nations_over_time = df.drop_duplicates(['Year', col])['Year'].value_counts().reset_index().sort_values('Year')
    nations_over_time.rename(columns={'Year': 'Edition', 'count': col}, inplace=True)

    return nations_over_time

def most_successful(df, sport):
    temp_df = df.dropna(subset=['Medal'])
    if sport != "Overall":
        temp_df = temp_df[temp_df['Sport'] == sport]

    x = temp_df['Name'].value_counts().reset_index().merge(df, on='Name', how='left')[['Name', 'count', 'Sport', 'region']].drop_duplicates('Name')
    x.rename(columns = {'count':'Medals'}, inplace=True)

    return x

def yearwise_medal_tally(df, country):
    new_df = country_event(df, country)
    final_df = new_df.groupby('Year')['Medal'].count().reset_index()

    return final_df

def country_event(df, country):
    team_df = df.dropna(subset='Medal')
    team_df = team_df.drop_duplicates(subset=['Team', 'NOC', 'Year', 'City', 'Sport', 'Event', 'Medal'])
    new_df = team_df[team_df['region'] == country]

    return new_df

def medal_won_country(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df[temp_df['region'] == country]

    return temp_df

def most_successful_countrywise(df, country):
    temp_df = medal_won_country(df, country)
    x = temp_df['Name'].value_counts().reset_index().head(10).merge(df, on='Name', how='left')[['Name', 'count', 'Sport']].drop_duplicates('Name')
    x.rename(columns = {'count':'Medals'}, inplace=True)

    return x