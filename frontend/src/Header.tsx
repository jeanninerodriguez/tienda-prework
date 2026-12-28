type Props = {
  unidades: number
}

function Header({ unidades }: Props) {
  return (
    <header className="cabecera">
      <h1>Evolve Shop Practice</h1>
      <p>Carrito: {unidades}</p>
    </header>
  )
}

export default Header