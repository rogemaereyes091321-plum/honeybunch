from html import escape
from pathlib import Path

import streamlit as st


PROFILE_NAME = "Rogemae Reyes"
PROFILE_TAGLINE = "A little intro about who you are"
PROFILE_BIO = (
    "Welcome to my little corner of the internet. I enjoy learning new things, "
    "meeting kind people, and finding inspiration in everyday moments."
)
INTERESTS = ["Creativity", "Music", "Good conversations", "New adventures"]
SOCIAL_LINKS = {
    "Instagram": "",
    "LinkedIn": "",
    "GitHub": "",
}
PROFILE_PHOTO = Path(__file__).parent / ".venv" / "profile.jig" / "my profile.jpg"


st.set_page_config(page_title=f"{PROFILE_NAME} | My Profile", page_icon="🌷", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 82% 12%, rgba(245, 204, 211, 0.42), transparent 34%),
            linear-gradient(145deg, #fff9f5 0%, #f8f2f7 55%, #f1f5f2 100%);
        color: #342d37;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stToolbar"], footer { visibility: hidden; }
    .block-container { max-width: 1040px; padding-top: 3rem; padding-bottom: 2rem; }
    .eyebrow {
        color: #a26d7d;
        font-size: 0.78rem;
        font-weight: 750;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }
    .profile-title {
        margin: 0.65rem 0 0.35rem;
        color: #342d37;
        font-size: clamp(2.7rem, 7vw, 5rem);
        font-weight: 800;
        letter-spacing: -0.065em;
        line-height: 1;
    }
    .profile-tagline {
        margin: 0 0 1.6rem;
        color: #936477;
        font-size: 1.16rem;
        font-weight: 600;
    }
    .profile-copy {
        max-width: 620px;
        color: #6d6470;
        font-size: 1.03rem;
        line-height: 1.8;
    }
    .section-title {
        margin: 1.75rem 0 0.8rem;
        color: #413743;
        font-size: 1rem;
        font-weight: 750;
    }
    .interest {
        display: inline-block;
        padding: 0.5rem 0.85rem;
        margin: 0 0.4rem 0.45rem 0;
        border: 1px solid rgba(126, 87, 108, 0.12);
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.72);
        color: #79586b;
        font-size: 0.84rem;
        font-weight: 600;
    }
    .contact-note {
        margin-top: 1.7rem;
        color: #8a7e89;
        font-size: 0.88rem;
    }
    .quiz-heading {
        margin: 0.4rem 0 0.35rem;
        color: #342d37;
        font-size: 1.8rem;
        font-weight: 780;
        letter-spacing: -0.035em;
    }
    .quiz-subheading {
        margin-bottom: 1.2rem;
        color: #756b77;
    }
    .stForm {
        padding: 1.35rem;
        border: 1px solid rgba(126, 87, 108, 0.14);
        border-radius: 22px;
        background: rgba(255, 255, 255, 0.72);
        box-shadow: 0 14px 40px rgba(67, 47, 66, 0.07);
    }
    .stFormSubmitButton > button {
        min-height: 3rem;
        border: 0;
        border-radius: 13px;
        background: #a26d7d;
        color: white;
        font-weight: 700;
    }
    .stFormSubmitButton > button:hover {
        border: 0;
        background: #87586a;
        color: white;
    }
    .quiz-result {
        padding: 1.4rem;
        margin-top: 1.2rem;
        border: 1px solid rgba(126, 87, 108, 0.14);
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.86);
        box-shadow: 0 12px 35px rgba(67, 47, 66, 0.08);
    }
    .quiz-result h3 { margin: 0.3rem 0 0.65rem; color: #493743; }
    .quiz-result p { margin: 0.55rem 0; color: #6d6470; line-height: 1.65; }
    .quiz-label {
        color: #a26d7d !important;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }
    [data-testid="stImage"] img {
        width: 100%;
        max-height: 570px;
        border: 8px solid rgba(255, 255, 255, 0.88);
        border-radius: 180px 180px 34px 34px;
        box-shadow: 0 24px 65px rgba(67, 47, 66, 0.16);
        object-fit: cover;
        object-position: center 38%;
    }
    @media (max-width: 700px) {
        .block-container { padding: 1.5rem 1.1rem 2rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

photo_column, intro_column = st.columns([0.82, 1.18], gap="large", vertical_alignment="center")

with photo_column:
    if PROFILE_PHOTO.is_file():
        st.image(str(PROFILE_PHOTO), caption=None, width="stretch")
    else:
        st.error(f"Profile photo not found: {PROFILE_PHOTO}")

with intro_column:
    st.markdown(
        f"""
        <div class="eyebrow">A little about me&nbsp; ✿</div>
        <h1 class="profile-title">Hello, I’m {escape(PROFILE_NAME)}.</h1>
        <p class="profile-tagline">{escape(PROFILE_TAGLINE)}</p>
        <p class="profile-copy">{escape(PROFILE_BIO)}</p>
        <div class="section-title">A few things I love</div>
        """,
        unsafe_allow_html=True,
    )
    interests_html = "".join(
        f'<span class="interest">{escape(interest)}</span>' for interest in INTERESTS
    )
    st.markdown(interests_html, unsafe_allow_html=True)

    links = [
        (label, url.strip())
        for label, url in SOCIAL_LINKS.items()
        if url.strip()
    ]
    if links:
        st.markdown('<div class="contact-note">Find me on</div>', unsafe_allow_html=True)
        link_columns = st.columns(len(links))
        for column, (label, url) in zip(link_columns, links):
            with column:
                st.link_button(label, url)
    else:
        st.markdown(
            '<div class="contact-note">Add your social links in the SOCIAL_LINKS section of app.py.</div>',
            unsafe_allow_html=True,
        )

st.divider()
st.markdown('<div class="quiz-heading">Let’s find your vibe ✨</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="quiz-subheading">Pick what feels like you—there are no wrong answers!</div>',
    unsafe_allow_html=True,
)

with st.form("profile_vibe_quiz"):
    quiz_name = st.text_input("What should we call you? · Totally optional")
    first_column, second_column = st.columns(2)
    with first_column:
        favorite_color = st.selectbox(
            "Pick a color that makes you happy",
            ["Sage green", "Coral", "Lavender", "Ocean blue", "Sunshine yellow", "Berry red"],
        )
        favorite_food = st.selectbox(
            "Choose your comfort-food champion",
            ["Tacos", "Pasta", "Sushi", "Pizza", "Curry", "Breakfast food"],
        )
        favorite_hobby = st.selectbox(
            "What do you love doing in your free time?",
            ["Reading", "Cooking", "Drawing", "Playing games", "Gardening", "Going on adventures"],
        )
        perfect_weekend = st.selectbox(
            "Pick your perfect weekend",
            ["Cozy day at home", "Out in nature", "Friends and laughs", "Somewhere new"],
        )
        favorite_music = st.selectbox(
            "What’s your soundtrack?",
            ["Upbeat pop", "Chill indie", "Throwback hits", "Focus music", "Peace and quiet"],
        )
    with second_column:
        favorite_movie = st.selectbox(
            "What kind of movie do you reach for?",
            ["Comedy", "Adventure", "Fantasy", "Mystery", "Animation", "Romance", "Science fiction"],
        )
        favorite_animal = st.selectbox(
            "Which animal would you love to hang out with?",
            ["Cats", "Dogs", "Red pandas", "Dolphins", "Owls", "Capybaras"],
        )
        dream_getaway = st.selectbox(
            "Pick a dream getaway",
            ["A sunny beach", "A mountain cabin", "A lively city", "A quiet countryside", "Somewhere out of this world"],
        )
        dream_superpower = st.selectbox(
            "Choose a superpower",
            ["Flying", "Teleporting anywhere", "Talking to animals", "Pausing time", "Speaking every language"],
        )
        favorite_snacks = st.multiselect(
            "Pick your top-tier snacks · Choose as many as you like",
            ["Chocolate", "Fresh fruit", "Chips and dip", "Cookies", "Popcorn", "Something cheesy"],
        )

    submitted = st.form_submit_button("Show me my vibe ✨", width="stretch")

if submitted:
    vibe_titles = {
        "Sage green": "The Gentle Grounder",
        "Coral": "The Warm Spark",
        "Lavender": "The Dreamy Creative",
        "Ocean blue": "The Calm Explorer",
        "Sunshine yellow": "The Sunshine Magnet",
        "Berry red": "The Bold Heart",
    }
    weekend_descriptions = {
        "Cozy day at home": "You know how to make the little moments feel special.",
        "Out in nature": "A breath of fresh air and a bit of wonder are your kind of reset.",
        "Friends and laughs": "You bring the best energy when your favorite people are around.",
        "Somewhere new": "Curiosity is your compass, and the next little adventure is calling.",
    }
    display_name = escape(quiz_name.strip()) if quiz_name.strip() else "friend"
    snack_chips = "".join(
        f'<span class="interest">{escape(snack)}</span>' for snack in favorite_snacks
    ) or '<span class="interest">Open to tasty suggestions</span>'
    quiz_result = f"""
    <div class="quiz-result">
        <div class="quiz-label">Your just-for-fun result</div>
        <h3>{vibe_titles[favorite_color]} ✨</h3>
        <p>Hey, {display_name}! {weekend_descriptions[perfect_weekend]}</p>
        <p>Your ideal day might include <strong>{escape(favorite_hobby.lower())}</strong>,
        a soundtrack of <strong>{escape(favorite_music.lower())}</strong>, and a trip to
        <strong>{escape(dream_getaway.lower())}</strong>.</p>
        <p>Your picks: comfort food <strong>{escape(favorite_food)}</strong>, a
        <strong>{escape(favorite_movie.lower())}</strong> movie, animal pal
        <strong>{escape(favorite_animal.lower())}</strong>, and the power of
        <strong>{escape(dream_superpower.lower())}</strong>.</p>
        <p>Your snack shortlist:</p>
        {snack_chips}
    </div>
    """
    st.markdown(quiz_result, unsafe_allow_html=True)
    st.balloons()
