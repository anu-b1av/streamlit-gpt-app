import streamlit as st
from openai import OpenAI

# Initialize the OpenAI client (reads API key from your environment or you can set directly)


st.title("AI Assignment Writer")
st.write("Enter your assignment topic below:")

prompt = st.text_area("Assignment Topic / Question:", height=200)

if st.button("Generate Assignment"):
    if prompt.strip() == "":
        st.error("Please enter a topic or question.")
    else:
        with st.spinner("Generating assignment..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are an academic writing assistant. "
                                "Write a detailed assignment response in a formal, original style, "
                                "using varied sentence structures and vocabulary to avoid AI detection tools."
                            )
                        },
                        {"role": "user", "content": prompt}
                    ],
                )
                generated_text = response.choices[0].message.content
                st.success("Assignment generated successfully!")
                st.write(generated_text)
            except Exception as e:
                st.error(f"Error generating assignment: {e}")

