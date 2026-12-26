type Props = {
  name: string
  price_cents: number
  stock: number
}

function ProductCard({ name, price_cents, stock }: Props) {
  return (
    <div className="tarjeta">
      <h3>{name}</h3>
      <p>{price_cents / 100} €</p>
      <p>{stock === 0 ? "Agotado" : `Stock: ${stock}`}</p>
    </div>
  )
}

export default ProductCard