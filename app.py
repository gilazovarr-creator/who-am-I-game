
import streamlit as st
import random

st.set_page_config(
    page_title="WHO AM I?",
    page_icon="⭐",
    layout="centered"
)

celebrities = {
    "Актеры и шоу": {
        "Леонардо Ди Каприо": [
            "В 1993 году получил первую номинацию на Оскар",
            "Снимался в Титанике",
            "Его часто называют Лео"
        ],
        "Ирина Шейк": [
            "Была лицом Intimissimi",
            "Встречалась с Роналду",
            "Российская супермодель"
        ],
        "Ольга Бузова": [
            "Была ведущей Дом-2",
            "Поет «Мало половин»",
            "Бывшая жена футболиста"
        ],
        "Шаман": [
            "Неравнодушен к озеру Байкал",
            "Любит кожаные штаны",
            "Настоящее имя — Ярослав"
        ]
    },
    "Музыканты": {
        "Майкл Джексон": [
            "Лунная походка",
            "Король поп-музыки",
            "Белый носок и черная шляпа"
        ],
        "Баста": [
            "В Ростове его знают как одного из главных представителей рэпа",
            "Про его молодость снимают фильм",
            "Его песни знают даже те, кто не слушает рэп"
        ],
        "Макан": [
            "Мемная фраза «Брат, брат»",
            "Недавно завершил срочную службу в армии",
            "Популярный российский рэпер"
        ]
    },
    "Спортсмены": {
        "Криштиану Роналду": [
            "Крик «Siu»",
            "Португалец",
            "Играл за Реал Мадрид"
        ],
        "Александр Овечкин": [
            "Хоккеист",
            "Играет за Вашингтон Кэпиталз",
            "Номер 8"
        ],
        "Хабиб Нурмагомедов": [
            "Боец ММА",
            "Отец — Абдулманап",
            "Ушел с рекордом 29-0"
        ]
    },
    "История и Наука": {
        "Александр Пушкин": [
            "Написал «Евгения Онегина»",
            "Жил в 19 веке",
            "Дуэль с Дантесом"
        ],
        "Альберт Эйнштейн": [
            "Теория относительности",
            "Волосы торчком",
            "Язык вместо фото"
        ],
        "Леонардо да Винчи": [
            "Создал рисунок «Витрувианский человек»",
            "Написал картину «Мона Лиза»",
            "Один из самых известных деятелей эпохи Возрождения"
        ]
    },
    "Бизнес и прочее": {
        "Илон Маск": [
            "Основал Tesla и SpaceX",
            "Покупал Twitter",
            "Запускает ракеты"
        ],
        "Волочкова": [
            "Сулейман Керимов, по её словам, снял Большой театр ради знакомства с ней",
            "Фраза про «дорогое просекко со свежей клубникой»",
            "Знаменита своими шпагатами"
        ]
    }
}

# Настройки внешнего вида
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #17132d, #302052);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton button {
    color: black !important;
    border-radius: 12px;
    min-height: 45px;
    font-weight: bold;
}

.stButton button p {
    color: black !important;
}

/* Чёрный текст внутри полей */
.stTextInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    color: black !important;
}

/* Чёрный текст подсказок */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: black !important;
    opacity: 1;
}
/* Окошко с подсказкой */
div[data-testid="stAlert"] {
    background-color: #ffffff !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)
# Заголовок
st.title("⭐ WHO AM I?")
st.subheader("Угадай знаменитость по подсказкам!")
st.write("Проверь, насколько хорошо ты знаешь известных людей.")

# Счет
if "score" not in st.session_state:
    st.session_state.score = 0

if "name" not in st.session_state:
    st.session_state.name = None

if "hints" not in st.session_state:
    st.session_state.hints = []

if "hint_number" not in st.session_state:
    st.session_state.hint_number = 0

if "active" not in st.session_state:
    st.session_state.active = False

if "used" not in st.session_state:
    st.session_state.used = []

st.divider()

st.metric("🏆 ТВОИ БАЛЛЫ", st.session_state.score)

# Выбор категории
selected_category = st.selectbox(
    "Выбери категорию:",
    list(celebrities.keys())
)

# Начало раунда
if st.button("🎮 Начать игру", use_container_width=True):
    available = [
        name for name in celebrities[selected_category]
        if (selected_category, name) not in st.session_state.used
    ]

    if not available:
        st.session_state.used = [
            item for item in st.session_state.used
            if item[0] != selected_category
        ]
        available = list(celebrities[selected_category].keys())

    name = random.choice(available)

    st.session_state.name = name
    st.session_state.hints = celebrities[selected_category][name]
    st.session_state.hint_number = 0
    st.session_state.active = True
    st.session_state.used.append((selected_category, name))
    st.rerun()

# Игровой экран
if st.session_state.active:

    st.divider()
    st.subheader("💡 Подсказки")

    for i in range(st.session_state.hint_number):
        st.info(
            f"Подсказка {i + 1}: {st.session_state.hints[i]}"
        )

    if st.session_state.hint_number < 3:
        if st.button("Следующая подсказка"):
            st.session_state.hint_number += 1
            st.rerun()

    answer = st.text_input(
        "Кто это?",
        key="player_answer"
    )

    if st.button("Проверить ответ", use_container_width=True):

        if answer.strip().casefold() == st.session_state.name.casefold():

            points = max(1, 4 - st.session_state.hint_number)
            st.session_state.score += points
            st.session_state.active = False

            st.success(
                f"🎉 Правильно! Это {st.session_state.name}!"
            )
            st.balloons()
            st.info(f"Ты заработал(а) {points} балл(а)!")

        else:
            st.error("Пока неправильно! Попробуй еще раз.")

    if st.button("⏭ Пропустить"):
        st.session_state.active = False
        st.warning(
            f"Правильный ответ: {st.session_state.name}"
        )
        st.rerun()

st.divider()

if st.button("🔄 Новая игра", use_container_width=True):
    st.session_state.score = 0
    st.session_state.name = None
    st.session_state.hints = []
    st.session_state.hint_number = 0
    st.session_state.active = False
    st.session_state.used = []
    st.rerun()
