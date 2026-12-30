# calibre-web-nextgen

[Calibre-Web-NextGen](https://github.com/new-usemame/Calibre-Web-NextGen) with [watchexec](https://github.com/watchexec/watchexec) added. Without a command it is the upstream image, unchanged.

- **Why:** a second container can run a `calibredb` command whenever the library changes, with the same calibre version as the web app and without a second large image.
- **Tags:** `rolling` and the upstream image tag (`version` in `.ci/metadata.yaml`, tracked by Renovate once a week, because upstream releases several times a day).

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
