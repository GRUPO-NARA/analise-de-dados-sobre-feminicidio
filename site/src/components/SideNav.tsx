"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export type NavItem = { href: string; label: string; hint?: string };

export default function SideNav({ items }: { items: NavItem[] }) {
  const path = usePathname();
  return (
    <nav className="sidenav" aria-label="Documentos">
      <ul>
        {items.map((i) => (
          <li key={i.href}>
            <Link href={i.href} title={i.hint} aria-current={path === i.href ? "page" : undefined}>
              {i.label}
            </Link>
          </li>
        ))}
      </ul>
    </nav>
  );
}
