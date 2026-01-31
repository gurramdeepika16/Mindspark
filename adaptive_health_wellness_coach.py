import streamlit as st
from groq import Groq
from PIL import Image
import numpy as np
import cv2
import os
import random
from datetime import datetime

# ------------------- PAGE CONFIG -------------------
st.set_page_config(
    page_title="Adaptive Health & Wellness Coach",
    page_icon="💎",
    layout="wide"
)

# ------------------- EASTER EGG 🎉 -------------------
def secret_knock():
    """Hidden easter egg - find the secret gem!"""
    if 'easter_egg_found' not in st.session_state:
        st.session_state.easter_egg_found = False
    
    if st.button("💎", key="secret_gem", help="Hmm, what's this? 🤔"):
        st.session_state.easter_egg_found = True
    
    if st.session_state.easter_egg_found:
        st.balloons()
        wisdom = [
            "👗 Pro tip: Confidence is the best outfit. But matching socks are a close second! 🧦",
            "🎨 Fun fact: Pink was once considered a 'boy color'! Times change, vibes don't. ✨",
            "👟 Fashion emergency protocol: When in doubt, add more pink gradients. Trust the process. 💕",
            "🌟 You found the secret! You're now officially part of the Pink Gradient Gang™ 💎"
        ]
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #ff6b9d, #ffa5d8); padding: 20px; border-radius: 15px; 
                    border: 3px dashed white; text-align: center; color: white; font-size: 18px; margin: 20px 0;
                    box-shadow: 0 10px 30px rgba(255, 107, 157, 0.5);'>
            <h2>🎉 SECRET UNLOCKED! 🎉</h2>
            <p>{random.choice(wisdom)}</p>
            <p style='font-size: 14px; margin-top: 15px;'>Easter egg found at {datetime.now().strftime("%I:%M %p")} 💎</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Hide this magic ✨"):
            st.session_state.easter_egg_found = False
            st.rerun()

# ------------------- CUSTOM CSS -------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 100%);
    background-size: 400% 400%;
    animation: gradientShift 15s ease infinite;
    font-family: 'Segoe UI', sans-serif;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.big-title {
    font-size: 46px;
    font-weight: 900;
    background: linear-gradient(90deg, #ffffff, #ffd89b, #ff9a9e, #fad0c4, #ffffff);
    background-size: 200% 200%;
    animation: titleShift 8s ease infinite;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: 10px;
    filter: drop-shadow(2px 2px 4px rgba(0,0,0,0.2));
}

@keyframes titleShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.sub-title {
    font-size: 18px;
    color: white;
    text-align: center;
    opacity: 0.95;
    margin-bottom: 30px;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
}

.card {
    background: rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-radius: 22px;
    padding: 25px;
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.4);
    margin-bottom: 25px;
    color: #1a1a1a;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 25px 45px rgba(0, 0, 0, 0.35);
}

.stButton > button {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    border-radius: 30px;
    padding: 14px 26px;
    font-size: 16px;
    font-weight: 600;
    border: none;
    box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 15px 35px rgba(102, 126, 234, 0.6);
    background: linear-gradient(135deg, #764ba2, #667eea);
}

.ai-text {
    font-size: 17px;
    line-height: 1.7;
    color: #1a1a1a;
}

input, textarea, .stSelectbox, .stMultiSelect {
    border-radius: 14px !important;
    padding: 12px !important;
    border: none !important;
    background: rgba(255, 255, 255, 0.9) !important;
    color: #1a1a1a !important;
}

hr {
    border: none;
    height: 1px;
    background: linear-gradient(to right, transparent, rgba(0,0,0,0.3), transparent);
}

.feature-badge {
    display: inline-block;
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin: 5px;
}
</style>
""", unsafe_allow_html=True)

# ------------------- GROQ CLIENT -------------------
client = Groq(api_key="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")

# ------------------- ENHANCED IMAGE ANALYSIS -------------------
def analyze_image_advanced(image):
    """Advanced image analysis including color tone, brightness, and dominant colors"""
    img = np.array(image)
    
    # Convert to different color spaces
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    
    # Brightness analysis
    brightness = np.mean(gray)
    
    # Color analysis
    avg_hue = np.mean(hsv[:,:,0])
    avg_saturation = np.mean(hsv[:,:,1])
    
    # Determine dominant color family
    if avg_saturation < 50:
        color_family = "Neutral/Grayscale"
    elif avg_hue < 15 or avg_hue > 165:
        color_family = "Red/Pink tones"
    elif avg_hue < 45:
        color_family = "Orange/Yellow tones"
    elif avg_hue < 80:
        color_family = "Green tones"
    elif avg_hue < 130:
        color_family = "Blue/Cyan tones"
    else:
        color_family = "Purple/Magenta tones"
    
    feedback = f"""
    **Image Analysis Results:**
    - **Brightness Level:** {'Dark' if brightness < 100 else 'Medium' if brightness < 180 else 'Light'}
    - **Dominant Colors:** {color_family}
    - **Saturation:** {'Low (Muted)' if avg_saturation < 80 else 'Medium' if avg_saturation < 150 else 'High (Vibrant)'}
    """
    
    return feedback

# ------------------- SKIN TONE MATCHER -------------------
def get_skin_tone_recommendations(skin_tone, climate):
    """Provides color recommendations based on skin tone"""
    recommendations = {
        "Fair/Light": {
            "Best Colors": ["Pastels", "Jewel tones", "Navy", "Burgundy", "Emerald"],
            "Avoid": ["Neon colors", "Very pale yellows"],
            "Hot Climate": "Light pastels, white, light blue",
            "Cold Climate": "Deep jewel tones, burgundy, forest green",
            "Moderate": "Soft pinks, lavender, mint green"
        },
        "Medium/Olive": {
            "Best Colors": ["Earth tones", "Warm reds", "Orange", "Golden yellow", "Teal"],
            "Avoid": ["Neon green", "Overly cool grays"],
            "Hot Climate": "Warm terracotta, sandy beige, coral",
            "Cold Climate": "Rich browns, burnt orange, deep teal",
            "Moderate": "Olive green, mustard, warm neutrals"
        },
        "Tan/Brown": {
            "Best Colors": ["Bold colors", "Bright white", "Cobalt blue", "Hot pink", "Gold"],
            "Avoid": ["Muddy browns", "Dull grays"],
            "Hot Climate": "Crisp white, bright coral, turquoise",
            "Cold Climate": "Deep purple, emerald, ruby red",
            "Moderate": "Vibrant blues, fuchsia, gold accents"
        },
        "Deep/Dark": {
            "Best Colors": ["All bright colors", "Metallics", "Pure white", "Electric blue", "Fuchsia"],
            "Avoid": ["Dark navy (low contrast)", "Muddy tones"],
            "Hot Climate": "Vibrant whites, bright yellows, electric blue",
            "Cold Climate": "Rich jewel tones, metallics, deep reds",
            "Moderate": "Bold patterns, saturated colors, gold/silver"
        }
    }
    
    return recommendations.get(skin_tone, recommendations["Medium/Olive"])

# ------------------- LLM RESPONSE -------------------
def get_ai_response(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional health, wellness, and fashion stylist AI. Provide personalized, actionable advice."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=800
    )
    return response.choices[0].message.content

# ------------------- HEADER -------------------
st.markdown('<div class="big-title">💎 Adaptive Health & Wellness Coach</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">AI-powered personalized styling with skin tone analysis, climate adaptation & comprehensive wardrobe planning</div>', unsafe_allow_html=True)

# Easter egg trigger
secret_knock()

st.write("")

# ------------------- USER INPUT SECTION -------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 👤 Personal Profile")
    
    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female", "Non-binary", "Prefer not to say"])
        age = st.slider("Age", 15, 70, 25)
        body_type = st.selectbox("Body Type", ["Slim", "Athletic", "Average", "Curvy", "Plus-size"])

    with col2:
        skin_tone = st.selectbox("Skin Tone", [
            "Fair/Light",
            "Medium/Olive", 
            "Tan/Brown",
            "Deep/Dark"
        ])
        hair_color = st.selectbox("Hair Color", [
            "Black", "Brown", "Blonde", "Red", "Gray/Silver", "Dyed/Fashion colors"
        ])
        
    with col3:
        climate = st.selectbox("Current Climate", ["Hot (25°C+)", "Cold (Below 15°C)", "Moderate (15-25°C)", "Rainy/Humid"])
        occasion = st.selectbox("Occasion", [
            "Casual Day Out", 
            "Office/Professional", 
            "Party/Night Out", 
            "Wedding/Formal Event",
            "Workout/Gym",
            "Beach/Vacation",
            "Date Night",
            "Business Meeting"
        ])

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------- STYLE & PREFERENCES -------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🎨 Style Preferences & Goals")
    
    col1, col2 = st.columns(2)
    
    with col1:
        style_pref = st.multiselect(
            "Style Preference (Select all that apply)",
            ["Minimal", "Trendy", "Classic", "Streetwear", "Ethnic/Traditional", 
             "Sporty", "Bohemian", "Preppy", "Edgy/Alternative", "Elegant"]
        )
        
        color_pref = st.multiselect(
            "Preferred Colors",
            ["Black", "White", "Gray", "Navy", "Beige/Tan", "Pastels",
             "Earth tones", "Jewel tones", "Bright colors", "Metallics"]
        )
        
    with col2:
        goal = st.selectbox("Primary Wellness Goal", [
            "Confidence Boost",
            "Weight Management", 
            "Professional Image",
            "Comfort & Ease",
            "Fashion-forward Look",
            "Sustainable/Minimalist Wardrobe"
        ])
        
        budget = st.selectbox("Budget Range", [
            "Budget-friendly",
            "Mid-range",
            "Premium/Luxury",
            "Mix of all"
        ])

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------- WARDROBE DETAILS -------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 👗 Wardrobe Components")
    st.markdown("*Select what you need recommendations for*")
    
    wardrobe_needs = st.multiselect(
        "What are you looking for?",
        ["Top/Shirt", "Bottom (Pants/Skirt)", "Dress", "Outerwear/Jacket", 
         "Footwear", "Accessories", "Complete Outfit", "Undergarments/Basics"]
    )
    
    if "Footwear" in wardrobe_needs:
        footwear_type = st.multiselect(
            "Footwear Type",
            ["Sneakers", "Formal Shoes", "Boots", "Sandals", "Heels", "Flats", "Loafers"]
        )
    else:
        footwear_type = []
    
    if "Accessories" in wardrobe_needs:
        accessory_type = st.multiselect(
            "Accessory Type",
            ["Jewelry", "Bags", "Belts", "Scarves", "Hats", "Sunglasses", "Watches"]
        )
    else:
        accessory_type = []

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------- IMAGE UPLOAD -------------------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📸 Upload Current Outfit (Optional)")
    upload = st.file_uploader("Upload an image for AI analysis", type=["jpg", "png", "jpeg"])
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------- PROCESS IMAGE -------------------
image_feedback = ""
if upload:
    image = Image.open(upload)
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(image, caption="Uploaded Outfit", use_container_width=True)
    with col2:
        with st.spinner("Analyzing your outfit..."):
            image_feedback = analyze_image_advanced(image)
            st.markdown(image_feedback)

# ------------------- GENERATE RECOMMENDATIONS -------------------
if st.button("✨ Generate Personalized Recommendations", use_container_width=True):
    with st.spinner("Creating your personalized styling guide..."):
        
        # Get skin tone recommendations
        skin_recommendations = get_skin_tone_recommendations(skin_tone, climate)
        
        # Build comprehensive prompt
        prompt = f"""
        Create a detailed, personalized fashion and wellness recommendation for:
        
        **Personal Profile:**
        - Gender: {gender}
        - Age: {age}
        - Body Type: {body_type}
        - Skin Tone: {skin_tone}
        - Hair Color: {hair_color}
        
        **Context:**
        - Climate: {climate}
        - Occasion: {occasion}
        - Style Preferences: {', '.join(style_pref) if style_pref else 'No specific preference'}
        - Color Preferences: {', '.join(color_pref) if color_pref else 'Open to suggestions'}
        - Budget: {budget}
        - Wellness Goal: {goal}
        
        **Wardrobe Needs:**
        - Items needed: {', '.join(wardrobe_needs) if wardrobe_needs else 'Complete outfit'}
        {f"- Footwear: {', '.join(footwear_type)}" if footwear_type else ""}
        {f"- Accessories: {', '.join(accessory_type)}" if accessory_type else ""}
        
        **Skin Tone Recommendations:**
        - Best colors for {skin_tone}: {', '.join(skin_recommendations['Best Colors'])}
        - Colors to avoid: {', '.join(skin_recommendations['Avoid'])}
        - Climate-specific: {skin_recommendations.get(climate.split()[0], 'N/A')}
        
        {f"**Image Analysis:** {image_feedback}" if image_feedback else ""}
        
        Please provide:
        1. Specific outfit recommendations with color combinations
        2. Footwear suggestions that complement the outfit
        3. Accessory ideas to complete the look
        4. Styling tips based on body type and occasion
        5. Wellness/confidence tips related to their goal
        6. Budget-conscious alternatives if applicable
        
        Make it personalized, practical, and empowering!
        """
        
        response = get_ai_response(prompt)
        
        # Display results
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Your Personalized Recommendations")
        st.markdown(f'<div class="ai-text">{response}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Additional Tips Card
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 💡 Quick Tips Based on Your Profile")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **Color Palette for {skin_tone}:**
            - ✨ Best: {', '.join(skin_recommendations['Best Colors'][:3])}
            - ⚠️ Avoid: {', '.join(skin_recommendations['Avoid'])}
            """)
        
        with col2:
            climate_key = climate.split()[0]  # Get "Hot", "Cold", or "Moderate"
            st.markdown(f"""
            **{climate} Weather Essentials:**
            - {skin_recommendations.get(climate_key, 'Versatile neutrals and layering pieces')}
            """)
        
        st.markdown('</div>', unsafe_allow_html=True)

# ------------------- FOOTER -------------------
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: rgba(0,0,0,0.6); padding: 20px;'>
    <p>💎 Made with AI magic • Powered by Groq & Llama 3.3</p>
    <p style='font-size: 12px;'>Your style, your rules, your confidence ✨</p>
</div>
""", unsafe_allow_html=True)