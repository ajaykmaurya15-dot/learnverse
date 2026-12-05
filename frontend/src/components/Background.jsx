/** Calm 3D backdrop: stars, soft glows and a perspective grid floor. Nothing moves. */
export default function Background() {
  return (
    <div className="bg" aria-hidden="true">
      <div className="stars s1" />
      <div className="stars s2" />
      <div className="glow g1" />
      <div className="glow g2" />
      <div className="floor-wrap">
        <div className="floor" />
      </div>
    </div>
  );
}
