import streamlit as st
import random

st.title("Chat Bot")

# ユーザー入力
user_input = st.text_input("あなた:")

if user_input:  # 入力がある場合だけ処理
    if user_input in ["こんにちは", "こんちわー", "こんにちわ"]:
        st.write("Bot: こんにちは！")
    elif user_input in ["おはよう", "Hello", "おはよー", "おはようございます"]:
        st.write("Bot: おはよう！")
    elif user_input in ["こんばんは", "こんばんわんこ", "こんばんわんこそば"]:
        st.write("Bot: こんばんは！")
    elif user_input in ["さようなら", "さよなら", "バイバイ"]:
        st.write("Bot: またね！バイバイ！")

    elif "名前は？" in user_input or "名前はなに？" in user_input or "名前を教えて" in user_input:
        st.write("Bot: 僕の名前はボットだよ！")
    elif "よろしく" in user_input:
        st.write("Bot : こちらこそ、よろしくね！")
    elif "疲れた" in user_input or "辛い" in user_input or "苦しい" in user_input:
        st.write("Bot: 大丈夫？僕で良ければ話聞くよ！")
    elif "死にたい" in user_input:
        st.write("Bot: 僕は生きててほしいな…")
        st.write("相談窓口 → https://www.mhlw.go.jp/mamorouyokokoro/")
    else:
        st.write("Bot: それって面白いね！")