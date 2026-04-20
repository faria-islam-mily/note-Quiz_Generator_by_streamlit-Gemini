import streamlit as st
from PIL import Image
from api_calling import note_generator, audio_transcription, quiz_generator

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note.",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )

    pil_images=[]

    for image in images:
        pil_image=Image.open(image)
        pil_images.append(pil_image)


    if images:
        if(len(images)>5):
            st.error("Upload at max 5 images")
        else:
                st.subheader("Uploaded images:")
                col = st.columns(len(images))
                for i, per_image in enumerate(images):
                    with col[i]:
                        st.image(per_image)

    selected_option = st.selectbox(
        "Enter the difficulty of your Quiz",
        ("Easy", "Medium", "Difficult"),
        index=None
    )

    pressed= st.button("Click the button to initiate AI", type='primary')

    if pressed:
        if not images:
            st.error("You must upload 1 image!!!")
        if not selected_option:
            st.error("You must select a difficulty!!!")
         
if pressed and images and selected_option:
    #note 
    with st.container(border=True):
        st.subheader("Your Note")
        with st.spinner("Your note is generating..."):
            generated_notes=note_generator(pil_images)
            st.markdown(generated_notes)


    #Audio Transcript
    with st.container(border=True):
        st.subheader("Audio Transcription")
        with st.spinner("Your audio note is generating..."):
            #clearing the markdown
            generated_notes=generated_notes.replace("#","")
            generated_notes=generated_notes.replace("*","")
            generated_notes=generated_notes.replace("-","")
            generated_notes=generated_notes.replace("'","")
            generated_notes=generated_notes.replace("$","")


            audio=audio_transcription(generated_notes)
            st.audio(audio)


    #quiz
    with st.container(border=True):
        st.subheader(f"Quiz {selected_option} difficulty")
        with st.spinner("Your quiz is generating...."):
            quiz= quiz_generator(pil_images, selected_option)
            st.markdown(quiz)