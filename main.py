#Have to remove stop words in this project

import streamlit as st
import numpy as np
import helper
import preprocessor
import matplotlib.pyplot as plt

st.sidebar.title("WhatApp Chat Analysis")

uploaded_file=st.sidebar.file_uploader("Choose a exported chat file...")
if uploaded_file is not None:
    bytes_data=uploaded_file.getvalue()
    data=bytes_data.decode("utf-8")
    df=preprocessor.preprocess(data)
    
    st.dataframe(df)

    #fetch unique users
    user_list=df.user.unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"Overall",)

    selected_user=st.sidebar.selectbox("Show analysis wrt",user_list)

    if st.sidebar.button("Show Analysis"):

        num_messages, words, num_media, links=helper.fetch_stats(selected_user, df)
        
        col1, col2, col3, col4=st.columns(4)

        with col1:
            st.header("Total Messages")
            st.title(num_messages)
        with col2:
            st.header("Total Words")
            st.title(len(words))
        with col3:
            st.header("Media Shared")
            st.title(num_media)
        with col4:
            st.header("Links Shared")
            st.title(len(links))


        #finding the busiest users in the group
        if selected_user=='Overall':
            st.title("Most Busy Users")
            x=helper.fetch_most_busy_users(df)
            fig,ax=plt.subplots()

            col1, col2=st.columns(2)

            with col1:
                ax.bar(x.index, x.values)
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

        #Creating wordcloud
        df_wc=helper.create_wordcloud(selected_user, df)
        fig, ax=plt.subplots()
        ax.imshow(df_wc.to_array(), interpolation='bilinear')
        st.pyplot(fig)

        per_day, per_hour=helper.messages_average(selected_user, df)

        st.title("Messages per day")
        fig, ax=plt.subplots()
        ax.bar(per_day.index, per_day.values)
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
        
        st.title("Messages per hour")
        fig,ax=plt.subplots()
        ax.bar(per_hour.index, per_hour.values,color=["darkred","darkblue"])
        plt.xticks(np.arange(24),rotation='vertical')
        st.pyplot(fig)

        #Creating timeline
        st.title("Timeline")
        timeline=helper.monthly_timeline(selected_user,df)
        fig,ax=plt.subplots()
        ax.plot(timeline['time'],timeline['message'])
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #Emoji analysis
        st.title("Emoji Analysis")
        emoji_df=helper.emoji_helper(selected_user,df)
        st.dataframe(emoji_df[:20])