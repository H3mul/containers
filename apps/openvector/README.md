# openvector

[OpenVector](https://github.com/Microck/openvector) web editor (raster-to-vector, runs in the browser tab; images never leave the client), self-hosted.

- **Builder stage:** Rust nightly + WASI SDK + wasm-bindgen compile the GPUI editor to wasm (`web/build-browser.py`). Long build; cached by the GHA layer cache.
- **Runner stage:** Caddy serving the static `dist/` on `:8080` with the COOP/COEP headers the editor needs (shared wasm memory). `/healthz` for probes. Terminate TLS in front: the editor needs a secure context (HTTPS or localhost).
- **Tags:** `rolling` and the upstream release (`version` in `.ci/metadata.yaml`, tracked by Renovate via git tags; the Dockerfile builds that tag).
- **Run:** `docker run -p 8080:8080 ghcr.io/h3mul/openvector:rolling`, then open `http://localhost:8080/editor/`.
