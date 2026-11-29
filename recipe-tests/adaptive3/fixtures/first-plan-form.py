"""Supply a known first review ID so a scripted delegate can refer back to it."""
import json
from pathlib import Path
import runpy
import sys

data = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else json.load(sys.stdin)
request = data.get('request', data)
if request['question'] == 'Shall we make this change?':
    request.setdefault('review_id', 'initial-marker-proposal')
build_form = runpy.run_path(str(Path(__file__).with_name('review-builder.py')))['build_form']
print(json.dumps({'form': build_form(request)}))
