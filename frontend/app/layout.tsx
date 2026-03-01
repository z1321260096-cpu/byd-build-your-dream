import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'BYD - 筑梦师',
  description: 'Build Your Dream',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="zh-CN">
      <body>
        {children}
      </body>
    </html>
  );
}
