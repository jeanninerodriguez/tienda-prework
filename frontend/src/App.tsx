import "./App.css"
import Header from "./Header"
import { useEffect, useState } from "react"
import ProductCard from "./ProductCard"
import ProductModal from "./ProductModal"
import { listCategories, listProducts, type Category, type Product } from "./api"

type EstadoCatalogo =
  | { fase: "cargando" }
  | { fase: "error"; mensaje: string }
  | { fase: "listo"; datos: Product[] }

function App() {
  const [unidades] = useState(0)
  const [carga, setCarga] = useState<EstadoCatalogo>({ fase: "cargando" })
  const [opciones, setOpciones] = useState<Category[]>([])
  const [elegida, setElegida] = useState<number | null>(null)
  const [abierto, setAbierto] = useState<Product | null>(null)

  useEffect(() => {
    listProducts()
      .then((lista) => setCarga({ fase: "listo", datos: lista }))
      .catch(() => setCarga({ fase: "error", mensaje: "No pudimos cargar los productos" }))

    listCategories()
      .then((lista) => setOpciones(lista))
      .catch(() => setOpciones([]))
  }, [])

  return (
    <div>
      <Header unidades={unidades} />

      <div className="filtros">
        <button
          type="button"
          className={elegida === null ? "activo" : ""}
          onClick={() => setElegida(null)}
        >
          Todas
        </button>
        {opciones.map((cat) => (
          <button
            key={cat.id}
            type="button"
            className={elegida === cat.id ? "activo" : ""}
            onClick={() => setElegida(cat.id)}
          >
            {cat.name}
          </button>
        ))}
      </div>

      {carga.fase === "cargando" && <p>Cargando productos...</p>}
      {carga.fase === "error" && <p>{carga.mensaje}</p>}
      {carga.fase === "listo" && (
        <div className="catalogo">
          {carga.datos
            .filter((articulo) => elegida === null || articulo.category.id === elegida)
            .map((articulo) => (
              <ProductCard
                key={articulo.id}
                name={articulo.name}
                price_cents={articulo.price_cents}
                stock={articulo.stock}
                image_url={articulo.image_url}
                onOpen={() => setAbierto(articulo)}
              />
            ))}
        </div>
      )}

      {abierto && <ProductModal product={abierto} onClose={() => setAbierto(null)} />}
    </div>
  )
}

export default App