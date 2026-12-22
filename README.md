# subnet-calculator

CIDR, masks and host ranges.

## Run

```bash
python subnet.py 192.168.10.77/26
```

## Example output

```text
192.168.10.77/26
  mask        255.255.255.192
  network     192.168.10.64
  broadcast   192.168.10.127
  first host  192.168.10.65
  last host   192.168.10.126
  hosts       62
```

## Concepts practised

- CIDR notation
- Bit masking

## Tests

```bash
pytest
```
