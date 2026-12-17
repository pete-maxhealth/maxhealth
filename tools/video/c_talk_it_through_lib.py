FAKE_SR = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; const s=window.__sr; s.onresult({resultIndex:0, results:[r]}); setTimeout(()=>s.onend&&s.onend(),30); }; return 0;})()"""
