# Our fork of Calibre-Web-NextGen plus watchexec and our metadata providers.
# "base" is the fork's image, built just before from `base` in .ci/metadata.yaml.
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

FROM base

COPY --from=watchexec /usr/local/bin/watchexec /usr/local/bin/watchexec
RUN watchexec --version && calibredb --version

ARG APP=/app/calibre-web-automated

# renovate: datasource=github-tags depName=H3mul/calibre-providers
ARG PROVIDERS_VERSION=v1.0.0

ADD --chmod=644 https://raw.githubusercontent.com/H3mul/calibre-providers/${PROVIDERS_VERSION}/providers/livelib/provider.py ${APP}/cps/metadata_provider/livelib.py

RUN --mount=type=bind,source=check_providers.py,target=/tmp/check_providers.py \
    CALIBRE_DBPATH="$(mktemp -d)" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="${APP}:${APP}/scripts" /lsiopy/bin/python3 /tmp/check_providers.py
