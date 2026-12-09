#!/usr/bin/env python3
"""Conditional outgoing pair/hidden lead model. Usage: python lead.py NOV7.py"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from collections import defaultdict
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=p.read_text().split('# Original six-bit 64 history')[0]; s=s.replace('Delta=3/20-80*pi/(1053*phi)\neta=-log(Delta)\n',''); exec(s)
C=np.zeros((20,12)); faces=ico['faces']
for j,f in enumerate(faces): C[j,f]=1
A=np.array([[len(set(f)&set(g))==2 for g in faces] for f in faces],float)
L=3*np.eye(20)-A; Ph=np.eye(20)-C@np.linalg.solve(C.T@C,C.T)
P3=Ph@(5*np.eye(20)-L)/2; P5=Ph@(L-3*np.eye(20))/2
la,U=eigh(ico['b1']@ico['b1'].T); la=la[1:]; U=U[:,1:]; CU=C@U
P=[P3,P5]; N=24

def pairs(theta,K):
    w=np.sqrt(la[None,:]+2*r*r*(1-np.cos(theta-2*pi*np.arange(N)[:,None]/N)))
    groups=defaultdict(lambda:np.zeros((20,20))); count=0
    for m in range(N):
        n=(K-m)%N
        for i in range(11):
            for j in range(11):
                a,b=m*11+i,n*11+j
                if a>b: continue
                t=(CU[:,i]*CU[:,j]); t=Ph@t
                g=(sqrt(2) if a==b else 2)*t/(2*sqrt(N*w[m,i]*w[n,j]))
                groups[round(w[m,i]+w[n,j],11)]+=np.outer(g,g);count+=1
    out=[]; err=0
    for proj in P:
        E=[]; G=[]
        for x,M in sorted(groups.items()):
            g=np.trace(proj@M)/4
            if g>1e-12:E.append(x);G.append(g)
            err=max(err,np.linalg.norm(proj@M@proj-g*proj),np.linalg.norm(P3@M@P5))
        out.append((np.array(E),np.sqrt(G)))
    assert err<1e-10
    return out,count,err

def run(theta,K,size):
    out,count,err=pairs(theta,K)
    print('theta,K,Nlead,pairs,Gramerr',format(theta,'.9f'),K,size,count,format(err,'.3g'))
    z=np.arange(1,size+1)*pi/(size+1); endpoint=np.sqrt(2/(size+1))*np.sin(z)
    t=np.linspace(100,200,201)
    results=[]
    for mu,(E,g) in zip((18,16),out):
        base=mu+2*r*r*(1-np.cos(2*theta-2*pi*K/N)); om=np.sqrt(base+2*r*r*(1-np.cos(z)))
        v=endpoint/np.sqrt(2*om); B=np.outer(g,v); H=np.block([[np.diag(E),B],[B.T,np.diag(om)]])
        en,Q=eigh(H); d=len(E); psi=np.r_[g/np.linalg.norm(g),np.zeros(size)]
        coeff=Q.T@psi; states=Q@(coeff[:,None]*np.exp(-1j*en[:,None]*t));
        surv=(abs(states[:d])**2).sum(axis=0); h=endpoint@states[d:];
        bounds=(en<sqrt(base)-1e-7)|(en>sqrt(base+4*r*r)+1e-7)
        trapped=(abs(coeff[bounds])**2).sum()
        # Bound projection of source state and mean pair survival distinguish escape from reversible capture.
        normerr=np.max(abs((abs(states)**2).sum(axis=0)-1))
        actual=np.einsum('it,ij,jt->t',states.conj(),H,states).real
        assert normerr<1e-10 and np.max(abs(actual-psi@H@psi))<1e-9
        # Independent arbitrary bright input controls, energy basis endpoints + equal superposition.
        controls=np.eye(d)[:,[0,d//2,d-1]]; controls=np.column_stack([controls,np.ones(d)/sqrt(d)])
        cc=Q[:d].T@controls
        bound_controls=(abs(cc[bounds])**2).sum(axis=0)
        row=(mu,d,float(g@g),float(sqrt(base)),float(sqrt(base+4*r*r)),float(en[0]),float(trapped),float(surv.mean()),float((abs(h)**2).mean()),[round(float(x),8) for x in bound_controls])
        print('mu bright gain bandlo bandhi Emin trapped latepair latecontact controls',row)
        results.append(row)
    print('lead escape ratio P5/P3 (bound complement)',(1-results[1][6])/(1-results[0][6]))
    return results

if __name__=='__main__':
    for th in (theta,0.,2*pi/3):
        k=2*int(np.argmin(2-2*np.cos(th-2*pi*np.arange(N)/N)))%N
        run(th,k,256)
    run(theta,18,512); run(theta,17,256); run(theta,19,256)
    print('ALL CHECKS PASSED')
