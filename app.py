import streamlit as st

st.set_page_config(page_title="We Need to Talk 😤", page_icon="😒")

# Enhanced CSS with classy romantic screen
st.markdown("""
<style>
/* Cute buttons with more personality */
.stButton > button {
    background-color: #ffb6c1; color: black; border-radius: 25px;
    padding: 12px 24px; font-size: 18px; border: none;
    transition: all 0.3s ease; margin-bottom: 12px;
    font-weight: bold; cursor: pointer;
}
.stButton > button:hover {
    background-color: #ff8fab; transform: scale(1.08);
    box-shadow: 0px 0px 15px #ff8fab;
}

/* Angry screen styling */
.angry-container {
    background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
    border-radius: 20px; padding: 30px; text-align: center;
    box-shadow: 0 10px 30px rgba(255, 107, 157, 0.3);
    margin: 20px 0; animation: shake 0.5s ease-in-out;
}
@keyframes shake {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-10px); }
    75% { transform: translateX(10px); }
}
.angry-title {
    font-size: 48px; font-family: 'Comic Sans MS', cursive;
    color: #d63447; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    margin-bottom: 15px; animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}
.angry-subtitle {
    font-size: 22px; color: #444; font-family: 'Georgia', serif;
    margin-top: 15px; font-style: italic;
}

/* Interactive image container */
.image-container {
    position: relative; display: inline-block; margin: 20px 0;
    animation: bounce 2s infinite;
}
@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-20px); }
}

/* Reasons screen styling */
.reasons-header {
    background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
    border-radius: 15px; padding: 25px; text-align: center;
    margin-bottom: 30px; box-shadow: 0 8px 20px rgba(253, 203, 110, 0.4);
}
.reasons-title {
    font-size: 42px; font-family: 'Comic Sans MS', cursive;
    color: #e17055; margin: 0;
}
.reasons-subtitle {
    font-size: 18px; color: #636e72; margin-top: 10px;
    font-family: 'Georgia', serif;
}

/* Enhanced sticky notes */
.sticky-note {
    background: #fff8dc; border: 2px dashed #e6b800; padding: 20px;
    width: 100%; max-width: 500px; font-family: 'Comic Sans MS', cursive;
    font-size: 18px; color: black; box-shadow: 5px 5px 0px #f4d03f;
    margin: 15px auto 25px auto; border-radius: 5px;
    transform: rotate(-1deg); transition: all 0.3s ease;
    animation: slideIn 0.5s ease-out;
}
@keyframes slideIn {
    from { opacity: 0; transform: translateX(-50px) rotate(-1deg); }
    to { opacity: 1; transform: translateX(0) rotate(-1deg); }
}
.sticky-note:hover {
    transform: rotate(0deg) scale(1.02);
    box-shadow: 8px 8px 0px #f4d03f;
}

/* Warning box for dramatic effect */
.warning-box {
    background: #ffe5e5; border: 3px solid #ff6b6b;
    border-radius: 15px; padding: 20px; margin: 25px 0;
    animation: warningPulse 2s infinite;
}
@keyframes warningPulse {
    0%, 100% { border-color: #ff6b6b; }
    50% { border-color: #ee5a6f; }
}
.warning-text {
    font-size: 20px; color: #c0392b; font-weight: bold;
    text-align: center; font-family: 'Arial', sans-serif;
}

/* CLASSY ROMANTIC SCREEN */
.romantic-wrapper {
    position: relative;
    min-height: 90vh;
    background: linear-gradient(to bottom, #0f0c29, #302b63, #24243e);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    border-radius: 20px;
    padding: 60px 20px;
}

/* Elegant particles */
.particle {
    position: absolute;
    background: white;
    border-radius: 50%;
    opacity: 0;
    animation: particleFloat 15s infinite ease-in-out;
}
.particle:nth-child(1) { width: 3px; height: 3px; left: 10%; animation-delay: 0s; }
.particle:nth-child(2) { width: 2px; height: 2px; left: 20%; animation-delay: 2s; }
.particle:nth-child(3) { width: 4px; height: 4px; left: 30%; animation-delay: 4s; }
.particle:nth-child(4) { width: 3px; height: 3px; left: 40%; animation-delay: 1s; }
.particle:nth-child(5) { width: 2px; height: 2px; left: 50%; animation-delay: 3s; }
.particle:nth-child(6) { width: 3px; height: 3px; left: 60%; animation-delay: 5s; }
.particle:nth-child(7) { width: 4px; height: 4px; left: 70%; animation-delay: 2.5s; }
.particle:nth-child(8) { width: 2px; height: 2px; left: 80%; animation-delay: 4.5s; }
.particle:nth-child(9) { width: 3px; height: 3px; left: 90%; animation-delay: 1.5s; }
.particle:nth-child(10) { width: 2px; height: 2px; left: 15%; animation-delay: 3.5s; }
.particle:nth-child(11) { width: 3px; height: 3px; left: 25%; animation-delay: 5.5s; }
.particle:nth-child(12) { width: 4px; height: 4px; left: 35%; animation-delay: 0.5s; }
.particle:nth-child(13) { width: 2px; height: 2px; left: 45%; animation-delay: 2.8s; }
.particle:nth-child(14) { width: 3px; height: 3px; left: 55%; animation-delay: 4.2s; }
.particle:nth-child(15) { width: 2px; height: 2px; left: 65%; animation-delay: 1.2s; }

@keyframes particleFloat {
    0% { 
        transform: translateY(100vh) scale(0);
        opacity: 0;
    }
    10% {
        opacity: 0.8;
    }
    90% {
        opacity: 0.8;
    }
    100% { 
        transform: translateY(-100vh) scale(1);
        opacity: 0;
    }
}

/* Elegant rose petals */
.petal {
    position: absolute;
    width: 15px;
    height: 15px;
    background: linear-gradient(135deg, #ff6b9d 0%, #c44569 100%);
    border-radius: 50% 0 50% 50%;
    opacity: 0;
    animation: petalFall 12s infinite ease-in-out;
}
.petal:nth-child(16) { left: 5%; animation-delay: 0s; }
.petal:nth-child(17) { left: 15%; animation-delay: 2s; }
.petal:nth-child(18) { left: 25%; animation-delay: 4s; }
.petal:nth-child(19) { left: 35%; animation-delay: 1s; }
.petal:nth-child(20) { left: 45%; animation-delay: 3s; }
.petal:nth-child(21) { left: 55%; animation-delay: 5s; }
.petal:nth-child(22) { left: 65%; animation-delay: 1.5s; }
.petal:nth-child(23) { left: 75%; animation-delay: 3.5s; }
.petal:nth-child(24) { left: 85%; animation-delay: 2.5s; }
.petal:nth-child(25) { left: 95%; animation-delay: 4.5s; }

@keyframes petalFall {
    0% {
        transform: translateY(-100px) rotate(0deg);
        opacity: 0;
    }
    10% {
        opacity: 0.9;
    }
    90% {
        opacity: 0.9;
    }
    100% {
        transform: translateY(100vh) rotate(360deg);
        opacity: 0;
    }
}

/* Main content container */
.love-content {
    position: relative;
    z-index: 10;
    text-align: center;
    max-width: 800px;
}

/* Elegant main text */
.elegant-love-text {
    font-size: 90px;
    font-family: 'Playfair Display', 'Georgia', serif;
    font-weight: 400;
    background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 50%, #ff9a9e 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 30px;
    letter-spacing: 3px;
    animation: elegantFadeIn 2s ease-out forwards;
    opacity: 0;
    text-shadow: 0 0 40px rgba(255, 182, 193, 0.3);
}

@keyframes elegantFadeIn {
    0% {
        opacity: 0;
        transform: translateY(30px);
        filter: blur(10px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
        filter: blur(0);
    }
}

/* Elegant subtitle */
.elegant-subtitle {
    font-size: 26px;
    font-family: 'Cormorant Garamond', 'Georgia', serif;
    font-style: italic;
    color: #ffd6e8;
    margin-bottom: 50px;
    letter-spacing: 2px;
    animation: elegantFadeIn 2s ease-out 0.5s forwards;
    opacity: 0;
}

/* Divider line */
.divider {
    width: 150px;
    height: 1px;
    background: linear-gradient(to right, transparent, #ff9a9e, transparent);
    margin: 40px auto;
    animation: elegantFadeIn 2s ease-out 1s forwards;
    opacity: 0;
}

/* Glass morphism message box */
.elegant-message-box {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 30px;
    padding: 50px 40px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                inset 0 1px 0 rgba(255, 255, 255, 0.1);
    animation: elegantFadeIn 2s ease-out 1.5s forwards;
    opacity: 0;
    position: relative;
    overflow: hidden;
}

.elegant-message-box::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(45deg, transparent, rgba(255, 255, 255, 0.03), transparent);
    animation: shimmer 8s infinite;
}

@keyframes shimmer {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Message text */
.elegant-message-text {
    font-size: 20px;
    font-family: 'Cormorant Garamond', 'Georgia', serif;
    color: #ffffff;
    line-height: 2;
    position: relative;
    z-index: 1;
}

.elegant-message-text p {
    margin: 20px 0;
    opacity: 0;
    animation: textReveal 1s ease-out forwards;
}

.elegant-message-text p:nth-child(1) { animation-delay: 2s; }
.elegant-message-text p:nth-child(2) { animation-delay: 2.3s; }
.elegant-message-text p:nth-child(3) { animation-delay: 2.6s; }

@keyframes textReveal {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Decorative elements */
.corner-decoration {
    position: absolute;
    width: 60px;
    height: 60px;
    border: 2px solid rgba(255, 154, 158, 0.3);
}

.corner-decoration.top-left {
    top: 20px;
    left: 20px;
    border-right: none;
    border-bottom: none;
    border-radius: 10px 0 0 0;
}

.corner-decoration.bottom-right {
    bottom: 20px;
    right: 20px;
    border-left: none;
    border-top: none;
    border-radius: 0 0 10px 0;
}

/* Button styling for romantic page */
.elegant-button {
    display: inline-block;
    margin-top: 40px;
    padding: 15px 40px;
    background: rgba(255, 255, 255, 0.1);
    border: 2px solid rgba(255, 154, 158, 0.5);
    border-radius: 50px;
    color: #ffd6e8;
    font-size: 18px;
    font-family: 'Cormorant Garamond', 'Georgia', serif;
    text-decoration: none;
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
    cursor: pointer;
}

.elegant-button:hover {
    background: rgba(255, 154, 158, 0.2);
    border-color: rgba(255, 154, 158, 0.8);
    transform: translateY(-2px);
    box-shadow: 0 10px 20px rgba(255, 154, 158, 0.3);
}
</style>
""", unsafe_allow_html=True)

# Session State
if "page" not in st.session_state:
    st.session_state.page = 1
if "active_reason" not in st.session_state:
    st.session_state.active_reason = 0

# PAGE 1 - ANGRY INTRO
if st.session_state.page == 1:
    st.markdown("""
    <div class="angry-container">
        <div class="angry-title">We Need to Talk! 😤</div>
        <div class="angry-subtitle">I'm not mad... I'm just disappointed 🙄</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="image-container">', unsafe_allow_html=True)
        st.image("angry.jpg", width=300)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-box">
        <div class="warning-text">⚠️ You better be ready for this ⚠️</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💢 Show Me What I Did ☹️ 💢", use_container_width=True):
            st.session_state.page = 2
            st.session_state.active_reason = 0
            st.rerun()

# PAGE 2 - REASONS
elif st.session_state.page == 2:
    st.markdown("""
    <div class="reasons-header">
        <div class="reasons-title">Here's Why I'm Mad 😒</div>
        <div class="reasons-subtitle">Click each reason to see what you did wrong...</div>
    </div>
    """, unsafe_allow_html=True)
    
    reasons = {
        1: "I understand when you're busy, but when I'm busy, you don't give me the same space and you start creating drama 😑",
        2: "You only do stuff which i had told u like, i told u i like long paragraphs so now on any occasion (happy, sad, angry) u just write paragraphs no extra effort :(",
        3: "Look i didn't wanted to complaint for efforts at this point of relationship but you are not understanding me what i am saying ☹️ i just want u to present yourself. what u are, what your love is, how u express it. its is not only my relationship it is OURS. so things should be like that half MINE half YOURS",
        4: "You have became very sensitive and had started throwing tantrums for no reason 😭"
    }
    
    reason_emojis = {1: "😤", 2: "🙄", 3: "😒", 4: "😠"}
    
    for i in range(1, 5):
        col1, col2 = st.columns([3, 1])
        with col1:
            if st.button(f"{reason_emojis[i]} Reason {i}: Click to reveal", key=f"reason_btn_{i}", use_container_width=True):
                st.session_state.active_reason = i
                st.rerun()
        
        if st.session_state.active_reason == i:
            st.markdown(f"""
            <div class="sticky-note">
                📝 <b>Reason #{i}</b><br><br>
                {reasons[i]}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Go Back", use_container_width=True):
            st.session_state.page = 1
            st.session_state.active_reason = 0
            st.rerun()
    
    with col2:
        if st.button("💕 But wait... there's more 💕", use_container_width=True):
            st.session_state.page = 3
            st.rerun()

# PAGE 3 - CLASSY ROMANTIC SCREEN
elif st.session_state.page == 3:
    # Generate particles and petals
    particles = "".join([f'<div class="particle"></div>' for _ in range(15)])
    petals = "".join([f'<div class="petal"></div>' for _ in range(10)])
    
    romantic_html = f"""
<div class="romantic-wrapper">
    {particles}
    {petals}
    <div class="love-content">
        <div class="elegant-love-text">I Love You</div>
        <div class="elegant-subtitle">eternally, unconditionally, infinitely</div>
        <div class="divider"></div>
        <div class="elegant-message-box">
            <div class="corner-decoration top-left"></div>
            <div class="corner-decoration bottom-right"></div>
            <div class="elegant-message-text">
                <p>Every moment with you is a blessing.</p>
                <p>You make my world brighter, my heart fuller, and my life complete.</p>
                <p>Even when you drive me crazy, I wouldn't have it any other way.</p>
            </div>
        </div>
    </div>
</div>
"""
    
    st.markdown(romantic_html, unsafe_allow_html=True)
    
    st.write("")
    st.write("")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("💖 Forever & Always 💖"):
            st.session_state.page = 2
            st.rerun()