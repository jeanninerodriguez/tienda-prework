import "./App.css"
import Header from "./Header"
import { useEffect, useRef, useState } from "react"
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
  const [siguiente, setSiguiente] = useState<number | null>(null)
  const [abierto, setAbierto] = useState<Product | null>(null)
  const vigente = useRef<number | null>(null)
  const centinela = useRef<HTMLDivElement>(null)

  useEffect(() => {
    listCategories()
      .then((lista) => setOpciones(lista))
      .catch(() => setOpciones([]))
  }, [])

useEffect(() => {
    listProducts(elegida, null)
      .then((pagina) => {
        if (vigente.current !== elegida) return
        setCarga({ fase: "listo", datos: pagina.items })
        setSiguiente(pagina.next_cursor)
      })
      .catch(() => {
        if (vigente.current !== elegida) return
        setCarga({ fase: "error", mensaje: "No pudimos cargar los productos" })
      })
  }, [elegida])

  function cargarMas() {
    listProducts(elegida, siguiente)
      .then((pagina) => {
        if (vigente.current !== elegida) return
        setCarga((antes) =>
          antes.fase === "listo"
            ? { fase: "listo", datos: [...antes.datos, ...pagina.items] }
            : antes,
        )
        setSiguiente(pagina.next_cursor)
      })
      .catch(() => {
        if (vigente.current !== elegida) return
        setCarga({ fase: "error", mensaje: "No pudimos cargar los productos" })
      })
  }

  useEffect(() => {
    const marca = centinela.current
    if (marca === null) return

    const vigia = new IntersectionObserver(([entrada]) => {
      if (entrada.isIntersecting) {
        vigia.disconnect()
        cargarMas()
      }
    })
    vigia.observe(marca)

    return () => vigia.disconnect()
  }, [siguiente])

  function elegir(id: number | null) {
    vigente.current = id
    setElegida(id)
    setSiguiente(null)
  }

  return (
    <div>
      <Header unidades={unidades} />

      <div className="filtros">
        <button
          type="button"
          className={elegida === null ? "activo" : ""}
          onClick={() => elegir(null)}
        >
          Todas
        </button>
        {opciones.map((cat) => (
          <button
            key={cat.id}
            type="button"
            className={elegida === cat.id ? "activo" : ""}
            onClick={() => elegir(cat.id)}
          >
            {cat.name}
          </button>
        ))}
      </div>

      {carga.fase === "cargando" && <p>Cargando productos...</p>}
      {carga.fase === "error" && <p>{carga.mensaje}</p>}
      {carga.fase === "listo" && (
        <div className="catalogo">
          {carga.datos.map((articulo) => (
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

      {siguiente !== null && <div ref={centinela} className="centinela" />}

      {abierto && <ProductModal product={abierto} onClose={() => setAbierto(null)} />}
    </div>
  )
}

export default App