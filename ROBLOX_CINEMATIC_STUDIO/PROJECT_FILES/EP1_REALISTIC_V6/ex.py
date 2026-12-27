import OpenEXR,numpy as np,PyOpenColorIO as ocio
C=ocio.Config.CreateFromFile('/usr/local/lib/python3.13/dist-packages/bpy/5.3/datafiles/colormanagement/config.ocio')
def proc(look='AgX - Medium High Contrast'):
    t=ocio.LookTransform();t.setSrc('scene_linear');t.setDst('AgX Base sRGB');t.setLooks(look);return C.getProcessor(t).getDefaultCPUProcessor()
def read(p):
    with OpenEXR.File(p,separate_channels=True) as f:
        c=f.channels();k={}
        for n,v in c.items():
            if n.endswith('Combined.R'):k['R']=v.pixels
            if n.endswith('Combined.G'):k['G']=v.pixels
            if n.endswith('Combined.B'):k['B']=v.pixels
            if n.lower().endswith('depth.z') or n.endswith('Depth.V') or n.endswith('.Z'):k['Z']=v.pixels
        return np.stack([k['R'],k['G'],k['B']],2).astype('f4').copy(),(k['Z'].astype('f4') if 'Z' in k else None),list(c)
if __name__=='__main__':
    import sys,cv2
    a,z,n=read(sys.argv[1]);print(n,a.shape,a.mean(),z if z is None else (z.min(),np.median(z),z.max()));P=proc();b=a.copy(order='C');P.applyRGB(b);cv2.imwrite(sys.argv[2],(np.clip(b,0,1)[:,:,::-1]*255).astype('u1'))
