/**
 * Vercel Edge Middleware — password gate (login page + cookie).
 *
 * Gates the ENTIRE site (including the JS bundle with the ghost reveals and the
 * Monster Method beats) behind a shared password. Unauthenticated visitors get
 * a styled login page with a real password box; a correct password sets a
 * cookie and lets them in. Nothing of the app is served until then.
 *
 * SET THE PASSWORD: Vercel → Project → Settings → Environment Variables →
 *   SITE_PASSWORD = <your password>   (then redeploy).
 * Falls back to DEFAULT_PASSWORD if unset, so the gate is never left open.
 */
export const config = { matcher: "/(.*)" };

const DEFAULT_PASSWORD = "vespermanor";
const COOKIE = "wm_gate";
const MAX_AGE = 60 * 60 * 24 * 7; // 7 days

// Cookie value = hash of the password, so it isn't the raw password and it
// auto-invalidates if the password is changed.
async function tokenFor(password) {
  const bytes = new TextEncoder().encode("writers-manor::" + password);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export default async function middleware(request) {
  const password = (process.env.SITE_PASSWORD || DEFAULT_PASSWORD).trim();
  const expected = await tokenFor(password);
  const url = new URL(request.url);

  // 1) Handle the login form submission
  if (request.method === "POST" && url.pathname === "/__enter") {
    let submitted = "";
    try {
      const form = await request.formData();
      submitted = String(form.get("password") || "");
    } catch (_) { /* ignore */ }

    if (submitted === password) {
      return new Response(null, {
        status: 303,
        headers: {
          Location: "/",
          "Set-Cookie": `${COOKIE}=${expected}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${MAX_AGE}`,
        },
      });
    }
    return loginResponse(true);
  }

  // 2) Already authenticated? (cookie present and valid)
  const cookies = request.headers.get("cookie") || "";
  if (cookies.split(/;\s*/).includes(`${COOKIE}=${expected}`)) {
    return; // pass through to the app
  }

  // 3) Otherwise, show the gate
  return loginResponse(false);
}

function loginResponse(failed) {
  const html = `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>The Writer's Manor</title>
<style>
  *{box-sizing:border-box}
  body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
    background:radial-gradient(ellipse at 50% 28%, #1c0c0c 0%, #0a0404 62%, #050202 100%);
    font-family:'Palatino Linotype',Palatino,Georgia,serif;color:#c8bfb0;padding:20px}
  .gate{width:min(420px,92vw);text-align:center;padding:42px 34px;
    background:rgba(10,4,4,0.72);border:1px solid rgba(201,168,124,0.25);border-radius:8px;
    box-shadow:0 0 90px rgba(100,20,20,0.25),inset 0 0 60px rgba(0,0,0,.5)}
  .ornament{font-size:30px;color:#8a6a3e;margin-bottom:8px}
  h1{font-size:27px;font-weight:normal;letter-spacing:.04em;color:#c9a87c;margin:0 0 6px}
  p.sub{font-size:14px;color:#7a6e60;margin:0 0 26px;font-style:italic}
  input{width:100%;padding:12px 14px;background:rgba(0,0,0,.35);
    border:1px solid rgba(201,168,124,.3);border-radius:4px;color:#f3e9d6;
    font-family:inherit;font-size:16px;outline:none}
  input:focus{border-color:#c9a87c}
  button{margin-top:14px;width:100%;padding:12px;background:#c9a87c;color:#1a1012;border:none;
    border-radius:4px;font-family:inherit;font-size:15px;letter-spacing:.08em;
    text-transform:uppercase;cursor:pointer}
  button:hover{background:#d8b888}
  .err{color:#cc5a5a;font-size:13px;margin-top:14px;min-height:16px}
</style></head>
<body>
  <form class="gate" method="POST" action="/__enter" autocomplete="on">
    <div class="ornament">&#10086;</div>
    <h1>The Writer's Manor</h1>
    <p class="sub">A private beta. Speak the word to enter.</p>
    <input type="password" name="password" placeholder="Password" autofocus autocomplete="current-password" aria-label="Password"/>
    <button type="submit">Enter</button>
    <div class="err">${failed ? "That isn't the word. Try again." : ""}</div>
  </form>
</body></html>`;
  return new Response(html, {
    status: 401,
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
  });
}
