import Link from "next/link";
import { products } from "./products";

export default function Home() {
  return (
    <main>
      <h1>My shop</h1>
      {products.map((p) => (
        <p key={p.id}>
          <Link href={"/shirts/" + p.id}>{p.name}</Link>
        </p>
      ))}
    </main>
  );
}
