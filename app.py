
import streamlit as st

st.set_page_config(page_title="AI Prompt Builder", layout="wide")

st.title("🎨 AI Prompt Builder")
st.write("設定を選んで、AI画像生成用のプロンプトを作成しましょう。")

# --- 設定項目 ---
col1, col2 = st.columns(2)

with col1:
    subject = st.text_input("被写体 (Subject)", placeholder="例: A cute girl with a cat")
    style = st.selectbox("スタイル (Style)", ["None", "Anime", "Realistic", "Oil Painting", "Cyberpunk"])
    lighting = st.selectbox("光の当たり方 (Lighting)", ["Natural", "Cinematic", "Soft", "Neon"])

with col2:
    camera = st.selectbox("アングル (Angle)", ["Front view", "Side view", "Back view", "Close up"])
    background = st.text_input("背景 (Background)", placeholder="例: Summer sea, sunset")
    quality = st.multiselect("品質タグ", ["High quality", "Masterpiece", "Detailed", "8k"], default=["High quality"])

# --- プロンプト生成 ---
prompt_parts = [subject, style, lighting, camera, background] + quality
final_prompt = ", ".join([p for p in prompt_parts if p and p != "None"])

st.subheader("生成されたプロンプト")
st.code(final_prompt, language="text")

if st.button("プロンプトをコピー"):
    st.write("プロンプトをコピーしました！(手動でコピーしてください)")
