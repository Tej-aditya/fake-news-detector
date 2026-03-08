import React, { useState } from 'react';

function App() {
    const [text, setText] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);

    const checkNews = async () => {
        if (!text.trim()) return;
        setLoading(true);
        setResult(null);

        try {
            const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
            const response = await fetch(`${apiUrl}/detect`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text }),
            });
            const data = await response.json();
            setResult(data);
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to connect to the backend server.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="app-container">
            <header>
                <h1>FakeNews Guard AI</h1>
                <p className="subtitle">Instant verification for viral news and WhatsApp messages.</p>
            </header>

            <main className="glass-panel">
                <div className="input-area">
                    <textarea
                        placeholder="Paste news article content or a suspicious message here..."
                        value={text}
                        onChange={(e) => setText(e.target.value)}
                    />
                    <button
                        className="btn-check"
                        onClick={checkNews}
                        disabled={loading}
                    >
                        {loading ? 'Analyzing...' : 'Verbatim Check'}
                    </button>
                </div>

                {result && (
                    <div className="results-area">
                        <div className="stat-card">
                            <span className={`stat-value prediction-${result.prediction}`}>
                                {result.prediction}
                            </span>
                            <span className="stat-label">AI Verdict</span>
                        </div>
                        <div className="stat-card">
                            <span className="stat-value">
                                {Math.round(result.score * 10) / 10}
                            </span>
                            <span className="stat-label">Confidence Score</span>
                        </div>

                        <div style={{ gridColumn: 'span 2' }} className="stat-card">
                            <p style={{ fontSize: '1.2rem' }}>{result.summary}</p>
                        </div>

                        {result.whatsapp_viral && (
                            <div style={{ gridColumn: 'span 2' }} className="whatsapp-warning">
                                ⚠️ This message contains patterns common in viral misinformation circles.
                            </div>
                        )}
                    </div>
                )}
            </main>

            <footer style={{ marginTop: '4rem', textAlign: 'center', color: 'var(--text-muted)', fontSize: '0.9rem' }}>
                Powered by NLP & Passive-Aggressive Machine Learning
            </footer>
        </div>
    );
}

export default App;
