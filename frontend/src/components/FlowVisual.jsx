/** Animated concept diagram: steps pop in one by one and a glowing dot travels along the arrows. */
export default function FlowVisual({ steps, color }) {
  if (!steps?.length) return null;
  return (
    <div className="flow" style={{ "--c": color, "--n": steps.length }}>
      <div className="flow-track">
        {steps.map((s, i) => (
          <div className="flow-item" key={i} style={{ "--i": i }}>
            <div className="flow-node">
              <span className="flow-num">{i + 1}</span>
              {s}
            </div>
            {i < steps.length - 1 && <div className="flow-arrow"><i /></div>}
          </div>
        ))}
      </div>
    </div>
  );
}
