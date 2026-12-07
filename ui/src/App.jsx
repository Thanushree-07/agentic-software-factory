import { useEffect, useRef, useState } from "react";
import "./App.css";

const API = "http://localhost:8000";
const EXAMPLES = [
  "a simple calculator that does addition and subtraction",
  "a unit converter for km to miles and kg to pounds",
  "a word counter that counts words in a typed sentence",
  "a temperature converter between celsius and fahrenheit",
];

const BUILD_WORDS = /\b(build|make|create|write|generate|develop|code|app|program|script|calculator|converter|counter|tool|game|tracker|manager|generator|bot|website|api)\b/i;

function looksLikeBuild(text) {
  return text.trim().split(/\s+/).length >= 4 && BUILD_WORDS.test(text);
}

function download(name, text) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text]));
  a.download = name;
  a.click();
}

function FilesPanel({ files, runId, onOpen }) {
  const app = Object.keys(files.app);
  const docs = Object.keys(files.docs);
  const row = (n, text) => (
    <div key={n} className="prow" onClick={() => onOpen({ name: n, text })}>
      <div className="ficon">{n.endsWith(".py") ? "PY" : "DOC"}</div>
      <div className="fname">{n}</div>
      <button onClick={(e) => { e.stopPropagation(); download(n, text); }}>Download</button>
    </div>
  );
  return (
    <aside className="rpanel">
      <div className="slabel">Generated files</div>
      {!app.length && <div className="muted">Files appear here as agents create them</div>}
      {app.map((n) => row(n, files.app[n]))}
      {runId && app.length > 0 && (
        <a className="zip" href={`${API}/api/runs/${runId}/zip`}>Download all as .zip</a>
      )}
      {docs.length > 0 && <div className="slabel">Project documents</div>}
      {docs.map((n) => row(n, files.docs[n]))}
    </aside>
  );
}

export default function App() {
  const [msgs, setMsgs] = useState([]);
  const [files, setFiles] = useState({ app: {}, docs: {} });
  const [history, setHistory] = useState([]);
  const [running, setRunning] = useState(false);
  const [runId, setRunId] = useState(null);
  const [input, setInput] = useState("");
  const [preview, setPreview] = useState(null);
  const [open, setOpen] = useState(true);
  const end = useRef();

  const loadHistory = () =>
    fetch(`${API}/api/runs`).then((r) => r.json()).then(setHistory).catch(() => {});
  useEffect(() => { loadHistory(); }, []);
  useEffect(() => { end.current?.scrollIntoView({ behavior: "smooth" }); }, [msgs]);

  function newChat() {
    if (running) return;
    setMsgs([]); setFiles({ app: {}, docs: {} }); setRunId(null);
  }

  async function start(text) {
    if (!text.trim() || running) return;
    setInput("");

    if (!looksLikeBuild(text)) {
      setMsgs((m) => [...m, { role: "user", text }]);
      setRunning(true);
      try {
        const r = await fetch(`${API}/api/chat?text=${encodeURIComponent(text)}`);
        const d = await r.json();
        setMsgs((m) => [...m, { role: "reply", text: d.reply }]);
      } catch (e) {
        setMsgs((m) => [...m, { role: "reply", text: "Sorry, I could not reach the backend." }]);
      }
      setRunning(false);
      return;
    }

    setMsgs([{ role: "user", text }]);
    setFiles({ app: {}, docs: {} });
    setRunning(true);
    setRunId(null);
    const es = new EventSource(`${API}/api/run?idea=${encodeURIComponent(text)}`);
    es.onmessage = (e) => {
      const d = JSON.parse(e.data);
      if (d.files) setFiles(d.files);
      if (d.type === "stage")
        setMsgs((m) => [...m, { role: "step", title: d.title, text: d.text }]);
      if (d.type === "done") {
        setMsgs((m) => [...m, { role: "result", row: d.row }]);
        setRunId(d.row.id); setRunning(false); es.close(); loadHistory();
      }
    };
    es.onerror = () => { es.close(); setRunning(false); };
  }

  function openRun(row) {
    if (running) return;
    fetch(`${API}/api/runs/${row.id}/files`).then((r) => r.json()).then((f) => {
      setFiles(f); setRunId(row.id);
      setMsgs([{ role: "user", text: row.idea }, { role: "result", row }]);
    });
  }

  return (
    <div className="app">
      {open && (
        <aside className="sidebar">
          <button className="newchat" onClick={newChat}>+ New chat</button>
          <div className="slabel">Recent runs</div>
          <div className="hlist">
            {history.length === 0 && <div className="muted">No runs yet</div>}
            {history.map((h) => (
              <div key={h.id} className="hitem" onClick={() => openRun(h)}>
                <span className={h.passed ? "dot ok" : "dot bad"} />
                <span className="htext">{h.idea}</span>
              </div>
            ))}
          </div>
        </aside>
      )}

      <main className="main">
        <header className="top">
          <button className="ghost" onClick={() => setOpen(!open)}>Menu</button>
          <span className="title">Software Factory</span>
        </header>

        <div className="scroll">
          <div className="col">
            {msgs.length === 0 && (
              <div className="hero">
                <h1>What do you want to build?</h1>
                <div className="chips">
                  {EXAMPLES.map((t) => (
                    <button key={t} className="chip" onClick={() => start(t)}>{t}</button>
                  ))}
                </div>
              </div>
            )}

            {msgs.map((m, i) => {
              if (m.role === "user")
                return <div key={i} className="urow"><div className="ububble">{m.text}</div></div>;
              if (m.role === "reply")
                return (
                  <div key={i} className="arow">
                    <div className="avatar">AI</div>
                    <div className="final"><p>{m.text}</p></div>
                  </div>
                );
              if (m.role === "step")
                return (
                  <div key={i} className="arow">
                    <div className="avatar">AI</div>
                    <details className="step">
                      <summary>{m.title}</summary>
                      <pre>{m.text}</pre>
                    </details>
                  </div>
                );
              return (
                <div key={i} className="arow">
                  <div className="avatar">AI</div>
                  <div className="final">
                    <p>{m.row.passed ? "Done. All tests pass." : "Finished, but some tests are still failing."}</p>
                    <p className="muted">
                      {m.row.attempts} fix attempt(s), {m.row.seconds}s, saved as {m.row.id}
                    </p>
                    {m.row.note && <p className="muted">{m.row.note}</p>}
                  </div>
                </div>
              );
            })}

            {running && (
              <div className="arow">
                <div className="avatar">AI</div>
                <div className="typing"><i /><i /><i /></div>
              </div>
            )}
            <div ref={end} />
          </div>
        </div>

        <form className="composer" onSubmit={(e) => { e.preventDefault(); start(input); }}>
          <div className="box">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Describe the app you want to build"
              disabled={running}
            />
            <button className="send" disabled={running || !input.trim()}>&#8593;</button>
          </div>
          <div className="foot">Pass or fail is decided by real pytest, not by the model.</div>
        </form>
      </main>

      <FilesPanel files={files} runId={runId} onOpen={setPreview} />

      {preview && (
        <div className="modal" onClick={() => setPreview(null)}>
          <div className="mbox" onClick={(e) => e.stopPropagation()}>
            <div className="mhead">
              <b>{preview.name}</b>
              <div>
                <button onClick={() => download(preview.name, preview.text)}>Download</button>
                <button onClick={() => setPreview(null)}>Close</button>
              </div>
            </div>
            <pre>{preview.text}</pre>
          </div>
        </div>
      )}
    </div>
  );
}