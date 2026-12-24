import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Solve ax=b mod m and return all residue classes or an empty set.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
