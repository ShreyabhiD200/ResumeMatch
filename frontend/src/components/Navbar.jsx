
function Navbar() {
  return (
    <nav className="navbar">
      <div className="logo">
        Resume<span>Match</span>
      </div>

      <div className="nav-links">
        <a href="#home">Home</a>
        <a href="#how-it-works">How it works</a>
        <a href="#about">About</a>
      </div>

      <a href="#analyzer" className="nav-button">
        Get Started
      </a>
    </nav>
  );
}

export default Navbar;
