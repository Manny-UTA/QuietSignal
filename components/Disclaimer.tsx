export function Disclaimer({ text }: { text: string }) {
  return (
    <div className="rounded-2xl border bg-gray-50 p-4 text-sm text-gray-700">
      <div className="font-medium">Disclaimer</div>
      <div className="mt-1">{text}</div>
    </div>
  );
}
