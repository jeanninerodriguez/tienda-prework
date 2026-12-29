import { buildImageUrl, type Product } from "./api"

type Props = {
  product: Product
  onClose: () => void
}

function ProductModal({ product, onClose }: Props) {
  return (
    <div className="fondo" onClick={onClose}>
      <div
        className="ficha"
        role="dialog"
        aria-label={product.name}
        onClick={(e) => e.stopPropagation()}
      >
        <button type="button" className="cerrar" aria-label="Cerrar" onClick={onClose}>
          ×
        </button>
        {product.image_url && (
          <img src={buildImageUrl(product.image_url)} alt={product.name} width={400} height={300} />
        )}
        <h2>{product.name}</h2>
        <p>{product.price_cents / 100} €</p>
        <p>{product.stock === 0 ? "Agotado" : `Stock: ${product.stock}`}</p>
        <p>{product.description}</p>
      </div>
    </div>
  )
}

export default ProductModal