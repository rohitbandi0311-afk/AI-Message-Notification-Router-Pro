<div align="center">

<img src="assets/router-hero.svg" alt="AI Message Notification Router Pro animated project banner" width="100%"/>

# 📩 AI Message Notification Router Pro

### Classify. Prioritize. Route.

**A lightweight Python and Streamlit prototype that sorts message text into High Priority, Normal, or Spam categories.**

[📂 Repository](https://github.com/rohitbandi0311-afk/AI-Message-Notification-Router-Pro)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Prototype-orange?style=for-the-badge)

</div>

---

## 🎯 What it does

Important messages can get buried among everyday notifications and unwanted promotional texts. This project demonstrates a simple message-triage workflow: enter a message, analyse its text, and display a category with a visual alert.

## ⚡ Classification categories

<details>
<summary><strong>🔴 High Priority</strong> — urgent or important terms detected</summary>

The current rule engine checks for terms such as `urgent`, `asap`, `emergency`, `deadline`, `meeting`, `interview`, `payment`, `security`, `otp`, `verification`, and `bank`.
</details>

<details>
<summary><strong>🟢 Normal</strong> — no configured urgent or spam term found</summary>

If neither the spam-word nor urgent-word rules match, the message is labelled Normal.
</details>

<details>
<summary><strong>🚫 Spam</strong> — configured spam terms detected</summary>

The current rule engine checks for terms such as `lottery`, `winner`, `free money`, `casino`, `crypto`, `claim prize`, and `offer`.
</details>

## 🧭 How it works

```mermaid
flowchart TD
    A["💬 Enter message text"] --> B["Convert text to lowercase"]
    B --> C{"Spam keyword found?"}
    C -- Yes --> D["🚫 Spam"]
    C -- No --> E{"Urgent keyword found?"}
    E -- Yes --> F["🔴 High Priority"]
    E -- No --> G["🟢 Normal"]
    D --> H["Display category, score and alert"]
    F --> H
    G --> H
```

## 🖥️ Streamlit dashboard

The dashboard in `dashboard/streamlit_app.py` provides:

- A text area for entering a message
- An **Analyze Message** action
- Priority, confidence-score and alert-color metrics
- A category-specific visual alert
- The original message for review

## 🛠️ Technology

| Component | Technology |
|---|---|
| Language | Python |
| Dashboard | Streamlit |
| Classification | Custom keyword/rule-based `PriorityEngine` |
| UI feedback | Streamlit metrics, alerts and columns |
| Version control | Git and GitHub |

## 🚀 Run locally

### 1. Clone the repository

```bash
git clone https://github.com/rohitbandi0311-afk/AI-Message-Notification-Router-Pro.git
cd AI-Message-Notification-Router-Pro
```

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Streamlit

```bash
python -m pip install streamlit
```

### 4. Launch the dashboard

```bash
streamlit run dashboard/streamlit_app.py
```

Streamlit will print a local URL in the terminal (normally `http://localhost:8501`). Open it in your browser.

> The current `requirements.txt` is empty, so the install command above installs the dashboard dependency directly. Add pinned dependencies to that file when the project dependency set is finalized.

## 🧪 Try sample messages

| Example input | Expected category | Why |
|---|---|---|
| `Emergency: please call me ASAP` | High | Contains urgent terms |
| `You won a lottery! Claim prize now` | Spam | Contains spam terms |
| `Lunch at the usual place today?` | Normal | No configured terms match |

These are illustrative examples based on the current keyword rules, not a measured evaluation dataset.

## ⚠️ Important: current prototype limitations

- **This version uses keyword rules, not a trained machine-learning model or an LLM.** The `PriorityEngine` checks whether configured words or phrases occur in the message.
- The displayed scores (0.95, 0.98 and 0.70) are fixed values assigned by the current rules. They are not calibrated probabilities or measured model confidence.
- Classification depends on exact configured terms and can miss context, sarcasm, spelling variations, other languages and new spam patterns.
- A message containing a keyword may be classified incorrectly when that word is used in a harmless context.
- The current Streamlit dashboard analyses text manually entered by the user. It does not connect to WhatsApp, read notifications in the background, or send notifications to a device.
- The project should be treated as an educational prototype, not a production security or notification-filtering service.

## 🔭 Future roadmap

- Build and evaluate a labelled message dataset
- Compare rule-based classification with a trained text-classification model
- Add context-aware classification and multilingual support
- Add configurable user rules and category controls
- Explore opt-in notification integrations with clear privacy permissions
- Add unit tests and report precision, recall and confusion-matrix results

## 👨‍💻 Author

**Rohith Bandi · Thedevodyssey**

[GitHub Profile](https://github.com/rohitbandi0311-afk)

---

<div align="center">

*Make important messages easier to notice.*

</div>
