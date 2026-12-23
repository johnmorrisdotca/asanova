import "@johnmorrisdotca/asanova";
import { createRoot } from "react-dom/client";

function Title({ children, kana }) {
  return (
    <>
      <h1 style={{ fontFamily: "Asanova, sans-serif", fontWeight: 700 }}>{children}</h1>
      <p style={{ fontFamily: "Asanova, sans-serif", fontWeight: 400 }}>{kana}</p>
    </>
  );
}

createRoot(document.getElementById("app")).render(<Title kana="かみなり">KAMINARI</Title>);
