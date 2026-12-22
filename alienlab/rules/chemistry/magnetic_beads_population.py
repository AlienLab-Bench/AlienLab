"""One finite, inspectable material population shared by grading and every camera."""
from functools import lru_cache
import math
import numpy as np
from alienlab.core.rules import rule


@lru_cache(maxsize=128)
def _ranks(seed,count):
    return tuple(int(v) for v in np.random.default_rng(seed).permutation(count))


@rule('chemistry/magnetic_beads_population')
def population(diameter_nm,aspect_ratio,responsive_fraction,closed_fraction,
               brown_fraction,separate_fraction,seed,*,particle_count=20,size_spread=0.025):
    """Textbook convention: twenty equally weighted, slightly size-disperse particles.

    Continuous constitutive laws determine finite particle states, not a second
    invisible grading population. Fractions round to nearest particle, half up.
    An adhesive particle joins a neighbour; an odd group has three members, so
    no supposedly clustered particle is drawn as an isolated singleton. A bonded
    group is collected as a unit if any member responds to the fixed field.
    """
    n=particle_count
    def number(f):return max(0,min(n,int(math.floor(n*f+0.5))))
    ranks=_ranks(seed,n)
    nmag=number(responsive_fraction);nclosed=number(closed_fraction);nbrown=number(brown_fraction)
    nbound=n-number(separate_fraction)
    if nbound==1:nbound=2
    bonded=sorted(sorted(range(n),key=lambda i:ranks[i])[:nbound])
    groups=[]
    if len(bonded)%2:
        groups.append(tuple(bonded[:3]));bonded=bonded[3:]
    groups.extend(tuple(bonded[i:i+2]) for i in range(0,len(bonded),2))
    bound={i for g in groups for i in g}
    groups.extend((i,) for i in range(n) if i not in bound)
    group_of={i:g for g in groups for i in g}
    particles=[]
    for i in range(n):
        group=group_of[i]
        particles.append(dict(index=i,diameter_nm=diameter_nm*(1+size_spread*math.sin(i*2.4)),
             aspect_ratio=aspect_ratio,magnetic=ranks[i]<nmag,
             captured=any(ranks[j]<nmag for j in group),shell_closed=ranks[i]<nclosed,
             brown_core=ranks[i]<nbrown,group=group[0],separate=len(group)==1))
    counts=dict(total=n,captured=sum(p['captured'] for p in particles),
                closed=sum(p['shell_closed'] for p in particles),brown=sum(p['brown_core'] for p in particles),
                separate=sum(p['separate'] for p in particles),
                spherical=sum(p['aspect_ratio']<=1.2 for p in particles),
                separate_spheres=sum(p['separate'] and p['aspect_ratio']<=1.2 for p in particles))
    return dict(particles=particles,groups=groups,counts=counts,
                responsive=counts['captured']/n,closed_fraction=counts['closed']/n,
                brown_fraction=counts['brown']/n,separate_fraction=counts['separate']/n,
                intrinsic_fractions=dict(responsive=responsive_fraction,closed=closed_fraction,
                                        brown=brown_fraction,separate=separate_fraction))
