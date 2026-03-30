import streamlit as st
import io
import zipfile
import json
from PIL import Image

st.set_page_config(page_title="MC Model & Texture Maker", page_icon="🏗️")

st.title("🏗️ Resource Pack Studio")
st.write("Собери свой пак: закинь текстуру и JSON-модель блока!")

# 1. Настройки пака
pack_name = st.text_input("Название пака:", "MySuperPack")
target_name = st.text_input("ID блока/предмета (например: diamond_sword):", "custom_block")

col1, col2 = st.columns(2)

with col1:
    st.header("🖼️ Текстура")
    up_img = st.file_uploader("Загрузи PNG", type=["png"])
    if up_img:
        st.image(up_img, width=100)

with col2:
    st.header("📐 Модель")
    up_json = st.file_uploader("Загрузи .json модель", type=["json"])
    if up_json:
        st.success("JSON модель считана!")

# Кнопка сборки
if st.button("📦 Собрать и скачать .zip"):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        # 1. Обязательный файл манифеста
        meta = {"pack": {"pack_format": 15, "description": "Created via Python Site"}}
        z.writestr("pack.mcmeta", json.dumps(meta))

        # 2. Сохраняем текстуру (если есть)
        if up_img:
            z.writestr(f"assets/minecraft/textures/block/{target_name}.png", up_img.getvalue())
        
        # 3. Сохраняем модель (если есть)
        if up_json:
            # Читаем загруженный JSON, чтобы убедиться, что он валидный
            try:
                model_data = json.load(up_json)
                z.writestr(f"assets/minecraft/models/block/{target_name}.json", json.dumps(model_data, indent=4))
            except:
                st.error("Ошибка в формате JSON файла!")

    st.success("Пак готов к загрузке!")
    st.download_button(
        label="💾 Скачать готовый ресурс-пак",
        data=buf.getvalue(),
        file_name=f"{pack_name}.zip",
        mime="application/zip"
    )

st.info("💡 Текстура попадёт в `textures/block`, а модель в `models/block`. Не забудь указать правильные пути внутри JSON!")
