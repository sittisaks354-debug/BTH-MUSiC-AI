"""ann.py (V13, eyes only where the clip moves the mouth well): face planes, eyes and mouth of every key picture (pixels of the 576x1024 picture, checked by eye with grid.py)"""
A={
'S01':dict(inpad=5,quad=[[163,392],[272,394],[274,479],[165,485]],eyes=[[184,405,210,437],[241,405,263,437]],lash=5,hook=5,lashc=[30,26,26],keep=[[166,440,274,482],[212,422,239,446]]),
'S03':dict(inpad=6,nosetone=[[262,370,322,436,.62]],quad=[[114,250],[455,250],[461,533],[116,535]],eyes=[[163,327,249,406],[333,326,419,405]],lash=13,hook=12,lashc=[30,26,26],keep=[[256,372,328,440],[120,428,458,534]]),
'S04':dict(inpad=4,quad=[[181,540],[252,541],[257,605],[181,607]],eyes=[[193,553,212.5,574],[234,553,248,574]],lash=4,hook=2.5,lashrows=0,inset=1.,pad=6,lashc=[30,26,26],keep=[[181,580,258,608],[214.5,566,231.5,582]]),
}
