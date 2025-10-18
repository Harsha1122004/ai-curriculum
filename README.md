# AI Curriculum Generator (Next.js + Python on Vercel)

Multi-agent curriculum designer using Google Gemini:
SME → Industry Analyst → Instructional Designer.
Frontend: Next.js. Backend: Python (FastAPI) as a Vercel Serverless Function.

## Local Dev

### 1) Environment
Copy `.env.example` and set your key in your terminal or Vercel:
```
export GOOGLE_API_KEY=your_gemini_key
```

### 2) Install & run frontend
```
npm install
npm run dev
```

### 3) Python deps for function (optional local test)
```
pip install -r requirements.txt
```

## Deploy on Vercel

1. Push this repo to GitHub.
2. Import the repo into Vercel.
3. Set Environment Variable in Vercel:
   - `GOOGLE_API_KEY = your_gemini_key`
4. Deploy. Vercel builds Next.js and the Python function at `/api/generate`.

## API

- `POST /api/generate`
  - body: `{ "topic": "Data Science" }`
  - response: `{ topic, research, industry, curriculum }`
