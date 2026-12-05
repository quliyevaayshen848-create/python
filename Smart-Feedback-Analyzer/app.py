
import json
import pandas as pd
import streamlit as st

from analyzer import analyze_feedback


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Luna AI | Customer Intelligence",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. LANGUAGES
# =========================================================

LANGUAGES = {
    "Azərbaycan dili": "az",
    "English": "en",
    "Русский": "ru"
}

TEXT = {
    "az": {
        "tagline": "Müştəri zəkası platforması",
        "nav_analysis": "Rəy analizi",
        "nav_dashboard": "İdarə paneli",
        "nav_csv": "CSV analizi",
        "nav_settings": "Ayarlar",
        "nav_about": "Haqqında",
        "nav_contact": "Əlaqə",
        "new_chat": "+ Yeni söhbət",
        "welcome": "Salam! Mən Luna AI 🌙",
        "welcome_desc": "Müştəri rəylərini analiz etməyə hazıram. Rəyini mənə göndər və nəticələri birlikdə araşdıraq.",
        "suggestion1": "Rəyin emosional istiqamətini müəyyən et",
        "suggestion2": "Müştəri şikayətlərini analiz et",
        "suggestion3": "Əsas problemləri aşkarlamağa kömək et",
        "chat_placeholder": "Müştəri rəyini bura yaz...",
        "analysis": "Rəy analizi",
        "sentiment": "Emosional qiymətləndirmə",
        "confidence": "Modelin əminlik göstəricisi",
        "topics": "Aşkarlanan mövzular",
        "sarcasm": "Mümkün sarkazm aşkarlanıb. Sentiment nəticəsi avtomatik dəyişdirilməyib.",
        "no_topics": "Xüsusi mövzu aşkarlanmadı.",
        "assistant_result": "Rəyin analiz nəticəsi hazırdır.",
        "total": "Ümumi rəy sayı",
        "positive": "Müsbət",
        "neutral": "Neytral",
        "negative": "Mənfi",
        "overview": "Ümumi göstəricilər",
        "analytics": "Analitika və nəticələr",
        "sentiment_chart": "Emosional paylanma",
        "topic_chart": "Mövzular üzrə paylanma",
        "results": "Bütün analiz nəticələri",
        "downloads": "Nəticələri ixrac et",
        "download_csv": "CSV yüklə",
        "download_json": "JSON yüklə",
        "empty_dashboard": "Statistikaları görmək üçün əvvəlcə rəy analiz edin və ya CSV faylı yükləyin.",
        "csv_title": "Çoxsaylı rəy analizi",
        "csv_desc": "CSV faylını yükləyərək bir neçə müştəri rəyini eyni anda analiz edin.",
        "upload": "CSV faylını yükləyin",
        "csv_error": "CSV faylında 'feedback' adlı sütun olmalıdır.",
        "csv_success": "CSV analizi uğurla tamamlandı!",
        "csv_empty": "Analiz ediləcək rəy tapılmadı.",
        "csv_results": "CSV analiz nəticələri",
        "settings_title": "Platforma ayarları",
        "settings_desc": "Luna AI interfeysini öz istəyinizə uyğun tənzimləyin.",
        "theme": "Görünüş rejimi",
        "light": "Gündüz rejimi",
        "dark": "Gecə rejimi",
        "language": "İnterfeys dili",
        "about_title": "Luna AI haqqında",
        "about_body": "Luna AI müştəri rəylərini analiz etmək, emosional istiqaməti müəyyənləşdirmək və əsas mövzuları aşkarlamaq üçün hazırlanmış süni intellekt əsaslı Smart Feedback Analyzer layihəsidir.",
        "technology_title": "İstifadə olunan texnologiyalar",
        "model_info": "Sentiment modeli: CardiffNLP XLM-RoBERTa. Mövzular açar sözlər əsasında müəyyən edilir. Sarkazm xəbərdarlığı qayda əsaslı yoxlamadır.",
        "contact_title": "Bizimlə əlaqə",
        "contact_body": "Luna AI layihəsi ilə bağlı sual və təkliflərinizi e-poçt vasitəsilə göndərə bilərsiniz.",
        "email_button": "E-poçt göndər",
        "email": "E-poçt ünvanı",
        "footer": "Luna AI · Süni intellektlə gücləndirilmiş müştəri analizi",
        "error": "Xəta baş verdi",
        "other": "Digər",
        "yes": "Bəli",
        "no": "Xeyr",
        "sarcasm_column": "Sarkazm ehtimalı",
        "count": "Say",
        "success": "Analiz tamamlandı!",
        "empty": "Zəhmət olmasa, rəy daxil edin.",
        "clear_chat": "Yeni söhbətə başlamaq istədiyinizə əminsiniz?",
        "clear_confirm": "Söhbəti təmizlə",
        "cancel": "Ləğv et"
    },

    "en": {
        "tagline": "Customer Intelligence Platform",
        "nav_analysis": "Feedback Analysis",
        "nav_dashboard": "Dashboard",
        "nav_csv": "CSV Analysis",
        "nav_settings": "Settings",
        "nav_about": "About",
        "nav_contact": "Contact",
        "new_chat": "+ New Chat",
        "welcome": "Hello! I'm Luna AI 🌙",
        "welcome_desc": "I'm ready to analyze customer feedback. Send me a review and let's explore the results together.",
        "suggestion1": "Identify feedback sentiment",
        "suggestion2": "Analyze customer complaints",
        "suggestion3": "Find the main problems",
        "chat_placeholder": "Write customer feedback here...",
        "analysis": "Feedback Analysis",
        "sentiment": "Sentiment",
        "confidence": "Model Confidence",
        "topics": "Detected Topics",
        "sarcasm": "Possible sarcasm detected. The sentiment result has not been changed.",
        "no_topics": "No specific topic detected.",
        "assistant_result": "Your feedback analysis is ready.",
        "total": "Total Feedback",
        "positive": "Positive",
        "neutral": "Neutral",
        "negative": "Negative",
        "overview": "Overview",
        "analytics": "Analytics and Results",
        "sentiment_chart": "Sentiment Distribution",
        "topic_chart": "Topic Distribution",
        "results": "All Analysis Results",
        "downloads": "Export Results",
        "download_csv": "Download CSV",
        "download_json": "Download JSON",
        "empty_dashboard": "Analyze feedback or upload a CSV file to view statistics.",
        "csv_title": "Multiple Feedback Analysis",
        "csv_desc": "Upload a CSV file to analyze multiple customer reviews at once.",
        "upload": "Upload CSV file",
        "csv_error": "Your CSV file must contain a 'feedback' column.",
        "csv_success": "CSV analysis completed successfully!",
        "csv_empty": "No feedback found to analyze.",
        "csv_results": "CSV Analysis Results",
        "settings_title": "Platform Settings",
        "settings_desc": "Customize the Luna AI interface.",
        "theme": "Appearance",
        "light": "Light Mode",
        "dark": "Dark Mode",
        "language": "Interface Language",
        "about_title": "About Luna AI",
        "about_body": "Luna AI is an AI-powered Smart Feedback Analyzer designed to analyze customer reviews, identify sentiment, and detect key topics.",
        "technology_title": "Technologies Used",
        "model_info": "Sentiment model: CardiffNLP XLM-RoBERTa. Topics are detected using keyword rules. Sarcasm alerts use rule-based checks.",
        "contact_title": "Contact Us",
        "contact_body": "Send your questions and suggestions about Luna AI via email.",
        "email_button": "Send Email",
        "email": "Email Address",
        "footer": "Luna AI · AI-powered customer intelligence",
        "error": "An error occurred",
        "other": "Other",
        "yes": "Yes",
        "no": "No",
        "sarcasm_column": "Possible Sarcasm",
        "count": "Count",
        "success": "Analysis completed!",
        "empty": "Please enter feedback.",
        "clear_chat": "Are you sure you want to start a new chat?",
        "clear_confirm": "Clear Chat",
        "cancel": "Cancel"
    },

    "ru": {
        "tagline": "Платформа анализа клиентов",
        "nav_analysis": "Анализ отзывов",
        "nav_dashboard": "Панель управления",
        "nav_csv": "Анализ CSV",
        "nav_settings": "Настройки",
        "nav_about": "О проекте",
        "nav_contact": "Контакты",
        "new_chat": "+ Новый чат",
        "welcome": "Привет! Я Luna AI 🌙",
        "welcome_desc": "Я готова анализировать отзывы клиентов. Отправьте мне отзыв, и мы вместе изучим результаты.",
        "suggestion1": "Определить эмоциональную окраску",
        "suggestion2": "Анализировать жалобы клиентов",
        "suggestion3": "Выявить основные проблемы",
        "chat_placeholder": "Введите отзыв клиента...",
        "analysis": "Анализ отзывов",
        "sentiment": "Эмоциональная оценка",
        "confidence": "Уверенность модели",
        "topics": "Обнаруженные темы",
        "sarcasm": "Возможно, обнаружен сарказм. Результат тональности не изменён.",
        "no_topics": "Конкретная тема не обнаружена.",
        "assistant_result": "Результат анализа готов.",
        "total": "Всего отзывов",
        "positive": "Положительные",
        "neutral": "Нейтральные",
        "negative": "Отрицательные",
        "overview": "Общие показатели",
        "analytics": "Аналитика и результаты",
        "sentiment_chart": "Распределение тональности",
        "topic_chart": "Распределение по темам",
        "results": "Все результаты анализа",
        "downloads": "Экспорт результатов",
        "download_csv": "Скачать CSV",
        "download_json": "Скачать JSON",
        "empty_dashboard": "Проанализируйте отзывы или загрузите CSV-файл, чтобы увидеть статистику.",
        "csv_title": "Анализ нескольких отзывов",
        "csv_desc": "Загрузите CSV-файл для анализа нескольких отзывов одновременно.",
        "upload": "Загрузить CSV-файл",
        "csv_error": "CSV-файл должен содержать столбец 'feedback'.",
        "csv_success": "Анализ CSV успешно завершён!",
        "csv_empty": "Не найдено отзывов для анализа.",
        "csv_results": "Результаты анализа CSV",
        "settings_title": "Настройки платформы",
        "settings_desc": "Настройте интерфейс Luna AI.",
        "theme": "Оформление",
        "light": "Светлая тема",
        "dark": "Тёмная тема",
        "language": "Язык интерфейса",
        "about_title": "О Luna AI",
        "about_body": "Luna AI — проект Smart Feedback Analyzer на основе искусственного интеллекта для анализа отзывов клиентов, определения тональности и выявления ключевых тем.",
        "technology_title": "Используемые технологии",
        "model_info": "Модель тональности: CardiffNLP XLM-RoBERTa. Темы определяются по ключевым словам. Предупреждение о сарказме основано на правилах.",
        "contact_title": "Связаться с нами",
        "contact_body": "Отправляйте вопросы и предложения о проекте Luna AI по электронной почте.",
        "email_button": "Отправить письмо",
        "email": "Электронная почта",
        "footer": "Luna AI · Интеллектуальный анализ отзывов клиентов",
        "error": "Произошла ошибка",
        "other": "Другое",
        "yes": "Да",
        "no": "Нет",
        "sarcasm_column": "Возможный сарказм",
        "count": "Количество",
        "success": "Анализ завершён!",
        "empty": "Пожалуйста, введите отзыв.",
        "clear_chat": "Вы уверены, что хотите начать новый чат?",
        "clear_confirm": "Очистить чат",
        "cancel": "Отмена"
    }
}


# =========================================================
# 3. SENTIMENT AND TOPIC TRANSLATIONS
# =========================================================

SENTIMENT_LABELS = {
    "az": {
        "Positive": "Müsbət",
        "Neutral": "Neytral",
        "Negative": "Mənfi"
    },
    "en": {
        "Positive": "Positive",
        "Neutral": "Neutral",
        "Negative": "Negative"
    },
    "ru": {
        "Positive": "Положительные",
        "Neutral": "Нейтральные",
        "Negative": "Отрицательные"
    }
}

TOPIC_LABELS = {
    "az": {
        "Qiymət": "Qiymət",
        "Xidmət": "Xidmət",
        "Keyfiyyət": "Keyfiyyət",
        "Çatdırılma": "Çatdırılma",
        "Digər": "Digər"
    },
    "en": {
        "Qiymət": "Price",
        "Xidmət": "Service",
        "Keyfiyyət": "Quality",
        "Çatdırılma": "Delivery",
        "Digər": "Other"
    },
    "ru": {
        "Qiymət": "Цена",
        "Xidmət": "Обслуживание",
        "Keyfiyyət": "Качество",
        "Çatdırılma": "Доставка",
        "Digər": "Другое"
    }
}


# =========================================================
# 4. SESSION STATE
# =========================================================

defaults = {
    "results": [],
    "csv_results": [],
    "chat_history": [],
    "language": "az",
    "theme": "light",
    "page": "analysis",
    "last_single_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 5. HELPER FUNCTIONS
# =========================================================

def translate_sentiment(value, language):
    return SENTIMENT_LABELS.get(
        language, SENTIMENT_LABELS["az"]
    ).get(value, value)


def translate_topic(value, language):
    return TOPIC_LABELS.get(
        language, TOPIC_LABELS["az"]
    ).get(value, value)


def analyze_one_feedback(feedback):
    """
    Uses the existing analyzer.py functionality.
    The sentiment model and analysis logic are not changed.
    """
    try:
        result = analyze_feedback(feedback)

        if not isinstance(result, dict):
            return {"error": "Invalid analyzer result."}

        if "error" in result:
            return result

        required_fields = [
            "feedback",
            "sentiment",
            "confidence",
            "topics"
        ]

        for field in required_fields:
            if field not in result:
                return {
                    "error": f"Missing analyzer field: {field}"
                }

        result.setdefault("possible_sarcasm", False)

        return result

    except Exception as error:
        return {"error": str(error)}


def make_display_dataframe(dataframe, language, t):
    display_df = dataframe.copy()

    if "sentiment" in display_df.columns:
        display_df["sentiment"] = display_df["sentiment"].apply(
            lambda value: translate_sentiment(value, language)
        )

    if "topics" in display_df.columns:
        display_df["topics"] = display_df["topics"].apply(
            lambda values: ", ".join(
                translate_topic(topic, language)
                for topic in values
            ) if isinstance(values, list) else str(values)
        )

    if "possible_sarcasm" in display_df.columns:
        display_df["possible_sarcasm"] = display_df[
            "possible_sarcasm"
        ].apply(
            lambda value: t["yes"] if bool(value) else t["no"]
        )

    return display_df.rename(columns={
        "feedback": "Feedback",
        "sentiment": t["sentiment"],
        "confidence": t["confidence"],
        "topics": t["topics"],
        "possible_sarcasm": t["sarcasm_column"]
    })


def show_analysis_result(result, language, t):
    if result.get("possible_sarcasm", False):
        st.warning(t["sarcasm"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            t["sentiment"],
            translate_sentiment(result["sentiment"], language)
        )

    with col2:
        st.metric(
            t["confidence"],
            f'{float(result["confidence"]):.2%}'
        )

    st.markdown("**" + t["topics"] + "**")

    topics = result.get("topics", [])

    if topics:
        topic_columns = st.columns(min(len(topics), 3))

        for index, topic in enumerate(topics):
            with topic_columns[index % len(topic_columns)]:
                st.markdown(
                    f'<div class="topic-chip">'
                    f'{translate_topic(topic, language)}'
                    f'</div>',
                    unsafe_allow_html=True
                )
    else:
        st.caption(t["no_topics"])


def create_dashboard(language, t):
    all_results = st.session_state.results

    if not all_results:
        st.info(t["empty_dashboard"])
        return

    results_df = pd.DataFrame(all_results)

    sentiment_counts = (
        results_df["sentiment"]
        .value_counts()
        .reindex(
            ["Positive", "Neutral", "Negative"],
            fill_value=0
        )
    )

    total = len(results_df)
    positive = int(sentiment_counts["Positive"])
    neutral = int(sentiment_counts["Neutral"])
    negative = int(sentiment_counts["Negative"])

    st.subheader(t["overview"])

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(t["total"], total)
    c2.metric(t["positive"], positive)
    c3.metric(t["neutral"], neutral)
    c4.metric(t["negative"], negative)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader(t["sentiment_chart"])

        sentiment_df = pd.DataFrame({
            t["sentiment"]: [
                translate_sentiment(x, language)
                for x in sentiment_counts.index
            ],
            t["count"]: sentiment_counts.values
        })

        st.bar_chart(
            sentiment_df.set_index(t["sentiment"])
        )

    with right:
        st.subheader(t["topic_chart"])

        if "topics" in results_df.columns:
            topic_series = results_df["topics"].explode().dropna()
            topic_counts = topic_series.value_counts()

            if not topic_counts.empty:
                topic_df = pd.DataFrame({
                    t["topics"]: [
                        translate_topic(x, language)
                        for x in topic_counts.index
                    ],
                    t["count"]: topic_counts.values
                })

                st.bar_chart(
                    topic_df.set_index(t["topics"])
                )

    st.divider()
    st.subheader(t["results"])

    display_df = make_display_dataframe(
        results_df,
        language,
        t
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader(t["downloads"])

    csv_data = results_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    json_data = json.dumps(
        all_results,
        ensure_ascii=False,
        indent=4
    ).encode("utf-8")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            t["download_csv"],
            data=csv_data,
            file_name="luna_ai_feedback.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            t["download_json"],
            data=json_data,
            file_name="luna_ai_feedback.json",
            mime="application/json",
            use_container_width=True
        )


# =========================================================
# 6. THEME
# =========================================================

theme = st.session_state.theme

if theme == "dark":
    main_bg = "#0D1728"
    card_bg = "#17263A"
    main_text = "#E8F0F7"
    muted_text = "#A8B8C9"
    border_color = "#2B4058"
    input_bg = "#17263A"
else:
    main_bg = "#F3F6FA"
    card_bg = "#FFFFFF"
    main_text = "#203449"
    muted_text = "#64778B"
    border_color = "#DDE5ED"
    input_bg = "#FFFFFF"


# =========================================================
# 7. CUSTOM CSS
# =========================================================

st.markdown(
    f"""
<style>

/* MAIN APPLICATION */

.stApp {{
    background: {main_bg};
    color: {main_text};
}}

.block-container {{
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

h1, h2, h3, h4, p, label {{
    color: {main_text};
}}

[data-testid="stCaptionContainer"] {{
    color: {muted_text};
}}

/* SIDEBAR — BLUE BRAND */

[data-testid="stSidebar"] {{
    background: linear-gradient(
        180deg,
        #102A49 0%,
        #153B61 100%
    ) !important;
    border-right: 1px solid #284A6C;
}}

[data-testid="stSidebar"] > div:first-child {{
    padding: 1.4rem 1rem 1rem 1rem;
}}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {{
    color: #E7F0FA !important;
}}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
    color: #A7BED5 !important;
}}

[data-testid="stSidebar"] hr {{
    border-color: #36536F !important;
    margin: 18px 0;
}}

/* LOGO */

[data-testid="stSidebar"] h2 {{
    color: #FFFFFF !important;
    font-size: 29px !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
    margin-bottom: 0;
}}

/* SIDEBAR SELECTBOX */

[data-testid="stSidebar"] [data-testid="stSelectbox"] > div > div {{
    background: #203F60 !important;
    border: 1px solid #426181 !important;
    border-radius: 10px !important;
    color: white !important;
}}

/* NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] > div {{
    gap: 6px !important;
}}

[data-testid="stSidebar"] [data-testid="stRadio"] label {{
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 9px 12px !important;
    transition: 0.2s ease;
}}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{
    background: #254968 !important;
    border-color: #3B6487 !important;
}}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {{
    background: #28649A !important;
    border-color: #4C8CC2 !important;
}}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {{
    color: #E7F0FA !important;
    font-size: 14px;
}}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {{
    color: #FFFFFF !important;
    font-weight: 700;
}}

/* SIDEBAR BUTTON */

[data-testid="stSidebar"] .stButton button {{
    background: #2875B5 !important;
    color: white !important;
    border: 1px solid #438BC6 !important;
    border-radius: 11px !important;
    min-height: 45px;
    font-weight: 650;
}}

[data-testid="stSidebar"] .stButton button:hover {{
    background: #3789C8 !important;
}}

/* MAIN HEADER */

.luna-header {{
    background: linear-gradient(
        115deg,
        #102F52,
        #174D7C 65%,
        #2475AA
    );
    padding: 27px 30px;
    border-radius: 18px;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px rgba(15, 48, 80, 0.18);
}}

.luna-title {{
    color: #FFFFFF !important;
    font-size: 33px;
    font-weight: 800;
    margin-bottom: 5px;
}}

.luna-subtitle {{
    color: #D7E8F7 !important;
    font-size: 13px;
    letter-spacing: 1.3px;
}}

/* WELCOME */

.welcome-card {{
    background: {card_bg};
    border: 1px solid {border_color};
    border-radius: 18px;
    padding: 30px;
    margin: 18px 0 25px 0;
}}

.welcome-title {{
    font-size: 27px;
    font-weight: 750;
    color: {main_text};
    margin-bottom: 10px;
}}

.welcome-description {{
    color: {muted_text};
    font-size: 15px;
    line-height: 1.7;
}}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {{
    background: {card_bg};
    border: 1px solid {border_color};
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}}

[data-testid="stChatInput"] {{
    border-radius: 15px;
}}

/* CARDS */

.luna-panel {{
    background: {card_bg};
    border: 1px solid {border_color};
    border-radius: 15px;
    padding: 22px;
    margin: 12px 0;
}}

.topic-chip {{
    background: #E5F0FA;
    color: #174D7C;
    border: 1px solid #C6DCEE;
    border-radius: 9px;
    padding: 9px 12px;
    text-align: center;
    font-weight: 650;
    margin: 5px 0;
}}

/* METRICS */

[data-testid="stMetric"] {{
    background: {card_bg};
    border: 1px solid {border_color};
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.05);
}}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {{
    color: {main_text} !important;
}}

/* BUTTONS */

div.stButton > button,
div.stDownloadButton > button {{
    background: #2469A6;
    color: white;
    border: 1px solid #2469A6;
    border-radius: 10px;
    padding: 0.55rem 1rem;
    font-weight: 650;
}}

div.stButton > button:hover,
div.stDownloadButton > button:hover {{
    background: #347FBE;
    color: white;
    border-color: #347FBE;
}}

/* INPUTS */

div[data-testid="stTextArea"] textarea {{
    background: {input_bg};
    color: {main_text};
    border: 1px solid {border_color};
    border-radius: 12px;
}}

div[data-testid="stFileUploader"] {{
    background: {card_bg};
    border: 1px dashed {border_color};
    border-radius: 13px;
    padding: 12px;
}}

/* TABLE */

div[data-testid="stDataFrame"] {{
    border: 1px solid {border_color};
    border-radius: 12px;
    overflow: hidden;
}}

/* FOOTER */

.luna-footer {{
    text-align: center;
    color: {muted_text};
    font-size: 12px;
    padding: 30px 0 10px;
}}

hr {{
    border-color: {border_color};
}}

@media (max-width: 700px) {{
    .block-container {{
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    .luna-header {{
        padding: 21px;
    }}

    .luna-title {{
        font-size: 27px;
    }}

    .welcome-card {{
        padding: 20px;
    }}
}}

</style>
""",
    unsafe_allow_html=True
)


# =========================================================
# 8. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🌙 LUNA AI")
    st.caption("CUSTOMER INTELLIGENCE")

    st.divider()

    language_names = list(LANGUAGES.keys())
    language_codes = list(LANGUAGES.values())

    current_index = language_codes.index(
        st.session_state.language
    )

    selected_language = st.selectbox(
        "🌐 Dil / Language / Язык",
        options=language_names,
        index=current_index,
        key="language_selector"
    )

    st.session_state.language = LANGUAGES[selected_language]

    language = st.session_state.language
    t = TEXT[language]

    st.divider()

    # New chat button
    if st.button(
        t["new_chat"],
        use_container_width=True
    ):
        st.session_state.chat_history = []
        st.session_state.last_single_result = None
        st.session_state.page = "analysis"
        st.rerun()

    st.markdown(
        '<p style="font-size:11px;letter-spacing:1.5px;'
        'color:#A7BED5;margin-top:22px;">NAVIGATION</p>',
        unsafe_allow_html=True
    )

    page_options = {
        t["nav_analysis"]: "analysis",
        t["nav_dashboard"]: "dashboard",
        t["nav_csv"]: "csv",
        t["nav_settings"]: "settings",
        t["nav_about"]: "about",
        t["nav_contact"]: "contact"
    }

    page_labels = list(page_options.keys())

    current_page_label = next(
        (
            label for label, value in page_options.items()
            if value == st.session_state.page
        ),
        t["nav_analysis"]
    )

    selected_page_label = st.radio(
        "Navigation",
        options=page_labels,
        index=page_labels.index(current_page_label),
        label_visibility="collapsed",
        key="page_selector"
    )

    st.session_state.page = page_options[selected_page_label]

    st.divider()

    st.markdown(
        '<p style="font-size:11px;color:#A7BED5;'
        'letter-spacing:1px;">APPEARANCE</p>',
        unsafe_allow_html=True
    )

    theme_options = {
        t["light"]: "light",
        t["dark"]: "dark"
    }

    current_theme_label = (
        t["light"] if st.session_state.theme == "light"
        else t["dark"]
    )

    selected_theme = st.selectbox(
        t["theme"],
        options=list(theme_options.keys()),
        index=list(theme_options.keys()).index(
            current_theme_label
        ),
        key="theme_selector"
    )

    st.session_state.theme = theme_options[selected_theme]

    st.divider()

    st.caption("LUNA AI · VERSION 1.1")
    st.caption("© 2026 Luna AI")


# =========================================================
# 9. CURRENT PAGE AND HEADER
# =========================================================

language = st.session_state.language
t = TEXT[language]
page = st.session_state.page

st.markdown(
    f"""
    <div class="luna-header">
        <div class="luna-title">🌙 Luna AI</div>
        <div class="luna-subtitle">{t["tagline"]}</div>
        <div class="luna-subtitle"
             style="margin-top:12px;font-size:10px;">
            CUSTOMER INTELLIGENCE PLATFORM
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 10. CHAT / FEEDBACK ANALYSIS
# =========================================================

if page == "analysis":

    if not st.session_state.chat_history:

        st.markdown(
            f"""
            <div class="welcome-card">
                <div class="welcome-title">
                    {t["welcome"]}
                </div>
                <div class="welcome-description">
                    {t["welcome_desc"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(
                f'<div class="luna-panel">✦<br><b>'
                f'{t["suggestion1"]}</b></div>',
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                f'<div class="luna-panel">✦<br><b>'
                f'{t["suggestion2"]}</b></div>',
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f'<div class="luna-panel">✦<br><b>'
                f'{t["suggestion3"]}</b></div>',
                unsafe_allow_html=True
            )

    # Display previous chat messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            if message["role"] == "user":
                st.write(message["content"])

            else:
                st.write(message["content"])

                result = message.get("result")

                if result:
                    show_analysis_result(
                        result,
                        language,
                        t
                    )

    # Chat input
    feedback = st.chat_input(
        t["chat_placeholder"]
    )

    if feedback:

        clean_feedback = feedback.strip()

        if clean_feedback:

            st.session_state.chat_history.append({
                "role": "user",
                "content": clean_feedback
            })

            result = analyze_one_feedback(clean_feedback)

            if "error" not in result:

                st.session_state.last_single_result = result
                st.session_state.results.append(result)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": t["assistant_result"],
                    "result": result
                })

            else:

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": f'{t["error"]}: {result["error"]}'
                })

            st.rerun()


# =========================================================
# 11. DASHBOARD
# =========================================================

elif page == "dashboard":

    st.header("📊 " + t["analytics"])

    create_dashboard(language, t)


# =========================================================
# 12. CSV ANALYSIS
# =========================================================

elif page == "csv":

    st.header("📁 " + t["csv_title"])
    st.caption(t["csv_desc"])

    uploaded_file = st.file_uploader(
        t["upload"],
        type=["csv"],
        key="csv_upload"
    )

    if uploaded_file is not None:

        try:

            uploaded_df = pd.read_csv(uploaded_file)

            if "feedback" not in uploaded_df.columns:

                st.error(t["csv_error"])

            else:

                st.success(
                    f"{len(uploaded_df)} feedback records loaded."
                )

                if st.button(
                    "✦ " + t["nav_csv"],
                    use_container_width=True
                ):

                    csv_results = []

                    progress = st.progress(0)

                    feedback_list = (
                        uploaded_df["feedback"]
                        .dropna()
                        .tolist()
                    )

                    total_items = len(feedback_list)

                    for index, feedback_text in enumerate(
                        feedback_list
                    ):

                        clean_text = str(feedback_text).strip()

                        if clean_text:

                            result = analyze_one_feedback(
                                clean_text
                            )

                            if "error" not in result:
                                csv_results.append(result)

                        if total_items:
                            progress.progress(
                                (index + 1) / total_items
                            )

                    st.session_state.csv_results = csv_results

                    if csv_results:

                        st.session_state.results.extend(
                            csv_results
                        )

                        st.success(t["csv_success"])

                        st.subheader(t["csv_results"])

                        display_df = make_display_dataframe(
                            pd.DataFrame(csv_results),
                            language,
                            t
                        )

                        st.dataframe(
                            display_df,
                            use_container_width=True,
                            hide_index=True
                        )

                        csv_output = pd.DataFrame(
                            csv_results
                        ).to_csv(
                            index=False
                        ).encode("utf-8-sig")

                        json_output = json.dumps(
                            csv_results,
                            ensure_ascii=False,
                            indent=4
                        ).encode("utf-8")

                        c1, c2 = st.columns(2)

                        with c1:
                            st.download_button(
                                t["download_csv"],
                                data=csv_output,
                                file_name="luna_ai_csv_results.csv",
                                mime="text/csv",
                                use_container_width=True
                            )

                        with c2:
                            st.download_button(
                                t["download_json"],
                                data=json_output,
                                file_name="luna_ai_csv_results.json",
                                mime="application/json",
                                use_container_width=True
                            )

                    else:
                        st.warning(t["csv_empty"])

        except Exception as error:
            st.error(f'{t["error"]}: {error}')


# =========================================================
# 13. SETTINGS
# =========================================================

elif page == "settings":

    st.header("⚙️ " + t["settings_title"])
    st.caption(t["settings_desc"])

    st.markdown(
        f"""
        <div class="luna-panel">
            <h3>{t["theme"]}</h3>
            <p>{t["light"] if theme == "light" else t["dark"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="luna-panel">
            <h3>🌐 {t["language"]}</h3>
            <p>{language_names[language_codes.index(language)]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "Dəyişikliklər yan menyudakı seçimlər vasitəsilə tətbiq olunur."
        if language == "az"
        else (
            "Changes are applied using the sidebar options."
            if language == "en"
            else "Изменения применяются через параметры боковой панели."
        )
    )


# =========================================================
# 14. ABOUT
# =========================================================

elif page == "about":

    st.header("🌙 " + t["about_title"])

    st.markdown(
        f"""
        <div class="luna-panel">
            <h3>Luna AI</h3>
            <p>{t["about_body"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader(t["technology_title"])

    technologies = [
        ("Python", "🐍"),
        ("Streamlit", "🖥️"),
        ("Hugging Face Transformers", "🤗"),
        ("Pandas", "📊"),
        ("PyTorch", "🔥")
    ]

    for name, symbol in technologies:

        st.markdown(
            f"""
            <div class="luna-panel"
                 style="padding:13px 18px;">
                {symbol} &nbsp; <b>{name}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        f"""
        <div class="luna-panel">
            <h3>AI Model</h3>
            <p>cardiffnlp/twitter-xlm-roberta-base-sentiment</p>
            <p>{t["model_info"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 15. CONTACT
# =========================================================

elif page == "contact":

    st.header("✉️ " + t["contact_title"])

    st.markdown(
        f"""
        <div class="luna-panel">
            <h3>🌙 Luna AI</h3>
            <p>{t["contact_body"]}</p>
            <p><b>{t["email"]}:</b></p>
            <p style="color:#2875B5;font-weight:700;">
                quliyevaayshen848@gmail.com
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.link_button(
        "✉️ " + t["email_button"],
        "mailto:quliyevaayshen848@gmail.com",
        use_container_width=True
    )


# =========================================================
# 16. FOOTER
# =========================================================

st.markdown(
    f"""
    <div class="luna-footer">
        {t["footer"]}<br>
        © 2026 Luna AI
    </div>
    """,
    unsafe_allow_html=True
)
