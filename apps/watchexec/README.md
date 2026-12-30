# watchexec

[watchexec](https://github.com/watchexec/watchexec) on Alpine: runs a command when files change. Upstream publishes binaries but no image.

- **Tags:** `rolling` and the upstream release (`version` in `.ci/metadata.yaml`, tracked by Renovate).
- **Entrypoint:** `watchexec`; its options and the command are the arguments.

## Watch a file on a network share

Changes made by other machines on NFS or SMB cause no inotify events, so use `--poll`:

```sh
docker run -v /mnt/share:/data ghcr.io/h3mul/watchexec:rolling \
  --poll 30s --debounce 60s --on-busy-update queue --rerun-after 1h --shell none \
  -w /data/some.db -- /data/on-change.sh
```

The command runs at the start (`--postpone` turns that off), once per burst of changes, and again after an hour without a run, which also repeats a failed one. A failing command does not stop the watcher.

## When the command needs another image

The binary is static. Copy it into a shared volume with an init container, and start it from the image that has the command:

```yaml
initContainers:
  - name: watchexec
    image: ghcr.io/h3mul/watchexec:v2.10.0
    command: [cp, /usr/local/bin/watchexec, /watchexec/]
    volumeMounts: [{name: watchexec, mountPath: /watchexec}]
containers:
  - name: job
    image: some/image
    command: [/watchexec/watchexec, --poll, 30s, -w, /data/some.db, --, some-command]
    volumeMounts: [{name: watchexec, mountPath: /watchexec}]
volumes:
  - {name: watchexec, emptyDir: {}}
```
