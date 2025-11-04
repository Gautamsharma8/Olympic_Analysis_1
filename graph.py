import plotly.figure_factory as ff


def sport_age_analysis(df):
    sports = df['Sport'].unique().tolist()
    x = []
    name = []

    for sport in sports:
        athlete_df = df.drop_duplicates(subset=['Name', 'region'])
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        gold_ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()
        if len(gold_ages) >= 2 and gold_ages.nunique() > 1:  # Need at least 2 values for KDE
            x.append(gold_ages)
            name.append(sport)

    fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)
    return fig

def weight_v_height(df, sport):
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])
    athlete_df['Medal'] = athlete_df['Medal'].fillna('No Medal')
    if sport != 'Overall':
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        return temp_df
    return athlete_df

def men_vs_women(df):
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])
    men = athlete_df[athlete_df['Sex'] == 'M'].groupby('Year')['Name'].count().reset_index()
    women = athlete_df[athlete_df['Sex'] == 'F'].groupby('Year')['Name'].count().reset_index()
    final = men.merge(women, on='Year', how='left')
    final.fillna(0, inplace=True)
    final = final.astype('int')
    final.rename(columns={'Name_x': 'Male', 'Name_y': 'Female'}, inplace=True)

    return final

