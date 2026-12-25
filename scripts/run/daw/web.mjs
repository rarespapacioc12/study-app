// Client HTTP pentru scenariile aplicațiilor: cookie-uri, formulare cu token antiforgery, text fără taguri.
const entities = { amp: '&', lt: '<', gt: '>', quot: '"', nbsp: ' ', copy: '©' }
export const decode = s => s.replace(/&(#x[0-9a-f]+|#\d+|\w+);/gi, (a, e) => e[0] === '#' ? String.fromCodePoint(e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : +e.slice(1)) : entities[e] ?? a)
export const text = html => decode(html.replace(/<(script|style)[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim()

export class Client {
  constructor(base) { this.base = base; this.cookies = new Map() }
  /** Un vizitator nou, fără cookie-uri. */
  nou() { return new Client(this.base) }
  async cere(method, url, body, headers = {}) {
    const r = await fetch(new URL(url, this.base), { method, body, redirect: 'manual', headers: { ...headers, cookie: [...this.cookies].map(([k, v]) => `${k}=${v}`).join('; ') } })
    for (const c of r.headers.getSetCookie()) { const [k, ...v] = c.split(';')[0].split('='); if (v.join('=')) this.cookies.set(k, v.join('=')); else this.cookies.delete(k) }
    const html = await r.text(), loc = r.headers.get('location')
    return { status: r.status, html, text: text(html), la: loc && loc.replace(this.base, ''), antete: r.headers }
  }
  get(url) { return this.cere('GET', url) }
  /** POST ca din browser: ia tokenul și câmpurile ascunse din formularul cu acțiunea dată (sau primul formular POST) al paginii `din`. */
  async post(url, date = {}, din) {
    const f = new URLSearchParams()
    if (din) {
      const page = await this.get(din), forms = [...page.html.matchAll(/<form\b[^>]*>[\s\S]*?<\/form>/gi)].map(m => m[0])
      const form = forms.find(x => decode(/action="([^"]*)"/i.exec(x)?.[1] ?? '') === url) ?? forms.find(x => /method="post"/i.test(x) && !/logout/i.test(x))
      if (!form) throw new Error(`niciun formular pentru ${url} în ${din} (${page.status})`)
      for (const i of form.matchAll(/<input\b[^>]*type="hidden"[^>]*>/gi)) { const n = /name="([^"]+)"/.exec(i[0])?.[1], v = /value="([^"]*)"/.exec(i[0])?.[1] ?? ''; if (n) f.set(n, decode(v)) }
    }
    const files = Object.values(date).some(v => v instanceof Blob)
    if (!files) { for (const [k, v] of Object.entries(date)) f.set(k, v); return this.cere('POST', url, f) }
    const fd = new FormData(); f.forEach((v, k) => fd.set(k, v)); for (const [k, v] of Object.entries(date)) fd.set(k, v)
    return this.cere('POST', url, fd)
  }
  /** Autentificare cu paginile Identity. */
  async login(email, parola) {
    const r = await this.post('/Identity/Account/Login', { 'Input.Email': email, 'Input.Password': parola, 'Input.RememberMe': 'false' }, '/Identity/Account/Login')
    if (r.status !== 302) throw new Error(`autentificarea ${email} a eșuat: ${r.text.slice(0, 300)}`)
    return this
  }
}
