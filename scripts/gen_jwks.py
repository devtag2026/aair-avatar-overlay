# Generates an RSA keypair and JWKS JSON for Avatar API
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
import json, base64, os, sys

def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b'=')
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
priv = key.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption()
)
pub = key.public_key()
nums = pub.public_numbers()
n = b64u(nums.n.to_bytes((nums.n.bit_length()+7)//8, 'big')).decode()
e = b64u(nums.e.to_bytes((nums.e.bit_length()+7)//8, 'big')).decode()
jwk = {"kty":"RSA","n":n,"e":e,"alg":"RS256","use":"sig","kid":"avatar-key-1"}
jwks = {"keys":[jwk]}
open("avatar_private_key.pem","wb").write(priv)
open("avatar_jwks.json","w").write(json.dumps(jwks, indent=2))
print("Wrote avatar_private_key.pem and avatar_jwks.json")
