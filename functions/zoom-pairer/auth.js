// Zoom OAuth redirect for Rob's exchange pairing app (/zoom-pairer).
// Zoom sends Rob here after he approves the app. We swap the code for a token
// and ask Zoom for a link that opens the app inside the Zoom client.
// Needs two secrets in Cloudflare Pages > Settings > Variables and secrets:
//   ZOOM_CLIENT_ID, ZOOM_CLIENT_SECRET
// Sets no cookies and stores nothing.

const HEADERS = {
  'Content-Type': 'text/html; charset=utf-8',
  'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
  'X-Content-Type-Options': 'nosniff',
  'Referrer-Policy': 'same-origin',
  'Content-Security-Policy': "default-src 'self'; style-src 'unsafe-inline'",
  'X-Robots-Tag': 'noindex, nofollow',
  'Cache-Control': 'no-store',
};

function page(title, text, status = 200) {
  return new Response(
    `<!DOCTYPE html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">` +
    `<title>${title}</title><body style="font:17px/1.5 system-ui,sans-serif;max-width:520px;margin:60px auto;padding:0 20px;color:#1b2a41">` +
    `<h1 style="font-size:24px">${title}</h1><p>${text}</p></body></html>`,
    { status, headers: HEADERS });
}

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  const code = url.searchParams.get('code');
  if (!code) return page('Exchange Pairer', 'Add the app from the Zoom Marketplace to install it.');
  if (!env.ZOOM_CLIENT_ID || !env.ZOOM_CLIENT_SECRET) {
    return page('Almost there', 'Zoom approved the app, but the site is missing its Zoom keys, so it could not finish. Add them in Cloudflare and try again.', 500);
  }

  const redirectUri = `${url.origin}${url.pathname}`;
  const tokenRes = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      Authorization: 'Basic ' + btoa(`${env.ZOOM_CLIENT_ID}:${env.ZOOM_CLIENT_SECRET}`),
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: new URLSearchParams({ grant_type: 'authorization_code', code, redirect_uri: redirectUri }),
  });
  if (!tokenRes.ok) {
    return page('Something went wrong', `Zoom refused the sign-in (error ${tokenRes.status}). Try adding the app again.`, 502);
  }
  const { access_token } = await tokenRes.json();

  const linkRes = await fetch('https://api.zoom.us/v2/zoomapp/deeplink', {
    method: 'POST',
    headers: { Authorization: `Bearer ${access_token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ action: JSON.stringify({ url: '/zoom-pairer', role_name: 'Owner', verified: 1, role_id: 0 }) }),
  });
  if (linkRes.ok) {
    const { deeplink } = await linkRes.json();
    if (deeplink) return Response.redirect(deeplink, 302);
  }
  return page('Installed', 'Exchange Pairer is now on your Zoom account. In a meeting, open Apps and choose it.');
}
