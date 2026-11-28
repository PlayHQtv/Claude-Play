"""signed.py <upload_dir> <timestamp> <audit_context> <id=sig[@ts]> [id=sig[@ts] ...]  (optional @ts when one signature got a different timestamp)  -> <upload_dir>/signed.json (stays outside the repo).
Cloud name, api key and preset come from env __BRx09___CLOUD / __BRx09___KEY / __BRx09___PRESET (never stored in the repo)."""
import json, os, sys
d, ts, ac, pairs = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
out = [{"upload_params": {"colors": 0, "overwrite": True, "public_id": "__BRx08__/tmp/" + p.split('=')[0], "timestamp": int(p.split('@')[1]) if '@' in p else ts,
        "upload_preset": os.environ['__BRx09___PRESET'], "audit_context": ac}, "api_key": os.environ['__BRx09___KEY'], "signature": p.split('=')[1].split('@')[0],
        "host": "api.cloudinary.com", "cloud_name": os.environ['__BRx09___CLOUD']} for p in pairs]
json.dump(out, open(os.path.join(d, 'signed.json'), 'w')); print(len(out), 'signed')
