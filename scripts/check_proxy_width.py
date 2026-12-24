#!/usr/bin/env python3
"""
Settle the proxy width (K = 5 or K = 10) from the trained V6 checkpoint.

No notebook needs re-running. The question is what the model behind Table 1 was
actually built with, and the only non-circular evidence is a saved checkpoint from
that run: its Hi-C encoder's first Linear layer has one row per input column.

Why not check the feature file instead: V6_features_chr1.npz is produced by NB00,
whose PROXY_WIDTH_MODE *assumes* an answer (default 'K10'). Checking it would just
return the assumption. The checkpoint predates that rebuild, so it is evidence.

Run on Colab with Drive mounted, or anywhere the checkpoint is reachable:

    python3 check_proxy_width.py [--path /path/to/chr1_V6_model_best.pt]
"""
import argparse, glob, os, sys

SEARCH = [
    '/content/drive/MyDrive/Meth3DNet_V6',
    '/content/drive/MyDrive/Meth3DNet_TCGA',
    '/content/drive/MyDrive/Meth3DNet_Data',
    '/content/drive/MyDrive',
    os.path.expanduser('~/MyDrive'),
    os.getcwd(),
]
PATTERNS = ['*_V6_model_best.pt', '*V6*model*.pt', 'chr*_model_best.pt', '*.pt']


def find_checkpoint():
    for root in SEARCH:
        if not os.path.isdir(root):
            continue
        for pat in PATTERNS:
            hits = sorted(glob.glob(os.path.join(root, '**', pat), recursive=True))
            hits = [h for h in hits if os.path.getsize(h) > 10_000]
            if hits:
                return hits[0]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--path', default=None)
    args = ap.parse_args()

    path = args.path or find_checkpoint()
    if not path or not os.path.isfile(path):
        print('No V6 checkpoint found.\n')
        print('Looked for *_V6_model_best.pt under:')
        for r in SEARCH:
            print(f'  {r}')
        print('\nIf no checkpoint from the original V6 run survives, the proxy width')
        print('cannot be recovered from evidence. In that case do NOT cite a verified')
        print('parameter count: state the construction (K partner bins x 4 sample')
        print('tracks) and give the count for whichever K the Methods declares.')
        sys.exit(1)

    import torch
    sd = torch.load(path, map_location='cpu')
    sd = sd.get('state_dict', sd) if isinstance(sd, dict) else sd

    hic = [(k, tuple(v.shape)) for k, v in sd.items()
           if k.startswith('hic') and hasattr(v, 'shape') and v.ndim == 2]
    print(f'checkpoint: {path}')
    if not hic:
        print('\nNo 2-D tensor under a "hic" key. Layer names in this checkpoint:')
        for k in list(sd)[:30]:
            print(' ', k)
        sys.exit(1)

    name, shape = hic[0]
    width = shape[1]
    print(f'first Hi-C layer: {name}  weight shape {shape}')
    print(f'\n--> proxy input width = {width}\n')

    params = 122113 - (40 - width) * 128
    if width == 20:
        print('K = 5 (5 partner bins x 4 sample tracks).')
        print('Methods 1.1 as currently written is CORRECT:')
        print('  "HiCEncoder: 20->128->96->64 over a 20-dimensional proxy"')
        print(f'  parameter count {params:,}')
        print('\nRemove the parenthetical about the 122,113 figure, since it does not')
        print('describe this model.')
    elif width == 40:
        print('K = 10 (10 partner bins x 4 sample tracks).')
        print('Methods 1.1 needs REVERTING to:')
        print('  "HiCEncoder: 40->128->96->64 over a 40-dimensional proxy"')
        print(f'  parameter count {params:,}  (the verified figure)')
        print('\nAnd the proxy paragraph should read "top K = 10 partner bins", not K = 5.')
    else:
        print(f'Unexpected width {width}: K = {width / 4:g} if the 4-track layout holds.')
        print(f'Parameter count would be {params:,}.')
        print('Check the sample stacking before writing this into Methods.')

    print(f'\nFor reference, the ablation and benchmark run at width 8 '
          f'(real Hi-C): {122113 - (40 - 8) * 128:,} parameters.')


if __name__ == '__main__':
    main()
