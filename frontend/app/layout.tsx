import type { ReactNode } from "react";
import "./globals.css";

export const metadata = {
  title: "Filing Research Workspace",
  description: "Single-company filing Q&A and year-over-year risk comparison.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
