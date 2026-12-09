# Lesson plan — Data apps, databases and Streamlit

## Shape of this block

**Four 90-minute sessions** for beginner analysts, using the existing `titanic.csv` throughout. This follows the previous EDA work deliberately: students ask the same sensible questions about a familiar dataset, but learn when automation, databases and small apps help.

The content is too broad for one session without turning into a sequence of disconnected demos. The sequence below keeps one idea per session and ends with a small, usable Streamlit project.

| Session | Main outcome | Topics covered |
| --- | --- | --- |
| 1 | Use a profiling report critically and plan a useful dashboard | Quick EDA: YData Profiling; data app vs ML API; dashboard principles; quiz |
| 2 | Explain how data is stored and retrieve it with SQL | What data is; storage; need for databases; relational vs non-relational data; modelling data; SQL; quiz |
| 3 | Turn a dashboard plan into a first Streamlit page | Dashboard planning; IDE and Streamlit; Streamlit dashboard |
| 4 | Finish a small multi-page data app | Streamlit multi-page; Streamlit calculator |

## Delivery decisions

- **Keep the old café-style notebook format** for YData Profiling and SQL: clear parts, empty task cells, then one `✅ Solutions` section at the end. It suits investigation and query-writing.
- **Use ordinary Python files for Streamlit**, not a notebook. Students should run the app with `streamlit run streamlit_app.py`, edit a file in their IDE and see the browser refresh. That change of working environment is an important part of the lesson, not a technical nuisance.
- **Do not embed YData Profiling inside the Streamlit app.** Use YData in the notebook to generate a report and export it as HTML. Then build a deliberately small dashboard from the questions that survived human judgement. The old Streamlit integration documented by YData applies only to YData Profiling versions 3.6.2 and earlier, so it is not a sound starting point for a new beginner exercise.
- **Teach MongoDB as a data-modelling comparison, not an installation task.** A local Mongo server, cloud account and authentication would consume the learning time. Students can still understand documents, embedding, references and the relational/non-relational trade-off before they ever use MongoDB in production.
- **Use SQLite for the SQL notebook.** It is built into Python, needs no server or account, and lets every student run real `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY` and `JOIN` queries.

## Shared learning outcomes

By the end of the block, students can:

1. Generate and question an automated EDA report rather than treating it as an answer.
2. Distinguish a human-facing data app from an ML API.
3. Explain why a database is useful, and choose a relational table or document-style model for a simple use case.
4. Sketch a small data model and write readable SQL against it.
5. Plan a dashboard around an audience question rather than a collection of charts.
6. Build and run a small Streamlit app with filters, metrics, charts, a second page and a calculator.

## Materials to prepare once

- `titanic.csv` beside each notebook/app; retain the missing `age` and `embarked` values so students can recognise the same data-quality issues from earlier weeks.
- A pre-generated `titanic_report.html` as a fallback for Session 1. Generating a profile can take longer on some student machines.
- The existing `tips.csv` can be used for the calculator if preferred, but Titanic keeps the dashboard story cleaner. The calculator itself can use entered values only.
- Students need VS Code (or their usual Python IDE), a working project virtual environment, and a terminal.
- Install before Session 1: `ydata-profiling` in the notebook environment. Install before Session 3: `streamlit`, `pandas`, `matplotlib` and `seaborn` in the project environment.

## Proposed teaching files

These are the follow-on teaching materials this plan is designed to support.

| File | Purpose | Format |
| --- | --- | --- |
| `ydata_profiling_eda_challenge.ipynb` | Generate, inspect and challenge a Titanic profiling report | Café-style notebook |
| `data_storage_sql_challenge.ipynb` | Model orders/customers, load SQLite tables and write queries | Café-style notebook |
| `streamlit_titanic_dashboard/streamlit_app.py` | App entry point and home dashboard | Python file |
| `streamlit_titanic_dashboard/pages/1_Explorer.py` | Filterable exploration page | Python file |
| `streamlit_titanic_dashboard/pages/2_Tip_Calculator.py` | Input widgets and calculations | Python file |
| `titanic.csv` | Shared notebook and app data; kept at the repository root | CSV |

Use the simple `pages/` directory approach for the first multi-page app. It makes the relationship between files and pages visible immediately; students can progress to `st.navigation` later if they need custom routing.

---

# Session 1 — Quick EDA, data apps and dashboard principles

## Instructor goal

Show that a profiling report is a fast first look, not a conclusion. Students should leave able to turn one finding into a dashboard question for a specific person.

## Run sheet (90 minutes)

| Time | Activity | Instructor notes |
| --- | --- | --- |
| 0–8 | Reconnect to the Titanic EDA | Ask: “What did we already know about this dataset before today?” Capture missing ages, passenger class and survival as familiar anchors. Set four repeatable EDA questions: What is here? What is missing? How do groups differ? What needs checking? |
| 8–18 | What YData Profiling does | Live-generate or open the prepared report. Point out dataset overview, variable types, missingness, distributions, duplicates and correlations. Say explicitly: it can flag a pattern; it cannot know whether a pattern matters or whether a field is suitable for a decision. |
| 18–35 | Notebook Parts 1–3: generate and inspect | Pairs run the setup, load Titanic, create `ProfileReport`, view it and export HTML. Their task is to write down three findings and label each as **check**, **possible insight** or **not useful yet**. |
| 35–45 | Notebook Part 4: challenge the report | Use the duplicate warning as the worked example. With a limited set of Titanic columns, rows can look duplicated while representing different passengers. Ask what extra identifier or source knowledge would be needed before deleting anything. |
| 45–57 | Data app vs ML API | Card-sort activity: classify a filterable public dashboard, a loan-risk endpoint returning a score, a spreadsheet, and a recommender used inside a shopping app. A **data app** helps a person explore data; an **ML API** is a program-to-program service that accepts defined inputs and returns a prediction or other model output. Both may use the same data, but have different users and contracts. |
| 57–70 | Dashboard principles mini-critique | Show a deliberately cluttered dashboard or rough sketch. Ask students to identify the intended audience, the one question, the visual hierarchy, chart/data fit, labels/units, and whether every filter earns its place. Emphasise that a dashboard is not a report with every chart available. |
| 70–82 | Dashboard question canvas | In pairs, choose one user: a museum educator, a shipping manager, or a fictional Titanic archive curator. Write: “They need to know ___ so that they can ___.” Then choose two metrics, one comparison chart and one filter. No code yet. |
| 82–90 | Quiz and exit ticket | Run the short quiz below. Exit ticket: one report finding they would investigate manually before publishing. |

## Notebook scope: `ydata_profiling_eda_challenge.ipynb`

1. **Setup and first look** — load Titanic; use `shape`, `head`, `info` and `isna().sum()` before automating anything.
2. **Make a profile** — create a `ProfileReport`, display it in the notebook and export `titanic_report.html`.
3. **Read the report** — find a type issue, a missing-data issue, a distribution worth checking and a possible duplicate issue.
4. **Automation needs judgement** — explain why a warning is not an instruction; compare the report with a small `groupby` from the earlier Pandas work.
5. **From finding to dashboard question** — turn one useful finding into an audience, decision and chart choice.

Keep the task cells short and let the report do the heavy visual work. The learning is in the written judgement, not in making students wait for a large report to render.

## Session 1 quiz

1. A profile says a column has 177 missing values. What is the next useful question before replacing or deleting them?
2. A website lets a manager filter sales by region and month. Is it a data app or an ML API, and why?
3. A service receives customer details and returns a churn probability to another application. Is it a data app or an ML API, and why?
4. Name one reason a pie chart might be a poor choice for a dashboard.
5. Which matters more: adding a sixth chart, or making the dashboard's audience and decision clear? Explain in one sentence.

**Fast finish:** Start the dashboard canvas early. **If time is tight:** demo the profile instead of having every student generate it; do not cut the judgement and dashboard-planning discussion.

---

# Session 2 — What data is, databases and SQL

## Instructor goal

Give students a concrete mental model: data has a structure, storage choices create trade-offs, and SQL is a way of asking questions of related tables.

## Run sheet (90 minutes)

| Time | Activity | Instructor notes |
| --- | --- | --- |
| 0–8 | Retrieval warm-up | Ask students to name the data formats they have already used: CSV, DataFrame, spreadsheet and Python list/dictionary. Use this to distinguish **data** from the tool currently showing it. |
| 8–20 | What is data, and how is it stored? | Demonstrate the same tiny customer/order information as a table, CSV, JSON document and database tables. Name values, fields, records, types, IDs and metadata. Do not present one format as universally best. |
| 20–32 | Why databases exist | Pose a spreadsheet problem: two people edit the same sales data; customer address repeats on every order; a large table is slow to search; a bad edit breaks a report. Introduce reliable storage, shared access, constraints, querying and reduced repetition. |
| 32–48 | Relational vs non-relational | Use the same order story twice. Relational: `customers`, `orders`, `order_items`, linked by keys. Document-style: an order document contains its shipping address and items. Relational is strong for consistent relationships and joins; a document model can suit records normally read together or data whose shape varies. “Non-relational” does not mean “unstructured” or “no rules.” |
| 48–62 | Modelling data activity | Pairs model a simple food-delivery service: entities, fields, primary keys, foreign keys and one-to-many relationships. Keep it on paper/whiteboard first. Ask what happens if an address changes, and which information must not be duplicated. |
| 62–82 | SQL notebook: query real tables | Use SQLite to create a small `passengers` table and a three-row `ports` lookup. Progress from `SELECT` and `WHERE` to `GROUP BY`, `ORDER BY` and a `LEFT JOIN`. Tie every query to the Pandas equivalent they recognise. |
| 82–90 | Quiz and exit query | Students answer a short quiz and write one SQL query in plain English before translating it to SQL. |

## Notebook scope: `data_storage_sql_challenge.ipynb`

Use `sqlite3` and `pandas` only. Build it around a small, clean subset of Titanic so query results are understandable.

1. **From CSV to a table** — load Titanic, select a few columns and save to an in-memory SQLite database.
2. **Ask for columns and rows** — `SELECT`, `FROM`, `WHERE`, aliases and `LIMIT`.
3. **Summarise groups** — `COUNT`, `AVG`, `GROUP BY`, `ORDER BY`; compare one query with the equivalent Pandas `groupby`.
4. **Use a second table** — create a port-code lookup and practise a `LEFT JOIN`. Count rows before and after, reinforcing the silent-row-loss lesson from Pandas.
5. **Model the data** — label a primary key and foreign key; answer where a document model could be more convenient.
6. **MongoDB translation, no server required** — show one order as JSON. Students decide whether to embed `items` and `shipping_address`, and when to reference a separate customer document. They should explain the choice, not memorise MongoDB commands.

### Core SQL target

Students should leave able to read and adapt a query of this shape:

```sql
SELECT pclass, COUNT(*) AS passengers, AVG(fare) AS average_fare
FROM passengers
WHERE fare IS NOT NULL
GROUP BY pclass
ORDER BY average_fare DESC;
```

## Session 2 quiz

1. What problem can a primary key solve?
2. In a one-to-many customer/order relationship, where would the customer ID normally go?
3. Which is safer when joining passengers to a port lookup if you do not want to lose passengers with a missing port: `INNER JOIN` or `LEFT JOIN`?
4. Give one situation where an embedded document could be more convenient than several joined tables.
5. Write a plain-English question that needs `GROUP BY`, then identify the column you would group on.

**Fast finish:** Add a second modelling scenario. **If time is tight:** use the prepared SQLite tables and keep the modelling activity; do not substitute a MongoDB installation for the concept work.

---

# Session 3 — Plan and build a first Streamlit dashboard

## Instructor goal

Move students from a dashboard sketch to a working, small data app. The standard is useful and honest, not feature-rich.

## Run sheet (90 minutes)

| Time | Activity | Instructor notes |
| --- | --- | --- |
| 0–10 | Revisit the dashboard canvas | Students choose one audience question from Session 1. Check that each proposed metric/chart/filter answers that question. Remove any feature that has no job. |
| 10–22 | IDE and project orientation | Create a project folder, open it in the IDE, identify the terminal, interpreter/virtual environment, `titanic.csv` and `streamlit_app.py`. Explain that notebooks are useful for exploration; `.py` files are useful for an app users can run. |
| 22–32 | First running app | Run `streamlit run streamlit_app.py`. Start with a title and one `st.write` so every student sees the edit-save-refresh loop before building anything substantial. |
| 32–48 | Static dashboard skeleton | Add title, one-sentence purpose, source note, three metrics and a small table. Each metric must have a label and sensible number format. |
| 48–66 | One question, one chart | Build a survival-by-class bar chart from a grouped DataFrame. Discuss why the chart exists and which aggregation is being shown; do not rely on default `sum` without checking. |
| 66–82 | Filters and the empty-state habit | Add a sidebar multiselect or selectbox. Filter the frame, calculate metrics from the filtered data, and show a helpful message if there are no matching rows. Explain that Streamlit reruns the file top-to-bottom whenever a widget changes. |
| 82–90 | Pair review | Swap screens. Reviewer checks: audience question visible, readable title/units, correct aggregation, filter behaviour, empty state and one thing to remove. |

## Minimum viable dashboard

- A title that says what question the page answers.
- One short explanatory sentence and data-source note.
- Two or three metrics calculated from the current filtered data.
- One comparison chart based on a named aggregation.
- One filter that changes both metrics and chart.
- A clear empty-state message.

Avoid login, deployment, custom CSS, session state and API calls in this first build. They add complexity without serving this block's learning goals.

---

# Session 4 — Multi-page Streamlit app and calculator

## Instructor goal

Make the app feel like a small product with a clear separation between exploring data and using a calculator.

## Run sheet (90 minutes)

| Time | Activity | Instructor notes |
| --- | --- | --- |
| 0–8 | Rerun model recap | Ask a student to explain what happens when they change a filter. Re-emphasise: Streamlit reruns the script, so variables should be derived clearly from the current widget values. |
| 8–22 | Make it multi-page | Add a `pages/` folder beside `streamlit_app.py`, move/create `1_Explorer.py` and confirm Streamlit adds navigation. Keep the home page intentionally light. |
| 22–42 | Build the Explorer page | Move the filterable dashboard here. Add an expander containing the filtered rows so users can check what supports the summary. |
| 42–62 | Build the Calculator page | Add `number_input` for bill/amount, `slider` for percentage, and `number_input` for people (minimum 1). Calculate tip, total and per-person amount. Display all three in `st.metric` columns. |
| 62–75 | Validation and clear feedback | Test zero/negative-like edge cases, one person, large amounts and empty dashboard filters. Use `st.warning`, `st.info` or a helpful label rather than an unexplained error. |
| 75–85 | Product review | Students use another pair's app without instructions. They record: What can I do? What result did I get? What confused me? Give builders ten minutes for one improvement. |
| 85–90 | Demo and exit reflection | Each pair shows one decision they made for a user and one validation/empty-state choice. |

## Suggested project structure

```text
streamlit_titanic_dashboard/
├── streamlit_app.py
├── titanic.csv
└── pages/
    ├── 1_Explorer.py
    └── 2_Tip_Calculator.py
```

Run it from the project folder:

```bash
streamlit run streamlit_app.py
```

## Completion checklist

- The app starts from the terminal without an import or file-path error.
- The sidebar filter changes the metrics and chart together.
- A no-results selection gives a friendly message.
- The Explorer page exposes the filtered data inside an expander.
- The Calculator gives a correct total and per-person figure for a known test case.
- Both pages make their purpose clear without the builder explaining them aloud.

---

## Why this order works

The first session teaches that **tools can surface signals, but people decide what they mean**. The database session explains where the data could live and how to ask it questions. Only then do students build a dashboard, where every metric and chart has a traceable question behind it. The final calculator prevents “data app” becoming synonymous with charts: an app can also help someone make a small, reliable decision.

## Reference links for preparation

- [YData Profiling quickstart](https://docs.profiling.ydata.ai/4.18/getting-started/quickstart/) — current notebook and HTML-report patterns.
- [YData Profiling installation](https://docs.profiling.ydata.ai/4.18/getting-started/installation/) — notebook environment setup.
- [YData Profiling interactive applications](https://docs.profiling.ydata.ai/latest/integrations/interactive_applications/) — confirms the older Streamlit integration applies only through version 3.6.2.
- [Run a Streamlit app](https://docs.streamlit.io/develop/concepts/architecture/run-your-app) — current `streamlit run` workflow.
- [Streamlit multipage apps](https://docs.streamlit.io/develop/concepts/multipage-apps/pages-directory) — the beginner-friendly `pages/` directory structure.
