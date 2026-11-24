/** Minúsculas e sem acentos, para busca e filtro ("Maranhão" casa com "maranhao"). */
export function normalize(s: string): string {
  return s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
}
