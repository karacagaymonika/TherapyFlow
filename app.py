import calendar
import html
import re
from datetime import date, datetime, time

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="TherapyFlow",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DESIGN
# =========================================================

st.markdown(
    """
    <style>
    :root {
        --tf-navy: #12304a;
        --tf-blue: #69b8e8;
        --tf-blue-dark: #318fc6;
        --tf-mint: #cfeee9;
        --tf-lavender: #eee8ff;
        --tf-ice: #f4fbff;
        --tf-border: #dbeaf4;
        --tf-muted: #647b8d;
    }

    .stApp {
        background:
            radial-gradient(circle at 85% 5%, rgba(236, 229, 255, 0.45), transparent 23rem),
            linear-gradient(180deg, #ffffff 0%, #f9fcff 100%);
        color: var(--tf-navy);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 1.7rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background:
            radial-gradient(circle at 20% 4%, rgba(206, 238, 255, 0.75), transparent 12rem),
            linear-gradient(180deg, #f7fcff 0%, #edf7ff 100%);
        border-right: 1px solid var(--tf-border);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1rem;
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 0.35rem;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        border-radius: 12px;
        padding: 0.62rem 0.75rem;
        transition: all 0.18s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: rgba(105, 184, 232, 0.13);
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(90deg, rgba(105, 184, 232, 0.22), rgba(238, 232, 255, 0.38));
        border: 1px solid rgba(105, 184, 232, 0.25);
    }

    .tf-brand {
        padding: 0.4rem 0.15rem 1rem 0.15rem;
    }

    .tf-brand-row {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .tf-logo {
        width: 48px;
        height: 48px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #ffffff;
        font-size: 29px;
        font-weight: 700;
        background: linear-gradient(145deg, #77c8ee, #9a8fe8);
        box-shadow: 0 8px 20px rgba(67, 145, 193, 0.22);
    }

    .tf-brand-name {
        margin: 0;
        color: var(--tf-navy);
        font-size: 1.65rem;
        line-height: 1;
    }

    .tf-brand-name span {
        color: #52aee0;
    }

    .tf-tagline {
        margin: 0.38rem 0 0 3.78rem;
        color: var(--tf-muted);
        font-size: 0.86rem;
    }

    .tf-secure {
        margin-top: 1.1rem;
        padding: 1rem;
        border-radius: 16px;
        color: #135d87;
        background: linear-gradient(145deg, rgba(224, 245, 255, 0.95), rgba(235, 231, 255, 0.8));
        border: 1px solid #d6e9f6;
        box-shadow: 0 6px 16px rgba(55, 112, 151, 0.06);
    }

    .tf-secure-title {
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    .tf-secure p {
        margin: 0;
        font-size: 0.84rem;
        line-height: 1.45;
    }

    .tf-hero {
        position: relative;
        overflow: hidden;
        min-height: 215px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.3rem;
        border-radius: 26px;
        border: 1px solid #deebf5;
        background:
            radial-gradient(circle at 78% 25%, rgba(255, 255, 255, 0.96) 0 1.1rem, transparent 1.15rem),
            linear-gradient(135deg, #ffffff 0%, #eef9ff 42%, #f3edff 100%);
        box-shadow: 0 10px 28px rgba(35, 86, 123, 0.07);
    }

    .tf-hero:before,
    .tf-hero:after {
        content: "";
        position: absolute;
        left: -8%;
        width: 118%;
        border-radius: 50%;
        pointer-events: none;
    }

    .tf-hero:before {
        height: 130px;
        bottom: -55px;
        background: rgba(99, 178, 224, 0.24);
        transform: rotate(-3deg);
    }

    .tf-hero:after {
        height: 110px;
        bottom: -68px;
        background: rgba(158, 143, 231, 0.18);
        transform: rotate(4deg);
    }

    .tf-hero h1 {
        position: relative;
        z-index: 2;
        margin: 0 0 0.45rem 0;
        color: var(--tf-navy);
        font-size: 2rem;
    }

    .tf-hero p {
        position: relative;
        z-index: 2;
        margin: 0;
        color: var(--tf-muted);
    }

    .tf-metric-card {
        min-height: 168px;
        padding: 1.25rem;
        border-radius: 19px;
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid var(--tf-border);
        box-shadow: 0 7px 20px rgba(26, 80, 117, 0.07);
    }

    .tf-metric-icon {
        width: 43px;
        height: 43px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.6rem;
        border-radius: 50%;
        background: linear-gradient(145deg, #e0f5ff, #efe9ff);
        font-size: 1.25rem;
    }

    .tf-metric-card h4 {
        margin: 0;
        color: var(--tf-navy);
        font-size: 0.92rem;
    }

    .tf-metric-card h2 {
        margin: 0.32rem 0;
        color: var(--tf-navy);
        font-size: 2rem;
    }

    .tf-metric-card p {
        margin: 0;
        color: var(--tf-muted);
        font-size: 0.82rem;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: var(--tf-border) !important;
        border-radius: 20px !important;
        background: rgba(255, 255, 255, 0.94);
        box-shadow: 0 7px 22px rgba(25, 76, 111, 0.055);
    }

    .tf-panel-title {
        margin: 0;
        color: var(--tf-navy);
        font-size: 1.28rem;
    }

    .tf-panel-subtitle {
        margin: 0.25rem 0 0.8rem 0;
        color: var(--tf-muted);
        font-size: 0.87rem;
    }

    .tf-calendar-head {
        padding: 0.55rem 0;
        text-align: center;
        color: #526d82;
        font-size: 0.8rem;
        font-weight: 700;
    }

    .tf-appointment {
        padding: 1rem 1.1rem;
        margin-bottom: 0.75rem;
        border-radius: 16px;
        border: 1px solid #d8eaf5;
        border-left: 5px solid var(--tf-blue);
        background: linear-gradient(100deg, #fbfeff, #f8fbff);
    }

    .tf-appointment h4 {
        margin: 0 0 0.25rem 0;
        color: var(--tf-navy);
    }

    .tf-appointment p {
        margin: 0.15rem 0;
        color: #5d7487;
        font-size: 0.87rem;
    }

    .tf-status {
        display: inline-block;
        padding: 0.3rem 0.65rem;
        margin-top: 0.4rem;
        border-radius: 999px;
        background: #e3f4ff;
        color: #14678f;
        font-size: 0.76rem;
        font-weight: 700;
    }

    .tf-status-completed {
        background: #e3f6ef;
        color: #26745c;
    }

    .tf-status-cancelled {
        background: #f8e8ef;
        color: #984967;
    }

    .tf-profile {
        padding: 1.1rem;
        border-radius: 17px;
        border: 1px solid var(--tf-border);
        background: linear-gradient(120deg, #ffffff, #f7fbff);
    }

    .tf-profile h3 {
        margin: 0 0 0.7rem 0;
    }

    .tf-profile p {
        margin: 0.32rem 0;
        color: #536d81;
    }

    .tf-quote {
        margin-top: 1.1rem;
        padding: 1.35rem 1.6rem;
        border-radius: 20px;
        border: 1px solid #d8e9f5;
        background:
            linear-gradient(135deg, rgba(224, 245, 255, 0.95), rgba(242, 236, 255, 0.9));
    }

    .tf-quote h3 {
        margin: 0 0 0.3rem 0;
        color: #1b506e;
    }

    .tf-quote p {
        margin: 0;
        color: #668195;
    }

    .tf-readonly {
        padding: 0.8rem 1rem;
        margin-bottom: 1rem;
        border-radius: 13px;
        border: 1px solid #f0dba5;
        background: #fff9e8;
        color: #7c6220;
    }

    div[data-testid="stButton"] button {
        border-radius: 12px;
        border-color: #d6e8f4;
    }

    div[data-testid="stButton"] button:hover {
        border-color: var(--tf-blue);
        color: #176a95;
    }

    .stFormSubmitButton button {
        background: linear-gradient(90deg, #55addf, #7e9ce8);
        color: white;
        border: 0;
    }

    @media (max-width: 900px) {
        .tf-hero {
            min-height: 175px;
            padding: 1.4rem;
        }

        .tf-metric-card {
            min-height: 145px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# HELPERS
# =========================================================

CLIENT_COLUMNS = [
    "client_id",
    "first_name",
    "last_name",
    "date_of_birth",
    "email",
    "phone",
    "status",
    "assigned_therapist",
    "general_notes",
    "archived",
    "created_at",
    "updated_at",
]

MEETING_COLUMNS = [
    "meeting_id",
    "client_id",
    "meeting_date",
    "meeting_time",
    "therapist",
    "meeting_type",
    "status",
    "session_notes",
    "follow_up_actions",
    "next_steps",
    "voice_transcription",
    "archived",
    "created_at",
    "updated_at",
]

AUDIT_COLUMNS = [
    "timestamp",
    "role",
    "action",
    "record_type",
    "record_id",
    "details",
]


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def parse_date(value, fallback: date | None = None) -> date:
    fallback = fallback or date.today()
    try:
        return pd.to_datetime(value).date()
    except (TypeError, ValueError):
        return fallback


def parse_time(value, fallback: time | None = None) -> time:
    fallback = fallback or time(10, 0)
    try:
        return datetime.strptime(str(value)[:5], "%H:%M").time()
    except (TypeError, ValueError):
        return fallback


def next_record_id(df: pd.DataFrame, column: str, prefix: str) -> str:
    numbers = []
    if column in df.columns:
        for value in df[column].astype(str):
            if value.startswith(prefix):
                suffix = value[len(prefix):]
                if suffix.isdigit():
                    numbers.append(int(suffix))
    next_number = max(numbers, default=0) + 1
    return f"{prefix}{next_number:03d}"


def add_audit(
    action: str,
    record_type: str,
    record_id: str,
    details: str,
) -> None:
    entry = pd.DataFrame(
        [
            {
                "timestamp": now_text(),
                "role": st.session_state.current_role,
                "action": action,
                "record_type": record_type,
                "record_id": record_id,
                "details": details,
            }
        ]
    )
    st.session_state.audit_log = pd.concat(
        [st.session_state.audit_log, entry],
        ignore_index=True,
    )


def get_client_name(client_id: str) -> str:
    matches = st.session_state.clients[
        st.session_state.clients["client_id"] == client_id
    ]
    if matches.empty:
        return "Unknown client"
    row = matches.iloc[0]
    return f"{row['first_name']} {row['last_name']}"


def appointment_status_class(status: str) -> str:
    normalized = str(status).lower()
    if normalized == "completed":
        return "tf-status tf-status-completed"
    if normalized == "cancelled":
        return "tf-status tf-status-cancelled"
    return "tf-status"


def clean_display_text(value) -> str:
    """Remove any accidental HTML saved from older demo versions."""
    text = html.unescape(str(value or ""))
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def render_appointment_card(row: pd.Series, show_date: bool = True) -> None:
    client_name = clean_display_text(get_client_name(str(row["client_id"])))
    meeting_time = clean_display_text(row.get("meeting_time", ""))
    meeting_type = clean_display_text(row.get("meeting_type", "Meeting"))
    therapist = clean_display_text(row.get("therapist", "Therapist"))
    status = clean_display_text(row.get("status", "Scheduled"))

    with st.container(border=True):
        st.markdown(f"### {meeting_time} · {client_name}")

        if show_date:
            st.write(f"**Date:** {parse_date(row.get('meeting_date')).strftime('%d %b %Y')}")

        st.write(f"**Type:** {meeting_type}")
        st.write(f"**Therapist:** {therapist}")
        st.write(f"**Status:** {status}")


def permission_message() -> None:
    st.markdown(
        """
        <div class="tf-readonly">
            You are viewing the app in <b>Read only</b> mode. Change the demo role
            in the sidebar to test editing features.
        </div>
        """,
        unsafe_allow_html=True,
    )


def save_voice_transcription_to_meeting(meeting_id: str, transcription: str) -> None:
    meeting_matches = st.session_state.meetings.index[
        st.session_state.meetings["meeting_id"] == meeting_id
    ]

    if len(meeting_matches) == 0:
        st.error("Selected meeting could not be found.")
        return

    meeting_index = meeting_matches[0]
    clean_transcription = transcription.strip()

    st.session_state.meetings.at[
        meeting_index,
        "voice_transcription",
    ] = clean_transcription
    st.session_state.meetings.at[
        meeting_index,
        "updated_at",
    ] = now_text()

    add_audit(
        "UPDATED",
        "Meeting",
        meeting_id,
        "Added or updated editable voice note transcription.",
    )
    st.success(f"Voice transcription saved to meeting {meeting_id}.")


# =========================================================
# DEMO DATA AND SESSION STATE
# =========================================================

if "current_role" not in st.session_state:
    st.session_state.current_role = "Admin"

if "clients" not in st.session_state:
    timestamp = now_text()
    st.session_state.clients = pd.DataFrame(
        [
            {
                "client_id": "C001",
                "first_name": "Anna",
                "last_name": "Kowalska",
                "date_of_birth": "1992-04-12",
                "email": "anna.demo@example.com",
                "phone": "000-000-000",
                "status": "Active",
                "assigned_therapist": "Dr Smith",
                "general_notes": "Client prefers morning appointments.",
                "archived": False,
                "created_at": timestamp,
                "updated_at": timestamp,
            },
            {
                "client_id": "C002",
                "first_name": "James",
                "last_name": "Miller",
                "date_of_birth": "1988-09-30",
                "email": "james.demo@example.com",
                "phone": "111-111-111",
                "status": "Active",
                "assigned_therapist": "Dr Smith",
                "general_notes": "Ongoing stress-management support.",
                "archived": False,
                "created_at": timestamp,
                "updated_at": timestamp,
            },
        ],
        columns=CLIENT_COLUMNS,
    )

if "meetings" not in st.session_state:
    timestamp = now_text()
    st.session_state.meetings = pd.DataFrame(
        [
            {
                "meeting_id": "M001",
                "client_id": "C001",
                "meeting_date": date.today().isoformat(),
                "meeting_time": "10:00",
                "therapist": "Dr Smith",
                "meeting_type": "Initial consultation",
                "status": "Scheduled",
                "session_notes": "Discussed client background and current concerns.",
                "follow_up_actions": "Prepare a fictional wellbeing plan.",
                "next_steps": "Book a fictional follow-up session.",
                "voice_transcription": "",
                "archived": False,
                "created_at": timestamp,
                "updated_at": timestamp,
            }
        ],
        columns=MEETING_COLUMNS,
    )

if "audit_log" not in st.session_state:
    st.session_state.audit_log = pd.DataFrame(
        [
            {
                "timestamp": now_text(),
                "role": "System",
                "action": "INITIALISED",
                "record_type": "Application",
                "record_id": "TherapyFlow",
                "details": "Fictional demo data loaded.",
            }
        ],
        columns=AUDIT_COLUMNS,
    )



# Upgrade data created by earlier TherapyFlow versions without losing it.
client_defaults = {
    "client_id": "",
    "first_name": "",
    "last_name": "",
    "date_of_birth": date.today().isoformat(),
    "email": "",
    "phone": "",
    "status": "Active",
    "assigned_therapist": "",
    "general_notes": "",
    "archived": False,
    "created_at": now_text(),
    "updated_at": now_text(),
}
for column_name, default_value in client_defaults.items():
    if column_name not in st.session_state.clients.columns:
        st.session_state.clients[column_name] = default_value
st.session_state.clients["archived"] = (
    st.session_state.clients["archived"].fillna(False).astype(bool)
)
st.session_state.clients = st.session_state.clients[CLIENT_COLUMNS]

meeting_defaults = {
    "meeting_id": "",
    "client_id": "",
    "meeting_date": date.today().isoformat(),
    "meeting_time": "10:00",
    "therapist": "",
    "meeting_type": "Follow-up",
    "status": "Scheduled",
    "session_notes": "",
    "follow_up_actions": "",
    "next_steps": "",
    "voice_transcription": "",
    "archived": False,
    "created_at": now_text(),
    "updated_at": now_text(),
}
for column_name, default_value in meeting_defaults.items():
    if column_name not in st.session_state.meetings.columns:
        st.session_state.meetings[column_name] = default_value
st.session_state.meetings["archived"] = (
    st.session_state.meetings["archived"].fillna(False).astype(bool)
)
st.session_state.meetings = st.session_state.meetings[MEETING_COLUMNS]

for column_name in AUDIT_COLUMNS:
    if column_name not in st.session_state.audit_log.columns:
        st.session_state.audit_log[column_name] = ""
st.session_state.audit_log = st.session_state.audit_log[AUDIT_COLUMNS]


if "selected_calendar_date" not in st.session_state:
    st.session_state.selected_calendar_date = date.today()

if "calendar_year" not in st.session_state:
    st.session_state.calendar_year = st.session_state.selected_calendar_date.year

if "calendar_month" not in st.session_state:
    st.session_state.calendar_month = st.session_state.selected_calendar_date.month


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <div class="tf-brand">
        <div class="tf-brand-row">
            <div class="tf-logo">≋</div>
            <h1 class="tf-brand-name">Therapy<span>Flow</span></h1>
        </div>
        <p class="tf-tagline">Care. Support. Progress.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

role = st.sidebar.selectbox(
    "Demo access role",
    ["Admin", "Therapist", "Read only"],
    key="current_role",
    help="This is a portfolio demonstration of role-based access, not production authentication.",
)

can_edit = role in {"Admin", "Therapist"}
can_archive = role == "Admin"

navigation = [
    "🏠 Dashboard",
    "👥 Clients",
    "🕘 Meeting History",
]

if can_edit:
    navigation.extend(
        [
            "➕ Add Client",
            "📅 Add Meeting",
            "🎙️ Voice Notes",
            "✏️ Edit Records",
        ]
    )

if role == "Admin":
    navigation.append("🧾 Audit Log")

page = st.sidebar.radio("Navigation", navigation)

st.sidebar.markdown(
    f"""
    <div class="tf-secure">
        <div class="tf-secure-title">🔒 Secure &amp; Confidential</div>
        <p>All records are fictional demo data only.</p>
        <p style="margin-top:0.55rem;"><b>Current role:</b> {role}</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":
    st.markdown(
        """
        <div class="tf-hero">
            <h1>Welcome back, Therapist</h1>
            <p>Here is what is happening in your fictional practice today.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    active_clients = st.session_state.clients[
        (~st.session_state.clients["archived"])
        & (st.session_state.clients["status"] == "Active")
    ]

    active_meetings = st.session_state.meetings[
        ~st.session_state.meetings["archived"]
    ].copy()

    active_meetings["parsed_date"] = pd.to_datetime(
        active_meetings["meeting_date"],
        errors="coerce",
    )

    upcoming = active_meetings[
        (active_meetings["status"] == "Scheduled")
        & (active_meetings["parsed_date"].dt.date >= date.today())
    ]

    completed_this_month = active_meetings[
        (active_meetings["status"] == "Completed")
        & (active_meetings["parsed_date"].dt.year == date.today().year)
        & (active_meetings["parsed_date"].dt.month == date.today().month)
    ]

    metric_columns = st.columns(4)

    metric_data = [
        (
            "👥",
            "Total Clients",
            len(st.session_state.clients[~st.session_state.clients["archived"]]),
            "Current fictional client records",
        ),
        (
            "💙",
            "Active Clients",
            len(active_clients),
            "Currently active cases",
        ),
        (
            "🗓️",
            "Upcoming Appointments",
            len(upcoming),
            "Scheduled future meetings",
        ),
        (
            "📝",
            "Sessions Completed",
            len(completed_this_month),
            "Completed this month",
        ),
    ]

    for column, (icon, title, value, caption) in zip(metric_columns, metric_data):
        with column:
            st.markdown(
                f"""
                <div class="tf-metric-card">
                    <div class="tf-metric-icon">{icon}</div>
                    <h4>{title}</h4>
                    <h2>{value}</h2>
                    <p>{caption}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")

    with st.container(border=True):
        st.markdown('<h3 class="tf-panel-title">🗓 Appointment Calendar</h3>', unsafe_allow_html=True)
        st.markdown(
            '<p class="tf-panel-subtitle">Choose a date directly from the calendar to view its appointments.</p>',
            unsafe_allow_html=True,
        )

        control_left, control_title, control_right, control_today = st.columns(
            [0.8, 3.2, 0.8, 1.1]
        )

        with control_left:
            if st.button("←", key="previous_month", help="Previous month"):
                if st.session_state.calendar_month == 1:
                    st.session_state.calendar_month = 12
                    st.session_state.calendar_year -= 1
                else:
                    st.session_state.calendar_month -= 1
                st.session_state.selected_calendar_date = date(
                    st.session_state.calendar_year,
                    st.session_state.calendar_month,
                    1,
                )
                st.rerun()

        with control_title:
            st.markdown(
                f"### {calendar.month_name[st.session_state.calendar_month]} "
                f"{st.session_state.calendar_year}"
            )

        with control_right:
            if st.button("→", key="next_month", help="Next month"):
                if st.session_state.calendar_month == 12:
                    st.session_state.calendar_month = 1
                    st.session_state.calendar_year += 1
                else:
                    st.session_state.calendar_month += 1
                st.session_state.selected_calendar_date = date(
                    st.session_state.calendar_year,
                    st.session_state.calendar_month,
                    1,
                )
                st.rerun()

        with control_today:
            if st.button("Today", key="calendar_today", use_container_width=True):
                st.session_state.selected_calendar_date = date.today()
                st.session_state.calendar_year = date.today().year
                st.session_state.calendar_month = date.today().month
                st.rerun()

        calendar_column, appointment_column = st.columns([1.15, 1.35])

        year = st.session_state.calendar_year
        month = st.session_state.calendar_month
        selected_date = st.session_state.selected_calendar_date

        month_meetings = active_meetings[
            (active_meetings["parsed_date"].dt.year == year)
            & (active_meetings["parsed_date"].dt.month == month)
        ]

        appointment_counts = (
            month_meetings.groupby(month_meetings["parsed_date"].dt.day)
            .size()
            .to_dict()
        )

        with calendar_column:
            header_columns = st.columns(7)
            for header_column, day_name in zip(
                header_columns,
                ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            ):
                header_column.markdown(
                    f'<div class="tf-calendar-head">{day_name}</div>',
                    unsafe_allow_html=True,
                )

            for week_number, week in enumerate(calendar.monthcalendar(year, month)):
                day_columns = st.columns(7)

                for weekday_index, day_number in enumerate(week):
                    with day_columns[weekday_index]:
                        if day_number == 0:
                            st.markdown("&nbsp;", unsafe_allow_html=True)
                            continue

                        current_date = date(year, month, day_number)
                        count = int(appointment_counts.get(day_number, 0))
                        button_label = str(day_number)

                        if count:
                            button_label = f"{day_number} · {count}"

                        selected = current_date == selected_date

                        if st.button(
                            button_label,
                            key=f"calendar_{year}_{month}_{day_number}_{week_number}",
                            type="primary" if selected else "secondary",
                            use_container_width=True,
                            help=(
                                f"{count} appointment{'s' if count != 1 else ''}"
                                if count
                                else "No appointments"
                            ),
                        ):
                            st.session_state.selected_calendar_date = current_date
                            st.rerun()

        with appointment_column:
            st.markdown(
                f"#### Appointments for "
                f"{selected_date.strftime('%A, %d %B %Y')}"
            )

            selected_appointments = active_meetings[
                active_meetings["parsed_date"].dt.date == selected_date
            ].sort_values(by=["meeting_time"])

            if selected_appointments.empty:
                st.info("No appointments booked for this date.")
            else:
                for _, appointment in selected_appointments.iterrows():
                    render_appointment_card(appointment, show_date=False)

    st.write("")

    with st.container(border=True):
        st.markdown('<h3 class="tf-panel-title">≋ Next Appointments</h3>', unsafe_allow_html=True)
        st.markdown(
            '<p class="tf-panel-subtitle">The next scheduled fictional meetings.</p>',
            unsafe_allow_html=True,
        )

        next_appointments = upcoming.sort_values(
            by=["parsed_date", "meeting_time"]
        ).head(5)

        if next_appointments.empty:
            st.info("No upcoming scheduled appointments.")
        else:
            for _, appointment in next_appointments.iterrows():
                render_appointment_card(appointment)

    st.markdown(
        """
        <div class="tf-quote">
            <h3>Small steps today, meaningful change tomorrow.</h3>
            <p>♡ You are making a difference.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# CLIENTS
# =========================================================

elif page == "👥 Clients":
    st.title("Client Management")
    st.caption("View fictional client details, notes, and meeting history.")

    search_column, status_column, archive_column = st.columns([2.4, 1.2, 1.2])

    with search_column:
        search = st.text_input(
            "Search by client name or ID",
            placeholder="Example: Anna or C001",
        )

    with status_column:
        client_status_filter = st.selectbox(
            "Status",
            ["All", "Active", "Inactive"],
        )

    with archive_column:
        include_archived_clients = st.checkbox(
            "Show archived",
            value=False,
        )

    clients_view = st.session_state.clients.copy()

    if not include_archived_clients:
        clients_view = clients_view[~clients_view["archived"]]

    if client_status_filter != "All":
        clients_view = clients_view[
            clients_view["status"] == client_status_filter
        ]

    if search:
        search_lower = search.lower().strip()
        full_name = (
            clients_view["first_name"].astype(str)
            + " "
            + clients_view["last_name"].astype(str)
        )
        clients_view = clients_view[
            clients_view["client_id"].astype(str).str.lower().str.contains(
                search_lower,
                na=False,
            )
            | full_name.str.lower().str.contains(search_lower, na=False)
        ]

    if clients_view.empty:
        st.info("No client records match these filters.")
    else:
        display_clients = clients_view[
            [
                "client_id",
                "first_name",
                "last_name",
                "status",
                "assigned_therapist",
                "archived",
            ]
        ].rename(
            columns={
                "client_id": "Client ID",
                "first_name": "First name",
                "last_name": "Last name",
                "status": "Status",
                "assigned_therapist": "Assigned therapist",
                "archived": "Archived",
            }
        )

        st.dataframe(
            display_clients,
            use_container_width=True,
            hide_index=True,
        )

        client_options = {
            f"{row['client_id']} — {row['first_name']} {row['last_name']}": row[
                "client_id"
            ]
            for _, row in clients_view.iterrows()
        }

        selected_label = st.selectbox(
            "Open client profile",
            list(client_options.keys()),
        )
        selected_client_id = client_options[selected_label]

        client_row = st.session_state.clients[
            st.session_state.clients["client_id"] == selected_client_id
        ].iloc[0]

        detail_column, notes_column = st.columns([1, 1])

        with detail_column:
            st.markdown(
                f"""
                <div class="tf-profile">
                    <h3>{client_row['first_name']} {client_row['last_name']}</h3>
                    <p><b>Client ID:</b> {client_row['client_id']}</p>
                    <p><b>Date of birth:</b> {client_row['date_of_birth']}</p>
                    <p><b>Status:</b> {client_row['status']}</p>
                    <p><b>Assigned therapist:</b> {client_row['assigned_therapist']}</p>
                    <p><b>Email:</b> {client_row['email'] or 'Not provided'}</p>
                    <p><b>Phone:</b> {client_row['phone'] or 'Not provided'}</p>
                    <p><b>Archived:</b> {'Yes' if client_row['archived'] else 'No'}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with notes_column:
            with st.container(border=True):
                st.subheader("General client notes")
                notes_value = str(client_row["general_notes"]).strip()
                st.write(notes_value or "No general notes recorded.")

        st.subheader("Meeting history")

        client_meetings = st.session_state.meetings[
            (st.session_state.meetings["client_id"] == selected_client_id)
            & (~st.session_state.meetings["archived"])
        ].copy()

        client_meetings["parsed_date"] = pd.to_datetime(
            client_meetings["meeting_date"],
            errors="coerce",
        )
        client_meetings = client_meetings.sort_values(
            by=["parsed_date", "meeting_time"],
            ascending=[False, False],
        )

        if client_meetings.empty:
            st.info("No active meeting records for this client.")
        else:
            for _, meeting in client_meetings.iterrows():
                with st.expander(
                    f"{parse_date(meeting['meeting_date']).strftime('%d %b %Y')} "
                    f"at {meeting['meeting_time']} — {meeting['meeting_type']}"
                ):
                    st.write(f"**Therapist:** {meeting['therapist']}")
                    st.write(f"**Status:** {meeting['status']}")
                    st.write("**Session notes**")
                    st.write(meeting["session_notes"] or "No notes recorded.")

                    if str(meeting.get("voice_transcription", "")).strip():
                        st.write("**Voice note transcription**")
                        st.write(meeting["voice_transcription"])

                    st.write("**Follow-up actions**")
                    st.write(
                        meeting["follow_up_actions"]
                        or "No follow-up actions recorded."
                    )
                    st.write("**Next steps**")
                    st.write(meeting["next_steps"] or "No next steps recorded.")


# =========================================================
# MEETING HISTORY
# =========================================================

elif page == "🕘 Meeting History":
    st.title("Meeting History")
    st.caption("Review fictional meetings and the notes attached to each session.")

    active_client_rows = st.session_state.clients[
        ~st.session_state.clients["archived"]
    ]

    client_filter_options = {"All clients": "All"}
    for _, row in active_client_rows.iterrows():
        client_filter_options[
            f"{row['client_id']} — {row['first_name']} {row['last_name']}"
        ] = row["client_id"]

    filter_client_column, filter_status_column, filter_archive_column = st.columns(
        [1.7, 1.1, 1]
    )

    with filter_client_column:
        meeting_client_label = st.selectbox(
            "Client",
            list(client_filter_options.keys()),
        )
        meeting_client_filter = client_filter_options[meeting_client_label]

    with filter_status_column:
        meeting_status_filter = st.selectbox(
            "Meeting status",
            ["All", "Scheduled", "Completed", "Cancelled"],
        )

    with filter_archive_column:
        include_archived_meetings = st.checkbox(
            "Show archived meetings",
            value=False,
        )

    meeting_view = st.session_state.meetings.copy()

    if not include_archived_meetings:
        meeting_view = meeting_view[~meeting_view["archived"]]

    if meeting_client_filter != "All":
        meeting_view = meeting_view[
            meeting_view["client_id"] == meeting_client_filter
        ]

    if meeting_status_filter != "All":
        meeting_view = meeting_view[
            meeting_view["status"] == meeting_status_filter
        ]

    meeting_view["parsed_date"] = pd.to_datetime(
        meeting_view["meeting_date"],
        errors="coerce",
    )
    meeting_view = meeting_view.sort_values(
        by=["parsed_date", "meeting_time"],
        ascending=[False, False],
    )

    if meeting_view.empty:
        st.info("No meeting records match these filters.")
    else:
        for _, meeting in meeting_view.iterrows():
            archive_text = " · Archived" if meeting["archived"] else ""
            with st.expander(
                f"{parse_date(meeting['meeting_date']).strftime('%d %b %Y')} "
                f"at {meeting['meeting_time']} — "
                f"{get_client_name(meeting['client_id'])}{archive_text}"
            ):
                st.write(f"**Meeting ID:** {meeting['meeting_id']}")
                st.write(f"**Type:** {meeting['meeting_type']}")
                st.write(f"**Therapist:** {meeting['therapist']}")
                st.write(f"**Status:** {meeting['status']}")
                st.divider()
                st.write("**Session notes**")
                st.write(meeting["session_notes"] or "No notes recorded.")

                if str(meeting.get("voice_transcription", "")).strip():
                    st.write("**Voice note transcription**")
                    st.write(meeting["voice_transcription"])

                st.write("**Follow-up actions**")
                st.write(
                    meeting["follow_up_actions"]
                    or "No follow-up actions recorded."
                )
                st.write("**Next steps**")
                st.write(meeting["next_steps"] or "No next steps recorded.")


# =========================================================
# ADD CLIENT
# =========================================================

elif page == "➕ Add Client":
    st.title("Add New Client")
    st.caption("Create a fictional demo client record.")

    if not can_edit:
        permission_message()
    else:
        with st.form("add_client_form", clear_on_submit=True):
            first_column, second_column = st.columns(2)

            with first_column:
                first_name = st.text_input("First name *")
                date_of_birth = st.date_input(
                    "Date of birth",
                    value=date(1990, 1, 1),
                    max_value=date.today(),
                )
                email = st.text_input("Email")
                status = st.selectbox("Status", ["Active", "Inactive"])

            with second_column:
                last_name = st.text_input("Last name *")
                phone = st.text_input("Phone")
                assigned_therapist = st.text_input(
                    "Assigned therapist *",
                    value="Dr Smith",
                )

            general_notes = st.text_area(
                "General client notes",
                height=130,
            )

            add_client_submitted = st.form_submit_button(
                "Add client",
                use_container_width=True,
            )

        if add_client_submitted:
            validation_errors = []

            if not first_name.strip():
                validation_errors.append("First name is required.")
            if not last_name.strip():
                validation_errors.append("Last name is required.")
            if not assigned_therapist.strip():
                validation_errors.append("Assigned therapist is required.")

            if validation_errors:
                for error in validation_errors:
                    st.error(error)
            else:
                client_id = next_record_id(
                    st.session_state.clients,
                    "client_id",
                    "C",
                )
                timestamp = now_text()

                new_client = pd.DataFrame(
                    [
                        {
                            "client_id": client_id,
                            "first_name": first_name.strip(),
                            "last_name": last_name.strip(),
                            "date_of_birth": date_of_birth.isoformat(),
                            "email": email.strip(),
                            "phone": phone.strip(),
                            "status": status,
                            "assigned_therapist": assigned_therapist.strip(),
                            "general_notes": general_notes.strip(),
                            "archived": False,
                            "created_at": timestamp,
                            "updated_at": timestamp,
                        }
                    ],
                    columns=CLIENT_COLUMNS,
                )

                st.session_state.clients = pd.concat(
                    [st.session_state.clients, new_client],
                    ignore_index=True,
                )
                add_audit(
                    "CREATED",
                    "Client",
                    client_id,
                    f"Created fictional client {first_name.strip()} {last_name.strip()}.",
                )
                st.success(f"Client {client_id} added successfully.")


# =========================================================
# ADD MEETING
# =========================================================

elif page == "📅 Add Meeting":
    st.title("Add Meeting and Session Notes")
    st.caption("Create a fictional appointment linked to a client record.")

    if not can_edit:
        permission_message()
    else:
        active_clients_for_meeting = st.session_state.clients[
            ~st.session_state.clients["archived"]
        ]

        if active_clients_for_meeting.empty:
            st.warning("Add an active client before creating a meeting.")
        else:
            client_options = {
                f"{row['client_id']} — {row['first_name']} {row['last_name']}": row[
                    "client_id"
                ]
                for _, row in active_clients_for_meeting.iterrows()
            }

            with st.form("add_meeting_form", clear_on_submit=True):
                selected_client_label = st.selectbox(
                    "Client *",
                    list(client_options.keys()),
                )
                selected_client_id = client_options[selected_client_label]

                first_column, second_column = st.columns(2)

                with first_column:
                    meeting_date = st.date_input(
                        "Meeting date *",
                        value=date.today(),
                    )
                    therapist = st.text_input(
                        "Therapist *",
                        value="Dr Smith",
                    )
                    meeting_status = st.selectbox(
                        "Status",
                        ["Scheduled", "Completed", "Cancelled"],
                    )

                with second_column:
                    meeting_time = st.time_input(
                        "Meeting time *",
                        value=time(10, 0),
                    )
                    meeting_type = st.selectbox(
                        "Meeting type",
                        [
                            "Initial consultation",
                            "Follow-up",
                            "Review",
                            "Emergency support",
                            "Other",
                        ],
                    )

                session_notes = st.text_area("Session notes", height=130)
                follow_up_actions = st.text_area(
                    "Follow-up actions",
                    height=100,
                )
                next_steps = st.text_area("Next steps", height=100)

                st.markdown("#### Optional voice note transcription")
                st.caption(
                    "Demo workflow: record or upload audio on the Voice Notes page, "
                    "then review and save the editable transcription to this meeting."
                )
                voice_transcription = st.text_area(
                    "Editable transcription",
                    height=100,
                    placeholder="Optional: paste reviewed transcription here.",
                )

                add_meeting_submitted = st.form_submit_button(
                    "Save meeting",
                    use_container_width=True,
                )

            if add_meeting_submitted:
                validation_errors = []

                if not therapist.strip():
                    validation_errors.append("Therapist is required.")

                if meeting_status == "Completed" and not session_notes.strip():
                    validation_errors.append(
                        "Completed meetings should include session notes."
                    )

                if validation_errors:
                    for error in validation_errors:
                        st.error(error)
                else:
                    meeting_id = next_record_id(
                        st.session_state.meetings,
                        "meeting_id",
                        "M",
                    )
                    timestamp = now_text()

                    new_meeting = pd.DataFrame(
                        [
                            {
                                "meeting_id": meeting_id,
                                "client_id": selected_client_id,
                                "meeting_date": meeting_date.isoformat(),
                                "meeting_time": meeting_time.strftime("%H:%M"),
                                "therapist": therapist.strip(),
                                "meeting_type": meeting_type,
                                "status": meeting_status,
                                "session_notes": session_notes.strip(),
                                "follow_up_actions": follow_up_actions.strip(),
                                "next_steps": next_steps.strip(),
                                "voice_transcription": voice_transcription.strip(),
                                "archived": False,
                                "created_at": timestamp,
                                "updated_at": timestamp,
                            }
                        ],
                        columns=MEETING_COLUMNS,
                    )

                    st.session_state.meetings = pd.concat(
                        [st.session_state.meetings, new_meeting],
                        ignore_index=True,
                    )
                    add_audit(
                        "CREATED",
                        "Meeting",
                        meeting_id,
                        f"Created {meeting_type.lower()} for {selected_client_id}.",
                    )
                    st.success(f"Meeting {meeting_id} saved successfully.")




# =========================================================
# VOICE NOTES
# =========================================================

elif page == "🎙️ Voice Notes":
    st.title("Voice Notes")
    st.caption(
        "Record or upload a fictional voice note, review the transcription, "
        "edit it if needed, and save it to the selected meeting."
    )

    if not can_edit:
        permission_message()
    else:
        active_meetings_for_voice = st.session_state.meetings[
            ~st.session_state.meetings["archived"]
        ].copy()

        if active_meetings_for_voice.empty:
            st.info("Create a meeting first before adding voice notes.")
        else:
            active_meetings_for_voice["parsed_date"] = pd.to_datetime(
                active_meetings_for_voice["meeting_date"],
                errors="coerce",
            )
            active_meetings_for_voice = active_meetings_for_voice.sort_values(
                by=["parsed_date", "meeting_time"],
                ascending=[False, False],
            )

            meeting_options = {
                (
                    f"{row['meeting_id']} — "
                    f"{parse_date(row['meeting_date']).strftime('%d %b %Y')} "
                    f"at {row['meeting_time']} — "
                    f"{get_client_name(row['client_id'])}"
                ): row["meeting_id"]
                for _, row in active_meetings_for_voice.iterrows()
            }

            selected_voice_meeting_label = st.selectbox(
                "Choose meeting",
                list(meeting_options.keys()),
                key="voice_meeting_selector",
            )
            selected_voice_meeting_id = meeting_options[
                selected_voice_meeting_label
            ]

            meeting_index = st.session_state.meetings.index[
                st.session_state.meetings["meeting_id"]
                == selected_voice_meeting_id
            ][0]
            selected_meeting = st.session_state.meetings.loc[meeting_index]

            with st.container(border=True):
                st.markdown('<h3 class="tf-panel-title">🎙 Record voice note</h3>', unsafe_allow_html=True)
                st.markdown(
                    '<p class="tf-panel-subtitle">This demo uses fictional data only. The transcription below is a simulated draft so the workflow can be tested safely.</p>',
                    unsafe_allow_html=True,
                )

                audio_file = st.audio_input(
                    "Record a fictional voice note",
                    key="voice_audio_input",
                )

                uploaded_audio = st.file_uploader(
                    "Or upload a fictional audio file",
                    type=["wav", "mp3", "m4a"],
                    key="voice_audio_upload",
                )

                if audio_file:
                    st.audio(audio_file)
                    st.success("Voice note recorded in the demo.")
                elif uploaded_audio:
                    st.audio(uploaded_audio)
                    st.success("Voice note uploaded in the demo.")

                existing_transcription = str(
                    selected_meeting.get("voice_transcription", "")
                ).strip()

                if not existing_transcription and (audio_file or uploaded_audio):
                    existing_transcription = (
                        "Demo transcription: Client discussed current progress, "
                        "main concerns, and possible next steps. Therapist should "
                        "review this text, correct any mistakes, and save it to the "
                        "meeting record."
                    )

                if not existing_transcription:
                    existing_transcription = (
                        "Demo transcription area. Record or upload fictional audio, "
                        "or type the transcription manually here."
                    )

                reviewed_transcription = st.text_area(
                    "Review and edit transcription before saving",
                    value=existing_transcription,
                    height=220,
                    key=f"voice_transcription_{selected_voice_meeting_id}",
                )

                if st.button(
                    "Save transcription to selected meeting",
                    use_container_width=True,
                    key="save_voice_transcription",
                ):
                    save_voice_transcription_to_meeting(
                        selected_voice_meeting_id,
                        reviewed_transcription,
                    )

            with st.container(border=True):
                st.subheader("Selected meeting preview")
                render_appointment_card(selected_meeting, show_date=True)
                st.write("**Current session notes**")
                st.write(selected_meeting["session_notes"] or "No session notes recorded.")
                st.write("**Saved voice transcription**")
                st.write(
                    selected_meeting.get("voice_transcription", "")
                    or "No voice transcription saved yet."
                )


# =========================================================
# EDIT RECORDS
# =========================================================

elif page == "✏️ Edit Records":
    st.title("Edit and Archive Records")
    st.caption(
        "Update fictional client and meeting records. Archiving preserves history."
    )

    if not can_edit:
        permission_message()
    else:
        edit_client_tab, edit_meeting_tab, archive_tab = st.tabs(
            ["Edit client", "Edit meeting", "Archive records"]
        )

        with edit_client_tab:
            editable_clients = st.session_state.clients[
                ~st.session_state.clients["archived"]
            ]

            if editable_clients.empty:
                st.info("There are no active client records to edit.")
            else:
                client_options = {
                    f"{row['client_id']} — {row['first_name']} {row['last_name']}": row[
                        "client_id"
                    ]
                    for _, row in editable_clients.iterrows()
                }

                edit_client_label = st.selectbox(
                    "Choose client",
                    list(client_options.keys()),
                    key="edit_client_selector",
                )
                edit_client_id = client_options[edit_client_label]
                client_index = st.session_state.clients.index[
                    st.session_state.clients["client_id"] == edit_client_id
                ][0]
                client_record = st.session_state.clients.loc[client_index]

                with st.form(f"edit_client_form_{edit_client_id}"):
                    first_column, second_column = st.columns(2)

                    with first_column:
                        edit_first_name = st.text_input(
                            "First name",
                            value=str(client_record["first_name"]),
                        )
                        edit_dob = st.date_input(
                            "Date of birth",
                            value=parse_date(client_record["date_of_birth"]),
                            max_value=date.today(),
                        )
                        edit_email = st.text_input(
                            "Email",
                            value=str(client_record["email"]),
                        )
                        edit_status = st.selectbox(
                            "Status",
                            ["Active", "Inactive"],
                            index=0
                            if client_record["status"] == "Active"
                            else 1,
                        )

                    with second_column:
                        edit_last_name = st.text_input(
                            "Last name",
                            value=str(client_record["last_name"]),
                        )
                        edit_phone = st.text_input(
                            "Phone",
                            value=str(client_record["phone"]),
                        )
                        edit_assigned_therapist = st.text_input(
                            "Assigned therapist",
                            value=str(client_record["assigned_therapist"]),
                        )

                    edit_general_notes = st.text_area(
                        "General client notes",
                        value=str(client_record["general_notes"]),
                        height=140,
                    )

                    update_client_submitted = st.form_submit_button(
                        "Save client changes",
                        use_container_width=True,
                    )

                if update_client_submitted:
                    if (
                        not edit_first_name.strip()
                        or not edit_last_name.strip()
                        or not edit_assigned_therapist.strip()
                    ):
                        st.error(
                            "First name, last name, and assigned therapist are required."
                        )
                    else:
                        updates = {
                            "first_name": edit_first_name.strip(),
                            "last_name": edit_last_name.strip(),
                            "date_of_birth": edit_dob.isoformat(),
                            "email": edit_email.strip(),
                            "phone": edit_phone.strip(),
                            "status": edit_status,
                            "assigned_therapist": edit_assigned_therapist.strip(),
                            "general_notes": edit_general_notes.strip(),
                            "updated_at": now_text(),
                        }

                        for column_name, value in updates.items():
                            st.session_state.clients.at[
                                client_index,
                                column_name,
                            ] = value

                        add_audit(
                            "UPDATED",
                            "Client",
                            edit_client_id,
                            "Updated client details and/or general notes.",
                        )
                        st.success(
                            f"Client {edit_client_id} updated successfully."
                        )

        with edit_meeting_tab:
            editable_meetings = st.session_state.meetings[
                ~st.session_state.meetings["archived"]
            ]

            if editable_meetings.empty:
                st.info("There are no active meeting records to edit.")
            else:
                meeting_options = {
                    (
                        f"{row['meeting_id']} — "
                        f"{parse_date(row['meeting_date']).strftime('%d %b %Y')} — "
                        f"{get_client_name(row['client_id'])}"
                    ): row["meeting_id"]
                    for _, row in editable_meetings.iterrows()
                }

                edit_meeting_label = st.selectbox(
                    "Choose meeting",
                    list(meeting_options.keys()),
                    key="edit_meeting_selector",
                )
                edit_meeting_id = meeting_options[edit_meeting_label]
                meeting_index = st.session_state.meetings.index[
                    st.session_state.meetings["meeting_id"] == edit_meeting_id
                ][0]
                meeting_record = st.session_state.meetings.loc[meeting_index]

                clients_for_edit = st.session_state.clients.copy()

                edit_client_options = {
                    (
                        f"{row['client_id']} — {row['first_name']} {row['last_name']}"
                        f"{' (archived)' if row['archived'] else ''}"
                    ): row["client_id"]
                    for _, row in clients_for_edit.iterrows()
                }

                client_labels = list(edit_client_options.keys())
                current_client_label = next(
                    (
                        label
                        for label, client_id in edit_client_options.items()
                        if client_id == meeting_record["client_id"]
                    ),
                    client_labels[0],
                )

                with st.form(f"edit_meeting_form_{edit_meeting_id}"):
                    edit_selected_client_label = st.selectbox(
                        "Client",
                        client_labels,
                        index=client_labels.index(current_client_label),
                    )

                    first_column, second_column = st.columns(2)

                    with first_column:
                        edit_meeting_date = st.date_input(
                            "Meeting date",
                            value=parse_date(meeting_record["meeting_date"]),
                        )
                        edit_therapist = st.text_input(
                            "Therapist",
                            value=str(meeting_record["therapist"]),
                        )
                        status_options = [
                            "Scheduled",
                            "Completed",
                            "Cancelled",
                        ]
                        edit_meeting_status = st.selectbox(
                            "Status",
                            status_options,
                            index=status_options.index(
                                meeting_record["status"]
                            )
                            if meeting_record["status"] in status_options
                            else 0,
                        )

                    with second_column:
                        edit_meeting_time = st.time_input(
                            "Meeting time",
                            value=parse_time(meeting_record["meeting_time"]),
                        )
                        type_options = [
                            "Initial consultation",
                            "Follow-up",
                            "Review",
                            "Emergency support",
                            "Other",
                        ]
                        edit_meeting_type = st.selectbox(
                            "Meeting type",
                            type_options,
                            index=type_options.index(
                                meeting_record["meeting_type"]
                            )
                            if meeting_record["meeting_type"] in type_options
                            else len(type_options) - 1,
                        )

                    edit_session_notes = st.text_area(
                        "Session notes",
                        value=str(meeting_record["session_notes"]),
                        height=140,
                    )
                    edit_follow_up = st.text_area(
                        "Follow-up actions",
                        value=str(meeting_record["follow_up_actions"]),
                        height=100,
                    )
                    edit_next_steps = st.text_area(
                        "Next steps",
                        value=str(meeting_record["next_steps"]),
                        height=100,
                    )

                    edit_voice_transcription = st.text_area(
                        "Voice note transcription",
                        value=str(meeting_record.get("voice_transcription", "")),
                        height=120,
                        help="Editable transcription reviewed by the therapist before saving.",
                    )

                    update_meeting_submitted = st.form_submit_button(
                        "Save meeting changes",
                        use_container_width=True,
                    )

                if update_meeting_submitted:
                    if not edit_therapist.strip():
                        st.error("Therapist is required.")
                    elif (
                        edit_meeting_status == "Completed"
                        and not edit_session_notes.strip()
                    ):
                        st.error(
                            "Completed meetings should include session notes."
                        )
                    else:
                        updates = {
                            "client_id": edit_client_options[
                                edit_selected_client_label
                            ],
                            "meeting_date": edit_meeting_date.isoformat(),
                            "meeting_time": edit_meeting_time.strftime("%H:%M"),
                            "therapist": edit_therapist.strip(),
                            "meeting_type": edit_meeting_type,
                            "status": edit_meeting_status,
                            "session_notes": edit_session_notes.strip(),
                            "follow_up_actions": edit_follow_up.strip(),
                            "next_steps": edit_next_steps.strip(),
                            "voice_transcription": edit_voice_transcription.strip(),
                            "updated_at": now_text(),
                        }

                        for column_name, value in updates.items():
                            st.session_state.meetings.at[
                                meeting_index,
                                column_name,
                            ] = value

                        add_audit(
                            "UPDATED",
                            "Meeting",
                            edit_meeting_id,
                            "Updated appointment details and/or session notes.",
                        )
                        st.success(
                            f"Meeting {edit_meeting_id} updated successfully."
                        )

        with archive_tab:
            if not can_archive:
                st.warning(
                    "Only the Admin demo role can archive records. "
                    "Therapists can add and edit records."
                )
            else:
                st.info(
                    "Archive preserves the record and its audit history. "
                    "Nothing is permanently deleted."
                )

                client_archive_column, meeting_archive_column = st.columns(2)

                with client_archive_column:
                    st.subheader("Archive client")
                    archivable_clients = st.session_state.clients[
                        ~st.session_state.clients["archived"]
                    ]

                    if archivable_clients.empty:
                        st.info("There are no active clients to archive.")
                    else:
                        archive_client_options = {
                            f"{row['client_id']} — {row['first_name']} {row['last_name']}": row[
                                "client_id"
                            ]
                            for _, row in archivable_clients.iterrows()
                        }
                        archive_client_label = st.selectbox(
                            "Choose client to archive",
                            list(archive_client_options.keys()),
                            key="archive_client_selector",
                        )
                        archive_client_id = archive_client_options[
                            archive_client_label
                        ]
                        archive_related_meetings = st.checkbox(
                            "Also archive this client's active meetings",
                            value=True,
                        )

                        if st.button(
                            "Archive client",
                            key="archive_client_button",
                            use_container_width=True,
                        ):
                            client_index = st.session_state.clients.index[
                                st.session_state.clients["client_id"]
                                == archive_client_id
                            ][0]
                            st.session_state.clients.at[
                                client_index,
                                "archived",
                            ] = True
                            st.session_state.clients.at[
                                client_index,
                                "updated_at",
                            ] = now_text()

                            archived_meeting_count = 0
                            if archive_related_meetings:
                                mask = (
                                    st.session_state.meetings["client_id"]
                                    == archive_client_id
                                ) & (~st.session_state.meetings["archived"])
                                archived_meeting_count = int(mask.sum())
                                st.session_state.meetings.loc[
                                    mask,
                                    "archived",
                                ] = True
                                st.session_state.meetings.loc[
                                    mask,
                                    "updated_at",
                                ] = now_text()

                            add_audit(
                                "ARCHIVED",
                                "Client",
                                archive_client_id,
                                (
                                    "Archived client record. "
                                    f"Related meetings archived: {archived_meeting_count}."
                                ),
                            )
                            st.success(
                                f"Client {archive_client_id} archived."
                            )
                            st.rerun()

                with meeting_archive_column:
                    st.subheader("Archive meeting")
                    archivable_meetings = st.session_state.meetings[
                        ~st.session_state.meetings["archived"]
                    ]

                    if archivable_meetings.empty:
                        st.info("There are no active meetings to archive.")
                    else:
                        archive_meeting_options = {
                            (
                                f"{row['meeting_id']} — "
                                f"{parse_date(row['meeting_date']).strftime('%d %b %Y')} — "
                                f"{get_client_name(row['client_id'])}"
                            ): row["meeting_id"]
                            for _, row in archivable_meetings.iterrows()
                        }
                        archive_meeting_label = st.selectbox(
                            "Choose meeting to archive",
                            list(archive_meeting_options.keys()),
                            key="archive_meeting_selector",
                        )
                        archive_meeting_id = archive_meeting_options[
                            archive_meeting_label
                        ]

                        if st.button(
                            "Archive meeting",
                            key="archive_meeting_button",
                            use_container_width=True,
                        ):
                            meeting_index = st.session_state.meetings.index[
                                st.session_state.meetings["meeting_id"]
                                == archive_meeting_id
                            ][0]
                            st.session_state.meetings.at[
                                meeting_index,
                                "archived",
                            ] = True
                            st.session_state.meetings.at[
                                meeting_index,
                                "updated_at",
                            ] = now_text()

                            add_audit(
                                "ARCHIVED",
                                "Meeting",
                                archive_meeting_id,
                                "Archived meeting record.",
                            )
                            st.success(
                                f"Meeting {archive_meeting_id} archived."
                            )
                            st.rerun()


# =========================================================
# AUDIT LOG
# =========================================================

elif page == "🧾 Audit Log":
    st.title("Audit Log")
    st.caption(
        "A demonstration of traceability for record creation, updates, and archiving."
    )

    if role != "Admin":
        st.error("Only the Admin demo role can view the audit log.")
    else:
        action_column, record_column = st.columns(2)

        with action_column:
            action_values = ["All"] + sorted(
                st.session_state.audit_log["action"].dropna().unique().tolist()
            )
            selected_action = st.selectbox(
                "Action",
                action_values,
            )

        with record_column:
            record_values = ["All"] + sorted(
                st.session_state.audit_log[
                    "record_type"
                ].dropna().unique().tolist()
            )
            selected_record_type = st.selectbox(
                "Record type",
                record_values,
            )

        audit_view = st.session_state.audit_log.copy()

        if selected_action != "All":
            audit_view = audit_view[
                audit_view["action"] == selected_action
            ]

        if selected_record_type != "All":
            audit_view = audit_view[
                audit_view["record_type"] == selected_record_type
            ]

        audit_view = audit_view.sort_values(
            by="timestamp",
            ascending=False,
        )

        st.dataframe(
            audit_view,
            use_container_width=True,
            hide_index=True,
        )

        st.info(
            "For this MVP, data is stored in Streamlit session state and resets "
            "when the app session is cleared. Supabase/PostgreSQL can be added "
            "later for persistent storage and real authentication."
        )
