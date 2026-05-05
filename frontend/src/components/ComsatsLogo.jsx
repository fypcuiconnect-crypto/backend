/**
 * Official COMSATS seal — colors align with @theme (--color-comsats-purple / --color-comsats-blue).
 * White circular frame keeps any non-transparent PNG edges clean on gradients.
 */
export default function ComsatsLogo({
  className = 'h-24 w-24 md:h-28 md:w-28',
  alt = 'CUI Connect',
}) {
  return (
    <div
      className={`shrink-0 rounded-full bg-white p-2 shadow-lg shadow-comsats-purple/20 ring-2 ring-comsats-blue/30 ${className}`}
    >
      <img
        src="/comsats-logo.png"
        alt={alt}
        className="h-full w-full rounded-full object-contain"
        decoding="async"
        draggable={false}
      />
    </div>
  )
}
