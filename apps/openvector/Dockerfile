# syntax=docker/dockerfile:1@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
#
# OpenVector web editor (GPUI compiled to wasm, runs entirely in the browser).
# Stage 1 builds the static site (Rust nightly + WASI SDK + wasm-bindgen); stage 2 is just Caddy serving it.
# Toolchain pins come from web/README.md and web/build-browser.py upstream; bump them together with VERSION.

FROM node:22-bookworm@sha256:452a97b71465cc1dfb61eddf8e5f3b6f156bab7de21f37d25d8a61eaccc24844 AS builder

ARG VERSION
ARG WASI_SDK_VERSION=25
ARG WASM_BINDGEN_VERSION=0.2.129
ARG RUST_NIGHTLY=nightly-2026-11-26

ENV RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo PATH=/opt/cargo/bin:$PATH
RUN curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain none \
    && rustup toolchain install ${RUST_NIGHTLY} --profile minimal --target wasm32-wasip1-threads --component rust-docs

RUN curl -fsSL https://github.com/WebAssembly/wasi-sdk/releases/download/wasi-sdk-${WASI_SDK_VERSION}/wasi-sdk-${WASI_SDK_VERSION}.0-x86_64-linux.tar.gz \
    | tar -xz -C /opt && mv /opt/wasi-sdk-* /opt/wasi-sdk \
    && curl -fsSL https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${WASM_BINDGEN_VERSION}/wasm-bindgen-${WASM_BINDGEN_VERSION}-x86_64-unknown-linux-musl.tar.gz \
    | tar -xz -C /usr/local/bin --strip-components=1 --wildcards '*/wasm-bindgen'

ADD https://github.com/Microck/openvector.git#${VERSION} /src
WORKDIR /src/web

RUN npm ci
RUN WASI_SDK_PATH=/opt/wasi-sdk npm run build -- --out /out

FROM caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0

COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=builder /out /srv

ENV XDG_DATA_HOME=/tmp XDG_CONFIG_HOME=/tmp
USER 1000:1000
EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s CMD wget -q -O /dev/null http://127.0.0.1:8080/healthz || exit 1
