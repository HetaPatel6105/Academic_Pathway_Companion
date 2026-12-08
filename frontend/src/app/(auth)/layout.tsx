//this affects styling and layouts only pages in (auth)

import Navbar from "@/app/components/Navbar";

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <>
      <Navbar />
      <main className="flex flex-1 flex-col items-center justify-center">{children}</main>
    </>
  );
}