import React, {useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';

function App(){
  const [question,setQuestion]=useState(''); const [answer,setAnswer]=useState<any>(null); const [loading,setLoading]=useState(false);
  async function ask(e:React.FormEvent){e.preventDefault();setLoading(true);const r=await fetch('/api/v1/query',{method:'POST',headers:{'Content-Type':'application/json','x-user-collections':'00000000-0000-0000-0000-000000000001'},body:JSON.stringify({question,collection_ids:['00000000-0000-0000-0000-000000000001']})});setAnswer(await r.json());setLoading(false)}
  return <main><header><div className="brand"><span className="mark">⌁</span><div><h1>Atlas RAG</h1><small>Enterprise knowledge intelligence</small></div></div><span className="status">● Local workspace</span></header><section className="hero"><p className="eyebrow">SECURE RETRIEVAL</p><h2>Ask your company’s knowledge base.</h2><p className="sub">Answers are grounded in permitted collections and every claim is traceable to source evidence.</p></section><form onSubmit={ask} className="query"><textarea value={question} onChange={e=>setQuestion(e.target.value)} placeholder="What would you like to know?"/><button disabled={loading||!question}>{loading?'Searching…':'Ask Atlas  ↗'}</button></form>{answer&&<section className="result"><div className="result-head"><span>ANSWER</span><span className={answer.confidence==='insufficient_evidence'?'warn':'confidence'}>{answer.confidence.replace('_',' ')}</span></div><p>{answer.answer}</p>{answer.sources?.length>0&&<div className="sources"><h3>Sources</h3>{answer.sources.map((s:any)=><article key={s.chunk_id}><b>{s.chunk_id.slice(0,8)}…</b><span>{Math.round(s.score*100)}% match</span><p>{s.text}</p></article>)}</div>}</section>}</main>
}
createRoot(document.getElementById('root')!).render(<App/>);
