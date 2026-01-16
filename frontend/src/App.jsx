import { Routes, Route, Link } from "react-router-dom";
import CaseFilesList from "./pages/CaseFilesList.jsx";
import CaseFileDetail from "./pages/CaseFileDetail.jsx";

export default function App() {
  return (
    <div style={{ maxWidth: 1000, margin: "0 auto", padding: 16 }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h1 style={{ margin: 0 }}>Hawkins Case Files</h1>
        <nav>
          <Link to="/">CaseFiles</Link>
        </nav>
      </header>

      <hr style={{ margin: "16px 0" }} />

      <Routes>
        <Route path="/" element={<CaseFilesList />} />
        <Route path="/casefiles/:id" element={<CaseFileDetail />} />
      </Routes>
    </div>
  );
}
