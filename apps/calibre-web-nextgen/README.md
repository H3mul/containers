# calibre-web-nextgen

[Our fork](https://github.com/H3mul/Calibre-Web-NextGen) of [Calibre-Web-NextGen](https://github.com/new-usemame/Calibre-Web-NextGen) with [watchexec](https://github.com/watchexec/watchexec) and the metadata providers of [calibre-providers](https://github.com/H3mul/calibre-providers) added. Without a command it starts like the upstream image.

- **Why:** a second container can run a `calibredb` command whenever the library changes, with the same calibre version as the web app and without a second large image.
- **Tags:** `rolling` and the NextGen release that the fork contains (`version` in `.ci/metadata.yaml`).

## Run a command when the library changes

Override the command; this skips the startup of the web app. Changes made by other machines on NFS or SMB cause no inotify events, so use `--poll`:

```yaml
command:
  - watchexec
  - --poll=30s
  - --debounce=30s
  - --on-busy-update=queue
  - --rerun-after=15m # also repeats a failed run
  - --shell=none
  - --watch=/calibre-library/metadata.db
  - --
  - /scripts/on-change.py
```

The command runs once at the start and then once per burst of changes. A failing command does not stop the watcher.

## Update NextGen

The image is built from the `main` of [our fork](https://github.com/H3mul/Calibre-Web-NextGen), with the fork's own Dockerfile. A push to the fork does not start a build here.

1. Merge the new NextGen release into the fork's `main`.
2. Set `version` in `.ci/metadata.yaml` to that release. This starts the build.
