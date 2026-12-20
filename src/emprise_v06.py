"""Indicative search envelope only. No surveyed control points."""
from math import radians, sin, cos, tan, log, pi, sqrt, exp, floor
import json
lat,lon=49+7/60+13/3600,6+10/60+32/3600
phi=radians(lat)
e=sqrt(1-(1-1/298.257222101)**2)
n=0.725607765053267
c=11754255.426096
L=log(tan(pi/4+phi/2)*((1-e*sin(phi))/(1+e*sin(phi)))**(e/2))
r=c*exp(-n*L)
theta=n*radians(lon-3)
x=700000+r*sin(theta)
y=12655612.049876-r*cos(theta)
print(json.dumps({'repere_geographique_approximatif':[lon,lat],
'projection':'EPSG:2154','centre_m':[round(x),round(y)],
'emprise_recherche_m':[round(x)-150,round(y)-150,round(x)+150,round(y)+150],
'coins_nord_ouest_km':[[i,j+1] for i in range(floor((x-150)/1000),floor((x+150)/1000)+1)
for j in range(floor((y-150)/1000),floor((y+150)/1000)+1)],
'nuage_charge':False},indent=2))
