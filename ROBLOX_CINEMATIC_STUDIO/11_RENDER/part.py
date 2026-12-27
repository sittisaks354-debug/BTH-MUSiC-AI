import film,sys
for a in sys.argv[1].split(','):
    i,t0,t1=a.split(':');i=int(i);s=film.SH[i]['start'];film.run(i,range(round((s+float(t0))*30),round((s+float(t1))*30)),540,5,2,'fr/%04d.jpg')
