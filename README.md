# LunaNode Tools

Scripts for [LunaNode](https://www.lunanode.com/) Dynamic API: VM snapshots and VM listing. Uses the [lndynamicapi](https://wiki.lunanode.com/index.php/API) client library.

## Setup

1. **Copy the sample config and add your credentials**

   ```bash
   cp config.sample.json config.json
   ```

   Edit `config.json` and set:
   - `api_id` — 16-character API ID from the LunaNode control panel
   - `api_key` — 128-character API key from the LunaNode control panel

   API credentials are in the control panel under **API** (Dashboard → API). The file `config.json` is gitignored; never commit it.

2. **Install Python dependencies** (for `ln_tools.py`)

   ```bash
   python3 -m pip install -r requirements.txt
   ```

## Usage

### Create VM snapshots (Python)

Creates a snapshot of each VM listed in `config.json` under `snapshots`. Snapshot names are `{name}: YYYY-MM-DD`.

```bash
./ln_tools.py
# or
python3 ln_tools.py
```

Configure which VMs to snapshot by editing `config.json` → `snapshots` (add/remove entries with `name` and `vm_id`).

### List VMs (PHP)

Prints the list of VMs from your account:

```bash
php ln_tools.php
```

Uses the same `config.json` for API credentials.

## Config file

- **`config.sample.json`** — Template (safe to commit). Copy to `config.json` and fill in credentials.
- **`config.json`** — Your real config with credentials and snapshot list. Do not commit.

**`config.json` shape:**

- `api_id` (string) — LunaNode API ID
- `api_key` (string) — LunaNode API key  
- `snapshots` (array) — VMs to snapshot. Each entry: `{ "name": "label", "vm_id": "uuid" }`
- `volumes` (array) — Reserved for future use (e.g. volume backups)

## API docs

LunaNode Dynamic API: https://wiki.lunanode.com/index.php/API
