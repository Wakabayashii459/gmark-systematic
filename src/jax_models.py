import jax.numpy as jnp
from jax import jit

@jit
def jax_vol(r):
    return jnp.std(r[-200:]) * jnp.sqrt(252*24)

@jit
def jax_vol_ratio(r):
    fast = jnp.std(r[-50:])
    slow = jnp.std(r[-500:])
    return fast / (slow + 1e-9)

if __name__ == "__main__":
    import numpy as np
    r = jnp.array(np.random.randn(10000))
    print("Vol:", jax_vol(r))
    print("Vol ratio:", jax_vol_ratio(r))
