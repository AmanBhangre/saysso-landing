# Saysso landing page

The landing page and waitlist for Saysso. One static HTML file, no framework and no build step to serve it.

## What's here

- `index.html`: the whole page, with its CSS and a few KB of JavaScript inline.
- `fonts/`: Bricolage Grotesque and Instrument Sans, Latin subset, self-hosted. Both are under the SIL Open Font License 1.1 (see the `OFL-*.txt` files next to them).
- `src/page.html` and `build.py`: the template the page is built from. Edit the template, then run `python3 build.py` to regenerate `index.html`.
- `supabase/waitlist.sql`: the table and function behind the waitlist form.

## Running it locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Hosting

The site is served by GitHub Pages from the `main` branch, root folder. Any static host works: upload `index.html` and the `fonts/` folder.

## The waitlist

The form posts sign-ups to a Supabase function, `join_waitlist`. The endpoint and key are set in `build.py` and written onto the `<html>` tag as `data-waitlist-endpoint` and `data-waitlist-key`.

The key in the page is Supabase's publishable key, which is meant to be public. It can only call `join_waitlist`, which adds a sign-up. It cannot read, change or delete the list: the table has row level security on and no public access.

To send sign-ups somewhere else, change the two values in `build.py` and run `python3 build.py`. Any endpoint that accepts a JSON POST of `{"email", "source", "page", "createdAt", "platform"?}` and allows cross-origin requests works.

## License

The code is under the MIT License (see `LICENSE`). The fonts keep their own SIL Open Font License.
