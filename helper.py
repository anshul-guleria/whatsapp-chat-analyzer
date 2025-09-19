import emoji
from collections import Counter
from calendar import day_name
import pandas as pd
from wordcloud import WordCloud
from urlextract import URLExtract
extract=URLExtract()

def fetch_stats(selected_user,df):
    if selected_user=='Overall':
        # number of messages
        num_messages = df.shape[0]

        #number of words
        words=[]
        for message in df['message']:
            words.extend(message.split())

        #number of media
        num_media=df[df['message']=='<Media omitted>\n'].shape[0]
    
        #number of links
        links=[]
        for message in df['message']:
            links.extend(extract.find_urls(message))

        return num_messages,words, num_media, links

    else:
        #1
        new_df=df[df['user']==selected_user]
        num_messages = new_df.shape[0]

        #2
        words=[]
        for message in new_df['message']:
            words.extend(message.split())

        #3 
        num_media=new_df[new_df['message']=='<Media omitted>\n'].shape[0]

        #4
        links=[]
        for message in new_df['message']:
            links.extend(extract.find_urls(message))

        return num_messages,words, num_media, links


def fetch_most_busy_users(df):
    x=df.user.value_counts().head()
    return x


def create_wordcloud(selected_user, df):
    df= df[~df['message'].str.contains('<Media omitted>\n', case=False)]
    if selected_user!='Overall':
        df=df[df['user']==selected_user]

    wc=WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    df_wc=wc.generate(df['message'].str.cat(sep=" "))

    return df_wc

def messages_average(selected_user,df):
    # df= df[~df['message'].str.contains('<Media omitted>\n', case=False)]
    if selected_user!='Overall':
        df=df[df['user']==selected_user] 

    #per day    
    df['day_name']=df.date.apply(lambda x: x.strftime("%A"))
    per_day= df.groupby(['day_name','day'])['message'].count().groupby('day_name').mean()

    custom_days_order=list(day_name)
    per_day=per_day.reindex(custom_days_order)
    
    #per hour

    per_hour=df.groupby(['hour','day'])['message'].count().groupby('hour').mean()

    return per_day, per_hour

def monthly_timeline(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user] 

    timeline=df.groupby(['year','month'])['message'].count().reset_index() 

    time=[]
    for i in range(timeline.shape[0]):
        time.append(timeline.month[i]+"-"+str(timeline.year[i]))

    timeline['time']=time
    
    return timeline

def emoji_helper(selected_user,df):
    #analyzing emojis
    emojis=[]
    for message in df['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])

    emoji_df=pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))

    return emoji_df