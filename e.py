import streamlit as st

# Настройка страницы
st.set_page_config(page_title="LTube - Твой видеохостинг", page_icon="📺", layout="wide")

# Стили для темной темы и кнопок
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    h1 { color: #FF0000; font-family: 'Arial Black', sans-serif; }
    .video-card { border-radius: 10px; background-color: #262730; padding: 10px; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

# Хедер сайта
st.title("🔴 LTube")
st.write("Смотри, делись, создавай!")

# Боковая панель для добавления видео
st.sidebar.header("📥 Добавить видео")
video_title = st.sidebar.text_input("Название видео")
video_url = st.sidebar.text_input("Ссылка на видео (YouTube или файл)")
video_category = st.sidebar.selectbox("Категория", ["Игры", "Обучение", "Мемы", "Технологии"])

if st.sidebar.button("Опубликовать"):
    if video_url:
        st.sidebar.success("Видео добавлено в ленту!")
    else:
        st.sidebar.error("Нужна ссылка!")

# Главная страница - Лента видео
st.subheader(f"🔥 Популярное в категории: {video_category}")

# Создаем сетку из колонок для видео
col1, col2 = st.columns(2)

# Тестовое видео №1
with col1:
    st.markdown('<div class="video-card">', unsafe_allow_html=True)
    st.video("https://www.youtube.com") # Классика
    st.subheader("Как выучить Python за 5 минут")
    st.caption("Просмотров: 1.2 млн • 2 часа назад")
    st.markdown('</div>', unsafe_allow_html=True)

# Тестовое видео №2
with col2:
    st.markdown('<div class="video-card">', unsafe_allow_html=True)
    if video_url:
        st.video(video_url)
        st.subheader(video_title if video_title else "Новое видео")
    else:
        st.video("https://www.youtube.com")
        st.subheader("Тут будет твое видео")
    st.caption("Просмотров: 0 • Только что")
    st.markdown('</div>', unsafe_allow_html=True)

# Футер
st.markdown("---")
st.write("© 2024 LTube Inc. Сделано на Python.")
