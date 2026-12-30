# Calibre-Web-NextGen plus watchexec. VERSION is the upstream image tag.
ARG VERSION

FROM alpine:3.25.1@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e AS watchexec

# renovate: datasource=github-releases depName=watchexec/watchexec
ARG WATCHEXEC_VERSION=v2.10.0

# The static (musl) release: Alpine's own package does not run on the Ubuntu below
RUN set -eu; cd /tmp; \
    name="watchexec-${WATCHEXEC_VERSION#v}-$(uname -m)-unknown-linux-musl"; \
    url="https://github.com/watchexec/watchexec/releases/download/${WATCHEXEC_VERSION}"; \
    wget -q "${url}/${name}.tar.xz" "${url}/SHA256SUMS"; \
    grep " ${name}.tar.xz$" SHA256SUMS | sha256sum -c -; \
    tar -xJf "${name}.tar.xz" -C /usr/local/bin --strip-components=1 "${name}/watchexec"

FROM ghcr.io/new-usemame/calibre-web-nextgen:${VERSION}

COPY --from=watchexec /usr/local/bin/watchexec /usr/local/bin/watchexec
RUN watchexec --version && calibredb --version
