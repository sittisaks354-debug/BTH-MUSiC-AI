import film,sys
i=int(sys.argv[1]);s=film.SH[i];a=round(s['start']*30);film.run(i,range(a,a+round(s['dur']*30)),540,5,2,'fr/%04d.jpg')
