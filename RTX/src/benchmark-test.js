const verify={
 started:false,original(){},frame(){
   if(!verify.go||busy||verify.last===shown)return;
   verify.last=shown;
   if(verify.step.motion){pn=verify.yaw+.24*Math.sin(.065*verify.frames);me=true;}
   const t=performance.now();
   if(verify.frames>=12){
     verify.ms.push(t-verify.t);
     if(typeof costInfo!=="undefined")verify.io.push(costInfo.slice());
     if(f32[276]>0)verify.gpu.push(f32.slice(276,280));
   }
   verify.t=t;
   if(++verify.frames>=12+verify.n){
    verify.go=false;
    log("SCHED "+verify.step.name+" "+verify.ms.slice(0,38).map(x=>x.toFixed(1)));const xs=verify.ms.sort((a,b)=>a-b);
    const avg=xs.reduce((s,x)=>s+x,0)/xs.length;
    const cost=verify.io.length?verify.io[0].map((_,i)=>+(verify.io.reduce((s,v)=>s+v[i],0)/verify.io.length).toFixed(2)):[];
    const gpu=verify.gpu.length?Array.from({length:4},(_,i)=>{
     const data=verify.gpu.map(row=>row[i]).sort((a,b)=>a-b);
     return +data[data.length>>1].toFixed(3);
    }):[];
    log("BENCH "+verify.step.name+" count="+xs.length+" mean="+avg.toFixed(2)+"ms median="+xs[(xs.length*.5)|0].toFixed(2)+"ms P95="+xs[(xs.length*.95)|0].toFixed(2)+"ms fps="+(1000/avg).toFixed(1)+" cost "+JSON.stringify(cost)+" GPU ms [light,resolve,NGX,output] "+JSON.stringify(gpu));
    if(verify.png)send("snap:"+verify.label+"-"+verify.step.name+","+canvas.toDataURL("image/png").split(",")[1]);
    setTimeout(verify.next,145);
   }
 },index:0,go:false,label:"benchmark",n:160,png:false,
 steps:[
  {
    "name": "stage1440",
    "point": "stage",
    "motion": true
  },
  {
    "name": "stageQ",
    "point": "stage",
    "mode": 2,
    "motion": true
  },
  {
    "name": "snow",
    "point": "stage",
    "clock": "day",
    "season": "winter",
    "sky": "snow"
  },
  {
    "name": "gate",
    "point": "avenue",
    "clock": "day"
  },
  {
    "name": "lookout",
    "trip": "utatsu",
    "clock": "dusk"
  },
  {
    "name": "station",
    "trip": "station"
  }
],
 async next(){
  try{
   if(verify.index>=verify.steps.length){
     log("BENCH DONE");send("exit");return;
   }
   const row=verify.steps[verify.index++];verify.step=row;
   if(row.trip)await tripGo(row.trip);else if(kanazawa)await tripGo("campus");
   if(!row.trip){co.show(row.clock||"night");hR(row.point||"stage");}
   else kanazawa.changeTime(row.clock||"night");
   campusWeather.choose("cycle",false);campusWeather.choose("season",row.season||"spring");campusWeather.choose("sky",row.sky||"sun");
   campusWeather.advance(0,true);campusWeather.advance(65);
   setMode(row.mode||3);
   await new Promise(r=>setTimeout(r,230));
   if(row.pose)Rd(row.pose);
   if(row.view)Rd(kanazawa.views[row.view]);
   verify.frames=0;verify.t=0;verify.ms=[];verify.io=[];verify.gpu=[];verify.yaw=pn;verify.last=-1;
   me=true;verify.go=true;
  }catch(e){log("FAIL "+e.stack);send("exit");}
 }
};
function readyBench(){
 if(!co.show||!Ve||document.getElementById("loading")||!shown||maxMode<3){setTimeout(readyBench,200);return}
 verify.started=true;verify.next();
}
if(test){setTimeout(readyBench,1400);setTimeout(()=>{log("FAIL timeout");send("exit");},218000)}
