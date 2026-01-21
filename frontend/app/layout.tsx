import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Jobber Support Bot',
  description: 'AI-powered support chatbot for Jobber',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
