# Codim.online Course Consultant Bot (RAG)

A Telegram consultant for the online programming school **Codim.online**. Parents, kids and teachers describe their situation in free text ("my son is 10, loves Minecraft, never coded before") and the bot recommends specific courses, explains why they fit, links to demo lessons and shows pricing. Answers are grounded in a vector knowledge base of the school's courses.

Try it: [@codimonlinebot](https://t.me/codimonlinebot)

<p>
  <img width="320" alt="Screenshot 1" src="https://github.com/user-attachments/assets/74113b9d-2491-49c1-8852-54442487f29b" />
  <img width="320" alt="Screenshot 2" src="https://github.com/user-attachments/assets/1509866c-eb05-485c-983f-ae89d9b22600" />
</p>

## Features

**For parents and students**
- Understands free-form Russian text and extracts age, prior experience (Scratch, Python…) and interests (games, AI, bots, 3D, design, robotics)
- Recommends concrete courses with a plain-language description, benefits, number of lessons and target age / level
- Direct links to course pages and demo lessons, subscription and PRO pricing
- Compares courses (e.g. Scratch vs Minecraft vs Roblox) and explains the programme structure

**For teachers**
- Separate "I'm a teacher" mode: group age, students' level, desired stack
- Suggests ready-made courses and teaching materials for offline and online classes
- Consultation requests are sent to managers

**Under the hood**
- Retrieval-augmented generation: course descriptions are split by headers, embedded with OpenAI embeddings and stored in a FAISS index; relevant chunks are injected into GPT-4o prompts
- Rule-based filters by age and experience on top of semantic search
- aiogram FSM for multi-step dialogs, follow-up reminders, manager hand-off
- Dialog logs and applications are mirrored to a private Telegram chat; optional Google Sheets export

## Architecture

```
user message ─► aiogram FSM ─► intent: parent / teacher / question
                                   │
          FAISS retriever ◄── courses knowledge base (bot/docs/courses_table.txt)
                                   │ top-k chunks + age/experience rules
                                   ▼
                    GPT-4o prompt (bot/prompts/*.md) ─► answer with links and prices
                                   │
                 log / application ─► managers chat (+ Google Sheets)
```

## Tech stack

Python 3.12, aiogram 3, OpenAI API (GPT-4o, embeddings), LangChain, FAISS, gspread, Docker.

## Run locally

```bash
git clone https://github.com/prokhorzsk/Online-School-Consultant.git
cd Online-School-Consultant
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # set BOT_TOKEN and OPENAI_API_KEY
python -m bot.main
```

The FAISS index is already built and stored in `bot/data/knowledge_chunks.db/`. After editing `bot/docs/courses_table.txt` rebuild it:

```bash
python -c "from bot.services.search_engine import create_vector_db; create_vector_db()"
```

Google Sheets export is optional: put a service account key at `bot/services/credentials.json` and fill in the sheet IDs in `.env`.

### Docker

```bash
docker build -t codim-bot .
docker run --env-file .env codim-bot
```

## Security

- **Anti-flood middleware** (`bot/throttling.py`): per-user rate limit and a 2,000-character cap on messages that go into GPT prompts — protects the OpenAI budget from spam and prompt stuffing; admins are exempt
- **Admin-only `/sendto`** checks the sender against `ADMINS`
- **No markup injection**: messages with user-supplied names are sent to the managers' chat as plain text or with escaped Markdown
- **Secrets** (bot token, OpenAI key, Google credentials) only in environment variables
- Tests: `pytest tests/`

## Configuration

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `OPENAI_API_KEY` | OpenAI API key (chat + embeddings) |
| `ADMINS` | Telegram IDs allowed to use `/sendto` |
| `APPLICATION_CHAT_ID` | Chat for dialog logs and applications (`/chatid` prints the ID of a chat) |
| `MANAGER_CHAT_ID` | Chat for "call a manager" requests |
| `CREDENTIALS_PATH`, `MAIN_SHEET_ID`, `COURSES_SHEET_ID`, `TARIFFS_SHEET_ID` | Optional Google Sheets integration |

## Project structure

```
bot/
  main.py                     # entry point
  config.py                   # settings from .env
  handlers/                   # dialog, course selection, generator agent
  services/
    search_engine.py          # FAISS retriever and course filters
    gpt_engine.py             # OpenAI client
    course_logic.py, course_descriptions.py
    sheets.py                 # Google Sheets export
  prompts/                    # system prompts
  docs/courses_table.txt      # knowledge base source
  data/knowledge_chunks.db/   # FAISS index
```

## License

Source-available for portfolio review — see [LICENSE.md](LICENSE.md).
