
import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8002/search";

function App() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();

    if (!query.trim()) {
      setError("Please enter a support issue.");
      return;
    }

    setLoading(true);
    setError("");
    setResults([]);
    setSearched(false);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query: query.trim() }),
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data = await response.json();

      setResults(data.suggestions || []);
      setSearched(true);
    } catch (err) {
      setError(
        "Unable to connect to the backend. Please check whether the API server is running."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <div className="logo">AI</div>
        <div>
          <h1>AI Knowledge Base</h1>
          <p>Intelligent Support Ticket Search</p>
        </div>
      </header>

      <main className="container">
        <section className="welcome">
          <h2>Find Similar Resolved Tickets</h2>
          <p>
            Describe your technical issue. AI will find the three most
            similar previously resolved support tickets.
          </p>
        </section>

        <form className="search-form" onSubmit={handleSearch}>
          <label htmlFor="issue">Describe your issue</label>

          <textarea
            id="issue"
            placeholder="Example: I cannot log in to my account..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            rows={4}
          />

          <button type="submit" disabled={loading}>
            {loading ? "Searching..." : "Search Similar Tickets"}
          </button>
        </form>

        {error && <p className="error">{error}</p>}

        {loading && <p className="loading">Finding similar tickets...</p>}

        {searched && (
          <section className="results">
            <h2>Similar Resolved Tickets</h2>
            <p className="result-count">
              Found {results.length} suggestions
            </p>

            {results.length === 0 ? (
              <p>No similar tickets found.</p>
            ) : (
              results.map((ticket, index) => (
                <article className="ticket-card" key={ticket.ticket_id || index}>
                  <div className="ticket-heading">
                    <h3>Ticket {ticket.ticket_id}</h3>
                    <span className="score">
                      {(Number(ticket.similarity_score) * 100).toFixed(1)}%
                      match
                    </span>
                  </div>

                  <p>{ticket.description}</p>
                  <small>Previously resolved support ticket</small>
                </article>
              ))
            )}
          </section>
        )}
      </main>

      <footer>
        Day 17 | FS09 | Mini-Project 2
      </footer>
    </div>
  );
}

export default App;
