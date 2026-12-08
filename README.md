### Hi, I'm Luis (Lee Chen Wei)

I build LLM systems and the full-stack apps around them. I'm based in Selangor, Malaysia.

Right now I'm a contract full-stack and AI engineer at Inside Advisory. I build and maintain client SaaS apps on Next.js and Supabase. Before that I interned at Dell, where I built an agentless database monitoring system. I studied Computer Science (AI) at the University of Malaya and graduated with Distinction (CGPA 3.80).

Portfolio, with a 3D version you can walk around in: **[luis-s-personal-web.vercel.app](https://luis-s-personal-web.vercel.app)**

---

### Things I've built

**[Self-Evaluating Agentic RAG](https://github.com/leechenwei/Agentic-RAG)** · [live demo](https://chenwei-rag.streamlit.app/) · [case study](https://luis-s-personal-web.vercel.app/projects/agentic-rag)\
A RAG chatbot that can test itself. You keep a small answer key of questions, run an evaluation, and see Hit@k, MRR and refusal accuracy change when you change the pipeline. It uses hybrid retrieval (dense + BM25) by default. I also tried a cross-encoder reranker, but it scored lower on this data (MRR 0.89 against 0.94), so it ships switched off. The LLM judge agreed with my hand labels on 12 of 12 answers.\
`Python` `LangGraph` `ChromaDB` `Gemini 2.5 Flash` `Streamlit`

**Inside Assistant** (internal, Inside Advisory)\
A company assistant that 8 to 10 staff used every day on WhatsApp, web and Lark: scheduling meetings, drafting documents and passing updates between teammates. Each person had their own memory (Supabase pgvector). I later moved it from a self-hosted Claude proxy to BytePlus to cut running costs.\
`Next.js` `Supabase` `pgvector` `Lark SDK`

**Client SaaS apps** (Inside Advisory)\
3 apps delivered end to end on Next.js and Supabase, for AV/IoT, steel manufacturing and education. Together they bring in about RM5k a month. One of them is an ERP with 10+ modules and 20 daily users. I also maintain 3 older production systems: pest control, fire safety and concrete manufacturing.

**[Task-oriented Dialogue System](https://github.com/leechenwei/TOD-for-Hotel-Booking)** (final year project)\
A multi-turn booking assistant. Rasa handles the quick, common requests, and an LLM handles the messy ones. Results: 86.8% intent F1, 94.3% slot filling, 86.7% task completion.\
`Python` `Flask` `Rasa`

**[This portfolio](https://github.com/leechenwei/Luis-s-Personal-Web)**\
Next.js, plus a first-person Three.js world with no downloaded assets, and a small RAG assistant that answers with citations.\
`Next.js` `Three.js` `Gemini`

---

### What I work with

**Daily:** TypeScript, Next.js, React, Supabase (Postgres, pgvector), Python\
**AI:** LangGraph, RAG and its evaluation (Hit@k, MRR, LLM-as-judge), Claude, Gemini\
**Also:** Hono, Electron, SQLite, GitHub Actions

### Awards

- Dell Hack2Hire, Honorable Mention
- UMHackathon, 2nd Runner-Up (Healthcare)
- Programming League National, UM 2nd Runner-Up
- Dean's List, 6 semesters

### Reach me

[LinkedIn](https://www.linkedin.com/in/luislcw02/) · LuisLCW02@gmail.com
