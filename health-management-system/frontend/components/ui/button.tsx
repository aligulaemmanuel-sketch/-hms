export function Button({ children, onClick }: { children: React.ReactNode; onClick?: () => void }) {
  return (
    <button
      onClick={onClick}
      style={{
        padding: '0.75rem 1.25rem',
        borderRadius: 8,
        border: 'none',
        background: '#2563eb',
        color: 'white',
        cursor: 'pointer',
      }}
    >
      {children}
    </button>
  );
}
