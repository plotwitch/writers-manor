/**
 * Vercel Edge Middleware — password gate for the private beta.
 *
 * Refuses to serve ANYTHING (including the JS bundle that contains the ghost
 * reveals and the Monster Method beats) until the visitor enters the password.
 * This is real protection at the edge — not a client-side box that downloads
 * the secrets first.
 *
 * SET THE PASSWORD: Vercel → Project → Settings → Environment Variables →
 *   add  SITE_PASSWORD = <your chosen password>  (then redeploy).
 * If unset, it falls back to DEFAULT_PASSWORD below so the gate is never
 * accidentally left open. The username at the browser prompt can be anything;
 * only the password is checked.
 */
export const config = { matcher: "/(.*)" };

const DEFAULT_PASSWORD = "vespermanor"; // change in Vercel env (SITE_PASSWORD)

export default function middleware(request) {
  const expected = (process.env.SITE_PASSWORD || DEFAULT_PASSWORD).trim();
  const header = request.headers.get("authorization") || "";

  if (header.startsWith("Basic ")) {
    try {
      const decoded = atob(header.slice(6)); // "username:password"
      const password = decoded.slice(decoded.indexOf(":") + 1);
      if (password === expected) return; // authorized — pass through
    } catch (_) {
      /* malformed header — fall through to the challenge */
    }
  }

  return new Response("The manor is sealed. A password is required.", {
    status: 401,
    headers: {
      "WWW-Authenticate": 'Basic realm="The Writer\'s Manor — private beta"',
      "Content-Type": "text/plain",
    },
  });
}
