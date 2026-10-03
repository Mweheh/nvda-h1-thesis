from pathlib import Path
import hashlib,json
R=Path('E:/Thesis');expected={
'research_workflow_h1.png':'a42f3c1a141e81041e69824e0e20a983b398a647fdf74ba6b65d23d0d4a45815',
'research_workflow_h1.svg':'26d8d4ed07cc009c311fb7b088d5b436117f0a17c1d6720b6ffb0c19a3e69e6e',
'sliding_window_h1.png':'8f8f742f877ac2cd64bf017a6d0236372921656b8598e93a0ea812f21d055d2a',
'sliding_window_h1.svg':'f29e2f1006b31c9724a8a9dbd25246138608b23836b66bccd4acdf0f6b5bbded',
'lstm_cell_verified.png':'05b0f519aea1a8ff9297f48098f5c6f56d22e18558a980192f698667a5c629da',
'lstm_cell_verified.svg':'0614fa9bf6995053074eeb051c014c54c20df32d0ce89c97e1f5d36b1b17bcc9',
'random_forest_verified.png':'ea53e6ec57fd02cc2b389f24b4f56d1afa6c5248e5da780e7796252c1bc0f21b',
'random_forest_verified.svg':'2ca51d5af79c4bf8f404c78c1b9522c86065fa5fa6e42f0536966713e6a5c6f8'}
result={k:{'expected':h,'actual':hashlib.sha256((R/'figures/methodology'/k).read_bytes()).hexdigest()} for k,h in expected.items()};passed=all(x['expected']==x['actual'] for x in result.values());out={'status':'PASS' if passed else 'FAIL','pairs':4,'artifacts':result};(R/'logs/phase6r_final_diagram_hashes.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True);raise SystemExit(0 if passed else 1)
