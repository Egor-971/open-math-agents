"""Encode branch ranks and relocate gate offsets; no mathematical result is trusted here."""
from pathlib import Path
root=Path(__file__).parent
old=(root/'bit-tape.bin').read_bytes()
gates=[line.split() for line in (root/'bit-gates.tsv').read_text().splitlines()]
needed={int(x[0]) for x in gates}|{int(x[1])-1 for x in gates}
mapping={};new=bytearray();i=0
while i<len(old):
    if i in needed:mapping[i]=len(new)
    rank=0
    while old[i]:
        assert old[i]==1
        rank+=1;i+=1
    i+=1
    code=1 if rank==0 else 0 if rank==1 else rank
    new.extend([1]*code);new.append(0)
mapping[len(old)]=len(new)
assert needed<=mapping.keys()
(root/'rank-tape.bin').write_bytes(new)
(root/'rank-gates.tsv').write_text(''.join(
    f'{mapping[int(a)]}\t{mapping[int(z)-1]+1}\t{may}\t{red}\t{depth}\n'
    for a,z,may,red,depth in gates))
print(f'Encoded {len(old)} raw bits as {len(new)} bits; relocated {len(gates)} gates.')
