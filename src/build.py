"""Regenera index.html, data.json y preview.html (vista previa autocontenida, fuera del repo)."""
import json, pathlib, sys
S=pathlib.Path(__file__).parent; sys.path.insert(0,str(S)); sys.dont_write_bytecode=True
from build_data import D
h=(S/'head.html').read_text(); j=(S/'script.js').read_text(); d=json.dumps(D,ensure_ascii=False,indent=1)
(S.parent/'data.json').write_text(d)
(S.parent/'index.html').write_text(h+'<script>\n'+j+'</script>\n</body>\n</html>\n')
if len(sys.argv)>1:
    e='<script>window.__DATA__='+json.dumps(D,ensure_ascii=False).replace('</','<\\/')+'</script>\n'
    pathlib.Path(sys.argv[1]).write_text(h+e+'<script>\n'+j+'</script>\n</body>\n</html>\n')
