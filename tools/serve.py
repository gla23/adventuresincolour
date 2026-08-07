#!/usr/bin/env python3
"""Local preview server for both the current site and the original Wix scrape.

    ./tools/serve.py            # http://localhost:8000
    ./tools/serve.py 9000       # a different port

    Current site   http://localhost:8000/
    Original Wix   http://localhost:8000/www.adventuresincolour.co.uk/

Always serves from the repo root, never from inside the scrape folder. The
scraped pages reference their assets as ../static.wixstatic.com/..., so a
server rooted at www.adventuresincolour.co.uk/ would put every image, font and
stylesheet above the document root, and they'd all 404.

It also forces text/html for extensionless files. wget saved the scraped pages
under their URL paths (about-me, get-in-touch, ...) with no .html suffix, and
the stdlib server would label those application/octet-stream — the browser then
downloads them instead of rendering. Renaming them to .html is not a fix: all
17 internal links point at the extensionless names.

Known gaps when viewing the original, none of which stop it rendering:
  - Wix's JavaScript bundles 404. wget saved them with the query string baked
    into the filename, and a server strips the query when resolving a path.
    Doesn't matter: the pages are server-rendered with their CSS inlined.
  - Two images are Wix's blurred loading placeholders. The real files were
    lazy-loaded by that same missing JavaScript, so the scrape never got them.
"""

import functools
import http.server
import os
import socketserver
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRAPE = 'www.adventuresincolour.co.uk'


class Handler(http.server.SimpleHTTPRequestHandler):
    def guess_type(self, path):
        # Extensionless file -> it's one of the scraped pages, serve as HTML.
        if os.path.isfile(path) and '.' not in os.path.basename(path):
            return 'text/html; charset=utf-8'
        return super().guess_type(path)

    def log_message(self, fmt, *args):
        status = str(args[1]) if len(args) > 1 else ''
        # Only surface failures; successful requests are noise.
        if status.startswith(('4', '5')):
            sys.stderr.write('  %s %s\n' % (status, args[0]))


class Server(socketserver.TCPServer):
    allow_reuse_address = True


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(Handler, directory=ROOT)

    print('Serving %s\n' % ROOT)
    print('  Current site   http://localhost:%d/' % port)
    if os.path.isdir(os.path.join(ROOT, SCRAPE)):
        print('  Original Wix   http://localhost:%d/%s/' % (port, SCRAPE))
    print('\nOnly errors are logged. Ctrl-C to stop.\n')

    try:
        with Server(('127.0.0.1', port), handler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
    except OSError as exc:
        sys.exit('Could not start on port %d: %s' % (port, exc))


if __name__ == '__main__':
    main()
