"""Lab 1.1: Sustainable tourism analysis. Synthetic training data."""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pathlib import Path

def main():
    df = pd.DataFrame({
        'origin': ['Tilal region','Other regions','Gulf','Asia','Europe']*3,
        'tourism_type': ['Ecotourism']*5+['Rural Tourism']*5+['Nature Reserves']*5,
        'nights': [0,3,5,4,7,1,4,5,3,6,1,3,6,5,8],
        'spend_sar': [250,1500,2500,1800,3500,500,1800,2800,1600,3200,600,2000,3500,2800,4500],
        'satisfaction': [3,4,5,4,5,4,5,4,4,5,4,4,5,5,5],
        'eco_awareness': [3,4,4,5,5,3,4,3,4,5,4,5,4,5,5],
        'revisit_intention': [3,4,4,4,5,4,5,4,3,5,4,4,5,4,5]
    })
    out = Path('outputs'); out.mkdir(exist_ok=True)
    df.to_csv(out/'tourism_data.csv', index=False)
    print(df.to_string(index=False))
    questions = [('Who stays longest?','origin, nights'),('Who spends most?','origin, spend_sar'),('Which type has highest satisfaction?','tourism_type, satisfaction'),('Stay vs spending?','nights, spend_sar'),('Spending vs satisfaction?','spend_sar, satisfaction'),('Which type generates higher spending?','tourism_type, spend_sar'),('Awareness vs satisfaction?','eco_awareness, satisfaction'),('Satisfaction vs revisit intention?','satisfaction, revisit_intention')]
    print(pd.DataFrame(questions, columns=['Question','Variables']).to_string(index=False))
    metrics = ['nights','spend_sar','satisfaction','eco_awareness','revisit_intention']
    for metric in metrics:
        highest = df[metric].max()
        print(metric, 'Average:', round(df[metric].mean(),2), 'Maximum:', highest)
        print(df.loc[df[metric].eq(highest), ['origin','tourism_type']].to_string(index=False))
    summary = df.groupby('tourism_type')[metrics].mean()
    print(summary.round(2)); print(df.groupby('origin')[metrics].mean().round(2))
    correlation = df[metrics].corr()
    print(correlation.round(2))
    summary.to_csv(out/'summary.csv'); correlation.to_csv(out/'correlation.csv')
    for metric, title in [('spend_sar','Average Spending (SAR)'),('nights','Average Length of Stay'),('satisfaction','Average Satisfaction')]:
        fig, ax = plt.subplots(figsize=(9,5))
        summary[metric].sort_values().plot.barh(ax=ax)
        ax.set_title(title); ax.set_xlabel(title); ax.set_ylabel('Tourism Type')
        if metric == 'satisfaction': ax.set_xlim(0,5)
        fig.tight_layout(); fig.savefig(out/f'{metric}.png'); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9,5))
    sns.scatterplot(data=df,x='nights',y='spend_sar',hue='tourism_type',ax=ax)
    ax.set_title('Length of Stay vs Spending'); fig.tight_layout(); fig.savefig(out/'scatter.png'); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9,6))
    sns.heatmap(correlation,annot=True,fmt='.2f',cmap='RdYlGn',vmin=-1,vmax=1,ax=ax)
    ax.set_title('Tourism Correlation Heatmap'); fig.tight_layout(); fig.savefig(out/'heatmap.png'); plt.close(fig)
    fig = px.scatter(df,x='nights',y='spend_sar',color='tourism_type',size='satisfaction',hover_name='origin',hover_data=['eco_awareness','revisit_intention'],title='Interactive Sustainable Tourism Analysis')
    fig.write_html(out/'dashboard.html')

if __name__ == '__main__':
    main()
