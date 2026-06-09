# Platform System Application Flow Mapping

The application switches views based on the dynamic state parameter initialized inside `st.session_state.page`. 

```text
                     ┌───────────────────────────┐
                     │        page_home.py       │
                     │  (Public Marketing Hub)   │
                     └─────────────┬─────────────┘
                                   │
                                   ▼ [Launch Button]
                     ┌───────────────────────────┐
                     │     page_login_gate.py    │
                     │   (Role Selection split)  │
                     └──────┬─────────────┬──────┘
                            │             │
    [Manager Route Select]  │             │  [Driver Route Select]
                            ▼             ▼
  ┌──────────────────────────┐           ┌──────────────────────────┐
  │ Match Credentials Step   │           │ Input Aadhaar Text Info  │
  └─────────────┬────────────┘           └─────────────┬────────────┘
                │                                      │
                ▼ [Sends SMTP 60s Token]               ▼ [Triggers Camera Input]
  ┌──────────────────────────┐           ┌──────────────────────────┐
  │ Verify 6-Digit Code Box  │           │ Computer-Vision Facial   │
  └─────────────┬────────────┘           │ Identity Profile Check   │
                │                                      │
                ▼ [Authentication Pass]                ▼ [Scan Complete Match]
  ┌──────────────────────────┐           ┌──────────────────────────┐
  │     page_manager.py      │           │      page_driver.py      │
  │  (Admin Portal Dashboard)│           │ (Tactical Cabin Monitor) │
  └──────────────────────────┘           └──────────────────────────┘