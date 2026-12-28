import "./globals.css";

export const metadata = {
  title: "My shop",
  description: "A small example shop",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
