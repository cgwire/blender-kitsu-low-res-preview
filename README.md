Full article: https://blog.cg-wire.com/blender-kitsu-low-res-preview

## Usage

1. Make sure you have execution rights on both `preview.sh` and `watermark.sh` scripts:

```bash
chmod 750 watermark.sh preview.sh
```

2. Run this command to upload a new low-resolution preview to an existing Kitsu asset task:

```bash
./preview.sh
```

## Manual steps

1. Alternatively you can start by generate a preview `preview.mp4`:

```
python3 render.py
```

2. Watermark it:

```
./watermark.sh
```

3. And upload it:

```
python3 upload.py
```
