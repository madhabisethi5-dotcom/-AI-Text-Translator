import streamlit as st
from google import genai
client = genai.Client(api_key="PUT_YOUR_API_KEY")
st.title("🌐 AI Text Translator")
def answers (prompt,language):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""You are an export text transtale the file {prompt} in to the language {language} follow this rules,
    So given text translate in alla languaes , you dont given heading and extra lines and not given input"""
    )
    return response
text = st.text_input("Enter text to translate: ")
language=st.selectbox("Select the language what you want to translate",
   {
       "Hindi": "hi","English": "en","French": "fr","Spanish": "es","German": "de","Chinese": "zh",
       "Japanese": "ja","Korean": "ko","Arabic": "ar","Russian": "ru","Portuguese": "pt",
       "Italian": "it","Bengali": "bn","Tamil": "ta","Telugu": "tel","Odia": "or" 
   })
if st.button("Translate"):
    if text:
        with st.spinner("Translating into all languages..."):
            prompt=text
            result=answers(prompt,language)
            st.write(result.text)
    else:
        st.warning("Please enter some text.")
