"""Inspect the publisher's source workbooks for Figs 1 and 2 of Chen et al. Nat. Phys. 17, 121."""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from hashlib import sha256
import argparse,json

import networkx as nx
import numpy as np
from scipy.spatial import ConvexHull,Delaunay,cKDTree


def sheet(path,name):
    with ZipFile(path) as arch,arch.open('xl/worksheets/'+name+'.xml') as source:
        parser=ET.iterparse(source,events=['end'])
        rows=[]
        for event,el in parser:
            if not el.tag.endswith('}row'):continue
            values=[float(v.text) for c in el for v in c if v.tag.endswith('}v')]
            if values: rows.append(values)
            el.clear()
    return np.asarray(rows)


def link(pos,idx):
    tess=Delaunay(pos)
    star=tess.simplices[np.any(tess.simplices==idx,axis=1)]
    faces=star[star!=idx].reshape(-1,3)
    graph=nx.Graph()
    for a,b,c in faces:graph.add_edges_from(((a,b),(b,c),(c,a)))
    outside=np.array(sorted(graph.nodes))
    radius=np.linalg.norm(pos[outside]-pos[idx],axis=1)
    return dict(center=[float(v) for v in pos[idx]],vertices=len(outside),
               edges=graph.number_of_edges(),triangles=len(faces),
               is_icosahedron=nx.is_isomorphic(graph,nx.icosahedral_graph()),
               spoke_lengths=[float(v) for v in sorted(radius)],
               degree_sequence=sorted(int(val) for _,val in graph.degree))


def analyze(figure1,figure2):
    parts=[sheet(figure1,'sheet'+str(i)) for i in range(1,4)]
    xyz=np.vstack(parts)
    r=dict(file1_sha256=sha256(figure1.read_bytes()).hexdigest(),
           file2_sha256=sha256(figure2.read_bytes()).hexdigest(),fig1_ico_sheet_sizes=[len(p) for p in parts])
    probes={}
    for desc,center in [('origin',np.zeros(3)),('mean_position',xyz.mean(axis=0)),('bounds_midpoint',0.5*(xyz.min(axis=0)+xyz.max(axis=0)))]:
        idx=int(np.argmin(np.linalg.norm(xyz-center,axis=1)))
        probes[desc]={'probe':center.tolist(),'nearest_id_zero_based':idx,'shell':link(xyz,idx)}
    r['fig1_probes']=probes
    # Follow the published twelve-neighbour local-shell convention. For the fixed
    # number twelve, the convex-hull facet graph can be tested without a radius.
    tree=cKDTree(xyz)
    for rank,center_index in enumerate(np.argsort(np.linalg.norm(xyz,axis=1)),1):
        d,ids=tree.query(xyz[center_index],k=14)
        hull=ConvexHull(xyz[ids[1:13]])
        graph=nx.Graph()
        for a,b,c in hull.simplices:
            graph.add_edges_from([(a,b),(b,c),(c,a)])
        signed=hull.equations[:,:3]@xyz[center_index]+hull.equations[:,3]
        if np.max(signed)<0 and nx.is_isomorphic(graph,nx.icosahedral_graph()):
            r['closest_radius_ranked_12_neighbor_icosahedron']=dict(rank_of_center=rank,
                center=xyz[center_index].tolist(),center_distance_from_origin=float(np.linalg.norm(xyz[center_index])),
                center_particle_row_zero_based=int(center_index),shell_radius_12th=float(d[12]),
                next_radius_13th=float(d[13]),number_of_triangular_faces=len(hull.simplices))
            break
    for name,idx in [('ICO-t',1),('FCC-t',2)]:
        a=sheet(figure2,'sheet'+str(idx))
        times,ns=np.unique(a[:,-1],return_counts=True)
        r[name]=dict(shape=list(a.shape),coordinates_ranges=[a[:,:3].min(axis=0).tolist(),a[:,:3].max(axis=0).tolist()],
                     times=times.tolist(),points_per_time=ns.tolist())
    return r

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('figure1',type=Path)
    parser.add_argument('figure2',type=Path)
    args=parser.parse_args()
    print(json.dumps(analyze(args.figure1,args.figure2),indent=2))
