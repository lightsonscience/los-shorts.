const DR=(t,o={})=>drag(t,{y:62,wing:1,wheel:1,jaw:1.0,head:HD(4,118,-60,{pitch:.35}),...o});
S(0,1,{sun:'side',sh:230,fs:1},t=>{X0();only();DR(t);look([44,100,60],[4,112,-44],62,0,{abs:1,ap:0})});
S(1,2,{sun:'back',sh:230,fs:1},t=>{X0();only();DR(t,{jaw:1.6,head:HD(4,104,-30,{pitch:.5})});look([-10,64,86],[4,104,-30],62,0,{abs:1,ap:0})});
S(2,3,{sun:'side',sh:230,fs:1},t=>{X0();only();DR(t);look([-30,26,70],[0,84,-130],78,0,{abs:1,ap:0})});
