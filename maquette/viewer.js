const $=s=>document.querySelector(s),start=$('#start'),box=$('.stage'),msg=$('#status');
start.hidden=false;
start.onclick=async()=>{
 start.disabled=true;start.textContent='Model laden…';
 try{
 const T=await import('./three.js');
 const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,1,3500);
 camera.up.set(0,0,1);
 const r=new T.WebGLRenderer({antialias:true}),canvas=r.domElement;
 r.setPixelRatio(Math.min(2,devicePixelRatio));r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
 scene.background=new T.Color(0xe8e5df);scene.add(new T.HemisphereLight(0xfffcf6,0xe8e1de,1.8));
 const light=new T.DirectionalLight(0xfff9f2,2.1);
 light.position.set(-450,-350,900);light.castShadow=true;light.shadow.mapSize.set(2048,2048);
 Object.assign(light.shadow.camera,{left:-540,right:540,top:540,bottom:-540,near:100,far:1800});light.shadow.camera.updateProjectionMatrix();light.shadow.normalBias=.25;scene.add(light);
 const parts=await Promise.all('A1 B1 A2 B2 A3 B3 Steenweg Oudegracht'.split(' ').map(async(name,i)=>{
 const res=await fetch(name+'.bin');if(!res.ok)throw Error(name);
 const buf=await new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 const n=new DataView(buf).getUint32(0,true),g=new T.BufferGeometry();
 g.setAttribute('position',new T.BufferAttribute(Float32Array.from(new Uint16Array(buf,4,n*3),x=>x/100),3));
 g.setIndex(new T.BufferAttribute(new Uint16Array(buf,4+6*n),1));
 const obj=new T.Mesh(g,new T.MeshStandardMaterial({color:i<6?0xe4dfd5:0xe1221a,flatShading:true}));
 obj.castShadow=obj.receiveShadow=true;scene.add(obj);return obj;
 }));
 let a,b,zoom,gap,leave,drag;
 const take=$('#take'),split=$('#split');
 function draw(){
 const w=box.clientWidth,h=box.clientHeight,s=(gap?1060:945)/zoom;
 const half=Math.max(s/w,(a===0?820:s*.82)/h)*.5;
 Object.assign(camera,{left:-w*half,right:w*half,top:h*half,bottom:-h*half});
 camera.position.set(1200*Math.cos(b)*Math.sin(a),-1200*Math.cos(b)*Math.cos(a),1200*Math.sin(b)+16);
 camera.lookAt(0,0,16);camera.updateProjectionMatrix();
 parts.forEach((p,i)=>{
 if(i<6)p.position.set((i%2-.5)*(240+gap)-120,(1-Math.floor(i/2))*(240+gap)-120,0);
 else{p.position.set(...(i===6?[-53.449,-143.867,2.4]:[-38.168,36.881,2.4]));p.visible=!leave&&!gap}
 });
 take.disabled=!!gap;take.textContent=leave||gap?'HEMA terugplaatsen':'HEMA uitnemen';take.setAttribute('aria-pressed',String(leave||!!gap));
 split.textContent=gap?'Platen aansluiten':'Platen uit elkaar';split.setAttribute('aria-pressed',String(!!gap));
 r.render(scene,camera);
 }
 function reset(){a=1.09;b=.83;zoom=1;gap=0;leave=false;draw()}
 take.onclick=()=>{leave=!leave;draw()};split.onclick=()=>{gap=gap?0:34;draw()};
 $('#topview').onclick=()=>{a=0;b=1.5707;zoom=1;draw()};$('#reset').onclick=reset;
 $('#plus').onclick=()=>{zoom=Math.min(4,zoom*1.25);draw()};$('#minus').onclick=()=>{zoom=Math.max(.65,zoom/1.25);draw()};
 canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,a,b]};
 canvas.onpointermove=e=>{if(drag){a=drag[2]-(e.clientX-drag[0])*.009;b=Math.min(1.5707,Math.max(.09,drag[3]+(e.clientY-drag[1])*.008));draw()}};
 canvas.onlostpointercapture=()=>drag=null;
 box.classList.add('active');box.append(canvas);canvas.setAttribute('aria-label','Draaibare maquette van de HEMA');
 new ResizeObserver(()=>{r.setSize(box.clientWidth,box.clientHeight,false);draw()}).observe(box);
 reset();start.hidden=true;$('.tools').hidden=false;$('#credit').hidden=false;msg.textContent='Sleep om te draaien. Bij het splitsen wordt de HEMA uitgenomen.';
 }catch(e){console.error(e);box.querySelector('canvas')?.remove();box.classList.remove('active');start.disabled=false;start.textContent='Opnieuw laden';msg.textContent='Het 3D-model kon niet laden. Gebruik een browser met WebGL.'}
};
