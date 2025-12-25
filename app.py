import streamlit as st
import pandas as pd

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="Список активити провайдера",
    layout="wide"
)

# ================== SIDEBAR ==================
with st.sidebar:
    st.markdown("### Провайдер")
    st.caption("International Free Zone Authority")

    st.markdown("---")
    menu = st.radio(
        "Навигация",
        [
            "Общие данные",
            "Контактные данные",
            "Описание и преимущества",
            "Инфраструктура",
            "Требования и возможности",
            "Формы собственности",
            "Виды деятельности",
            "Прайс-лист услуг",
            "Акции и спецпредложения",
            "Сотрудничество",
            "Рейтинги и отзывы",
            "Медиа",
        ],
        index=6
    )

    st.markdown("---")
    st.checkbox("Активен", value=True)

# ================== HEADER ==================
st.markdown(
    """
    <h2 style="margin-bottom: 0;">
        Список активити провайдера
    </h2>
    """,
    unsafe_allow_html=True
)

# ================== TOP ACTION BAR ==================
col1, col2, col3, col4, col5 = st.columns([1, 1, 4, 2, 1])

with col1:
    st.button("Импорт")

with col2:
    st.button("Экспорт")

with col4:
    st.button(
        "Актуализировать",
        type="primary",
        use_container_width=True
    )

with col5:
    st.button("+ Добавить")

st.markdown("---")

# ================== TABLE AREA ==================
columns = [
    "Универсальное наименование",
    "Официальное наименование",
    "Группа",
    "Класс",
    "Код",
    "Продукты",
    "NOC",
]

df = pd.DataFrame(columns=columns)

st.dataframe(
    df,
    use_container_width=True,
    height=420
)

# ================== FOOTER ACTIONS ==================
st.markdown("---")
f1, f2, f3, f4 = st.columns([6, 1, 1, 2])

with f2:
    st.button("Отмена")

with f3:
    st.button("Сохранить")

with f4:
    st.button(
        "Сохранить и закрыть",
        type="primary",
        use_container_width=True
    )
