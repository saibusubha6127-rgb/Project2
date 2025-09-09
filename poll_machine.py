import streamlit as st
st.header("Welcome to ChaiWallah")
st.subheader("lets have a vOTE")
col1 ,col2 = st.columns(2)
with col1:
    st.header("Adrak Chaii")
    st.image("ginger-tea-sliced-on-wooden-260nw-2506026355.webp")
    vote1 = st.button("Vote Adrak chaii")

with col2:
    st.header("Lemon tea")
    st.image("360_F_95820402_nvMKdWxL3IBfNxqw6ab3fCd2vumzZLdD.jpg")
    vote2 = st .button("VBote for lemon Tea") 

if vote1 :
    st.success("thanks for voting Adrak chaii")
else:
    st.success("Thanks for voting Lemon Tea")
with st.expander("Show chaii making instruction"):
    st.write("""
Boil water in a saucepan.

Add grated ginger and let it simmer for 2–3 minutes so the flavor infuses.

Add tea leaves/tea bags and boil for another 1–2 minutes.

Pour in milk and stir.

Add sugar as per taste.

Let the tea boil on medium heat until it gets a rich color and aroma.

Strain the tea into cups using a strainer.

Serve hot and enjoy your fresh adrak chai! ☕✨
             """)
    

st.markdown("## This is It")
st.markdown('Please Give us ur valuable feed bacck')

feed = st.text_input("feedback please",max_chars= 1000)
if feed :
    if st.button("submit"):
        st.success("thanks for ur valuable feedback")
    
