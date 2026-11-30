import streamlit as st

st.set_page_config(
    page_title="Secret Message Encoder & Decoder",
    page_icon="🕵️",
    layout="centered"
)

UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
SHIFT = 3

# Set APP_PASSWORD in Streamlit Secrets for deployment.
APP_PASSWORD = st.secrets.get("APP_PASSWORD", "zaid123")

def encode_message(message):
    result = []
    for character in message:
        if character in UPPERCASE:
            position = UPPERCASE.index(character)
            new_position = (position + SHIFT) % 26
            result.append(UPPERCASE[new_position])
        elif character in LOWERCASE:
            position = LOWERCASE.index(character)
            new_position = (position + SHIFT) % 26
            result.append(LOWERCASE[new_position])
        else:
            result.append(character)
    return "".join(result)

def decode_message(message):
    result = []
    for character in message:
        if character in UPPERCASE:
            position = UPPERCASE.index(character)
            new_position = (position - SHIFT) % 26
            result.append(UPPERCASE[new_position])
        elif character in LOWERCASE:
            position = LOWERCASE.index(character)
            new_position = (position - SHIFT) % 26
            result.append(LOWERCASE[new_position])
        else:
            result.append(character)
    return "".join(result)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "attempts_left" not in st.session_state:
    st.session_state.attempts_left = 3

st.title("🕵️ Secret Message Encoder & Decoder")
st.write("Encode and decode messages using a Caesar cipher with a shift of 3.")

if not st.session_state.authenticated:
    st.subheader("🔐 Password Verification")
    password_input = st.text_input("Enter password", type="password")

    if st.button("Verify Password"):
        if password_input == APP_PASSWORD:
            st.session_state.authenticated = True
            st.success("Verification successful!")
            st.rerun()
        else:
            st.session_state.attempts_left -= 1
            if st.session_state.attempts_left > 0:
                st.error(
                    f"Wrong password! Attempts remaining: "
                    f"{st.session_state.attempts_left}"
                )
            else:
                st.error("Verification failed. Please refresh the app to try again.")
    st.info(f"Attempts available: {st.session_state.attempts_left}")
else:
    st.success("You are verified. Choose an operation below.")

    operation = st.radio(
        "Select an operation",
        ["Encode Message", "Decode Message"],
        horizontal=True
    )

    message = st.text_area("Enter your message", height=150)

    if st.button("Process Message", type="primary"):
        if not message:
            st.warning("Please enter a message first.")
        elif operation == "Encode Message":
            st.session_state.result = encode_message(message)
            st.session_state.result_label = "Encoded Message"
        else:
            st.session_state.result = decode_message(message)
            st.session_state.result_label = "Decoded Message"

    if "result" in st.session_state:
        st.subheader(st.session_state.result_label)
        st.code(st.session_state.result)
        st.download_button(
            "Download Result",
            data=st.session_state.result,
            file_name="secret_message.txt",
            mime="text/plain"
        )

    if st.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.attempts_left = 3
        st.session_state.pop("result", None)
        st.session_state.pop("result_label", None)
        st.rerun()

st.divider()
st.caption("Educational project | Caesar Cipher | Shift: 3")
