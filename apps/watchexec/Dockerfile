FROM alpine:3.25.1@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e

ARG VERSION

# The static (musl) release instead of `apk add watchexec`, so that the binary also runs when it is copied into an
# image with another libc (see README)
RUN set -eu; cd /tmp; \
    name="watchexec-${VERSION#v}-$(uname -m)-unknown-linux-musl"; \
    url="https://github.com/watchexec/watchexec/releases/download/${VERSION}"; \
    wget -q "${url}/${name}.tar.xz" "${url}/SHA256SUMS"; \
    grep " ${name}.tar.xz$" SHA256SUMS | sha256sum -c -; \
    tar -xJf "${name}.tar.xz" -C /usr/local/bin --strip-components=1 "${name}/watchexec"; \
    rm -f "${name}.tar.xz" SHA256SUMS; \
    watchexec --version

ENTRYPOINT ["watchexec"]
