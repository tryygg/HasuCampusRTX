// Loaded together with spatial-test.js. Poison the untouched mirror
// outside its scissor so a stale pixel from the control cannot pass.
async function testMirror(){
 const shots=[
  ["kenrokuen","lantern"],["kenrokuen","stream"],["kenrokuen","garden"],
  ["saigawa","deck"],["saigawa","span"],["saigawa","shore"],
  ["kazuemachi","river"],["kazuemachi","across"],["gyokusen","pond"],
  ["ice","boards"],["ice","rink"],["masuho","surf"],["masuho","coast"],
  ["masuho","shore"],["masuho","hill"],["masuho","terrace"]
 ];
 const gl=Ve.getContext(),render=Ve.render,poison=new Float32Array([1,0,1,1]);
 let reduced=0,visible=0,area=0,passes=0;
 const data=new Int32Array(4);
 try{
  Ve.render=function(scene,camera){
   if(camera?.userData?.waterClip){
    const t=Ve.getRenderTarget();
    if(!t?.scissorTest||!gl.isEnabled(gl.SCISSOR_TEST))throw Error("scissor inactive");
    data.set(gl.getParameter(gl.SCISSOR_BOX));
    gl.disable(gl.SCISSOR_TEST);
    gl.clearBufferfv(gl.COLOR,0,poison);
    gl.enable(gl.SCISSOR_TEST);
    gl.scissor(...data);passes++;
   }
   return render.call(this,scene,camera);
  };
  for(const [id,view] of shots){
   const sky=id==="ice"?"snow":"rain";
   campusWeather.choose("season",sky==="snow"?"winter":"summer");campusWeather.choose("sky",sky);
   campusWeather.choose("strength",1);campusWeather.advance(0,true);campusWeather.advance(65);
   await tripGo(id,view);
   if(!kanazawa||kanazawa.id!==id)throw Error("travel "+id);
   if(!tripStops[id].views[view])Rd(kanazawa.views[view]);
   kanazawa.changeTime(reduced%2?"night":"day");
   setMode(1);await until(()=>shown>6);
   const user=kanazawa.scene.userData;
   pair(id+"-"+view,on=>{user.fullMirror=!on;});
   const fraction=user.mirrorFraction;
   if(fraction){visible++;area+=fraction;if(fraction<.999)reduced++;}
   log("Mirror coverage "+id+" "+view+" "+fraction.toFixed(4));
  }
 }finally{Ve.render=render;}
 if(passes<16||reduced<8||visible<10)throw Error("not enough cropped mirrors "+[passes,reduced,visible]);
 log("Mirror complete draws="+passes+" reduced="+reduced+" of "+visible+" mean="+(area/visible).toFixed(4));
 send("exit");
}
