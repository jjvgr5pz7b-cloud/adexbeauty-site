"""Keep the deployed staging build separate from the future production release."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_settings():
    parser = argparse.ArgumentParser()
    parser.add_argument('--profile', choices=['staging', 'production'], default='staging')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    config = json.loads((ROOT / 'build/site.config.json').read_text())
    if args.profile == 'production':
        config.update(json.loads((ROOT / 'build/site.production.json').read_text()))
    site = (args.output or ROOT / ('site' if args.profile == 'staging' else 'dist/production')).resolve()
    if args.profile == 'production' and site == (ROOT / 'site').resolve():
        parser.error('Production must not overwrite the published staging directory.')
    return config, site, args.profile
