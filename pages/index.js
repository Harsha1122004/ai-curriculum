import { useState } from "react";
import Head from "next/head";
import styles from "../styles/globals.module.css";

export default function Home() {
  const [topic, setTopic] = useState("");
  const [loading, setLoading] = useState(false);
  const [research, setResearch] = useState("");
  const [industry, setIndustry] = useState("");
  const [curriculum, setCurriculum] = useState("");
  const [error, setError] = useState("");

  const generate = async () => {
    setError("");
    setLoading(true);
    setResearch("");
    setIndustry("");
    setCurriculum("");

    try {
      const res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Something went wrong.");
      }

      setResearch(data.research || "");
      setIndustry(data.industry || "");
      setCurriculum(data.curriculum || "");
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Head>
        <title>AI Curriculum Generator</title>
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>

      <main className={styles.container}>
        <h1>📘 AI Curriculum Generator</h1>
        <p className={styles.sub}>
          Multi-agent pipeline (SME → Industry Analyst → Instructional Designer) on Gemini.
        </p>

        <div className={styles.card}>
          <label htmlFor="topic">Course Topic</label>
          <input
            id="topic"
            placeholder="e.g., Data Science, Cybersecurity, Cloud Computing"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
          />
          <button onClick={generate} disabled={loading || !topic.trim()}>
            {loading ? "Generating..." : "Generate Curriculum"}
          </button>
          {error && <p className={styles.error}>❌ {error}</p>}
        </div>

        <div className={styles.grid}>
          <section className={styles.panel}>
            <h2>1) SME — Research Summary</h2>
            {loading && !research ? <p className={styles.muted}>Working…</p> : <pre>{research}</pre>}
          </section>

          <section className={styles.panel}>
            <h2>2) Industry Analyst — Skills & Trends</h2>
            {loading && !industry ? <p className={styles.muted}>Working…</p> : <pre>{industry}</pre>}
          </section>

          <section className={styles.panelWide}>
            <h2>3) Instructional Designer — Final Curriculum</h2>
            {loading && !curriculum ? <p className={styles.muted}>Working…</p> : <pre>{curriculum}</pre>}
          </section>
        </div>
      </main>
    </>
  );
}
