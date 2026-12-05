import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { title: "Local AI Archives", description: "로컬 AI 모델 조사 기록", robots: { index: false, follow: false, nocache: true } };
export default function RootLayout({children}: Readonly<{children:React.ReactNode}>) {return <html lang="ko"><body>{children}</body></html>}
