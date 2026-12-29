import { buildImageUrl } from "./api"

type Props = {
  name: string
  price_cents: number
  stock: number
  image_url: string | null;
  onOpen: () => void
}

function ProductCard({ name, price_cents, stock, image_url, onOpen }: Props) {
  return (
    <div className="tarjeta">
      {image_url && <img className="foto" src={buildImageUrl(image_url)} alt={name} />}
      <h3>
        <button type="button" className="nombre" onClick={onOpen}>
          {name}
        </button>
      </h3>
      <p>{price_cents / 100} €</p>
      <p>{stock === 0 ? "Agotado" : `Stock: ${stock}`}</p>
    </div>
  )
}

export default ProductCard