import { products } from "../../products";
import LikeButton from "./like";

export function generateStaticParams() {
  return products.map((p) => ({ id: p.id }));
}

export default async function Shirt({ params }) {
  const { id } = await params;
  const shirt = products.find((p) => p.id === id);
  if (!shirt) return <h1>No shirt here</h1>;

  return (
    <main>
      <h1>{shirt.name}</h1>
      <p>{shirt.price} dollars</p>
      <LikeButton />
    </main>
  );
}
