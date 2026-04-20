import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Health Management System',
  description: 'Next.js frontend for the health management platform',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
