import streamlit as st

st.set_page_config(page_title="The Style Studio", page_icon="👗", layout="centered")

# pink, light blue, pastel green cards; purple headings
st.markdown("""<style>
.stApp {background:#FFF0F6; color:#2E1A47;}
h1, h2, h3 {color:#6A3FA0;}
.st-key-card0 {background:#FFD6E7;}
.st-key-card1 {background:#D6ECFF;}
.st-key-card2 {background:#D9F5DC;}
</style>""", unsafe_allow_html=True)

st.title("The Style Studio")
st.write("Unga style, unga size. (Sample boutique page)")

home, collections, gallery, contact = st.tabs(["Home", "Collections", "Gallery", "Book a visit"])

with home:
    st.subheader("Bridal reception gowns, made for your day")
    st.write("Custom gowns stitched to your measurements.")

with collections:
    # Sample items and prices: replace with your own
    items = [
        ("Ball gown", 8000, "Full flare, grand reception look"),
        ("A-line gown", 6000, "Light and easy to walk in"),
        ("Mermaid gown", 7000, "Fitted, with a flare below the knee"),
    ]
    for i, (col, (name, price, note)) in enumerate(zip(st.columns(3), items)):
        with col.container(border=True, key=f"card{i}"):
            st.markdown(f"**{name}**")
            st.write(note)
            st.write(f"From ₹{price}")

with gallery:
    # Simple drawings: replace with your own dress photos later
    bodice = "M75 50 Q88 62 100 52 Q112 62 125 50 L118 115 L82 115 Z"
    gowns = [
        ("Ball gown", "#F48FB1", "M82 115 L118 115 Q185 170 182 280 Q100 298 18 280 Q15 170 82 115 Z"),
        ("A-line gown", "#9575CD", "M82 115 L118 115 L158 282 Q100 294 42 282 Z"),
        ("Mermaid gown", "#64B5F6", "M82 115 L118 115 Q132 150 114 215 Q125 260 165 284 Q100 296 35 284 Q75 260 86 215 Q68 150 82 115 Z"),
    ]
    for col, (name, colour, skirt) in zip(st.columns(3), gowns):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300">'
               f'<path d="{bodice}" fill="{colour}"/><path d="{skirt}" fill="{colour}" opacity="0.85"/>'
               f'<path d="M82 115 L118 115" stroke="#FFFFFF" stroke-width="6"/></svg>')
        col.image(svg, caption=name)

with contact:
    name = st.text_input("Your name")
    service = st.selectbox("Service", ["Ball gown", "A-line gown", "Mermaid gown"])
    day = st.date_input("Preferred date")
    if st.button("Prepare booking message"):
        if name.strip():
            st.write("Copy this and send it to us on WhatsApp:")
            st.code(f"Hi, I am {name}. I want to book {service} on {day:%d-%m-%Y}.", language=None)
        else:
            st.warning("Please type your name first.")
    st.write("Phone: add your number here")
