(()=>{var dh=Object.defineProperty;var ea=(i,t,e)=>()=>{if(e)throw e[0];try{return i&&(t=i(i=0)),t}catch(n){throw e=[n],n}};var fh=(i,t)=>{for(var e in t)dh(i,e,{get:t[e],enumerable:!0})};function us(){let i=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Oe[i&255]+Oe[i>>8&255]+Oe[i>>16&255]+Oe[i>>24&255]+"-"+Oe[t&255]+Oe[t>>8&255]+"-"+Oe[t>>16&15|64]+Oe[t>>24&255]+"-"+Oe[e&63|128]+Oe[e>>8&255]+"-"+Oe[e>>16&255]+Oe[e>>24&255]+Oe[n&255]+Oe[n>>8&255]+Oe[n>>16&255]+Oe[n>>24&255]).toLowerCase()}function ze(i,t,e){return Math.max(t,Math.min(e,i))}function Qh(i,t){return(i%t+t)%t}function ra(i,t,e){return(1-e)*i+e*t}function xs(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return i/4294967295;case Uint16Array:return i/65535;case Uint8Array:return i/255;case Int32Array:return Math.max(i/2147483647,-1);case Int16Array:return Math.max(i/32767,-1);case Int8Array:return Math.max(i/127,-1);default:throw new Error("Invalid component type.")}}function Ke(i,t){switch(t.constructor){case Float32Array:return i;case Uint32Array:return Math.round(i*4294967295);case Uint16Array:return Math.round(i*65535);case Uint8Array:return Math.round(i*255);case Int32Array:return Math.round(i*2147483647);case Int16Array:return Math.round(i*32767);case Int8Array:return Math.round(i*127);default:throw new Error("Invalid component type.")}}function Wl(i){for(let t=i.length-1;t>=0;--t)if(i[t]>=65535)return!0;return!1}function Er(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function tu(){let i=Er("canvas");return i.style.display="block",i}function Ts(i){i in Uc||(Uc[i]=!0,console.warn(i))}function eu(i,t,e){return new Promise(function(n,r){function s(){switch(i.clientWaitSync(t,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:r();break;case i.TIMEOUT_EXPIRED:setTimeout(s,e);break;default:n()}}setTimeout(s,e)})}function nu(i){let t=i.elements;t[2]=.5*t[2]+.5*t[3],t[6]=.5*t[6]+.5*t[7],t[10]=.5*t[10]+.5*t[11],t[14]=.5*t[14]+.5*t[15]}function iu(i){let t=i.elements;t[11]===-1?(t[10]=-t[10]-1,t[14]=-t[14]):(t[10]=-t[10],t[14]=-t[14]+1)}function Bn(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function Ki(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}function oa(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?bo.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}function la(i,t,e,n,r){for(let s=0,a=i.length-3;s<=a;s+=3){li.fromArray(i,s);let o=r.x*Math.abs(li.x)+r.y*Math.abs(li.y)+r.z*Math.abs(li.z),c=t.dot(li),l=e.dot(li),u=n.dot(li);if(Math.max(-Math.max(c,l,u),Math.min(c,l,u))>o)return!1}return!0}function Sa(i,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?i+(t-i)*6*e:e<1/2?t:e<2/3?i+(t-i)*6*(2/3-e):i}function mu(i,t,e,n,r,s,a,o){let c;if(t.side===De?c=n.intersectTriangle(a,s,r,!0,o):c=n.intersectTriangle(r,s,a,t.side===ti,o),c===null)return null;ar.copy(o),ar.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(ar);return l<e.near||l>e.far?null:{distance:l,point:ar.clone(),object:i}}function or(i,t,e,n,r,s,a,o,c,l){i.getVertexPosition(o,nr),i.getVertexPosition(c,ir),i.getVertexPosition(l,sr);let u=mu(i,t,e,n,nr,ir,sr,Kc);if(u){let h=new V;gi.getBarycoord(Kc,nr,ir,sr,h),r&&(u.uv=gi.getInterpolatedAttribute(r,o,c,l,h,new Dt)),s&&(u.uv1=gi.getInterpolatedAttribute(s,o,c,l,h,new Dt)),a&&(u.normal=gi.getInterpolatedAttribute(a,o,c,l,h,new V),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let d={a:o,b:c,c:l,normal:new V,materialIndex:0};gi.getNormal(nr,ir,sr,d.normal),u.face=d,u.barycoord=h}return u}function is(i){let t={};for(let e in i){t[e]={};for(let n in i[e]){let r=i[e][n];r&&(r.isColor||r.isMatrix3||r.isMatrix4||r.isVector2||r.isVector3||r.isVector4||r.isTexture||r.isQuaternion)?r.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=r.clone():Array.isArray(r)?t[e][n]=r.slice():t[e][n]=r}}return t}function Ge(i){let t={};for(let e=0;e<i.length;e++){let n=is(i[e]);for(let r in n)t[r]=n[r]}return t}function gu(i){let t=[];for(let e=0;e<i.length;e++)t.push(i[e].clone());return t}function ql(i){let t=i.getRenderTarget();return t===null?i.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:ce.workingColorSpace}function Yl(){let i=null,t=!1,e=null,n=null;function r(s,a){e(s,a),n=i.requestAnimationFrame(r)}return{start:function(){t!==!0&&e!==null&&(n=i.requestAnimationFrame(r),t=!0)},stop:function(){i.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(s){e=s},setContext:function(s){i=s}}}function Su(i){let t=new WeakMap;function e(o,c){let l=o.array,u=o.usage,h=l.byteLength,d=i.createBuffer();i.bindBuffer(c,d),i.bufferData(c,l,u),o.onUploadCallback();let p;if(l instanceof Float32Array)p=i.FLOAT;else if(l instanceof Uint16Array)o.isFloat16BufferAttribute?p=i.HALF_FLOAT:p=i.UNSIGNED_SHORT;else if(l instanceof Int16Array)p=i.SHORT;else if(l instanceof Uint32Array)p=i.UNSIGNED_INT;else if(l instanceof Int32Array)p=i.INT;else if(l instanceof Int8Array)p=i.BYTE;else if(l instanceof Uint8Array)p=i.UNSIGNED_BYTE;else if(l instanceof Uint8ClampedArray)p=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+l);return{buffer:d,type:p,bytesPerElement:l.BYTES_PER_ELEMENT,version:o.version,size:h}}function n(o,c,l){let u=c.array,h=c.updateRanges;if(i.bindBuffer(l,o),h.length===0)i.bufferSubData(l,0,u);else{h.sort((p,g)=>p.start-g.start);let d=0;for(let p=1;p<h.length;p++){let g=h[d],v=h[p];v.start<=g.start+g.count+1?g.count=Math.max(g.count,v.start+v.count-g.start):(++d,h[d]=v)}h.length=d+1;for(let p=0,g=h.length;p<g;p++){let v=h[p];i.bufferSubData(l,v.start*u.BYTES_PER_ELEMENT,u,v.start,v.count)}c.clearUpdateRanges()}c.onUploadCallback()}function r(o){return o.isInterleavedBufferAttribute&&(o=o.data),t.get(o)}function s(o){o.isInterleavedBufferAttribute&&(o=o.data);let c=t.get(o);c&&(i.deleteBuffer(c.buffer),t.delete(o))}function a(o,c){if(o.isInterleavedBufferAttribute&&(o=o.data),o.isGLBufferAttribute){let u=t.get(o);(!u||u.version<o.version)&&t.set(o,{buffer:o.buffer,type:o.type,bytesPerElement:o.elementSize,version:o.version});return}let l=t.get(o);if(l===void 0)t.set(o,e(o,c));else if(l.version<o.version){if(l.size!==o.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(l.buffer,o,c),l.version=o.version}}return{get:r,remove:s,update:a}}function sp(i,t,e,n,r,s,a){let o=new Jt(0),c=s===!0?0:1,l,u,h=null,d=0,p=null;function g(w){let b=w.isScene===!0?w.background:null;return b&&b.isTexture&&(b=(w.backgroundBlurriness>0?e:t).get(b)),b}function v(w){let b=!1,x=g(w);x===null?f(o,c):x&&x.isColor&&(f(x,1),b=!0);let N=i.xr.getEnvironmentBlendMode();N==="additive"?n.buffers.color.setClear(0,0,0,1,a):N==="alpha-blend"&&n.buffers.color.setClear(0,0,0,0,a),(i.autoClear||b)&&(n.buffers.depth.setTest(!0),n.buffers.depth.setMask(!0),n.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function m(w,b){let x=g(b);x&&(x.isCubeTexture||x.mapping===Jr)?(u===void 0&&(u=new qt(new Mi(1,1,1),new Qe({name:"BackgroundCubeMaterial",uniforms:is(En.backgroundCube.uniforms),vertexShader:En.backgroundCube.vertexShader,fragmentShader:En.backgroundCube.fragmentShader,side:De,depthTest:!1,depthWrite:!1,fog:!1})),u.geometry.deleteAttribute("normal"),u.geometry.deleteAttribute("uv"),u.onBeforeRender=function(N,R,T){this.matrixWorld.copyPosition(T.matrixWorld)},Object.defineProperty(u.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),r.update(u)),di.copy(b.backgroundRotation),di.x*=-1,di.y*=-1,di.z*=-1,x.isCubeTexture&&x.isRenderTargetTexture===!1&&(di.y*=-1,di.z*=-1),u.material.uniforms.envMap.value=x,u.material.uniforms.flipEnvMap.value=x.isCubeTexture&&x.isRenderTargetTexture===!1?-1:1,u.material.uniforms.backgroundBlurriness.value=b.backgroundBlurriness,u.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,u.material.uniforms.backgroundRotation.value.setFromMatrix4(ip.makeRotationFromEuler(di)),u.material.toneMapped=ce.getTransfer(x.colorSpace)!==ge,(h!==x||d!==x.version||p!==i.toneMapping)&&(u.material.needsUpdate=!0,h=x,d=x.version,p=i.toneMapping),u.layers.enableAll(),w.unshift(u,u.geometry,u.material,0,0,null)):x&&x.isTexture&&(l===void 0&&(l=new qt(new Fe(2,2),new Qe({name:"BackgroundMaterial",uniforms:is(En.background.uniforms),vertexShader:En.background.vertexShader,fragmentShader:En.background.fragmentShader,side:ti,depthTest:!1,depthWrite:!1,fog:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),r.update(l)),l.material.uniforms.t2D.value=x,l.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,l.material.toneMapped=ce.getTransfer(x.colorSpace)!==ge,x.matrixAutoUpdate===!0&&x.updateMatrix(),l.material.uniforms.uvTransform.value.copy(x.matrix),(h!==x||d!==x.version||p!==i.toneMapping)&&(l.material.needsUpdate=!0,h=x,d=x.version,p=i.toneMapping),l.layers.enableAll(),w.unshift(l,l.geometry,l.material,0,0,null))}function f(w,b){w.getRGB(lr,ql(i)),n.buffers.color.setClear(lr.r,lr.g,lr.b,b,a)}return{getClearColor:function(){return o},setClearColor:function(w,b=1){o.set(w),c=b,f(o,c)},getClearAlpha:function(){return c},setClearAlpha:function(w){c=w,f(o,c)},render:v,addToRenderList:m}}function rp(i,t){let e=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},r=d(null),s=r,a=!1;function o(S,C,tt,U,Y){let X=!1,$=h(U,tt,C);s!==$&&(s=$,l(s.object)),X=p(S,U,tt,Y),X&&g(S,U,tt,Y),Y!==null&&t.update(Y,i.ELEMENT_ARRAY_BUFFER),(X||a)&&(a=!1,x(S,C,tt,U),Y!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,t.get(Y).buffer))}function c(){return i.createVertexArray()}function l(S){return i.bindVertexArray(S)}function u(S){return i.deleteVertexArray(S)}function h(S,C,tt){let U=tt.wireframe===!0,Y=n[S.id];Y===void 0&&(Y={},n[S.id]=Y);let X=Y[C.id];X===void 0&&(X={},Y[C.id]=X);let $=X[U];return $===void 0&&($=d(c()),X[U]=$),$}function d(S){let C=[],tt=[],U=[];for(let Y=0;Y<e;Y++)C[Y]=0,tt[Y]=0,U[Y]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:C,enabledAttributes:tt,attributeDivisors:U,object:S,attributes:{},index:null}}function p(S,C,tt,U){let Y=s.attributes,X=C.attributes,$=0,ot=tt.getAttributes();for(let W in ot)if(ot[W].location>=0){let Tt=Y[W],yt=X[W];if(yt===void 0&&(W==="instanceMatrix"&&S.instanceMatrix&&(yt=S.instanceMatrix),W==="instanceColor"&&S.instanceColor&&(yt=S.instanceColor)),Tt===void 0||Tt.attribute!==yt||yt&&Tt.data!==yt.data)return!0;$++}return s.attributesNum!==$||s.index!==U}function g(S,C,tt,U){let Y={},X=C.attributes,$=0,ot=tt.getAttributes();for(let W in ot)if(ot[W].location>=0){let Tt=X[W];Tt===void 0&&(W==="instanceMatrix"&&S.instanceMatrix&&(Tt=S.instanceMatrix),W==="instanceColor"&&S.instanceColor&&(Tt=S.instanceColor));let yt={};yt.attribute=Tt,Tt&&Tt.data&&(yt.data=Tt.data),Y[W]=yt,$++}s.attributes=Y,s.attributesNum=$,s.index=U}function v(){let S=s.newAttributes;for(let C=0,tt=S.length;C<tt;C++)S[C]=0}function m(S){f(S,0)}function f(S,C){let tt=s.newAttributes,U=s.enabledAttributes,Y=s.attributeDivisors;tt[S]=1,U[S]===0&&(i.enableVertexAttribArray(S),U[S]=1),Y[S]!==C&&(i.vertexAttribDivisor(S,C),Y[S]=C)}function w(){let S=s.newAttributes,C=s.enabledAttributes;for(let tt=0,U=C.length;tt<U;tt++)C[tt]!==S[tt]&&(i.disableVertexAttribArray(tt),C[tt]=0)}function b(S,C,tt,U,Y,X,$){$===!0?i.vertexAttribIPointer(S,C,tt,Y,X):i.vertexAttribPointer(S,C,tt,U,Y,X)}function x(S,C,tt,U){v();let Y=U.attributes,X=tt.getAttributes(),$=C.defaultAttributeValues;for(let ot in X){let W=X[ot];if(W.location>=0){let mt=Y[ot];if(mt===void 0&&(ot==="instanceMatrix"&&S.instanceMatrix&&(mt=S.instanceMatrix),ot==="instanceColor"&&S.instanceColor&&(mt=S.instanceColor)),mt!==void 0){let Tt=mt.normalized,yt=mt.itemSize,kt=t.get(mt);if(kt===void 0)continue;let Ut=kt.buffer,rt=kt.type,pt=kt.bytesPerElement,ht=rt===i.INT||rt===i.UNSIGNED_INT||mt.gpuType===lc;if(mt.isInterleavedBufferAttribute){let _t=mt.data,it=_t.stride,Wt=mt.offset;if(_t.isInstancedInterleavedBuffer){for(let K=0;K<W.locationSize;K++)f(W.location+K,_t.meshPerAttribute);S.isInstancedMesh!==!0&&U._maxInstanceCount===void 0&&(U._maxInstanceCount=_t.meshPerAttribute*_t.count)}else for(let K=0;K<W.locationSize;K++)m(W.location+K);i.bindBuffer(i.ARRAY_BUFFER,Ut);for(let K=0;K<W.locationSize;K++)b(W.location+K,yt/W.locationSize,rt,Tt,it*pt,(Wt+yt/W.locationSize*K)*pt,ht)}else{if(mt.isInstancedBufferAttribute){for(let _t=0;_t<W.locationSize;_t++)f(W.location+_t,mt.meshPerAttribute);S.isInstancedMesh!==!0&&U._maxInstanceCount===void 0&&(U._maxInstanceCount=mt.meshPerAttribute*mt.count)}else for(let _t=0;_t<W.locationSize;_t++)m(W.location+_t);i.bindBuffer(i.ARRAY_BUFFER,Ut);for(let _t=0;_t<W.locationSize;_t++)b(W.location+_t,yt/W.locationSize,rt,Tt,yt*pt,yt/W.locationSize*_t*pt,ht)}}else if($!==void 0){let Tt=$[ot];if(Tt!==void 0)switch(Tt.length){case 2:i.vertexAttrib2fv(W.location,Tt);break;case 3:i.vertexAttrib3fv(W.location,Tt);break;case 4:i.vertexAttrib4fv(W.location,Tt);break;default:i.vertexAttrib1fv(W.location,Tt)}}}}w()}function N(){L();for(let S in n){let C=n[S];for(let tt in C){let U=C[tt];for(let Y in U)u(U[Y].object),delete U[Y];delete C[tt]}delete n[S]}}function R(S){if(n[S.id]===void 0)return;let C=n[S.id];for(let tt in C){let U=C[tt];for(let Y in U)u(U[Y].object),delete U[Y];delete C[tt]}delete n[S.id]}function T(S){for(let C in n){let tt=n[C];if(tt[S.id]===void 0)continue;let U=tt[S.id];for(let Y in U)u(U[Y].object),delete U[Y];delete tt[S.id]}}function L(){E(),a=!0,s!==r&&(s=r,l(s.object))}function E(){r.geometry=null,r.program=null,r.wireframe=!1}return{setup:o,reset:L,resetDefaultState:E,dispose:N,releaseStatesOfGeometry:R,releaseStatesOfProgram:T,initAttributes:v,enableAttribute:m,disableUnusedAttributes:w}}function ap(i,t,e){let n;function r(l){n=l}function s(l,u){i.drawArrays(n,l,u),e.update(u,n,1)}function a(l,u,h){h!==0&&(i.drawArraysInstanced(n,l,u,h),e.update(u,n,h))}function o(l,u,h){if(h===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,u,0,h);let p=0;for(let g=0;g<h;g++)p+=u[g];e.update(p,n,1)}function c(l,u,h,d){if(h===0)return;let p=t.get("WEBGL_multi_draw");if(p===null)for(let g=0;g<l.length;g++)a(l[g],u[g],d[g]);else{p.multiDrawArraysInstancedWEBGL(n,l,0,u,0,d,0,h);let g=0;for(let v=0;v<h;v++)g+=u[v]*d[v];e.update(g,n,1)}}this.setMode=r,this.render=s,this.renderInstances=a,this.renderMultiDraw=o,this.renderMultiDrawInstances=c}function op(i,t,e,n){let r;function s(){if(r!==void 0)return r;if(t.has("EXT_texture_filter_anisotropic")===!0){let T=t.get("EXT_texture_filter_anisotropic");r=i.getParameter(T.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else r=0;return r}function a(T){return!(T!==Mn&&n.convert(T)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(T){let L=T===Hs&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(T!==zn&&n.convert(T)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE)&&T!==An&&!L)}function c(T){if(T==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";T="mediump"}return T==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=e.precision!==void 0?e.precision:"highp",u=c(l);u!==l&&(console.warn("THREE.WebGLRenderer:",l,"not supported, using",u,"instead."),l=u);let h=e.logarithmicDepthBuffer===!0,d=e.reverseDepthBuffer===!0&&t.has("EXT_clip_control"),p=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),v=i.getParameter(i.MAX_TEXTURE_SIZE),m=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),f=i.getParameter(i.MAX_VERTEX_ATTRIBS),w=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),b=i.getParameter(i.MAX_VARYING_VECTORS),x=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),N=g>0,R=i.getParameter(i.MAX_SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:s,getMaxPrecision:c,textureFormatReadable:a,textureTypeReadable:o,precision:l,logarithmicDepthBuffer:h,reverseDepthBuffer:d,maxTextures:p,maxVertexTextures:g,maxTextureSize:v,maxCubemapSize:m,maxAttributes:f,maxVertexUniforms:w,maxVaryings:b,maxFragmentUniforms:x,vertexTextures:N,maxSamples:R}}function cp(i){let t=this,e=null,n=0,r=!1,s=!1,a=new Dn,o=new te,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(h,d){let p=h.length!==0||d||n!==0||r;return r=d,n=h.length,p},this.beginShadows=function(){s=!0,u(null)},this.endShadows=function(){s=!1},this.setGlobalState=function(h,d){e=u(h,d,0)},this.setState=function(h,d,p){let g=h.clippingPlanes,v=h.clipIntersection,m=h.clipShadows,f=i.get(h);if(!r||g===null||g.length===0||s&&!m)s?u(null):l();else{let w=s?0:n,b=w*4,x=f.clippingState||null;c.value=x,x=u(g,d,b,p);for(let N=0;N!==b;++N)x[N]=e[N];f.clippingState=x,this.numIntersection=v?this.numPlanes:0,this.numPlanes+=w}};function l(){c.value!==e&&(c.value=e,c.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function u(h,d,p,g){let v=h!==null?h.length:0,m=null;if(v!==0){if(m=c.value,g!==!0||m===null){let f=p+v*4,w=d.matrixWorldInverse;o.getNormalMatrix(w),(m===null||m.length<f)&&(m=new Float32Array(f));for(let b=0,x=p;b!==v;++b,x+=4)a.copy(h[b]).applyMatrix4(w,o),a.normal.toArray(m,x),m[x+3]=a.constant}c.value=m,c.needsUpdate=!0}return t.numPlanes=v,t.numIntersection=0,m}}function lp(i){let t=new WeakMap;function e(a,o){return o===Xa?a.mapping=Qi:o===qa&&(a.mapping=ts),a}function n(a){if(a&&a.isTexture){let o=a.mapping;if(o===Xa||o===qa)if(t.has(a)){let c=t.get(a).texture;return e(c,a.mapping)}else{let c=a.image;if(c&&c.height>0){let l=new Ro(c.height);return l.fromEquirectangularTexture(i,a),t.set(a,l),a.addEventListener("dispose",r),e(l.texture,a.mapping)}else return null}}return a}function r(a){let o=a.target;o.removeEventListener("dispose",r);let c=t.get(o);c!==void 0&&(t.delete(o),c.dispose())}function s(){t=new WeakMap}return{get:n,dispose:s}}function hp(i){let t=[],e=[],n=[],r=i,s=i-qi+1+Qc.length;for(let a=0;a<s;a++){let o=Math.pow(2,r);e.push(o);let c=1/o;a>i-qi?c=Qc[a-i+qi-1]:a===0&&(c=0),n.push(c);let l=1/(o-2),u=-l,h=1+l,d=[u,u,h,u,h,h,u,u,h,h,u,h],p=6,g=6,v=3,m=2,f=1,w=new Float32Array(v*g*p),b=new Float32Array(m*g*p),x=new Float32Array(f*g*p);for(let R=0;R<p;R++){let T=R%3*2/3-1,L=R>2?0:-1,E=[T,L,0,T+2/3,L,0,T+2/3,L+1,0,T,L,0,T+2/3,L+1,0,T,L+1,0];w.set(E,v*g*R),b.set(d,m*g*R);let S=[R,R,R,R,R,R];x.set(S,f*g*R)}let N=new Ye;N.setAttribute("position",new Ne(w,v)),N.setAttribute("uv",new Ne(b,m)),N.setAttribute("faceIndex",new Ne(x,f)),t.push(N),r>qi&&r--}return{lodPlanes:t,sizeLods:e,sigmas:n}}function nl(i,t,e){let n=new kn(i,t,e);return n.texture.mapping=Jr,n.texture.name="PMREM.cubeUv",n.scissorTest=!0,n}function hr(i,t,e,n,r){i.viewport.set(t,e,n,r),i.scissor.set(t,e,n,r)}function up(i,t,e){let n=new Float32Array(_i),r=new V(0,1,0);return new Qe({name:"SphericalGaussianBlur",defines:{n:_i,CUBEUV_TEXEL_WIDTH:1/t,CUBEUV_TEXEL_HEIGHT:1/e,CUBEUV_MAX_MIP:`${i}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:n},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:r}},vertexShader:_c(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;
			uniform int samples;
			uniform float weights[ n ];
			uniform bool latitudinal;
			uniform float dTheta;
			uniform float mipInt;
			uniform vec3 poleAxis;

			#define ENVMAP_TYPE_CUBE_UV
			#include <cube_uv_reflection_fragment>

			vec3 getSample( float theta, vec3 axis ) {

				float cosTheta = cos( theta );
				// Rodrigues' axis-angle rotation
				vec3 sampleDirection = vOutputDirection * cosTheta
					+ cross( axis, vOutputDirection ) * sin( theta )
					+ axis * dot( axis, vOutputDirection ) * ( 1.0 - cosTheta );

				return bilinearCubeUV( envMap, sampleDirection, mipInt );

			}

			void main() {

				vec3 axis = latitudinal ? poleAxis : cross( poleAxis, vOutputDirection );

				if ( all( equal( axis, vec3( 0.0 ) ) ) ) {

					axis = vec3( vOutputDirection.z, 0.0, - vOutputDirection.x );

				}

				axis = normalize( axis );

				gl_FragColor = vec4( 0.0, 0.0, 0.0, 1.0 );
				gl_FragColor.rgb += weights[ 0 ] * getSample( 0.0, axis );

				for ( int i = 1; i < n; i++ ) {

					if ( i >= samples ) {

						break;

					}

					float theta = dTheta * float( i );
					gl_FragColor.rgb += weights[ i ] * getSample( -1.0 * theta, axis );
					gl_FragColor.rgb += weights[ i ] * getSample( theta, axis );

				}

			}
		`,blending:jn,depthTest:!1,depthWrite:!1})}function il(){return new Qe({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:_c(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;

			#include <common>

			void main() {

				vec3 outputDirection = normalize( vOutputDirection );
				vec2 uv = equirectUv( outputDirection );

				gl_FragColor = vec4( texture2D ( envMap, uv ).rgb, 1.0 );

			}
		`,blending:jn,depthTest:!1,depthWrite:!1})}function sl(){return new Qe({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:_c(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:jn,depthTest:!1,depthWrite:!1})}function _c(){return`

		precision mediump float;
		precision mediump int;

		attribute float faceIndex;

		varying vec3 vOutputDirection;

		// RH coordinate system; PMREM face-indexing convention
		vec3 getDirection( vec2 uv, float face ) {

			uv = 2.0 * uv - 1.0;

			vec3 direction = vec3( uv, 1.0 );

			if ( face == 0.0 ) {

				direction = direction.zyx; // ( 1, v, u ) pos x

			} else if ( face == 1.0 ) {

				direction = direction.xzy;
				direction.xz *= -1.0; // ( -u, 1, -v ) pos y

			} else if ( face == 2.0 ) {

				direction.x *= -1.0; // ( -u, v, 1 ) pos z

			} else if ( face == 3.0 ) {

				direction = direction.zyx;
				direction.xz *= -1.0; // ( -1, v, -u ) neg x

			} else if ( face == 4.0 ) {

				direction = direction.xzy;
				direction.xy *= -1.0; // ( -u, -1, v ) neg y

			} else if ( face == 5.0 ) {

				direction.z *= -1.0; // ( u, v, -1 ) neg z

			}

			return direction;

		}

		void main() {

			vOutputDirection = getDirection( uv, faceIndex );
			gl_Position = vec4( position, 1.0 );

		}
	`}function dp(i){let t=new WeakMap,e=null;function n(o){if(o&&o.isTexture){let c=o.mapping,l=c===Xa||c===qa,u=c===Qi||c===ts;if(l||u){let h=t.get(o),d=h!==void 0?h.texture.pmremVersion:0;if(o.isRenderTargetTexture&&o.pmremVersion!==d)return e===null&&(e=new ss(i)),h=l?e.fromEquirectangular(o,h):e.fromCubemap(o,h),h.texture.pmremVersion=o.pmremVersion,t.set(o,h),h.texture;if(h!==void 0)return h.texture;{let p=o.image;return l&&p&&p.height>0||u&&p&&r(p)?(e===null&&(e=new ss(i)),h=l?e.fromEquirectangular(o):e.fromCubemap(o),h.texture.pmremVersion=o.pmremVersion,t.set(o,h),o.addEventListener("dispose",s),h.texture):null}}}return o}function r(o){let c=0,l=6;for(let u=0;u<l;u++)o[u]!==void 0&&c++;return c===l}function s(o){let c=o.target;c.removeEventListener("dispose",s);let l=t.get(c);l!==void 0&&(t.delete(c),l.dispose())}function a(){t=new WeakMap,e!==null&&(e.dispose(),e=null)}return{get:n,dispose:a}}function fp(i){let t={};function e(n){if(t[n]!==void 0)return t[n];let r;switch(n){case"WEBGL_depth_texture":r=i.getExtension("WEBGL_depth_texture")||i.getExtension("MOZ_WEBGL_depth_texture")||i.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":r=i.getExtension("EXT_texture_filter_anisotropic")||i.getExtension("MOZ_EXT_texture_filter_anisotropic")||i.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":r=i.getExtension("WEBGL_compressed_texture_s3tc")||i.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":r=i.getExtension("WEBGL_compressed_texture_pvrtc")||i.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:r=i.getExtension(n)}return t[n]=r,r}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let r=e(n);return r===null&&Ts("THREE.WebGLRenderer: "+n+" extension not supported."),r}}}function pp(i,t,e,n){let r={},s=new WeakMap;function a(h){let d=h.target;d.index!==null&&t.remove(d.index);for(let g in d.attributes)t.remove(d.attributes[g]);for(let g in d.morphAttributes){let v=d.morphAttributes[g];for(let m=0,f=v.length;m<f;m++)t.remove(v[m])}d.removeEventListener("dispose",a),delete r[d.id];let p=s.get(d);p&&(t.remove(p),s.delete(d)),n.releaseStatesOfGeometry(d),d.isInstancedBufferGeometry===!0&&delete d._maxInstanceCount,e.memory.geometries--}function o(h,d){return r[d.id]===!0||(d.addEventListener("dispose",a),r[d.id]=!0,e.memory.geometries++),d}function c(h){let d=h.attributes;for(let g in d)t.update(d[g],i.ARRAY_BUFFER);let p=h.morphAttributes;for(let g in p){let v=p[g];for(let m=0,f=v.length;m<f;m++)t.update(v[m],i.ARRAY_BUFFER)}}function l(h){let d=[],p=h.index,g=h.attributes.position,v=0;if(p!==null){let w=p.array;v=p.version;for(let b=0,x=w.length;b<x;b+=3){let N=w[b+0],R=w[b+1],T=w[b+2];d.push(N,R,R,T,T,N)}}else if(g!==void 0){let w=g.array;v=g.version;for(let b=0,x=w.length/3-1;b<x;b+=3){let N=b+0,R=b+1,T=b+2;d.push(N,R,R,T,T,N)}}else return;let m=new(Wl(d)?Cr:Rr)(d,1);m.version=v;let f=s.get(h);f&&t.remove(f),s.set(h,m)}function u(h){let d=s.get(h);if(d){let p=h.index;p!==null&&d.version<p.version&&l(h)}else l(h);return s.get(h)}return{get:o,update:c,getWireframeAttribute:u}}function mp(i,t,e){let n;function r(d){n=d}let s,a;function o(d){s=d.type,a=d.bytesPerElement}function c(d,p){i.drawElements(n,p,s,d*a),e.update(p,n,1)}function l(d,p,g){g!==0&&(i.drawElementsInstanced(n,p,s,d*a,g),e.update(p,n,g))}function u(d,p,g){if(g===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,p,0,s,d,0,g);let m=0;for(let f=0;f<g;f++)m+=p[f];e.update(m,n,1)}function h(d,p,g,v){if(g===0)return;let m=t.get("WEBGL_multi_draw");if(m===null)for(let f=0;f<d.length;f++)l(d[f]/a,p[f],v[f]);else{m.multiDrawElementsInstancedWEBGL(n,p,0,s,d,0,v,0,g);let f=0;for(let w=0;w<g;w++)f+=p[w]*v[w];e.update(f,n,1)}}this.setMode=r,this.setIndex=o,this.render=c,this.renderInstances=l,this.renderMultiDraw=u,this.renderMultiDrawInstances=h}function gp(i){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(s,a,o){switch(e.calls++,a){case i.TRIANGLES:e.triangles+=o*(s/3);break;case i.LINES:e.lines+=o*(s/2);break;case i.LINE_STRIP:e.lines+=o*(s-1);break;case i.LINE_LOOP:e.lines+=o*s;break;case i.POINTS:e.points+=o*s;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",a);break}}function r(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:r,update:n}}function _p(i,t,e){let n=new WeakMap,r=new ye;function s(a,o,c){let l=a.morphTargetInfluences,u=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,h=u!==void 0?u.length:0,d=n.get(o);if(d===void 0||d.count!==h){let E=function(){T.dispose(),n.delete(o),o.removeEventListener("dispose",E)};d!==void 0&&d.texture.dispose();let p=o.morphAttributes.position!==void 0,g=o.morphAttributes.normal!==void 0,v=o.morphAttributes.color!==void 0,m=o.morphAttributes.position||[],f=o.morphAttributes.normal||[],w=o.morphAttributes.color||[],b=0;p===!0&&(b=1),g===!0&&(b=2),v===!0&&(b=3);let x=o.attributes.position.count*b,N=1;x>t.maxTextureSize&&(N=Math.ceil(x/t.maxTextureSize),x=t.maxTextureSize);let R=new Float32Array(x*N*4*h),T=new Tr(R,x,N,h);T.type=An,T.needsUpdate=!0;let L=b*4;for(let S=0;S<h;S++){let C=m[S],tt=f[S],U=w[S],Y=x*N*4*S;for(let X=0;X<C.count;X++){let $=X*L;p===!0&&(r.fromBufferAttribute(C,X),R[Y+$+0]=r.x,R[Y+$+1]=r.y,R[Y+$+2]=r.z,R[Y+$+3]=0),g===!0&&(r.fromBufferAttribute(tt,X),R[Y+$+4]=r.x,R[Y+$+5]=r.y,R[Y+$+6]=r.z,R[Y+$+7]=0),v===!0&&(r.fromBufferAttribute(U,X),R[Y+$+8]=r.x,R[Y+$+9]=r.y,R[Y+$+10]=r.z,R[Y+$+11]=U.itemSize===4?r.w:1)}}d={count:h,texture:T,size:new Dt(x,N)},n.set(o,d),o.addEventListener("dispose",E)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",a.morphTexture,e);else{let p=0;for(let v=0;v<l.length;v++)p+=l[v];let g=o.morphTargetsRelative?1:1-p;c.getUniforms().setValue(i,"morphTargetBaseInfluence",g),c.getUniforms().setValue(i,"morphTargetInfluences",l)}c.getUniforms().setValue(i,"morphTargetsTexture",d.texture,e),c.getUniforms().setValue(i,"morphTargetsTextureSize",d.size)}return{update:s}}function vp(i,t,e,n){let r=new WeakMap;function s(c){let l=n.render.frame,u=c.geometry,h=t.get(c,u);if(r.get(h)!==l&&(t.update(h),r.set(h,l)),c.isInstancedMesh&&(c.hasEventListener("dispose",o)===!1&&c.addEventListener("dispose",o),r.get(c)!==l&&(e.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&e.update(c.instanceColor,i.ARRAY_BUFFER),r.set(c,l))),c.isSkinnedMesh){let d=c.skeleton;r.get(d)!==l&&(d.update(),r.set(d,l))}return h}function a(){r=new WeakMap}function o(c){let l=c.target;l.removeEventListener("dispose",o),e.remove(l.instanceMatrix),l.instanceColor!==null&&e.remove(l.instanceColor)}return{update:s,dispose:a}}function ds(i,t,e){let n=i[0];if(n<=0||n>0)return i;let r=t*e,s=al[r];if(s===void 0&&(s=new Float32Array(r),al[r]=s),t!==0){n.toArray(s,0);for(let a=1,o=0;a!==t;++a)o+=e,i[a].toArray(s,o)}return s}function Re(i,t){if(i.length!==t.length)return!1;for(let e=0,n=i.length;e<n;e++)if(i[e]!==t[e])return!1;return!0}function Ce(i,t){for(let e=0,n=t.length;e<n;e++)i[e]=t[e]}function $r(i,t){let e=ol[t];e===void 0&&(e=new Int32Array(t),ol[t]=e);for(let n=0;n!==t;++n)e[n]=i.allocateTextureUnit();return e}function xp(i,t){let e=this.cache;e[0]!==t&&(i.uniform1f(this.addr,t),e[0]=t)}function yp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Re(e,t))return;i.uniform2fv(this.addr,t),Ce(e,t)}}function Mp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(i.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(Re(e,t))return;i.uniform3fv(this.addr,t),Ce(e,t)}}function Sp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Re(e,t))return;i.uniform4fv(this.addr,t),Ce(e,t)}}function bp(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(Re(e,t))return;i.uniformMatrix2fv(this.addr,!1,t),Ce(e,t)}else{if(Re(e,n))return;hl.set(n),i.uniformMatrix2fv(this.addr,!1,hl),Ce(e,n)}}function Ep(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(Re(e,t))return;i.uniformMatrix3fv(this.addr,!1,t),Ce(e,t)}else{if(Re(e,n))return;ll.set(n),i.uniformMatrix3fv(this.addr,!1,ll),Ce(e,n)}}function wp(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(Re(e,t))return;i.uniformMatrix4fv(this.addr,!1,t),Ce(e,t)}else{if(Re(e,n))return;cl.set(n),i.uniformMatrix4fv(this.addr,!1,cl),Ce(e,n)}}function Tp(i,t){let e=this.cache;e[0]!==t&&(i.uniform1i(this.addr,t),e[0]=t)}function Ap(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Re(e,t))return;i.uniform2iv(this.addr,t),Ce(e,t)}}function Rp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(Re(e,t))return;i.uniform3iv(this.addr,t),Ce(e,t)}}function Cp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Re(e,t))return;i.uniform4iv(this.addr,t),Ce(e,t)}}function Ip(i,t){let e=this.cache;e[0]!==t&&(i.uniform1ui(this.addr,t),e[0]=t)}function Pp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Re(e,t))return;i.uniform2uiv(this.addr,t),Ce(e,t)}}function Lp(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(Re(e,t))return;i.uniform3uiv(this.addr,t),Ce(e,t)}}function Up(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Re(e,t))return;i.uniform4uiv(this.addr,t),Ce(e,t)}}function Dp(i,t,e){let n=this.cache,r=e.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r);let s;this.type===i.SAMPLER_2D_SHADOW?(rl.compareFunction=Vl,s=rl):s=Zl,e.setTexture2D(t||s,r)}function Np(i,t,e){let n=this.cache,r=e.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r),e.setTexture3D(t||Kl,r)}function Fp(i,t,e){let n=this.cache,r=e.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r),e.setTextureCube(t||$l,r)}function Op(i,t,e){let n=this.cache,r=e.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r),e.setTexture2DArray(t||Jl,r)}function Bp(i){switch(i){case 5126:return xp;case 35664:return yp;case 35665:return Mp;case 35666:return Sp;case 35674:return bp;case 35675:return Ep;case 35676:return wp;case 5124:case 35670:return Tp;case 35667:case 35671:return Ap;case 35668:case 35672:return Rp;case 35669:case 35673:return Cp;case 5125:return Ip;case 36294:return Pp;case 36295:return Lp;case 36296:return Up;case 35678:case 36198:case 36298:case 36306:case 35682:return Dp;case 35679:case 36299:case 36307:return Np;case 35680:case 36300:case 36308:case 36293:return Fp;case 36289:case 36303:case 36311:case 36292:return Op}}function zp(i,t){i.uniform1fv(this.addr,t)}function kp(i,t){let e=ds(t,this.size,2);i.uniform2fv(this.addr,e)}function Hp(i,t){let e=ds(t,this.size,3);i.uniform3fv(this.addr,e)}function Vp(i,t){let e=ds(t,this.size,4);i.uniform4fv(this.addr,e)}function Gp(i,t){let e=ds(t,this.size,4);i.uniformMatrix2fv(this.addr,!1,e)}function Wp(i,t){let e=ds(t,this.size,9);i.uniformMatrix3fv(this.addr,!1,e)}function Xp(i,t){let e=ds(t,this.size,16);i.uniformMatrix4fv(this.addr,!1,e)}function qp(i,t){i.uniform1iv(this.addr,t)}function Yp(i,t){i.uniform2iv(this.addr,t)}function Zp(i,t){i.uniform3iv(this.addr,t)}function Jp(i,t){i.uniform4iv(this.addr,t)}function Kp(i,t){i.uniform1uiv(this.addr,t)}function $p(i,t){i.uniform2uiv(this.addr,t)}function jp(i,t){i.uniform3uiv(this.addr,t)}function Qp(i,t){i.uniform4uiv(this.addr,t)}function tm(i,t,e){let n=this.cache,r=t.length,s=$r(e,r);Re(n,s)||(i.uniform1iv(this.addr,s),Ce(n,s));for(let a=0;a!==r;++a)e.setTexture2D(t[a]||Zl,s[a])}function em(i,t,e){let n=this.cache,r=t.length,s=$r(e,r);Re(n,s)||(i.uniform1iv(this.addr,s),Ce(n,s));for(let a=0;a!==r;++a)e.setTexture3D(t[a]||Kl,s[a])}function nm(i,t,e){let n=this.cache,r=t.length,s=$r(e,r);Re(n,s)||(i.uniform1iv(this.addr,s),Ce(n,s));for(let a=0;a!==r;++a)e.setTextureCube(t[a]||$l,s[a])}function im(i,t,e){let n=this.cache,r=t.length,s=$r(e,r);Re(n,s)||(i.uniform1iv(this.addr,s),Ce(n,s));for(let a=0;a!==r;++a)e.setTexture2DArray(t[a]||Jl,s[a])}function sm(i){switch(i){case 5126:return zp;case 35664:return kp;case 35665:return Hp;case 35666:return Vp;case 35674:return Gp;case 35675:return Wp;case 35676:return Xp;case 5124:case 35670:return qp;case 35667:case 35671:return Yp;case 35668:case 35672:return Zp;case 35669:case 35673:return Jp;case 5125:return Kp;case 36294:return $p;case 36295:return jp;case 36296:return Qp;case 35678:case 36198:case 36298:case 36306:case 35682:return tm;case 35679:case 36299:case 36307:return em;case 35680:case 36300:case 36308:case 36293:return nm;case 36289:case 36303:case 36311:case 36292:return im}}function ul(i,t){i.seq.push(t),i.map[t.id]=t}function rm(i,t,e){let n=i.name,r=n.length;for(Pa.lastIndex=0;;){let s=Pa.exec(n),a=Pa.lastIndex,o=s[1],c=s[2]==="]",l=s[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===r){ul(e,l===void 0?new Co(o,i,t):new Io(o,i,t));break}else{let h=e.map[o];h===void 0&&(h=new Po(o),ul(e,h)),e=h}}}function dl(i,t,e){let n=i.createShader(t);return i.shaderSource(n,e),i.compileShader(n),n}function cm(i,t){let e=i.split(`
`),n=[],r=Math.max(t-6,0),s=Math.min(t+6,e.length);for(let a=r;a<s;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}function lm(i){ce._getMatrix(fl,ce.workingColorSpace,i);let t=`mat3( ${fl.elements.map(e=>e.toFixed(4))} )`;switch(ce.getTransfer(i)){case Kr:return[t,"LinearTransferOETF"];case ge:return[t,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space: ",i),[t,"LinearTransferOETF"]}}function pl(i,t,e){let n=i.getShaderParameter(t,i.COMPILE_STATUS),r=i.getShaderInfoLog(t).trim();if(n&&r==="")return"";let s=/ERROR: 0:(\d+)/.exec(r);if(s){let a=parseInt(s[1]);return e.toUpperCase()+`

`+r+`

`+cm(i.getShaderSource(t),a)}else return r}function hm(i,t){let e=lm(t);return[`vec4 ${i}( vec4 value ) {`,`	return ${e[1]}( vec4( value.rgb * ${e[0]}, value.a ) );`,"}"].join(`
`)}function um(i,t){let e;switch(t){case Fh:e="Linear";break;case Oh:e="Reinhard";break;case Bh:e="Cineon";break;case zh:e="ACESFilmic";break;case Hh:e="AgX";break;case cc:e="Neutral";break;case kh:e="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",t),e="Linear"}return"vec3 "+i+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}function dm(){ce.getLuminanceCoefficients(ur);let i=ur.x.toFixed(4),t=ur.y.toFixed(4),e=ur.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function fm(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(As).join(`
`)}function pm(i){let t=[];for(let e in i){let n=i[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function mm(i,t){let e={},n=i.getProgramParameter(t,i.ACTIVE_ATTRIBUTES);for(let r=0;r<n;r++){let s=i.getActiveAttrib(t,r),a=s.name,o=1;s.type===i.FLOAT_MAT2&&(o=2),s.type===i.FLOAT_MAT3&&(o=3),s.type===i.FLOAT_MAT4&&(o=4),e[a]={type:s.type,location:i.getAttribLocation(t,a),locationSize:o}}return e}function As(i){return i!==""}function ml(i,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return i.replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows)}function gl(i,t){return i.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}function Lo(i){return i.replace(gm,vm)}function vm(i,t){let e=ee[t];if(e===void 0){let n=_m.get(t);if(n!==void 0)e=ee[n],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',t,n);else throw new Error("Can not resolve #include <"+t+">")}return Lo(e)}function _l(i){return i.replace(xm,ym)}function ym(i,t,e,n){let r="";for(let s=parseInt(t);s<parseInt(e);s++)r+=n.replace(/\[\s*i\s*\]/g,"[ "+s+" ]").replace(/UNROLLED_LOOP_INDEX/g,s);return r}function vl(i){let t=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?t+=`
#define HIGH_PRECISION`:i.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}function Mm(i){let t="SHADOWMAP_TYPE_BASIC";return i.shadowMapType===Pl?t="SHADOWMAP_TYPE_PCF":i.shadowMapType===ac?t="SHADOWMAP_TYPE_PCF_SOFT":i.shadowMapType===Un&&(t="SHADOWMAP_TYPE_VSM"),t}function Sm(i){let t="ENVMAP_TYPE_CUBE";if(i.envMap)switch(i.envMapMode){case Qi:case ts:t="ENVMAP_TYPE_CUBE";break;case Jr:t="ENVMAP_TYPE_CUBE_UV";break}return t}function bm(i){let t="ENVMAP_MODE_REFLECTION";return i.envMap&&i.envMapMode===ts&&(t="ENVMAP_MODE_REFRACTION"),t}function Em(i){let t="ENVMAP_BLENDING_NONE";if(i.envMap)switch(i.combine){case oc:t="ENVMAP_BLENDING_MULTIPLY";break;case Dh:t="ENVMAP_BLENDING_MIX";break;case Nh:t="ENVMAP_BLENDING_ADD";break}return t}function wm(i){let t=i.envMapCubeUVHeight;if(t===null)return null;let e=Math.log2(t)-2,n=1/t;return{texelWidth:1/(3*Math.max(Math.pow(2,e),112)),texelHeight:n,maxMip:e}}function Tm(i,t,e,n){let r=i.getContext(),s=e.defines,a=e.vertexShader,o=e.fragmentShader,c=Mm(e),l=Sm(e),u=bm(e),h=Em(e),d=wm(e),p=fm(e),g=pm(s),v=r.createProgram(),m,f,w=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(m=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,g].filter(As).join(`
`),m.length>0&&(m+=`
`),f=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,g].filter(As).join(`
`),f.length>0&&(f+=`
`)):(m=[vl(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,g,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+u:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.reverseDepthBuffer?"#define USE_REVERSEDEPTHBUF":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(As).join(`
`),f=[vl(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,g,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+l:"",e.envMap?"#define "+u:"",e.envMap?"#define "+h:"",d?"#define CUBEUV_TEXEL_WIDTH "+d.texelWidth:"",d?"#define CUBEUV_TEXEL_HEIGHT "+d.texelHeight:"",d?"#define CUBEUV_MAX_MIP "+d.maxMip+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor||e.batchingColor?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.numLightProbes>0?"#define USE_LIGHT_PROBES":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGDEPTHBUF":"",e.reverseDepthBuffer?"#define USE_REVERSEDEPTHBUF":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Qn?"#define TONE_MAPPING":"",e.toneMapping!==Qn?ee.tonemapping_pars_fragment:"",e.toneMapping!==Qn?um("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",ee.colorspace_pars_fragment,hm("linearToOutputTexel",e.outputColorSpace),dm(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(As).join(`
`)),a=Lo(a),a=ml(a,e),a=gl(a,e),o=Lo(o),o=ml(o,e),o=gl(o,e),a=_l(a),o=_l(o),e.isRawShaderMaterial!==!0&&(w=`#version 300 es
`,m=[p,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+m,f=["#define varying in",e.glslVersion===Lc?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===Lc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+f);let b=w+m+a,x=w+f+o,N=dl(r,r.VERTEX_SHADER,b),R=dl(r,r.FRAGMENT_SHADER,x);r.attachShader(v,N),r.attachShader(v,R),e.index0AttributeName!==void 0?r.bindAttribLocation(v,0,e.index0AttributeName):e.morphTargets===!0&&r.bindAttribLocation(v,0,"position"),r.linkProgram(v);function T(C){if(i.debug.checkShaderErrors){let tt=r.getProgramInfoLog(v).trim(),U=r.getShaderInfoLog(N).trim(),Y=r.getShaderInfoLog(R).trim(),X=!0,$=!0;if(r.getProgramParameter(v,r.LINK_STATUS)===!1)if(X=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(r,v,N,R);else{let ot=pl(r,N,"vertex"),W=pl(r,R,"fragment");console.error("THREE.WebGLProgram: Shader Error "+r.getError()+" - VALIDATE_STATUS "+r.getProgramParameter(v,r.VALIDATE_STATUS)+`

Material Name: `+C.name+`
Material Type: `+C.type+`

Program Info Log: `+tt+`
`+ot+`
`+W)}else tt!==""?console.warn("THREE.WebGLProgram: Program Info Log:",tt):(U===""||Y==="")&&($=!1);$&&(C.diagnostics={runnable:X,programLog:tt,vertexShader:{log:U,prefix:m},fragmentShader:{log:Y,prefix:f}})}r.deleteShader(N),r.deleteShader(R),L=new $i(r,v),E=mm(r,v)}let L;this.getUniforms=function(){return L===void 0&&T(this),L};let E;this.getAttributes=function(){return E===void 0&&T(this),E};let S=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return S===!1&&(S=r.getProgramParameter(v,am)),S},this.destroy=function(){n.releaseStatesOfProgram(this),r.deleteProgram(v),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=om++,this.cacheKey=t,this.usedTimes=1,this.program=v,this.vertexShader=N,this.fragmentShader=R,this}function Rm(i,t,e,n,r,s,a){let o=new Ar,c=new Uo,l=new Set,u=[],h=r.logarithmicDepthBuffer,d=r.vertexTextures,p=r.precision,g={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function v(E){return l.add(E),E===0?"uv":`uv${E}`}function m(E,S,C,tt,U){let Y=tt.fog,X=U.geometry,$=E.isMeshStandardMaterial?tt.environment:null,ot=(E.isMeshStandardMaterial?e:t).get(E.envMap||$),W=ot&&ot.mapping===Jr?ot.image.height:null,mt=g[E.type];E.precision!==null&&(p=r.getMaxPrecision(E.precision),p!==E.precision&&console.warn("THREE.WebGLProgram.getParameters:",E.precision,"not supported, using",p,"instead."));let Tt=X.morphAttributes.position||X.morphAttributes.normal||X.morphAttributes.color,yt=Tt!==void 0?Tt.length:0,kt=0;X.morphAttributes.position!==void 0&&(kt=1),X.morphAttributes.normal!==void 0&&(kt=2),X.morphAttributes.color!==void 0&&(kt=3);let Ut,rt,pt,ht;if(mt){let ie=En[mt];Ut=ie.vertexShader,rt=ie.fragmentShader}else Ut=E.vertexShader,rt=E.fragmentShader,c.update(E),pt=c.getVertexShaderID(E),ht=c.getFragmentShaderID(E);let _t=i.getRenderTarget(),it=i.state.buffers.depth.getReversed(),Wt=U.isInstancedMesh===!0,K=U.isBatchedMesh===!0,at=!!E.map,j=!!E.matcap,et=!!ot,I=!!E.aoMap,Pt=!!E.lightMap,vt=!!E.bumpMap,Nt=!!E.normalMap,A=!!E.displacementMap,J=!!E.emissiveMap,q=!!E.metalnessMap,y=!!E.roughnessMap,_=E.anisotropy>0,P=E.clearcoat>0,z=E.dispersion>0,F=E.iridescence>0,H=E.sheen>0,st=E.transmission>0,ut=_&&!!E.anisotropyMap,gt=P&&!!E.clearcoatMap,bt=P&&!!E.clearcoatNormalMap,lt=P&&!!E.clearcoatRoughnessMap,ft=F&&!!E.iridescenceMap,ct=F&&!!E.iridescenceThicknessMap,It=H&&!!E.sheenColorMap,xt=H&&!!E.sheenRoughnessMap,zt=!!E.specularMap,Ct=!!E.specularColorMap,Yt=!!E.specularIntensityMap,B=st&&!!E.transmissionMap,Mt=st&&!!E.thicknessMap,G=!!E.gradientMap,dt=!!E.alphaMap,At=E.alphaTest>0,wt=!!E.alphaHash,Zt=!!E.extensions,$t=Qn;E.toneMapped&&(_t===null||_t.isXRRenderTarget===!0)&&($t=i.toneMapping);let pe={shaderID:mt,shaderType:E.type,shaderName:E.name,vertexShader:Ut,fragmentShader:rt,defines:E.defines,customVertexShaderID:pt,customFragmentShaderID:ht,isRawShaderMaterial:E.isRawShaderMaterial===!0,glslVersion:E.glslVersion,precision:p,batching:K,batchingColor:K&&U._colorsTexture!==null,instancing:Wt,instancingColor:Wt&&U.instanceColor!==null,instancingMorph:Wt&&U.morphTexture!==null,supportsVertexTextures:d,outputColorSpace:_t===null?i.outputColorSpace:_t.isXRRenderTarget===!0?_t.texture.colorSpace:hs,alphaToCoverage:!!E.alphaToCoverage,map:at,matcap:j,envMap:et,envMapMode:et&&ot.mapping,envMapCubeUVHeight:W,aoMap:I,lightMap:Pt,bumpMap:vt,normalMap:Nt,displacementMap:d&&A,emissiveMap:J,normalMapObjectSpace:Nt&&E.normalMapType===Xh,normalMapTangentSpace:Nt&&E.normalMapType===gc,metalnessMap:q,roughnessMap:y,anisotropy:_,anisotropyMap:ut,clearcoat:P,clearcoatMap:gt,clearcoatNormalMap:bt,clearcoatRoughnessMap:lt,dispersion:z,iridescence:F,iridescenceMap:ft,iridescenceThicknessMap:ct,sheen:H,sheenColorMap:It,sheenRoughnessMap:xt,specularMap:zt,specularColorMap:Ct,specularIntensityMap:Yt,transmission:st,transmissionMap:B,thicknessMap:Mt,gradientMap:G,opaque:E.transparent===!1&&E.blending===Zi&&E.alphaToCoverage===!1,alphaMap:dt,alphaTest:At,alphaHash:wt,combine:E.combine,mapUv:at&&v(E.map.channel),aoMapUv:I&&v(E.aoMap.channel),lightMapUv:Pt&&v(E.lightMap.channel),bumpMapUv:vt&&v(E.bumpMap.channel),normalMapUv:Nt&&v(E.normalMap.channel),displacementMapUv:A&&v(E.displacementMap.channel),emissiveMapUv:J&&v(E.emissiveMap.channel),metalnessMapUv:q&&v(E.metalnessMap.channel),roughnessMapUv:y&&v(E.roughnessMap.channel),anisotropyMapUv:ut&&v(E.anisotropyMap.channel),clearcoatMapUv:gt&&v(E.clearcoatMap.channel),clearcoatNormalMapUv:bt&&v(E.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:lt&&v(E.clearcoatRoughnessMap.channel),iridescenceMapUv:ft&&v(E.iridescenceMap.channel),iridescenceThicknessMapUv:ct&&v(E.iridescenceThicknessMap.channel),sheenColorMapUv:It&&v(E.sheenColorMap.channel),sheenRoughnessMapUv:xt&&v(E.sheenRoughnessMap.channel),specularMapUv:zt&&v(E.specularMap.channel),specularColorMapUv:Ct&&v(E.specularColorMap.channel),specularIntensityMapUv:Yt&&v(E.specularIntensityMap.channel),transmissionMapUv:B&&v(E.transmissionMap.channel),thicknessMapUv:Mt&&v(E.thicknessMap.channel),alphaMapUv:dt&&v(E.alphaMap.channel),vertexTangents:!!X.attributes.tangent&&(Nt||_),vertexColors:E.vertexColors,vertexAlphas:E.vertexColors===!0&&!!X.attributes.color&&X.attributes.color.itemSize===4,pointsUvs:U.isPoints===!0&&!!X.attributes.uv&&(at||dt),fog:!!Y,useFog:E.fog===!0,fogExp2:!!Y&&Y.isFogExp2,flatShading:E.flatShading===!0,sizeAttenuation:E.sizeAttenuation===!0,logarithmicDepthBuffer:h,reverseDepthBuffer:it,skinning:U.isSkinnedMesh===!0,morphTargets:X.morphAttributes.position!==void 0,morphNormals:X.morphAttributes.normal!==void 0,morphColors:X.morphAttributes.color!==void 0,morphTargetsCount:yt,morphTextureStride:kt,numDirLights:S.directional.length,numPointLights:S.point.length,numSpotLights:S.spot.length,numSpotLightMaps:S.spotLightMap.length,numRectAreaLights:S.rectArea.length,numHemiLights:S.hemi.length,numDirLightShadows:S.directionalShadowMap.length,numPointLightShadows:S.pointShadowMap.length,numSpotLightShadows:S.spotShadowMap.length,numSpotLightShadowsWithMaps:S.numSpotLightShadowsWithMaps,numLightProbes:S.numLightProbes,numClippingPlanes:a.numPlanes,numClipIntersection:a.numIntersection,dithering:E.dithering,shadowMapEnabled:i.shadowMap.enabled&&C.length>0,shadowMapType:i.shadowMap.type,toneMapping:$t,decodeVideoTexture:at&&E.map.isVideoTexture===!0&&ce.getTransfer(E.map.colorSpace)===ge,decodeVideoTextureEmissive:J&&E.emissiveMap.isVideoTexture===!0&&ce.getTransfer(E.emissiveMap.colorSpace)===ge,premultipliedAlpha:E.premultipliedAlpha,doubleSided:E.side===Nn,flipSided:E.side===De,useDepthPacking:E.depthPacking>=0,depthPacking:E.depthPacking||0,index0AttributeName:E.index0AttributeName,extensionClipCullDistance:Zt&&E.extensions.clipCullDistance===!0&&n.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Zt&&E.extensions.multiDraw===!0||K)&&n.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:n.has("KHR_parallel_shader_compile"),customProgramCacheKey:E.customProgramCacheKey()};return pe.vertexUv1s=l.has(1),pe.vertexUv2s=l.has(2),pe.vertexUv3s=l.has(3),l.clear(),pe}function f(E){let S=[];if(E.shaderID?S.push(E.shaderID):(S.push(E.customVertexShaderID),S.push(E.customFragmentShaderID)),E.defines!==void 0)for(let C in E.defines)S.push(C),S.push(E.defines[C]);return E.isRawShaderMaterial===!1&&(w(S,E),b(S,E),S.push(i.outputColorSpace)),S.push(E.customProgramCacheKey),S.join()}function w(E,S){E.push(S.precision),E.push(S.outputColorSpace),E.push(S.envMapMode),E.push(S.envMapCubeUVHeight),E.push(S.mapUv),E.push(S.alphaMapUv),E.push(S.lightMapUv),E.push(S.aoMapUv),E.push(S.bumpMapUv),E.push(S.normalMapUv),E.push(S.displacementMapUv),E.push(S.emissiveMapUv),E.push(S.metalnessMapUv),E.push(S.roughnessMapUv),E.push(S.anisotropyMapUv),E.push(S.clearcoatMapUv),E.push(S.clearcoatNormalMapUv),E.push(S.clearcoatRoughnessMapUv),E.push(S.iridescenceMapUv),E.push(S.iridescenceThicknessMapUv),E.push(S.sheenColorMapUv),E.push(S.sheenRoughnessMapUv),E.push(S.specularMapUv),E.push(S.specularColorMapUv),E.push(S.specularIntensityMapUv),E.push(S.transmissionMapUv),E.push(S.thicknessMapUv),E.push(S.combine),E.push(S.fogExp2),E.push(S.sizeAttenuation),E.push(S.morphTargetsCount),E.push(S.morphAttributeCount),E.push(S.numDirLights),E.push(S.numPointLights),E.push(S.numSpotLights),E.push(S.numSpotLightMaps),E.push(S.numHemiLights),E.push(S.numRectAreaLights),E.push(S.numDirLightShadows),E.push(S.numPointLightShadows),E.push(S.numSpotLightShadows),E.push(S.numSpotLightShadowsWithMaps),E.push(S.numLightProbes),E.push(S.shadowMapType),E.push(S.toneMapping),E.push(S.numClippingPlanes),E.push(S.numClipIntersection),E.push(S.depthPacking)}function b(E,S){o.disableAll(),S.supportsVertexTextures&&o.enable(0),S.instancing&&o.enable(1),S.instancingColor&&o.enable(2),S.instancingMorph&&o.enable(3),S.matcap&&o.enable(4),S.envMap&&o.enable(5),S.normalMapObjectSpace&&o.enable(6),S.normalMapTangentSpace&&o.enable(7),S.clearcoat&&o.enable(8),S.iridescence&&o.enable(9),S.alphaTest&&o.enable(10),S.vertexColors&&o.enable(11),S.vertexAlphas&&o.enable(12),S.vertexUv1s&&o.enable(13),S.vertexUv2s&&o.enable(14),S.vertexUv3s&&o.enable(15),S.vertexTangents&&o.enable(16),S.anisotropy&&o.enable(17),S.alphaHash&&o.enable(18),S.batching&&o.enable(19),S.dispersion&&o.enable(20),S.batchingColor&&o.enable(21),E.push(o.mask),o.disableAll(),S.fog&&o.enable(0),S.useFog&&o.enable(1),S.flatShading&&o.enable(2),S.logarithmicDepthBuffer&&o.enable(3),S.reverseDepthBuffer&&o.enable(4),S.skinning&&o.enable(5),S.morphTargets&&o.enable(6),S.morphNormals&&o.enable(7),S.morphColors&&o.enable(8),S.premultipliedAlpha&&o.enable(9),S.shadowMapEnabled&&o.enable(10),S.doubleSided&&o.enable(11),S.flipSided&&o.enable(12),S.useDepthPacking&&o.enable(13),S.dithering&&o.enable(14),S.transmission&&o.enable(15),S.sheen&&o.enable(16),S.opaque&&o.enable(17),S.pointsUvs&&o.enable(18),S.decodeVideoTexture&&o.enable(19),S.decodeVideoTextureEmissive&&o.enable(20),S.alphaToCoverage&&o.enable(21),E.push(o.mask)}function x(E){let S=g[E.type],C;if(S){let tt=En[S];C=_u.clone(tt.uniforms)}else C=E.uniforms;return C}function N(E,S){let C;for(let tt=0,U=u.length;tt<U;tt++){let Y=u[tt];if(Y.cacheKey===S){C=Y,++C.usedTimes;break}}return C===void 0&&(C=new Tm(i,S,E,s),u.push(C)),C}function R(E){if(--E.usedTimes===0){let S=u.indexOf(E);u[S]=u[u.length-1],u.pop(),E.destroy()}}function T(E){c.remove(E)}function L(){c.dispose()}return{getParameters:m,getProgramCacheKey:f,getUniforms:x,acquireProgram:N,releaseProgram:R,releaseShaderCache:T,programs:u,dispose:L}}function Cm(){let i=new WeakMap;function t(a){return i.has(a)}function e(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function r(a,o,c){i.get(a)[o]=c}function s(){i=new WeakMap}return{has:t,get:e,remove:n,update:r,dispose:s}}function Im(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.material.id!==t.material.id?i.material.id-t.material.id:i.z!==t.z?i.z-t.z:i.id-t.id}function xl(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.z!==t.z?t.z-i.z:i.id-t.id}function yl(){let i=[],t=0,e=[],n=[],r=[];function s(){t=0,e.length=0,n.length=0,r.length=0}function a(h,d,p,g,v,m){let f=i[t];return f===void 0?(f={id:h.id,object:h,geometry:d,material:p,groupOrder:g,renderOrder:h.renderOrder,z:v,group:m},i[t]=f):(f.id=h.id,f.object=h,f.geometry=d,f.material=p,f.groupOrder=g,f.renderOrder=h.renderOrder,f.z=v,f.group=m),t++,f}function o(h,d,p,g,v,m){let f=a(h,d,p,g,v,m);p.transmission>0?n.push(f):p.transparent===!0?r.push(f):e.push(f)}function c(h,d,p,g,v,m){let f=a(h,d,p,g,v,m);p.transmission>0?n.unshift(f):p.transparent===!0?r.unshift(f):e.unshift(f)}function l(h,d){e.length>1&&e.sort(h||Im),n.length>1&&n.sort(d||xl),r.length>1&&r.sort(d||xl)}function u(){for(let h=t,d=i.length;h<d;h++){let p=i[h];if(p.id===null)break;p.id=null,p.object=null,p.geometry=null,p.material=null,p.group=null}}return{opaque:e,transmissive:n,transparent:r,init:s,push:o,unshift:c,finish:u,sort:l}}function Pm(){let i=new WeakMap;function t(n,r){let s=i.get(n),a;return s===void 0?(a=new yl,i.set(n,[a])):r>=s.length?(a=new yl,s.push(a)):a=s[r],a}function e(){i=new WeakMap}return{get:t,dispose:e}}function Lm(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={direction:new V,color:new Jt};break;case"SpotLight":e={position:new V,direction:new V,color:new Jt,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new V,color:new Jt,distance:0,decay:0};break;case"HemisphereLight":e={direction:new V,skyColor:new Jt,groundColor:new Jt};break;case"RectAreaLight":e={color:new Jt,position:new V,halfWidth:new V,halfHeight:new V};break}return i[t.id]=e,e}}}function Um(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[t.id]=e,e}}}function Nm(i,t){return(t.castShadow?2:0)-(i.castShadow?2:0)+(t.map?1:0)-(i.map?1:0)}function Fm(i){let t=new Lm,e=Um(),n={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let l=0;l<9;l++)n.probe.push(new V);let r=new V,s=new me,a=new me;function o(l){let u=0,h=0,d=0;for(let E=0;E<9;E++)n.probe[E].set(0,0,0);let p=0,g=0,v=0,m=0,f=0,w=0,b=0,x=0,N=0,R=0,T=0;l.sort(Nm);for(let E=0,S=l.length;E<S;E++){let C=l[E],tt=C.color,U=C.intensity,Y=C.distance,X=C.shadow&&C.shadow.map?C.shadow.map.texture:null;if(C.isAmbientLight)u+=tt.r*U,h+=tt.g*U,d+=tt.b*U;else if(C.isLightProbe){for(let $=0;$<9;$++)n.probe[$].addScaledVector(C.sh.coefficients[$],U);T++}else if(C.isDirectionalLight){let $=t.get(C);if($.color.copy(C.color).multiplyScalar(C.intensity),C.castShadow){let ot=C.shadow,W=e.get(C);W.shadowIntensity=ot.intensity,W.shadowBias=ot.bias,W.shadowNormalBias=ot.normalBias,W.shadowRadius=ot.radius,W.shadowMapSize=ot.mapSize,n.directionalShadow[p]=W,n.directionalShadowMap[p]=X,n.directionalShadowMatrix[p]=C.shadow.matrix,w++}n.directional[p]=$,p++}else if(C.isSpotLight){let $=t.get(C);$.position.setFromMatrixPosition(C.matrixWorld),$.color.copy(tt).multiplyScalar(U),$.distance=Y,$.coneCos=Math.cos(C.angle),$.penumbraCos=Math.cos(C.angle*(1-C.penumbra)),$.decay=C.decay,n.spot[v]=$;let ot=C.shadow;if(C.map&&(n.spotLightMap[N]=C.map,N++,ot.updateMatrices(C),C.castShadow&&R++),n.spotLightMatrix[v]=ot.matrix,C.castShadow){let W=e.get(C);W.shadowIntensity=ot.intensity,W.shadowBias=ot.bias,W.shadowNormalBias=ot.normalBias,W.shadowRadius=ot.radius,W.shadowMapSize=ot.mapSize,n.spotShadow[v]=W,n.spotShadowMap[v]=X,x++}v++}else if(C.isRectAreaLight){let $=t.get(C);$.color.copy(tt).multiplyScalar(U),$.halfWidth.set(C.width*.5,0,0),$.halfHeight.set(0,C.height*.5,0),n.rectArea[m]=$,m++}else if(C.isPointLight){let $=t.get(C);if($.color.copy(C.color).multiplyScalar(C.intensity),$.distance=C.distance,$.decay=C.decay,C.castShadow){let ot=C.shadow,W=e.get(C);W.shadowIntensity=ot.intensity,W.shadowBias=ot.bias,W.shadowNormalBias=ot.normalBias,W.shadowRadius=ot.radius,W.shadowMapSize=ot.mapSize,W.shadowCameraNear=ot.camera.near,W.shadowCameraFar=ot.camera.far,n.pointShadow[g]=W,n.pointShadowMap[g]=X,n.pointShadowMatrix[g]=C.shadow.matrix,b++}n.point[g]=$,g++}else if(C.isHemisphereLight){let $=t.get(C);$.skyColor.copy(C.color).multiplyScalar(U),$.groundColor.copy(C.groundColor).multiplyScalar(U),n.hemi[f]=$,f++}}m>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Ot.LTC_FLOAT_1,n.rectAreaLTC2=Ot.LTC_FLOAT_2):(n.rectAreaLTC1=Ot.LTC_HALF_1,n.rectAreaLTC2=Ot.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=h,n.ambient[2]=d;let L=n.hash;(L.directionalLength!==p||L.pointLength!==g||L.spotLength!==v||L.rectAreaLength!==m||L.hemiLength!==f||L.numDirectionalShadows!==w||L.numPointShadows!==b||L.numSpotShadows!==x||L.numSpotMaps!==N||L.numLightProbes!==T)&&(n.directional.length=p,n.spot.length=v,n.rectArea.length=m,n.point.length=g,n.hemi.length=f,n.directionalShadow.length=w,n.directionalShadowMap.length=w,n.pointShadow.length=b,n.pointShadowMap.length=b,n.spotShadow.length=x,n.spotShadowMap.length=x,n.directionalShadowMatrix.length=w,n.pointShadowMatrix.length=b,n.spotLightMatrix.length=x+N-R,n.spotLightMap.length=N,n.numSpotLightShadowsWithMaps=R,n.numLightProbes=T,L.directionalLength=p,L.pointLength=g,L.spotLength=v,L.rectAreaLength=m,L.hemiLength=f,L.numDirectionalShadows=w,L.numPointShadows=b,L.numSpotShadows=x,L.numSpotMaps=N,L.numLightProbes=T,n.version=Dm++)}function c(l,u){let h=0,d=0,p=0,g=0,v=0,m=u.matrixWorldInverse;for(let f=0,w=l.length;f<w;f++){let b=l[f];if(b.isDirectionalLight){let x=n.directional[h];x.direction.setFromMatrixPosition(b.matrixWorld),r.setFromMatrixPosition(b.target.matrixWorld),x.direction.sub(r),x.direction.transformDirection(m),h++}else if(b.isSpotLight){let x=n.spot[p];x.position.setFromMatrixPosition(b.matrixWorld),x.position.applyMatrix4(m),x.direction.setFromMatrixPosition(b.matrixWorld),r.setFromMatrixPosition(b.target.matrixWorld),x.direction.sub(r),x.direction.transformDirection(m),p++}else if(b.isRectAreaLight){let x=n.rectArea[g];x.position.setFromMatrixPosition(b.matrixWorld),x.position.applyMatrix4(m),a.identity(),s.copy(b.matrixWorld),s.premultiply(m),a.extractRotation(s),x.halfWidth.set(b.width*.5,0,0),x.halfHeight.set(0,b.height*.5,0),x.halfWidth.applyMatrix4(a),x.halfHeight.applyMatrix4(a),g++}else if(b.isPointLight){let x=n.point[d];x.position.setFromMatrixPosition(b.matrixWorld),x.position.applyMatrix4(m),d++}else if(b.isHemisphereLight){let x=n.hemi[v];x.direction.setFromMatrixPosition(b.matrixWorld),x.direction.transformDirection(m),v++}}}return{setup:o,setupView:c,state:n}}function Ml(i){let t=new Fm(i),e=[],n=[];function r(u){l.camera=u,e.length=0,n.length=0}function s(u){e.push(u)}function a(u){n.push(u)}function o(){t.setup(e)}function c(u){t.setupView(e,u)}let l={lightsArray:e,shadowsArray:n,camera:null,lights:t,transmissionRenderTarget:{}};return{init:r,state:l,setupLights:o,setupLightsView:c,pushLight:s,pushShadow:a}}function Om(i){let t=new WeakMap;function e(r,s=0){let a=t.get(r),o;return a===void 0?(o=new Ml(i),t.set(r,[o])):s>=a.length?(o=new Ml(i),a.push(o)):o=a[s],o}function n(){t=new WeakMap}return{get:e,dispose:n}}function km(i,t,e){let n=new Ds,r=new Dt,s=new Dt,a=new ye,o=new No({depthPacking:Wh}),c=new Fo,l={},u=e.maxTextureSize,h={[ti]:De,[De]:ti,[Nn]:Nn},d=new Qe({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Dt},radius:{value:4}},vertexShader:Bm,fragmentShader:zm}),p=d.clone();p.defines.HORIZONTAL_PASS=1;let g=new Ye;g.setAttribute("position",new Ne(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let v=new qt(g,d),m=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Pl;let f=this.type;this.render=function(R,T,L){if(m.enabled===!1||m.autoUpdate===!1&&m.needsUpdate===!1||R.length===0)return;let E=i.getRenderTarget(),S=i.getActiveCubeFace(),C=i.getActiveMipmapLevel(),tt=i.state;tt.setBlending(jn),tt.buffers.color.setClear(1,1,1,1),tt.buffers.depth.setTest(!0),tt.setScissorTest(!1);let U=f!==Un&&this.type===Un,Y=f===Un&&this.type!==Un;for(let X=0,$=R.length;X<$;X++){let ot=R[X],W=ot.shadow;if(W===void 0){console.warn("THREE.WebGLShadowMap:",ot,"has no shadow.");continue}if(W.autoUpdate===!1&&W.needsUpdate===!1)continue;r.copy(W.mapSize);let mt=W.getFrameExtents();if(r.multiply(mt),s.copy(W.mapSize),(r.x>u||r.y>u)&&(r.x>u&&(s.x=Math.floor(u/mt.x),r.x=s.x*mt.x,W.mapSize.x=s.x),r.y>u&&(s.y=Math.floor(u/mt.y),r.y=s.y*mt.y,W.mapSize.y=s.y)),W.map===null||U===!0||Y===!0){let yt=this.type!==Un?{minFilter:on,magFilter:on}:{};W.map!==null&&W.map.dispose(),W.map=new kn(r.x,r.y,yt),W.map.texture.name=ot.name+".shadowMap",W.camera.updateProjectionMatrix()}i.setRenderTarget(W.map),i.clear();let Tt=W.getViewportCount();for(let yt=0;yt<Tt;yt++){let kt=W.getViewport(yt);a.set(s.x*kt.x,s.y*kt.y,s.x*kt.z,s.y*kt.w),tt.viewport(a),W.updateMatrices(ot,yt),n=W.getFrustum(),x(T,L,W.camera,ot,this.type)}W.isPointLightShadow!==!0&&this.type===Un&&w(W,L),W.needsUpdate=!1}f=this.type,m.needsUpdate=!1,i.setRenderTarget(E,S,C)};function w(R,T){let L=t.update(v);d.defines.VSM_SAMPLES!==R.blurSamples&&(d.defines.VSM_SAMPLES=R.blurSamples,p.defines.VSM_SAMPLES=R.blurSamples,d.needsUpdate=!0,p.needsUpdate=!0),R.mapPass===null&&(R.mapPass=new kn(r.x,r.y)),d.uniforms.shadow_pass.value=R.map.texture,d.uniforms.resolution.value=R.mapSize,d.uniforms.radius.value=R.radius,i.setRenderTarget(R.mapPass),i.clear(),i.renderBufferDirect(T,null,L,d,v,null),p.uniforms.shadow_pass.value=R.mapPass.texture,p.uniforms.resolution.value=R.mapSize,p.uniforms.radius.value=R.radius,i.setRenderTarget(R.map),i.clear(),i.renderBufferDirect(T,null,L,p,v,null)}function b(R,T,L,E){let S=null,C=L.isPointLight===!0?R.customDistanceMaterial:R.customDepthMaterial;if(C!==void 0)S=C;else if(S=L.isPointLight===!0?c:o,i.localClippingEnabled&&T.clipShadows===!0&&Array.isArray(T.clippingPlanes)&&T.clippingPlanes.length!==0||T.displacementMap&&T.displacementScale!==0||T.alphaMap&&T.alphaTest>0||T.map&&T.alphaTest>0){let tt=S.uuid,U=T.uuid,Y=l[tt];Y===void 0&&(Y={},l[tt]=Y);let X=Y[U];X===void 0&&(X=S.clone(),Y[U]=X,T.addEventListener("dispose",N)),S=X}if(S.visible=T.visible,S.wireframe=T.wireframe,E===Un?S.side=T.shadowSide!==null?T.shadowSide:T.side:S.side=T.shadowSide!==null?T.shadowSide:h[T.side],S.alphaMap=T.alphaMap,S.alphaTest=T.alphaTest,S.map=T.map,S.clipShadows=T.clipShadows,S.clippingPlanes=T.clippingPlanes,S.clipIntersection=T.clipIntersection,S.displacementMap=T.displacementMap,S.displacementScale=T.displacementScale,S.displacementBias=T.displacementBias,S.wireframeLinewidth=T.wireframeLinewidth,S.linewidth=T.linewidth,L.isPointLight===!0&&S.isMeshDistanceMaterial===!0){let tt=i.properties.get(S);tt.light=L}return S}function x(R,T,L,E,S){if(R.visible===!1)return;if(R.layers.test(T.layers)&&(R.isMesh||R.isLine||R.isPoints)&&(R.castShadow||R.receiveShadow&&S===Un)&&(!R.frustumCulled||n.intersectsObject(R))){R.modelViewMatrix.multiplyMatrices(L.matrixWorldInverse,R.matrixWorld);let U=t.update(R),Y=R.material;if(Array.isArray(Y)){let X=U.groups;for(let $=0,ot=X.length;$<ot;$++){let W=X[$],mt=Y[W.materialIndex];if(mt&&mt.visible){let Tt=b(R,mt,E,S);R.onBeforeShadow(i,R,T,L,U,Tt,W),i.renderBufferDirect(L,null,U,Tt,R,W),R.onAfterShadow(i,R,T,L,U,Tt,W)}}}else if(Y.visible){let X=b(R,Y,E,S);R.onBeforeShadow(i,R,T,L,U,X,null),i.renderBufferDirect(L,null,U,X,R,null),R.onAfterShadow(i,R,T,L,U,X,null)}}let tt=R.children;for(let U=0,Y=tt.length;U<Y;U++)x(tt[U],T,L,E,S)}function N(R){R.target.removeEventListener("dispose",N);for(let L in l){let E=l[L],S=R.target.uuid;S in E&&(E[S].dispose(),delete E[S])}}}function Vm(i,t){function e(){let B=!1,Mt=new ye,G=null,dt=new ye(0,0,0,0);return{setMask:function(At){G!==At&&!B&&(i.colorMask(At,At,At,At),G=At)},setLocked:function(At){B=At},setClear:function(At,wt,Zt,$t,pe){pe===!0&&(At*=$t,wt*=$t,Zt*=$t),Mt.set(At,wt,Zt,$t),dt.equals(Mt)===!1&&(i.clearColor(At,wt,Zt,$t),dt.copy(Mt))},reset:function(){B=!1,G=null,dt.set(-1,0,0,0)}}}function n(){let B=!1,Mt=!1,G=null,dt=null,At=null;return{setReversed:function(wt){if(Mt!==wt){let Zt=t.get("EXT_clip_control");Mt?Zt.clipControlEXT(Zt.LOWER_LEFT_EXT,Zt.ZERO_TO_ONE_EXT):Zt.clipControlEXT(Zt.LOWER_LEFT_EXT,Zt.NEGATIVE_ONE_TO_ONE_EXT);let $t=At;At=null,this.setClear($t)}Mt=wt},getReversed:function(){return Mt},setTest:function(wt){wt?_t(i.DEPTH_TEST):it(i.DEPTH_TEST)},setMask:function(wt){G!==wt&&!B&&(i.depthMask(wt),G=wt)},setFunc:function(wt){if(Mt&&(wt=Hm[wt]),dt!==wt){switch(wt){case Ba:i.depthFunc(i.NEVER);break;case za:i.depthFunc(i.ALWAYS);break;case ka:i.depthFunc(i.LESS);break;case ji:i.depthFunc(i.LEQUAL);break;case Ha:i.depthFunc(i.EQUAL);break;case Va:i.depthFunc(i.GEQUAL);break;case Ga:i.depthFunc(i.GREATER);break;case Wa:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}dt=wt}},setLocked:function(wt){B=wt},setClear:function(wt){At!==wt&&(Mt&&(wt=1-wt),i.clearDepth(wt),At=wt)},reset:function(){B=!1,G=null,dt=null,At=null,Mt=!1}}}function r(){let B=!1,Mt=null,G=null,dt=null,At=null,wt=null,Zt=null,$t=null,pe=null;return{setTest:function(ie){B||(ie?_t(i.STENCIL_TEST):it(i.STENCIL_TEST))},setMask:function(ie){Mt!==ie&&!B&&(i.stencilMask(ie),Mt=ie)},setFunc:function(ie,Ee,Ae){(G!==ie||dt!==Ee||At!==Ae)&&(i.stencilFunc(ie,Ee,Ae),G=ie,dt=Ee,At=Ae)},setOp:function(ie,Ee,Ae){(wt!==ie||Zt!==Ee||$t!==Ae)&&(i.stencilOp(ie,Ee,Ae),wt=ie,Zt=Ee,$t=Ae)},setLocked:function(ie){B=ie},setClear:function(ie){pe!==ie&&(i.clearStencil(ie),pe=ie)},reset:function(){B=!1,Mt=null,G=null,dt=null,At=null,wt=null,Zt=null,$t=null,pe=null}}}let s=new e,a=new n,o=new r,c=new WeakMap,l=new WeakMap,u={},h={},d=new WeakMap,p=[],g=null,v=!1,m=null,f=null,w=null,b=null,x=null,N=null,R=null,T=new Jt(0,0,0),L=0,E=!1,S=null,C=null,tt=null,U=null,Y=null,X=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),$=!1,ot=0,W=i.getParameter(i.VERSION);W.indexOf("WebGL")!==-1?(ot=parseFloat(/^WebGL (\d)/.exec(W)[1]),$=ot>=1):W.indexOf("OpenGL ES")!==-1&&(ot=parseFloat(/^OpenGL ES (\d)/.exec(W)[1]),$=ot>=2);let mt=null,Tt={},yt=i.getParameter(i.SCISSOR_BOX),kt=i.getParameter(i.VIEWPORT),Ut=new ye().fromArray(yt),rt=new ye().fromArray(kt);function pt(B,Mt,G,dt){let At=new Uint8Array(4),wt=i.createTexture();i.bindTexture(B,wt),i.texParameteri(B,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(B,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Zt=0;Zt<G;Zt++)B===i.TEXTURE_3D||B===i.TEXTURE_2D_ARRAY?i.texImage3D(Mt,0,i.RGBA,1,1,dt,0,i.RGBA,i.UNSIGNED_BYTE,At):i.texImage2D(Mt+Zt,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,At);return wt}let ht={};ht[i.TEXTURE_2D]=pt(i.TEXTURE_2D,i.TEXTURE_2D,1),ht[i.TEXTURE_CUBE_MAP]=pt(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),ht[i.TEXTURE_2D_ARRAY]=pt(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),ht[i.TEXTURE_3D]=pt(i.TEXTURE_3D,i.TEXTURE_3D,1,1),s.setClear(0,0,0,1),a.setClear(1),o.setClear(0),_t(i.DEPTH_TEST),a.setFunc(ji),vt(!1),Nt(bc),_t(i.CULL_FACE),I(jn);function _t(B){u[B]!==!0&&(i.enable(B),u[B]=!0)}function it(B){u[B]!==!1&&(i.disable(B),u[B]=!1)}function Wt(B,Mt){return h[B]!==Mt?(i.bindFramebuffer(B,Mt),h[B]=Mt,B===i.DRAW_FRAMEBUFFER&&(h[i.FRAMEBUFFER]=Mt),B===i.FRAMEBUFFER&&(h[i.DRAW_FRAMEBUFFER]=Mt),!0):!1}function K(B,Mt){let G=p,dt=!1;if(B){G=d.get(Mt),G===void 0&&(G=[],d.set(Mt,G));let At=B.textures;if(G.length!==At.length||G[0]!==i.COLOR_ATTACHMENT0){for(let wt=0,Zt=At.length;wt<Zt;wt++)G[wt]=i.COLOR_ATTACHMENT0+wt;G.length=At.length,dt=!0}}else G[0]!==i.BACK&&(G[0]=i.BACK,dt=!0);dt&&i.drawBuffers(G)}function at(B){return g!==B?(i.useProgram(B),g=B,!0):!1}let j={[mi]:i.FUNC_ADD,[_h]:i.FUNC_SUBTRACT,[vh]:i.FUNC_REVERSE_SUBTRACT};j[xh]=i.MIN,j[yh]=i.MAX;let et={[Mh]:i.ZERO,[Sh]:i.ONE,[bh]:i.SRC_COLOR,[Fa]:i.SRC_ALPHA,[Ch]:i.SRC_ALPHA_SATURATE,[Ah]:i.DST_COLOR,[wh]:i.DST_ALPHA,[Eh]:i.ONE_MINUS_SRC_COLOR,[Oa]:i.ONE_MINUS_SRC_ALPHA,[Rh]:i.ONE_MINUS_DST_COLOR,[Th]:i.ONE_MINUS_DST_ALPHA,[Ih]:i.CONSTANT_COLOR,[Ph]:i.ONE_MINUS_CONSTANT_COLOR,[Lh]:i.CONSTANT_ALPHA,[Uh]:i.ONE_MINUS_CONSTANT_ALPHA};function I(B,Mt,G,dt,At,wt,Zt,$t,pe,ie){if(B===jn){v===!0&&(it(i.BLEND),v=!1);return}if(v===!1&&(_t(i.BLEND),v=!0),B!==gh){if(B!==m||ie!==E){if((f!==mi||x!==mi)&&(i.blendEquation(i.FUNC_ADD),f=mi,x=mi),ie)switch(B){case Zi:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Ec:i.blendFunc(i.ONE,i.ONE);break;case wc:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Tc:i.blendFuncSeparate(i.ZERO,i.SRC_COLOR,i.ZERO,i.SRC_ALPHA);break;default:console.error("THREE.WebGLState: Invalid blending: ",B);break}else switch(B){case Zi:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Ec:i.blendFunc(i.SRC_ALPHA,i.ONE);break;case wc:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Tc:i.blendFunc(i.ZERO,i.SRC_COLOR);break;default:console.error("THREE.WebGLState: Invalid blending: ",B);break}w=null,b=null,N=null,R=null,T.set(0,0,0),L=0,m=B,E=ie}return}At=At||Mt,wt=wt||G,Zt=Zt||dt,(Mt!==f||At!==x)&&(i.blendEquationSeparate(j[Mt],j[At]),f=Mt,x=At),(G!==w||dt!==b||wt!==N||Zt!==R)&&(i.blendFuncSeparate(et[G],et[dt],et[wt],et[Zt]),w=G,b=dt,N=wt,R=Zt),($t.equals(T)===!1||pe!==L)&&(i.blendColor($t.r,$t.g,$t.b,pe),T.copy($t),L=pe),m=B,E=!1}function Pt(B,Mt){B.side===Nn?it(i.CULL_FACE):_t(i.CULL_FACE);let G=B.side===De;Mt&&(G=!G),vt(G),B.blending===Zi&&B.transparent===!1?I(jn):I(B.blending,B.blendEquation,B.blendSrc,B.blendDst,B.blendEquationAlpha,B.blendSrcAlpha,B.blendDstAlpha,B.blendColor,B.blendAlpha,B.premultipliedAlpha),a.setFunc(B.depthFunc),a.setTest(B.depthTest),a.setMask(B.depthWrite),s.setMask(B.colorWrite);let dt=B.stencilWrite;o.setTest(dt),dt&&(o.setMask(B.stencilWriteMask),o.setFunc(B.stencilFunc,B.stencilRef,B.stencilFuncMask),o.setOp(B.stencilFail,B.stencilZFail,B.stencilZPass)),J(B.polygonOffset,B.polygonOffsetFactor,B.polygonOffsetUnits),B.alphaToCoverage===!0?_t(i.SAMPLE_ALPHA_TO_COVERAGE):it(i.SAMPLE_ALPHA_TO_COVERAGE)}function vt(B){S!==B&&(B?i.frontFace(i.CW):i.frontFace(i.CCW),S=B)}function Nt(B){B!==ph?(_t(i.CULL_FACE),B!==C&&(B===bc?i.cullFace(i.BACK):B===mh?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):it(i.CULL_FACE),C=B}function A(B){B!==tt&&($&&i.lineWidth(B),tt=B)}function J(B,Mt,G){B?(_t(i.POLYGON_OFFSET_FILL),(U!==Mt||Y!==G)&&(i.polygonOffset(Mt,G),U=Mt,Y=G)):it(i.POLYGON_OFFSET_FILL)}function q(B){B?_t(i.SCISSOR_TEST):it(i.SCISSOR_TEST)}function y(B){B===void 0&&(B=i.TEXTURE0+X-1),mt!==B&&(i.activeTexture(B),mt=B)}function _(B,Mt,G){G===void 0&&(mt===null?G=i.TEXTURE0+X-1:G=mt);let dt=Tt[G];dt===void 0&&(dt={type:void 0,texture:void 0},Tt[G]=dt),(dt.type!==B||dt.texture!==Mt)&&(mt!==G&&(i.activeTexture(G),mt=G),i.bindTexture(B,Mt||ht[B]),dt.type=B,dt.texture=Mt)}function P(){let B=Tt[mt];B!==void 0&&B.type!==void 0&&(i.bindTexture(B.type,null),B.type=void 0,B.texture=void 0)}function z(){try{i.compressedTexImage2D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function F(){try{i.compressedTexImage3D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function H(){try{i.texSubImage2D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function st(){try{i.texSubImage3D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function ut(){try{i.compressedTexSubImage2D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function gt(){try{i.compressedTexSubImage3D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function bt(){try{i.texStorage2D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function lt(){try{i.texStorage3D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function ft(){try{i.texImage2D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function ct(){try{i.texImage3D.apply(i,arguments)}catch(B){console.error("THREE.WebGLState:",B)}}function It(B){Ut.equals(B)===!1&&(i.scissor(B.x,B.y,B.z,B.w),Ut.copy(B))}function xt(B){rt.equals(B)===!1&&(i.viewport(B.x,B.y,B.z,B.w),rt.copy(B))}function zt(B,Mt){let G=l.get(Mt);G===void 0&&(G=new WeakMap,l.set(Mt,G));let dt=G.get(B);dt===void 0&&(dt=i.getUniformBlockIndex(Mt,B.name),G.set(B,dt))}function Ct(B,Mt){let dt=l.get(Mt).get(B);c.get(Mt)!==dt&&(i.uniformBlockBinding(Mt,dt,B.__bindingPointIndex),c.set(Mt,dt))}function Yt(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),u={},mt=null,Tt={},h={},d=new WeakMap,p=[],g=null,v=!1,m=null,f=null,w=null,b=null,x=null,N=null,R=null,T=new Jt(0,0,0),L=0,E=!1,S=null,C=null,tt=null,U=null,Y=null,Ut.set(0,0,i.canvas.width,i.canvas.height),rt.set(0,0,i.canvas.width,i.canvas.height),s.reset(),a.reset(),o.reset()}return{buffers:{color:s,depth:a,stencil:o},enable:_t,disable:it,bindFramebuffer:Wt,drawBuffers:K,useProgram:at,setBlending:I,setMaterial:Pt,setFlipSided:vt,setCullFace:Nt,setLineWidth:A,setPolygonOffset:J,setScissorTest:q,activeTexture:y,bindTexture:_,unbindTexture:P,compressedTexImage2D:z,compressedTexImage3D:F,texImage2D:ft,texImage3D:ct,updateUBOMapping:zt,uniformBlockBinding:Ct,texStorage2D:bt,texStorage3D:lt,texSubImage2D:H,texSubImage3D:st,compressedTexSubImage2D:ut,compressedTexSubImage3D:gt,scissor:It,viewport:xt,reset:Yt}}function Sl(i,t,e,n){let r=Gm(n);switch(e){case Fl:return i*t;case Bl:return i*t;case zl:return i*t*2;case dc:return i*t/r.components*r.byteLength;case fc:return i*t/r.components*r.byteLength;case kl:return i*t*2/r.components*r.byteLength;case pc:return i*t*2/r.components*r.byteLength;case Ol:return i*t*3/r.components*r.byteLength;case Mn:return i*t*4/r.components*r.byteLength;case mc:return i*t*4/r.components*r.byteLength;case _r:case vr:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case xr:case yr:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case Ja:case $a:return Math.max(i,16)*Math.max(t,8)/4;case Za:case Ka:return Math.max(i,8)*Math.max(t,8)/2;case ja:case Qa:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case to:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case eo:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case no:return Math.floor((i+4)/5)*Math.floor((t+3)/4)*16;case io:return Math.floor((i+4)/5)*Math.floor((t+4)/5)*16;case so:return Math.floor((i+5)/6)*Math.floor((t+4)/5)*16;case ro:return Math.floor((i+5)/6)*Math.floor((t+5)/6)*16;case ao:return Math.floor((i+7)/8)*Math.floor((t+4)/5)*16;case oo:return Math.floor((i+7)/8)*Math.floor((t+5)/6)*16;case co:return Math.floor((i+7)/8)*Math.floor((t+7)/8)*16;case lo:return Math.floor((i+9)/10)*Math.floor((t+4)/5)*16;case ho:return Math.floor((i+9)/10)*Math.floor((t+5)/6)*16;case uo:return Math.floor((i+9)/10)*Math.floor((t+7)/8)*16;case fo:return Math.floor((i+9)/10)*Math.floor((t+9)/10)*16;case po:return Math.floor((i+11)/12)*Math.floor((t+9)/10)*16;case mo:return Math.floor((i+11)/12)*Math.floor((t+11)/12)*16;case Mr:case go:case _o:return Math.ceil(i/4)*Math.ceil(t/4)*16;case Hl:case vo:return Math.ceil(i/4)*Math.ceil(t/4)*8;case xo:case yo:return Math.ceil(i/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function Gm(i){switch(i){case zn:case Ul:return{byteLength:1,components:1};case Us:case Dl:case Hs:return{byteLength:2,components:1};case hc:case uc:return{byteLength:2,components:4};case xi:case lc:case An:return{byteLength:4,components:1};case Nl:return{byteLength:4,components:3}}throw new Error(`Unknown texture type ${i}.`)}function Wm(i,t,e,n,r,s,a){let o=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new Dt,u=new WeakMap,h,d=new WeakMap,p=!1;try{p=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function g(y,_){return p?new OffscreenCanvas(y,_):Er("canvas")}function v(y,_,P){let z=1,F=q(y);if((F.width>P||F.height>P)&&(z=P/Math.max(F.width,F.height)),z<1)if(typeof HTMLImageElement<"u"&&y instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&y instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&y instanceof ImageBitmap||typeof VideoFrame<"u"&&y instanceof VideoFrame){let H=Math.floor(z*F.width),st=Math.floor(z*F.height);h===void 0&&(h=g(H,st));let ut=_?g(H,st):h;return ut.width=H,ut.height=st,ut.getContext("2d").drawImage(y,0,0,H,st),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+F.width+"x"+F.height+") to ("+H+"x"+st+")."),ut}else return"data"in y&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+F.width+"x"+F.height+")."),y;return y}function m(y){return y.generateMipmaps}function f(y){i.generateMipmap(y)}function w(y){return y.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:y.isWebGL3DRenderTarget?i.TEXTURE_3D:y.isWebGLArrayRenderTarget||y.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function b(y,_,P,z,F=!1){if(y!==null){if(i[y]!==void 0)return i[y];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+y+"'")}let H=_;if(_===i.RED&&(P===i.FLOAT&&(H=i.R32F),P===i.HALF_FLOAT&&(H=i.R16F),P===i.UNSIGNED_BYTE&&(H=i.R8)),_===i.RED_INTEGER&&(P===i.UNSIGNED_BYTE&&(H=i.R8UI),P===i.UNSIGNED_SHORT&&(H=i.R16UI),P===i.UNSIGNED_INT&&(H=i.R32UI),P===i.BYTE&&(H=i.R8I),P===i.SHORT&&(H=i.R16I),P===i.INT&&(H=i.R32I)),_===i.RG&&(P===i.FLOAT&&(H=i.RG32F),P===i.HALF_FLOAT&&(H=i.RG16F),P===i.UNSIGNED_BYTE&&(H=i.RG8)),_===i.RG_INTEGER&&(P===i.UNSIGNED_BYTE&&(H=i.RG8UI),P===i.UNSIGNED_SHORT&&(H=i.RG16UI),P===i.UNSIGNED_INT&&(H=i.RG32UI),P===i.BYTE&&(H=i.RG8I),P===i.SHORT&&(H=i.RG16I),P===i.INT&&(H=i.RG32I)),_===i.RGB_INTEGER&&(P===i.UNSIGNED_BYTE&&(H=i.RGB8UI),P===i.UNSIGNED_SHORT&&(H=i.RGB16UI),P===i.UNSIGNED_INT&&(H=i.RGB32UI),P===i.BYTE&&(H=i.RGB8I),P===i.SHORT&&(H=i.RGB16I),P===i.INT&&(H=i.RGB32I)),_===i.RGBA_INTEGER&&(P===i.UNSIGNED_BYTE&&(H=i.RGBA8UI),P===i.UNSIGNED_SHORT&&(H=i.RGBA16UI),P===i.UNSIGNED_INT&&(H=i.RGBA32UI),P===i.BYTE&&(H=i.RGBA8I),P===i.SHORT&&(H=i.RGBA16I),P===i.INT&&(H=i.RGBA32I)),_===i.RGB&&P===i.UNSIGNED_INT_5_9_9_9_REV&&(H=i.RGB9_E5),_===i.RGBA){let st=F?Kr:ce.getTransfer(z);P===i.FLOAT&&(H=i.RGBA32F),P===i.HALF_FLOAT&&(H=i.RGBA16F),P===i.UNSIGNED_BYTE&&(H=st===ge?i.SRGB8_ALPHA8:i.RGBA8),P===i.UNSIGNED_SHORT_4_4_4_4&&(H=i.RGBA4),P===i.UNSIGNED_SHORT_5_5_5_1&&(H=i.RGB5_A1)}return(H===i.R16F||H===i.R32F||H===i.RG16F||H===i.RG32F||H===i.RGBA16F||H===i.RGBA32F)&&t.get("EXT_color_buffer_float"),H}function x(y,_){let P;return y?_===null||_===xi||_===es?P=i.DEPTH24_STENCIL8:_===An?P=i.DEPTH32F_STENCIL8:_===Us&&(P=i.DEPTH24_STENCIL8,console.warn("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):_===null||_===xi||_===es?P=i.DEPTH_COMPONENT24:_===An?P=i.DEPTH_COMPONENT32F:_===Us&&(P=i.DEPTH_COMPONENT16),P}function N(y,_){return m(y)===!0||y.isFramebufferTexture&&y.minFilter!==on&&y.minFilter!==Tn?Math.log2(Math.max(_.width,_.height))+1:y.mipmaps!==void 0&&y.mipmaps.length>0?y.mipmaps.length:y.isCompressedTexture&&Array.isArray(y.image)?_.mipmaps.length:1}function R(y){let _=y.target;_.removeEventListener("dispose",R),L(_),_.isVideoTexture&&u.delete(_)}function T(y){let _=y.target;_.removeEventListener("dispose",T),S(_)}function L(y){let _=n.get(y);if(_.__webglInit===void 0)return;let P=y.source,z=d.get(P);if(z){let F=z[_.__cacheKey];F.usedTimes--,F.usedTimes===0&&E(y),Object.keys(z).length===0&&d.delete(P)}n.remove(y)}function E(y){let _=n.get(y);i.deleteTexture(_.__webglTexture);let P=y.source,z=d.get(P);delete z[_.__cacheKey],a.memory.textures--}function S(y){let _=n.get(y);if(y.depthTexture&&(y.depthTexture.dispose(),n.remove(y.depthTexture)),y.isWebGLCubeRenderTarget)for(let z=0;z<6;z++){if(Array.isArray(_.__webglFramebuffer[z]))for(let F=0;F<_.__webglFramebuffer[z].length;F++)i.deleteFramebuffer(_.__webglFramebuffer[z][F]);else i.deleteFramebuffer(_.__webglFramebuffer[z]);_.__webglDepthbuffer&&i.deleteRenderbuffer(_.__webglDepthbuffer[z])}else{if(Array.isArray(_.__webglFramebuffer))for(let z=0;z<_.__webglFramebuffer.length;z++)i.deleteFramebuffer(_.__webglFramebuffer[z]);else i.deleteFramebuffer(_.__webglFramebuffer);if(_.__webglDepthbuffer&&i.deleteRenderbuffer(_.__webglDepthbuffer),_.__webglMultisampledFramebuffer&&i.deleteFramebuffer(_.__webglMultisampledFramebuffer),_.__webglColorRenderbuffer)for(let z=0;z<_.__webglColorRenderbuffer.length;z++)_.__webglColorRenderbuffer[z]&&i.deleteRenderbuffer(_.__webglColorRenderbuffer[z]);_.__webglDepthRenderbuffer&&i.deleteRenderbuffer(_.__webglDepthRenderbuffer)}let P=y.textures;for(let z=0,F=P.length;z<F;z++){let H=n.get(P[z]);H.__webglTexture&&(i.deleteTexture(H.__webglTexture),a.memory.textures--),n.remove(P[z])}n.remove(y)}let C=0;function tt(){C=0}function U(){let y=C;return y>=r.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+y+" texture units while this GPU supports only "+r.maxTextures),C+=1,y}function Y(y){let _=[];return _.push(y.wrapS),_.push(y.wrapT),_.push(y.wrapR||0),_.push(y.magFilter),_.push(y.minFilter),_.push(y.anisotropy),_.push(y.internalFormat),_.push(y.format),_.push(y.type),_.push(y.generateMipmaps),_.push(y.premultiplyAlpha),_.push(y.flipY),_.push(y.unpackAlignment),_.push(y.colorSpace),_.join()}function X(y,_){let P=n.get(y);if(y.isVideoTexture&&A(y),y.isRenderTargetTexture===!1&&y.version>0&&P.__version!==y.version){let z=y.image;if(z===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(z.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{rt(P,y,_);return}}e.bindTexture(i.TEXTURE_2D,P.__webglTexture,i.TEXTURE0+_)}function $(y,_){let P=n.get(y);if(y.version>0&&P.__version!==y.version){rt(P,y,_);return}e.bindTexture(i.TEXTURE_2D_ARRAY,P.__webglTexture,i.TEXTURE0+_)}function ot(y,_){let P=n.get(y);if(y.version>0&&P.__version!==y.version){rt(P,y,_);return}e.bindTexture(i.TEXTURE_3D,P.__webglTexture,i.TEXTURE0+_)}function W(y,_){let P=n.get(y);if(y.version>0&&P.__version!==y.version){pt(P,y,_);return}e.bindTexture(i.TEXTURE_CUBE_MAP,P.__webglTexture,i.TEXTURE0+_)}let mt={[Ls]:i.REPEAT,[vi]:i.CLAMP_TO_EDGE,[Ya]:i.MIRRORED_REPEAT},Tt={[on]:i.NEAREST,[Vh]:i.NEAREST_MIPMAP_NEAREST,[Xs]:i.NEAREST_MIPMAP_LINEAR,[Tn]:i.LINEAR,[na]:i.LINEAR_MIPMAP_NEAREST,[Fn]:i.LINEAR_MIPMAP_LINEAR},yt={[qh]:i.NEVER,[jh]:i.ALWAYS,[Yh]:i.LESS,[Vl]:i.LEQUAL,[Zh]:i.EQUAL,[$h]:i.GEQUAL,[Jh]:i.GREATER,[Kh]:i.NOTEQUAL};function kt(y,_){if(_.type===An&&t.has("OES_texture_float_linear")===!1&&(_.magFilter===Tn||_.magFilter===na||_.magFilter===Xs||_.magFilter===Fn||_.minFilter===Tn||_.minFilter===na||_.minFilter===Xs||_.minFilter===Fn)&&console.warn("THREE.WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device."),i.texParameteri(y,i.TEXTURE_WRAP_S,mt[_.wrapS]),i.texParameteri(y,i.TEXTURE_WRAP_T,mt[_.wrapT]),(y===i.TEXTURE_3D||y===i.TEXTURE_2D_ARRAY)&&i.texParameteri(y,i.TEXTURE_WRAP_R,mt[_.wrapR]),i.texParameteri(y,i.TEXTURE_MAG_FILTER,Tt[_.magFilter]),i.texParameteri(y,i.TEXTURE_MIN_FILTER,Tt[_.minFilter]),_.compareFunction&&(i.texParameteri(y,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(y,i.TEXTURE_COMPARE_FUNC,yt[_.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(_.magFilter===on||_.minFilter!==Xs&&_.minFilter!==Fn||_.type===An&&t.has("OES_texture_float_linear")===!1)return;if(_.anisotropy>1||n.get(_).__currentAnisotropy){let P=t.get("EXT_texture_filter_anisotropic");i.texParameterf(y,P.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(_.anisotropy,r.getMaxAnisotropy())),n.get(_).__currentAnisotropy=_.anisotropy}}}function Ut(y,_){let P=!1;y.__webglInit===void 0&&(y.__webglInit=!0,_.addEventListener("dispose",R));let z=_.source,F=d.get(z);F===void 0&&(F={},d.set(z,F));let H=Y(_);if(H!==y.__cacheKey){F[H]===void 0&&(F[H]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,P=!0),F[H].usedTimes++;let st=F[y.__cacheKey];st!==void 0&&(F[y.__cacheKey].usedTimes--,st.usedTimes===0&&E(_)),y.__cacheKey=H,y.__webglTexture=F[H].texture}return P}function rt(y,_,P){let z=i.TEXTURE_2D;(_.isDataArrayTexture||_.isCompressedArrayTexture)&&(z=i.TEXTURE_2D_ARRAY),_.isData3DTexture&&(z=i.TEXTURE_3D);let F=Ut(y,_),H=_.source;e.bindTexture(z,y.__webglTexture,i.TEXTURE0+P);let st=n.get(H);if(H.version!==st.__version||F===!0){e.activeTexture(i.TEXTURE0+P);let ut=ce.getPrimaries(ce.workingColorSpace),gt=_.colorSpace===wn?null:ce.getPrimaries(_.colorSpace),bt=_.colorSpace===wn||ut===gt?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,_.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,_.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,_.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,bt);let lt=v(_.image,!1,r.maxTextureSize);lt=J(_,lt);let ft=s.convert(_.format,_.colorSpace),ct=s.convert(_.type),It=b(_.internalFormat,ft,ct,_.colorSpace,_.isVideoTexture);kt(z,_);let xt,zt=_.mipmaps,Ct=_.isVideoTexture!==!0,Yt=st.__version===void 0||F===!0,B=H.dataReady,Mt=N(_,lt);if(_.isDepthTexture)It=x(_.format===ns,_.type),Yt&&(Ct?e.texStorage2D(i.TEXTURE_2D,1,It,lt.width,lt.height):e.texImage2D(i.TEXTURE_2D,0,It,lt.width,lt.height,0,ft,ct,null));else if(_.isDataTexture)if(zt.length>0){Ct&&Yt&&e.texStorage2D(i.TEXTURE_2D,Mt,It,zt[0].width,zt[0].height);for(let G=0,dt=zt.length;G<dt;G++)xt=zt[G],Ct?B&&e.texSubImage2D(i.TEXTURE_2D,G,0,0,xt.width,xt.height,ft,ct,xt.data):e.texImage2D(i.TEXTURE_2D,G,It,xt.width,xt.height,0,ft,ct,xt.data);_.generateMipmaps=!1}else Ct?(Yt&&e.texStorage2D(i.TEXTURE_2D,Mt,It,lt.width,lt.height),B&&e.texSubImage2D(i.TEXTURE_2D,0,0,0,lt.width,lt.height,ft,ct,lt.data)):e.texImage2D(i.TEXTURE_2D,0,It,lt.width,lt.height,0,ft,ct,lt.data);else if(_.isCompressedTexture)if(_.isCompressedArrayTexture){Ct&&Yt&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Mt,It,zt[0].width,zt[0].height,lt.depth);for(let G=0,dt=zt.length;G<dt;G++)if(xt=zt[G],_.format!==Mn)if(ft!==null)if(Ct){if(B)if(_.layerUpdates.size>0){let At=Sl(xt.width,xt.height,_.format,_.type);for(let wt of _.layerUpdates){let Zt=xt.data.subarray(wt*At/xt.data.BYTES_PER_ELEMENT,(wt+1)*At/xt.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,G,0,0,wt,xt.width,xt.height,1,ft,Zt)}_.clearLayerUpdates()}else e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,G,0,0,0,xt.width,xt.height,lt.depth,ft,xt.data)}else e.compressedTexImage3D(i.TEXTURE_2D_ARRAY,G,It,xt.width,xt.height,lt.depth,0,xt.data,0,0);else console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else Ct?B&&e.texSubImage3D(i.TEXTURE_2D_ARRAY,G,0,0,0,xt.width,xt.height,lt.depth,ft,ct,xt.data):e.texImage3D(i.TEXTURE_2D_ARRAY,G,It,xt.width,xt.height,lt.depth,0,ft,ct,xt.data)}else{Ct&&Yt&&e.texStorage2D(i.TEXTURE_2D,Mt,It,zt[0].width,zt[0].height);for(let G=0,dt=zt.length;G<dt;G++)xt=zt[G],_.format!==Mn?ft!==null?Ct?B&&e.compressedTexSubImage2D(i.TEXTURE_2D,G,0,0,xt.width,xt.height,ft,xt.data):e.compressedTexImage2D(i.TEXTURE_2D,G,It,xt.width,xt.height,0,xt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Ct?B&&e.texSubImage2D(i.TEXTURE_2D,G,0,0,xt.width,xt.height,ft,ct,xt.data):e.texImage2D(i.TEXTURE_2D,G,It,xt.width,xt.height,0,ft,ct,xt.data)}else if(_.isDataArrayTexture)if(Ct){if(Yt&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Mt,It,lt.width,lt.height,lt.depth),B)if(_.layerUpdates.size>0){let G=Sl(lt.width,lt.height,_.format,_.type);for(let dt of _.layerUpdates){let At=lt.data.subarray(dt*G/lt.data.BYTES_PER_ELEMENT,(dt+1)*G/lt.data.BYTES_PER_ELEMENT);e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,dt,lt.width,lt.height,1,ft,ct,At)}_.clearLayerUpdates()}else e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,lt.width,lt.height,lt.depth,ft,ct,lt.data)}else e.texImage3D(i.TEXTURE_2D_ARRAY,0,It,lt.width,lt.height,lt.depth,0,ft,ct,lt.data);else if(_.isData3DTexture)Ct?(Yt&&e.texStorage3D(i.TEXTURE_3D,Mt,It,lt.width,lt.height,lt.depth),B&&e.texSubImage3D(i.TEXTURE_3D,0,0,0,0,lt.width,lt.height,lt.depth,ft,ct,lt.data)):e.texImage3D(i.TEXTURE_3D,0,It,lt.width,lt.height,lt.depth,0,ft,ct,lt.data);else if(_.isFramebufferTexture){if(Yt)if(Ct)e.texStorage2D(i.TEXTURE_2D,Mt,It,lt.width,lt.height);else{let G=lt.width,dt=lt.height;for(let At=0;At<Mt;At++)e.texImage2D(i.TEXTURE_2D,At,It,G,dt,0,ft,ct,null),G>>=1,dt>>=1}}else if(zt.length>0){if(Ct&&Yt){let G=q(zt[0]);e.texStorage2D(i.TEXTURE_2D,Mt,It,G.width,G.height)}for(let G=0,dt=zt.length;G<dt;G++)xt=zt[G],Ct?B&&e.texSubImage2D(i.TEXTURE_2D,G,0,0,ft,ct,xt):e.texImage2D(i.TEXTURE_2D,G,It,ft,ct,xt);_.generateMipmaps=!1}else if(Ct){if(Yt){let G=q(lt);e.texStorage2D(i.TEXTURE_2D,Mt,It,G.width,G.height)}B&&e.texSubImage2D(i.TEXTURE_2D,0,0,0,ft,ct,lt)}else e.texImage2D(i.TEXTURE_2D,0,It,ft,ct,lt);m(_)&&f(z),st.__version=H.version,_.onUpdate&&_.onUpdate(_)}y.__version=_.version}function pt(y,_,P){if(_.image.length!==6)return;let z=Ut(y,_),F=_.source;e.bindTexture(i.TEXTURE_CUBE_MAP,y.__webglTexture,i.TEXTURE0+P);let H=n.get(F);if(F.version!==H.__version||z===!0){e.activeTexture(i.TEXTURE0+P);let st=ce.getPrimaries(ce.workingColorSpace),ut=_.colorSpace===wn?null:ce.getPrimaries(_.colorSpace),gt=_.colorSpace===wn||st===ut?i.NONE:i.BROWSER_DEFAULT_WEBGL;i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,_.flipY),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,_.premultiplyAlpha),i.pixelStorei(i.UNPACK_ALIGNMENT,_.unpackAlignment),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,gt);let bt=_.isCompressedTexture||_.image[0].isCompressedTexture,lt=_.image[0]&&_.image[0].isDataTexture,ft=[];for(let dt=0;dt<6;dt++)!bt&&!lt?ft[dt]=v(_.image[dt],!0,r.maxCubemapSize):ft[dt]=lt?_.image[dt].image:_.image[dt],ft[dt]=J(_,ft[dt]);let ct=ft[0],It=s.convert(_.format,_.colorSpace),xt=s.convert(_.type),zt=b(_.internalFormat,It,xt,_.colorSpace),Ct=_.isVideoTexture!==!0,Yt=H.__version===void 0||z===!0,B=F.dataReady,Mt=N(_,ct);kt(i.TEXTURE_CUBE_MAP,_);let G;if(bt){Ct&&Yt&&e.texStorage2D(i.TEXTURE_CUBE_MAP,Mt,zt,ct.width,ct.height);for(let dt=0;dt<6;dt++){G=ft[dt].mipmaps;for(let At=0;At<G.length;At++){let wt=G[At];_.format!==Mn?It!==null?Ct?B&&e.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At,0,0,wt.width,wt.height,It,wt.data):e.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At,zt,wt.width,wt.height,0,wt.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):Ct?B&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At,0,0,wt.width,wt.height,It,xt,wt.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At,zt,wt.width,wt.height,0,It,xt,wt.data)}}}else{if(G=_.mipmaps,Ct&&Yt){G.length>0&&Mt++;let dt=q(ft[0]);e.texStorage2D(i.TEXTURE_CUBE_MAP,Mt,zt,dt.width,dt.height)}for(let dt=0;dt<6;dt++)if(lt){Ct?B&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,0,0,0,ft[dt].width,ft[dt].height,It,xt,ft[dt].data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,0,zt,ft[dt].width,ft[dt].height,0,It,xt,ft[dt].data);for(let At=0;At<G.length;At++){let Zt=G[At].image[dt].image;Ct?B&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At+1,0,0,Zt.width,Zt.height,It,xt,Zt.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At+1,zt,Zt.width,Zt.height,0,It,xt,Zt.data)}}else{Ct?B&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,0,0,0,It,xt,ft[dt]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,0,zt,It,xt,ft[dt]);for(let At=0;At<G.length;At++){let wt=G[At];Ct?B&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At+1,0,0,It,xt,wt.image[dt]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+dt,At+1,zt,It,xt,wt.image[dt])}}}m(_)&&f(i.TEXTURE_CUBE_MAP),H.__version=F.version,_.onUpdate&&_.onUpdate(_)}y.__version=_.version}function ht(y,_,P,z,F,H){let st=s.convert(P.format,P.colorSpace),ut=s.convert(P.type),gt=b(P.internalFormat,st,ut,P.colorSpace),bt=n.get(_),lt=n.get(P);if(lt.__renderTarget=_,!bt.__hasExternalTextures){let ft=Math.max(1,_.width>>H),ct=Math.max(1,_.height>>H);F===i.TEXTURE_3D||F===i.TEXTURE_2D_ARRAY?e.texImage3D(F,H,gt,ft,ct,_.depth,0,st,ut,null):e.texImage2D(F,H,gt,ft,ct,0,st,ut,null)}e.bindFramebuffer(i.FRAMEBUFFER,y),Nt(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,z,F,lt.__webglTexture,0,vt(_)):(F===i.TEXTURE_2D||F>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&F<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,z,F,lt.__webglTexture,H),e.bindFramebuffer(i.FRAMEBUFFER,null)}function _t(y,_,P){if(i.bindRenderbuffer(i.RENDERBUFFER,y),_.depthBuffer){let z=_.depthTexture,F=z&&z.isDepthTexture?z.type:null,H=x(_.stencilBuffer,F),st=_.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ut=vt(_);Nt(_)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,ut,H,_.width,_.height):P?i.renderbufferStorageMultisample(i.RENDERBUFFER,ut,H,_.width,_.height):i.renderbufferStorage(i.RENDERBUFFER,H,_.width,_.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,st,i.RENDERBUFFER,y)}else{let z=_.textures;for(let F=0;F<z.length;F++){let H=z[F],st=s.convert(H.format,H.colorSpace),ut=s.convert(H.type),gt=b(H.internalFormat,st,ut,H.colorSpace),bt=vt(_);P&&Nt(_)===!1?i.renderbufferStorageMultisample(i.RENDERBUFFER,bt,gt,_.width,_.height):Nt(_)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,bt,gt,_.width,_.height):i.renderbufferStorage(i.RENDERBUFFER,gt,_.width,_.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function it(y,_){if(_&&_.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(e.bindFramebuffer(i.FRAMEBUFFER,y),!(_.depthTexture&&_.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");let z=n.get(_.depthTexture);z.__renderTarget=_,(!z.__webglTexture||_.depthTexture.image.width!==_.width||_.depthTexture.image.height!==_.height)&&(_.depthTexture.image.width=_.width,_.depthTexture.image.height=_.height,_.depthTexture.needsUpdate=!0),X(_.depthTexture,0);let F=z.__webglTexture,H=vt(_);if(_.depthTexture.format===Ji)Nt(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,F,0,H):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_ATTACHMENT,i.TEXTURE_2D,F,0);else if(_.depthTexture.format===ns)Nt(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,F,0,H):i.framebufferTexture2D(i.FRAMEBUFFER,i.DEPTH_STENCIL_ATTACHMENT,i.TEXTURE_2D,F,0);else throw new Error("Unknown depthTexture format")}function Wt(y){let _=n.get(y),P=y.isWebGLCubeRenderTarget===!0;if(_.__boundDepthTexture!==y.depthTexture){let z=y.depthTexture;if(_.__depthDisposeCallback&&_.__depthDisposeCallback(),z){let F=()=>{delete _.__boundDepthTexture,delete _.__depthDisposeCallback,z.removeEventListener("dispose",F)};z.addEventListener("dispose",F),_.__depthDisposeCallback=F}_.__boundDepthTexture=z}if(y.depthTexture&&!_.__autoAllocateDepthBuffer){if(P)throw new Error("target.depthTexture not supported in Cube render targets");it(_.__webglFramebuffer,y)}else if(P){_.__webglDepthbuffer=[];for(let z=0;z<6;z++)if(e.bindFramebuffer(i.FRAMEBUFFER,_.__webglFramebuffer[z]),_.__webglDepthbuffer[z]===void 0)_.__webglDepthbuffer[z]=i.createRenderbuffer(),_t(_.__webglDepthbuffer[z],y,!1);else{let F=y.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,H=_.__webglDepthbuffer[z];i.bindRenderbuffer(i.RENDERBUFFER,H),i.framebufferRenderbuffer(i.FRAMEBUFFER,F,i.RENDERBUFFER,H)}}else if(e.bindFramebuffer(i.FRAMEBUFFER,_.__webglFramebuffer),_.__webglDepthbuffer===void 0)_.__webglDepthbuffer=i.createRenderbuffer(),_t(_.__webglDepthbuffer,y,!1);else{let z=y.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,F=_.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,F),i.framebufferRenderbuffer(i.FRAMEBUFFER,z,i.RENDERBUFFER,F)}e.bindFramebuffer(i.FRAMEBUFFER,null)}function K(y,_,P){let z=n.get(y);_!==void 0&&ht(z.__webglFramebuffer,y,y.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),P!==void 0&&Wt(y)}function at(y){let _=y.texture,P=n.get(y),z=n.get(_);y.addEventListener("dispose",T);let F=y.textures,H=y.isWebGLCubeRenderTarget===!0,st=F.length>1;if(st||(z.__webglTexture===void 0&&(z.__webglTexture=i.createTexture()),z.__version=_.version,a.memory.textures++),H){P.__webglFramebuffer=[];for(let ut=0;ut<6;ut++)if(_.mipmaps&&_.mipmaps.length>0){P.__webglFramebuffer[ut]=[];for(let gt=0;gt<_.mipmaps.length;gt++)P.__webglFramebuffer[ut][gt]=i.createFramebuffer()}else P.__webglFramebuffer[ut]=i.createFramebuffer()}else{if(_.mipmaps&&_.mipmaps.length>0){P.__webglFramebuffer=[];for(let ut=0;ut<_.mipmaps.length;ut++)P.__webglFramebuffer[ut]=i.createFramebuffer()}else P.__webglFramebuffer=i.createFramebuffer();if(st)for(let ut=0,gt=F.length;ut<gt;ut++){let bt=n.get(F[ut]);bt.__webglTexture===void 0&&(bt.__webglTexture=i.createTexture(),a.memory.textures++)}if(y.samples>0&&Nt(y)===!1){P.__webglMultisampledFramebuffer=i.createFramebuffer(),P.__webglColorRenderbuffer=[],e.bindFramebuffer(i.FRAMEBUFFER,P.__webglMultisampledFramebuffer);for(let ut=0;ut<F.length;ut++){let gt=F[ut];P.__webglColorRenderbuffer[ut]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,P.__webglColorRenderbuffer[ut]);let bt=s.convert(gt.format,gt.colorSpace),lt=s.convert(gt.type),ft=b(gt.internalFormat,bt,lt,gt.colorSpace,y.isXRRenderTarget===!0),ct=vt(y);i.renderbufferStorageMultisample(i.RENDERBUFFER,ct,ft,y.width,y.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ut,i.RENDERBUFFER,P.__webglColorRenderbuffer[ut])}i.bindRenderbuffer(i.RENDERBUFFER,null),y.depthBuffer&&(P.__webglDepthRenderbuffer=i.createRenderbuffer(),_t(P.__webglDepthRenderbuffer,y,!0)),e.bindFramebuffer(i.FRAMEBUFFER,null)}}if(H){e.bindTexture(i.TEXTURE_CUBE_MAP,z.__webglTexture),kt(i.TEXTURE_CUBE_MAP,_);for(let ut=0;ut<6;ut++)if(_.mipmaps&&_.mipmaps.length>0)for(let gt=0;gt<_.mipmaps.length;gt++)ht(P.__webglFramebuffer[ut][gt],y,_,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+ut,gt);else ht(P.__webglFramebuffer[ut],y,_,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+ut,0);m(_)&&f(i.TEXTURE_CUBE_MAP),e.unbindTexture()}else if(st){for(let ut=0,gt=F.length;ut<gt;ut++){let bt=F[ut],lt=n.get(bt);e.bindTexture(i.TEXTURE_2D,lt.__webglTexture),kt(i.TEXTURE_2D,bt),ht(P.__webglFramebuffer,y,bt,i.COLOR_ATTACHMENT0+ut,i.TEXTURE_2D,0),m(bt)&&f(i.TEXTURE_2D)}e.unbindTexture()}else{let ut=i.TEXTURE_2D;if((y.isWebGL3DRenderTarget||y.isWebGLArrayRenderTarget)&&(ut=y.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),e.bindTexture(ut,z.__webglTexture),kt(ut,_),_.mipmaps&&_.mipmaps.length>0)for(let gt=0;gt<_.mipmaps.length;gt++)ht(P.__webglFramebuffer[gt],y,_,i.COLOR_ATTACHMENT0,ut,gt);else ht(P.__webglFramebuffer,y,_,i.COLOR_ATTACHMENT0,ut,0);m(_)&&f(ut),e.unbindTexture()}y.depthBuffer&&Wt(y)}function j(y){let _=y.textures;for(let P=0,z=_.length;P<z;P++){let F=_[P];if(m(F)){let H=w(y),st=n.get(F).__webglTexture;e.bindTexture(H,st),f(H),e.unbindTexture()}}}let et=[],I=[];function Pt(y){if(y.samples>0){if(Nt(y)===!1){let _=y.textures,P=y.width,z=y.height,F=i.COLOR_BUFFER_BIT,H=y.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,st=n.get(y),ut=_.length>1;if(ut)for(let gt=0;gt<_.length;gt++)e.bindFramebuffer(i.FRAMEBUFFER,st.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+gt,i.RENDERBUFFER,null),e.bindFramebuffer(i.FRAMEBUFFER,st.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+gt,i.TEXTURE_2D,null,0);e.bindFramebuffer(i.READ_FRAMEBUFFER,st.__webglMultisampledFramebuffer),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,st.__webglFramebuffer);for(let gt=0;gt<_.length;gt++){if(y.resolveDepthBuffer&&(y.depthBuffer&&(F|=i.DEPTH_BUFFER_BIT),y.stencilBuffer&&y.resolveStencilBuffer&&(F|=i.STENCIL_BUFFER_BIT)),ut){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,st.__webglColorRenderbuffer[gt]);let bt=n.get(_[gt]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,bt,0)}i.blitFramebuffer(0,0,P,z,0,0,P,z,F,i.NEAREST),c===!0&&(et.length=0,I.length=0,et.push(i.COLOR_ATTACHMENT0+gt),y.depthBuffer&&y.resolveDepthBuffer===!1&&(et.push(H),I.push(H),i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,I)),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,et))}if(e.bindFramebuffer(i.READ_FRAMEBUFFER,null),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),ut)for(let gt=0;gt<_.length;gt++){e.bindFramebuffer(i.FRAMEBUFFER,st.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+gt,i.RENDERBUFFER,st.__webglColorRenderbuffer[gt]);let bt=n.get(_[gt]).__webglTexture;e.bindFramebuffer(i.FRAMEBUFFER,st.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+gt,i.TEXTURE_2D,bt,0)}e.bindFramebuffer(i.DRAW_FRAMEBUFFER,st.__webglMultisampledFramebuffer)}else if(y.depthBuffer&&y.resolveDepthBuffer===!1&&c){let _=y.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[_])}}}function vt(y){return Math.min(r.maxSamples,y.samples)}function Nt(y){let _=n.get(y);return y.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&_.__useRenderToTexture!==!1}function A(y){let _=a.render.frame;u.get(y)!==_&&(u.set(y,_),y.update())}function J(y,_){let P=y.colorSpace,z=y.format,F=y.type;return y.isCompressedTexture===!0||y.isVideoTexture===!0||P!==hs&&P!==wn&&(ce.getTransfer(P)===ge?(z!==Mn||F!==zn)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",P)),_}function q(y){return typeof HTMLImageElement<"u"&&y instanceof HTMLImageElement?(l.width=y.naturalWidth||y.width,l.height=y.naturalHeight||y.height):typeof VideoFrame<"u"&&y instanceof VideoFrame?(l.width=y.displayWidth,l.height=y.displayHeight):(l.width=y.width,l.height=y.height),l}this.allocateTextureUnit=U,this.resetTextureUnits=tt,this.setTexture2D=X,this.setTexture2DArray=$,this.setTexture3D=ot,this.setTextureCube=W,this.rebindTextures=K,this.setupRenderTarget=at,this.updateRenderTargetMipmap=j,this.updateMultisampleRenderTarget=Pt,this.setupDepthRenderbuffer=Wt,this.setupFrameBufferTexture=ht,this.useMultisampledRTT=Nt}function Xm(i,t){function e(n,r=wn){let s,a=ce.getTransfer(r);if(n===zn)return i.UNSIGNED_BYTE;if(n===hc)return i.UNSIGNED_SHORT_4_4_4_4;if(n===uc)return i.UNSIGNED_SHORT_5_5_5_1;if(n===Nl)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===Ul)return i.BYTE;if(n===Dl)return i.SHORT;if(n===Us)return i.UNSIGNED_SHORT;if(n===lc)return i.INT;if(n===xi)return i.UNSIGNED_INT;if(n===An)return i.FLOAT;if(n===Hs)return i.HALF_FLOAT;if(n===Fl)return i.ALPHA;if(n===Ol)return i.RGB;if(n===Mn)return i.RGBA;if(n===Bl)return i.LUMINANCE;if(n===zl)return i.LUMINANCE_ALPHA;if(n===Ji)return i.DEPTH_COMPONENT;if(n===ns)return i.DEPTH_STENCIL;if(n===dc)return i.RED;if(n===fc)return i.RED_INTEGER;if(n===kl)return i.RG;if(n===pc)return i.RG_INTEGER;if(n===mc)return i.RGBA_INTEGER;if(n===_r||n===vr||n===xr||n===yr)if(a===ge)if(s=t.get("WEBGL_compressed_texture_s3tc_srgb"),s!==null){if(n===_r)return s.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===vr)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===xr)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===yr)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(s=t.get("WEBGL_compressed_texture_s3tc"),s!==null){if(n===_r)return s.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===vr)return s.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===xr)return s.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===yr)return s.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Za||n===Ja||n===Ka||n===$a)if(s=t.get("WEBGL_compressed_texture_pvrtc"),s!==null){if(n===Za)return s.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===Ja)return s.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Ka)return s.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===$a)return s.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===ja||n===Qa||n===to)if(s=t.get("WEBGL_compressed_texture_etc"),s!==null){if(n===ja||n===Qa)return a===ge?s.COMPRESSED_SRGB8_ETC2:s.COMPRESSED_RGB8_ETC2;if(n===to)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:s.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(n===eo||n===no||n===io||n===so||n===ro||n===ao||n===oo||n===co||n===lo||n===ho||n===uo||n===fo||n===po||n===mo)if(s=t.get("WEBGL_compressed_texture_astc"),s!==null){if(n===eo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:s.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===no)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:s.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===io)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:s.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===so)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:s.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===ro)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:s.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===ao)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:s.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===oo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:s.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===co)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:s.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===lo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:s.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===ho)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:s.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===uo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:s.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===fo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:s.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===po)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:s.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===mo)return a===ge?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:s.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Mr||n===go||n===_o)if(s=t.get("EXT_texture_compression_bptc"),s!==null){if(n===Mr)return a===ge?s.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:s.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===go)return s.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===_o)return s.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Hl||n===vo||n===xo||n===yo)if(s=t.get("EXT_texture_compression_rgtc"),s!==null){if(n===Mr)return s.COMPRESSED_RED_RGTC1_EXT;if(n===vo)return s.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===xo)return s.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===yo)return s.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===es?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:e}}function Km(i,t){function e(m,f){m.matrixAutoUpdate===!0&&m.updateMatrix(),f.value.copy(m.matrix)}function n(m,f){f.color.getRGB(m.fogColor.value,ql(i)),f.isFog?(m.fogNear.value=f.near,m.fogFar.value=f.far):f.isFogExp2&&(m.fogDensity.value=f.density)}function r(m,f,w,b,x){f.isMeshBasicMaterial||f.isMeshLambertMaterial?s(m,f):f.isMeshToonMaterial?(s(m,f),h(m,f)):f.isMeshPhongMaterial?(s(m,f),u(m,f)):f.isMeshStandardMaterial?(s(m,f),d(m,f),f.isMeshPhysicalMaterial&&p(m,f,x)):f.isMeshMatcapMaterial?(s(m,f),g(m,f)):f.isMeshDepthMaterial?s(m,f):f.isMeshDistanceMaterial?(s(m,f),v(m,f)):f.isMeshNormalMaterial?s(m,f):f.isLineBasicMaterial?(a(m,f),f.isLineDashedMaterial&&o(m,f)):f.isPointsMaterial?c(m,f,w,b):f.isSpriteMaterial?l(m,f):f.isShadowMaterial?(m.color.value.copy(f.color),m.opacity.value=f.opacity):f.isShaderMaterial&&(f.uniformsNeedUpdate=!1)}function s(m,f){m.opacity.value=f.opacity,f.color&&m.diffuse.value.copy(f.color),f.emissive&&m.emissive.value.copy(f.emissive).multiplyScalar(f.emissiveIntensity),f.map&&(m.map.value=f.map,e(f.map,m.mapTransform)),f.alphaMap&&(m.alphaMap.value=f.alphaMap,e(f.alphaMap,m.alphaMapTransform)),f.bumpMap&&(m.bumpMap.value=f.bumpMap,e(f.bumpMap,m.bumpMapTransform),m.bumpScale.value=f.bumpScale,f.side===De&&(m.bumpScale.value*=-1)),f.normalMap&&(m.normalMap.value=f.normalMap,e(f.normalMap,m.normalMapTransform),m.normalScale.value.copy(f.normalScale),f.side===De&&m.normalScale.value.negate()),f.displacementMap&&(m.displacementMap.value=f.displacementMap,e(f.displacementMap,m.displacementMapTransform),m.displacementScale.value=f.displacementScale,m.displacementBias.value=f.displacementBias),f.emissiveMap&&(m.emissiveMap.value=f.emissiveMap,e(f.emissiveMap,m.emissiveMapTransform)),f.specularMap&&(m.specularMap.value=f.specularMap,e(f.specularMap,m.specularMapTransform)),f.alphaTest>0&&(m.alphaTest.value=f.alphaTest);let w=t.get(f),b=w.envMap,x=w.envMapRotation;b&&(m.envMap.value=b,fi.copy(x),fi.x*=-1,fi.y*=-1,fi.z*=-1,b.isCubeTexture&&b.isRenderTargetTexture===!1&&(fi.y*=-1,fi.z*=-1),m.envMapRotation.value.setFromMatrix4(Jm.makeRotationFromEuler(fi)),m.flipEnvMap.value=b.isCubeTexture&&b.isRenderTargetTexture===!1?-1:1,m.reflectivity.value=f.reflectivity,m.ior.value=f.ior,m.refractionRatio.value=f.refractionRatio),f.lightMap&&(m.lightMap.value=f.lightMap,m.lightMapIntensity.value=f.lightMapIntensity,e(f.lightMap,m.lightMapTransform)),f.aoMap&&(m.aoMap.value=f.aoMap,m.aoMapIntensity.value=f.aoMapIntensity,e(f.aoMap,m.aoMapTransform))}function a(m,f){m.diffuse.value.copy(f.color),m.opacity.value=f.opacity,f.map&&(m.map.value=f.map,e(f.map,m.mapTransform))}function o(m,f){m.dashSize.value=f.dashSize,m.totalSize.value=f.dashSize+f.gapSize,m.scale.value=f.scale}function c(m,f,w,b){m.diffuse.value.copy(f.color),m.opacity.value=f.opacity,m.size.value=f.size*w,m.scale.value=b*.5,f.map&&(m.map.value=f.map,e(f.map,m.uvTransform)),f.alphaMap&&(m.alphaMap.value=f.alphaMap,e(f.alphaMap,m.alphaMapTransform)),f.alphaTest>0&&(m.alphaTest.value=f.alphaTest)}function l(m,f){m.diffuse.value.copy(f.color),m.opacity.value=f.opacity,m.rotation.value=f.rotation,f.map&&(m.map.value=f.map,e(f.map,m.mapTransform)),f.alphaMap&&(m.alphaMap.value=f.alphaMap,e(f.alphaMap,m.alphaMapTransform)),f.alphaTest>0&&(m.alphaTest.value=f.alphaTest)}function u(m,f){m.specular.value.copy(f.specular),m.shininess.value=Math.max(f.shininess,1e-4)}function h(m,f){f.gradientMap&&(m.gradientMap.value=f.gradientMap)}function d(m,f){m.metalness.value=f.metalness,f.metalnessMap&&(m.metalnessMap.value=f.metalnessMap,e(f.metalnessMap,m.metalnessMapTransform)),m.roughness.value=f.roughness,f.roughnessMap&&(m.roughnessMap.value=f.roughnessMap,e(f.roughnessMap,m.roughnessMapTransform)),f.envMap&&(m.envMapIntensity.value=f.envMapIntensity)}function p(m,f,w){m.ior.value=f.ior,f.sheen>0&&(m.sheenColor.value.copy(f.sheenColor).multiplyScalar(f.sheen),m.sheenRoughness.value=f.sheenRoughness,f.sheenColorMap&&(m.sheenColorMap.value=f.sheenColorMap,e(f.sheenColorMap,m.sheenColorMapTransform)),f.sheenRoughnessMap&&(m.sheenRoughnessMap.value=f.sheenRoughnessMap,e(f.sheenRoughnessMap,m.sheenRoughnessMapTransform))),f.clearcoat>0&&(m.clearcoat.value=f.clearcoat,m.clearcoatRoughness.value=f.clearcoatRoughness,f.clearcoatMap&&(m.clearcoatMap.value=f.clearcoatMap,e(f.clearcoatMap,m.clearcoatMapTransform)),f.clearcoatRoughnessMap&&(m.clearcoatRoughnessMap.value=f.clearcoatRoughnessMap,e(f.clearcoatRoughnessMap,m.clearcoatRoughnessMapTransform)),f.clearcoatNormalMap&&(m.clearcoatNormalMap.value=f.clearcoatNormalMap,e(f.clearcoatNormalMap,m.clearcoatNormalMapTransform),m.clearcoatNormalScale.value.copy(f.clearcoatNormalScale),f.side===De&&m.clearcoatNormalScale.value.negate())),f.dispersion>0&&(m.dispersion.value=f.dispersion),f.iridescence>0&&(m.iridescence.value=f.iridescence,m.iridescenceIOR.value=f.iridescenceIOR,m.iridescenceThicknessMinimum.value=f.iridescenceThicknessRange[0],m.iridescenceThicknessMaximum.value=f.iridescenceThicknessRange[1],f.iridescenceMap&&(m.iridescenceMap.value=f.iridescenceMap,e(f.iridescenceMap,m.iridescenceMapTransform)),f.iridescenceThicknessMap&&(m.iridescenceThicknessMap.value=f.iridescenceThicknessMap,e(f.iridescenceThicknessMap,m.iridescenceThicknessMapTransform))),f.transmission>0&&(m.transmission.value=f.transmission,m.transmissionSamplerMap.value=w.texture,m.transmissionSamplerSize.value.set(w.width,w.height),f.transmissionMap&&(m.transmissionMap.value=f.transmissionMap,e(f.transmissionMap,m.transmissionMapTransform)),m.thickness.value=f.thickness,f.thicknessMap&&(m.thicknessMap.value=f.thicknessMap,e(f.thicknessMap,m.thicknessMapTransform)),m.attenuationDistance.value=f.attenuationDistance,m.attenuationColor.value.copy(f.attenuationColor)),f.anisotropy>0&&(m.anisotropyVector.value.set(f.anisotropy*Math.cos(f.anisotropyRotation),f.anisotropy*Math.sin(f.anisotropyRotation)),f.anisotropyMap&&(m.anisotropyMap.value=f.anisotropyMap,e(f.anisotropyMap,m.anisotropyMapTransform))),m.specularIntensity.value=f.specularIntensity,m.specularColor.value.copy(f.specularColor),f.specularColorMap&&(m.specularColorMap.value=f.specularColorMap,e(f.specularColorMap,m.specularColorMapTransform)),f.specularIntensityMap&&(m.specularIntensityMap.value=f.specularIntensityMap,e(f.specularIntensityMap,m.specularIntensityMapTransform))}function g(m,f){f.matcap&&(m.matcap.value=f.matcap)}function v(m,f){let w=t.get(f).light;m.referencePosition.value.setFromMatrixPosition(w.matrixWorld),m.nearDistance.value=w.shadow.camera.near,m.farDistance.value=w.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:r}}function $m(i,t,e,n){let r={},s={},a=[],o=i.getParameter(i.MAX_UNIFORM_BUFFER_BINDINGS);function c(w,b){let x=b.program;n.uniformBlockBinding(w,x)}function l(w,b){let x=r[w.id];x===void 0&&(g(w),x=u(w),r[w.id]=x,w.addEventListener("dispose",m));let N=b.program;n.updateUBOMapping(w,N);let R=t.render.frame;s[w.id]!==R&&(d(w),s[w.id]=R)}function u(w){let b=h();w.__bindingPointIndex=b;let x=i.createBuffer(),N=w.__size,R=w.usage;return i.bindBuffer(i.UNIFORM_BUFFER,x),i.bufferData(i.UNIFORM_BUFFER,N,R),i.bindBuffer(i.UNIFORM_BUFFER,null),i.bindBufferBase(i.UNIFORM_BUFFER,b,x),x}function h(){for(let w=0;w<o;w++)if(a.indexOf(w)===-1)return a.push(w),w;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function d(w){let b=r[w.id],x=w.uniforms,N=w.__cache;i.bindBuffer(i.UNIFORM_BUFFER,b);for(let R=0,T=x.length;R<T;R++){let L=Array.isArray(x[R])?x[R]:[x[R]];for(let E=0,S=L.length;E<S;E++){let C=L[E];if(p(C,R,E,N)===!0){let tt=C.__offset,U=Array.isArray(C.value)?C.value:[C.value],Y=0;for(let X=0;X<U.length;X++){let $=U[X],ot=v($);typeof $=="number"||typeof $=="boolean"?(C.__data[0]=$,i.bufferSubData(i.UNIFORM_BUFFER,tt+Y,C.__data)):$.isMatrix3?(C.__data[0]=$.elements[0],C.__data[1]=$.elements[1],C.__data[2]=$.elements[2],C.__data[3]=0,C.__data[4]=$.elements[3],C.__data[5]=$.elements[4],C.__data[6]=$.elements[5],C.__data[7]=0,C.__data[8]=$.elements[6],C.__data[9]=$.elements[7],C.__data[10]=$.elements[8],C.__data[11]=0):($.toArray(C.__data,Y),Y+=ot.storage/Float32Array.BYTES_PER_ELEMENT)}i.bufferSubData(i.UNIFORM_BUFFER,tt,C.__data)}}}i.bindBuffer(i.UNIFORM_BUFFER,null)}function p(w,b,x,N){let R=w.value,T=b+"_"+x;if(N[T]===void 0)return typeof R=="number"||typeof R=="boolean"?N[T]=R:N[T]=R.clone(),!0;{let L=N[T];if(typeof R=="number"||typeof R=="boolean"){if(L!==R)return N[T]=R,!0}else if(L.equals(R)===!1)return L.copy(R),!0}return!1}function g(w){let b=w.uniforms,x=0,N=16;for(let T=0,L=b.length;T<L;T++){let E=Array.isArray(b[T])?b[T]:[b[T]];for(let S=0,C=E.length;S<C;S++){let tt=E[S],U=Array.isArray(tt.value)?tt.value:[tt.value];for(let Y=0,X=U.length;Y<X;Y++){let $=U[Y],ot=v($),W=x%N,mt=W%ot.boundary,Tt=W+mt;x+=mt,Tt!==0&&N-Tt<ot.storage&&(x+=N-Tt),tt.__data=new Float32Array(ot.storage/Float32Array.BYTES_PER_ELEMENT),tt.__offset=x,x+=ot.storage}}}let R=x%N;return R>0&&(x+=N-R),w.__size=x,w.__cache={},this}function v(w){let b={boundary:0,storage:0};return typeof w=="number"||typeof w=="boolean"?(b.boundary=4,b.storage=4):w.isVector2?(b.boundary=8,b.storage=8):w.isVector3||w.isColor?(b.boundary=16,b.storage=12):w.isVector4?(b.boundary=16,b.storage=16):w.isMatrix3?(b.boundary=48,b.storage=48):w.isMatrix4?(b.boundary=64,b.storage=64):w.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",w),b}function m(w){let b=w.target;b.removeEventListener("dispose",m);let x=a.indexOf(b.__bindingPointIndex);a.splice(x,1),i.deleteBuffer(r[b.id]),delete r[b.id],delete s[b.id]}function f(){for(let w in r)i.deleteBuffer(r[w]);a=[],r={},s={}}return{bind:c,update:l,dispose:f}}function vc(){let i=0,t=0,e=0,n=0;function r(s,a,o,c){i=s,t=o,e=-3*s+3*a-2*o-c,n=2*s-2*a+o+c}return{initCatmullRom:function(s,a,o,c,l){r(a,o,l*(o-s),l*(c-a))},initNonuniformCatmullRom:function(s,a,o,c,l,u,h){let d=(a-s)/l-(o-s)/(l+u)+(o-a)/u,p=(o-a)/u-(c-a)/(u+h)+(c-o)/h;d*=u,p*=u,r(a,o,d,p)},calc:function(s){let a=s*s,o=a*s;return i+t*s+e*a+n*o}}}function wl(i,t,e,n,r){let s=(n-t)*.5,a=(r-e)*.5,o=i*i,c=i*o;return(2*e-2*n+s+a)*c+(-3*e+3*n-2*s-a)*o+s*i+e}function Qm(i,t){let e=1-i;return e*e*t}function t0(i,t){return 2*(1-i)*i*t}function e0(i,t){return i*i*t}function Cs(i,t,e,n){return Qm(i,t)+t0(i,e)+e0(i,n)}function n0(i,t){let e=1-i;return e*e*e*t}function i0(i,t){let e=1-i;return 3*e*e*i*t}function s0(i,t){return 3*(1-i)*i*i*t}function r0(i,t){return i*i*i*t}function Is(i,t,e,n,r){return n0(i,t)+i0(i,e)+s0(i,n)+r0(i,r)}function jl(i,t,e,n,r){let s,a;if(r===S0(i,t,e,n)>0)for(s=t;s<e;s+=n)a=Tl(s,i[s],i[s+1],a);else for(s=e-n;s>=t;s-=n)a=Tl(s,i[s],i[s+1],a);return a&&jr(a,a.next)&&(zs(a),a=a.next),a}function bi(i,t){if(!i)return i;t||(t=i);let e=i,n;do if(n=!1,!e.steiner&&(jr(e,e.next)||Se(e.prev,e,e.next)===0)){if(zs(e),e=t=e.prev,e===e.next)break;n=!0}else e=e.next;while(n||e!==t);return t}function Os(i,t,e,n,r,s,a){if(!i)return;!a&&s&&g0(i,n,r,s);let o=i,c,l;for(;i.prev!==i.next;){if(c=i.prev,l=i.next,s?c0(i,n,r,s):o0(i)){t.push(c.i/e|0),t.push(i.i/e|0),t.push(l.i/e|0),zs(i),i=l.next,o=l.next;continue}if(i=l,i===o){a?a===1?(i=l0(bi(i),t,e),Os(i,t,e,n,r,s,2)):a===2&&h0(i,t,e,n,r,s):Os(bi(i),t,e,n,r,s,1);break}}}function o0(i){let t=i.prev,e=i,n=i.next;if(Se(t,e,n)>=0)return!1;let r=t.x,s=e.x,a=n.x,o=t.y,c=e.y,l=n.y,u=r<s?r<a?r:a:s<a?s:a,h=o<c?o<l?o:l:c<l?c:l,d=r>s?r>a?r:a:s>a?s:a,p=o>c?o>l?o:l:c>l?c:l,g=n.next;for(;g!==t;){if(g.x>=u&&g.x<=d&&g.y>=h&&g.y<=p&&Yi(r,o,s,c,a,l,g.x,g.y)&&Se(g.prev,g,g.next)>=0)return!1;g=g.next}return!0}function c0(i,t,e,n){let r=i.prev,s=i,a=i.next;if(Se(r,s,a)>=0)return!1;let o=r.x,c=s.x,l=a.x,u=r.y,h=s.y,d=a.y,p=o<c?o<l?o:l:c<l?c:l,g=u<h?u<d?u:d:h<d?h:d,v=o>c?o>l?o:l:c>l?c:l,m=u>h?u>d?u:d:h>d?h:d,f=qo(p,g,t,e,n),w=qo(v,m,t,e,n),b=i.prevZ,x=i.nextZ;for(;b&&b.z>=f&&x&&x.z<=w;){if(b.x>=p&&b.x<=v&&b.y>=g&&b.y<=m&&b!==r&&b!==a&&Yi(o,u,c,h,l,d,b.x,b.y)&&Se(b.prev,b,b.next)>=0||(b=b.prevZ,x.x>=p&&x.x<=v&&x.y>=g&&x.y<=m&&x!==r&&x!==a&&Yi(o,u,c,h,l,d,x.x,x.y)&&Se(x.prev,x,x.next)>=0))return!1;x=x.nextZ}for(;b&&b.z>=f;){if(b.x>=p&&b.x<=v&&b.y>=g&&b.y<=m&&b!==r&&b!==a&&Yi(o,u,c,h,l,d,b.x,b.y)&&Se(b.prev,b,b.next)>=0)return!1;b=b.prevZ}for(;x&&x.z<=w;){if(x.x>=p&&x.x<=v&&x.y>=g&&x.y<=m&&x!==r&&x!==a&&Yi(o,u,c,h,l,d,x.x,x.y)&&Se(x.prev,x,x.next)>=0)return!1;x=x.nextZ}return!0}function l0(i,t,e){let n=i;do{let r=n.prev,s=n.next.next;!jr(r,s)&&Ql(r,n,n.next,s)&&Bs(r,s)&&Bs(s,r)&&(t.push(r.i/e|0),t.push(n.i/e|0),t.push(s.i/e|0),zs(n),zs(n.next),n=i=s),n=n.next}while(n!==i);return bi(n)}function h0(i,t,e,n,r,s){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&x0(a,o)){let c=th(a,o);a=bi(a,a.next),c=bi(c,c.next),Os(a,t,e,n,r,s,0),Os(c,t,e,n,r,s,0);return}o=o.next}a=a.next}while(a!==i)}function u0(i,t,e,n){let r=[],s,a,o,c,l;for(s=0,a=t.length;s<a;s++)o=t[s]*n,c=s<a-1?t[s+1]*n:i.length,l=jl(i,o,c,n,!1),l===l.next&&(l.steiner=!0),r.push(v0(l));for(r.sort(d0),s=0;s<r.length;s++)e=f0(r[s],e);return e}function d0(i,t){return i.x-t.x}function f0(i,t){let e=p0(i,t);if(!e)return t;let n=th(e,i);return bi(n,n.next),bi(e,e.next)}function p0(i,t){let e=t,n=-1/0,r,s=i.x,a=i.y;do{if(a<=e.y&&a>=e.next.y&&e.next.y!==e.y){let d=e.x+(a-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(d<=s&&d>n&&(n=d,r=e.x<e.next.x?e:e.next,d===s))return r}e=e.next}while(e!==t);if(!r)return null;let o=r,c=r.x,l=r.y,u=1/0,h;e=r;do s>=e.x&&e.x>=c&&s!==e.x&&Yi(a<l?s:n,a,c,l,a<l?n:s,a,e.x,e.y)&&(h=Math.abs(a-e.y)/(s-e.x),Bs(e,i)&&(h<u||h===u&&(e.x>r.x||e.x===r.x&&m0(r,e)))&&(r=e,u=h)),e=e.next;while(e!==o);return r}function m0(i,t){return Se(i.prev,i,t.prev)<0&&Se(t.next,i,i.next)<0}function g0(i,t,e,n){let r=i;do r.z===0&&(r.z=qo(r.x,r.y,t,e,n)),r.prevZ=r.prev,r.nextZ=r.next,r=r.next;while(r!==i);r.prevZ.nextZ=null,r.prevZ=null,_0(r)}function _0(i){let t,e,n,r,s,a,o,c,l=1;do{for(e=i,i=null,s=null,a=0;e;){for(a++,n=e,o=0,t=0;t<l&&(o++,n=n.nextZ,!!n);t++);for(c=l;o>0||c>0&&n;)o!==0&&(c===0||!n||e.z<=n.z)?(r=e,e=e.nextZ,o--):(r=n,n=n.nextZ,c--),s?s.nextZ=r:i=r,r.prevZ=s,s=r;e=n}s.nextZ=null,l*=2}while(a>1);return i}function qo(i,t,e,n,r){return i=(i-e)*r|0,t=(t-n)*r|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,i|t<<1}function v0(i){let t=i,e=i;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==i);return e}function Yi(i,t,e,n,r,s,a,o){return(r-a)*(t-o)>=(i-a)*(s-o)&&(i-a)*(n-o)>=(e-a)*(t-o)&&(e-a)*(s-o)>=(r-a)*(n-o)}function x0(i,t){return i.next.i!==t.i&&i.prev.i!==t.i&&!y0(i,t)&&(Bs(i,t)&&Bs(t,i)&&M0(i,t)&&(Se(i.prev,i,t.prev)||Se(i,t.prev,t))||jr(i,t)&&Se(i.prev,i,i.next)>0&&Se(t.prev,t,t.next)>0)}function Se(i,t,e){return(t.y-i.y)*(e.x-t.x)-(t.x-i.x)*(e.y-t.y)}function jr(i,t){return i.x===t.x&&i.y===t.y}function Ql(i,t,e,n){let r=mr(Se(i,t,e)),s=mr(Se(i,t,n)),a=mr(Se(e,n,i)),o=mr(Se(e,n,t));return!!(r!==s&&a!==o||r===0&&pr(i,e,t)||s===0&&pr(i,n,t)||a===0&&pr(e,i,n)||o===0&&pr(e,t,n))}function pr(i,t,e){return t.x<=Math.max(i.x,e.x)&&t.x>=Math.min(i.x,e.x)&&t.y<=Math.max(i.y,e.y)&&t.y>=Math.min(i.y,e.y)}function mr(i){return i>0?1:i<0?-1:0}function y0(i,t){let e=i;do{if(e.i!==i.i&&e.next.i!==i.i&&e.i!==t.i&&e.next.i!==t.i&&Ql(e,e.next,i,t))return!0;e=e.next}while(e!==i);return!1}function Bs(i,t){return Se(i.prev,i,i.next)<0?Se(i,t,i.next)>=0&&Se(i,i.prev,t)>=0:Se(i,t,i.prev)<0||Se(i,i.next,t)<0}function M0(i,t){let e=i,n=!1,r=(i.x+t.x)/2,s=(i.y+t.y)/2;do e.y>s!=e.next.y>s&&e.next.y!==e.y&&r<(e.next.x-e.x)*(s-e.y)/(e.next.y-e.y)+e.x&&(n=!n),e=e.next;while(e!==i);return n}function th(i,t){let e=new Yo(i.i,i.x,i.y),n=new Yo(t.i,t.x,t.y),r=i.next,s=t.prev;return i.next=t,t.prev=i,e.next=r,r.prev=e,n.next=e,e.prev=n,s.next=n,n.prev=s,n}function Tl(i,t,e,n){let r=new Yo(i,t,e);return n?(r.next=n.next,r.prev=n,n.next.prev=r,n.next=r):(r.prev=r,r.next=r),r}function zs(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function Yo(i,t,e){this.i=i,this.x=t,this.y=e,this.prev=null,this.next=null,this.z=0,this.prevZ=null,this.nextZ=null,this.steiner=!1}function S0(i,t,e,n){let r=0;for(let s=t,a=e-n;s<e;s+=n)r+=(i[a]-i[s])*(i[s+1]+i[a+1]),a=s;return r}function Al(i){let t=i.length;t>2&&i[t-1].equals(i[0])&&i.pop()}function Rl(i,t){for(let e=0;e<t.length;e++)i.push(t[e].x),i.push(t[e].y)}function E0(i,t,e){if(e.shapes=[],Array.isArray(i))for(let n=0,r=i.length;n<r;n++){let s=i[n];e.shapes.push(s.uuid)}else e.shapes.push(i.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}function gr(i,t,e){return!i||!e&&i.constructor===t?i:typeof t.BYTES_PER_ELEMENT=="number"?new t(i):Array.prototype.slice.call(i)}function w0(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}var ph,bc,mh,Pl,ac,Un,ti,De,Nn,jn,Zi,Ec,wc,Tc,gh,mi,_h,vh,xh,yh,Mh,Sh,bh,Eh,Fa,Oa,wh,Th,Ah,Rh,Ch,Ih,Ph,Lh,Uh,Ba,za,ka,ji,Ha,Va,Ga,Wa,oc,Dh,Nh,Qn,Fh,Oh,Bh,zh,kh,Hh,cc,Ll,Qi,ts,Xa,qa,Jr,Ls,vi,Ya,on,Vh,Xs,Tn,na,Fn,zn,Ul,Dl,Us,lc,xi,An,Hs,hc,uc,es,Nl,Fl,Ol,Mn,Bl,zl,Ji,ns,dc,fc,kl,pc,mc,_r,vr,xr,yr,Za,Ja,Ka,$a,ja,Qa,to,eo,no,io,so,ro,ao,oo,co,lo,ho,uo,fo,po,mo,Mr,go,_o,Hl,vo,xo,yo,Sr,Mo,ia,Ac,Rc,Cc,Gh,Wh,gc,Xh,wn,Me,hs,Kr,ge,Pi,Ic,qh,Yh,Zh,Vl,Jh,Kh,$h,jh,Pc,Gl,Lc,On,br,ei,Oe,sa,So,Dt,te,aa,Uc,ce,Dc,Nc,Fc,Oc,Bc,Li,bo,su,wr,ru,ke,ye,Eo,kn,Tr,wo,$e,V,ca,zc,Hn,Rn,vn,qs,Ui,Di,Ni,qn,Yn,ci,ys,Ys,Zs,li,au,Ms,ha,yi,Cn,ua,Js,Zn,da,Ks,fa,To,me,Fi,xn,ou,cu,Jn,$s,rn,kc,Hc,je,Ar,lu,Vc,Oi,In,js,Ss,hu,uu,Gc,Wc,Xc,qc,du,Bi,pa,Xe,yn,Pn,ma,Ln,zi,ki,Yc,ga,_a,va,xa,ya,Ma,gi,Xl,Kn,Qs,Jt,Be,fu,ni,qe,we,tr,Ne,Rr,Cr,he,pu,dn,ba,Hi,an,bs,Le,Ye,Zc,hi,er,Jc,nr,ir,sr,Ea,rr,Kc,ar,qt,Mi,_u,vu,xu,Qe,Ir,$n,$c,jc,We,Vi,Gi,Ao,Pr,Ro,wa,yu,Mu,Dn,ui,cr,Ds,Fe,bu,Eu,wu,Tu,Au,Ru,Cu,Iu,Pu,Lu,Uu,Du,Nu,Fu,Ou,Bu,zu,ku,Hu,Vu,Gu,Wu,Xu,qu,Yu,Zu,Ju,Ku,$u,ju,Qu,td,ed,nd,id,sd,rd,ad,od,cd,ld,hd,ud,dd,fd,pd,md,gd,_d,vd,xd,yd,Md,Sd,bd,Ed,wd,Td,Ad,Rd,Cd,Id,Pd,Ld,Ud,Dd,Nd,Fd,Od,Bd,zd,kd,Hd,Vd,Gd,Wd,Xd,qd,Yd,Zd,Jd,Kd,$d,jd,Qd,tf,ef,nf,sf,rf,af,of,cf,lf,hf,uf,df,ff,pf,mf,gf,_f,vf,xf,yf,Mf,Sf,bf,Ef,wf,Tf,Af,Rf,Cf,If,Pf,Lf,Uf,Df,Nf,Ff,Of,Bf,zf,kf,Hf,Vf,Gf,Wf,Xf,qf,Yf,Zf,Jf,Kf,$f,jf,Qf,tp,ep,np,ee,Ot,En,lr,di,ip,Lr,qi,Qc,_i,Ta,tl,Aa,Ra,Ca,Ia,pi,Wi,el,ss,Ur,Zl,rl,Jl,Kl,$l,al,ol,cl,ll,hl,Co,Io,Po,Pa,$i,am,om,fl,ur,gm,_m,xm,Am,Uo,Do,Dm,No,Fo,Bm,zm,Hm,Oo,le,qm,Rs,Ym,Zm,Bo,zo,fi,Jm,Dr,Nr,rs,ko,Fr,Xi,bl,dr,El,jm,Es,ws,ii,cn,fn,Ns,Ho,fr,La,Ua,Da,Si,Or,Vo,Br,Go,zr,kr,Hr,Vr,Wo,Gr,as,Te,Fs,Xo,si,a0,Ps,Ei,b0,Wr,Xr,He,wi,os,se,cs,ls,Zo,Jo,Ko,Sn,Ti,$o,jo,Qo,qr,Ai,tc,ec,T0,nc,Yr,Zr,Na,Cl,Il,ic,sc,ks,xc,A0,yc,R0,C0,I0,P0,L0,U0,D0,rc,xe,X0,fs=ea(()=>{ph=0,bc=1,mh=2,Pl=1,ac=2,Un=3,ti=0,De=1,Nn=2,jn=0,Zi=1,Ec=2,wc=3,Tc=4,gh=5,mi=100,_h=101,vh=102,xh=103,yh=104,Mh=200,Sh=201,bh=202,Eh=203,Fa=204,Oa=205,wh=206,Th=207,Ah=208,Rh=209,Ch=210,Ih=211,Ph=212,Lh=213,Uh=214,Ba=0,za=1,ka=2,ji=3,Ha=4,Va=5,Ga=6,Wa=7,oc=0,Dh=1,Nh=2,Qn=0,Fh=1,Oh=2,Bh=3,zh=4,kh=5,Hh=6,cc=7,Ll=300,Qi=301,ts=302,Xa=303,qa=304,Jr=306,Ls=1e3,vi=1001,Ya=1002,on=1003,Vh=1004,Xs=1005,Tn=1006,na=1007,Fn=1008,zn=1009,Ul=1010,Dl=1011,Us=1012,lc=1013,xi=1014,An=1015,Hs=1016,hc=1017,uc=1018,es=1020,Nl=35902,Fl=1021,Ol=1022,Mn=1023,Bl=1024,zl=1025,Ji=1026,ns=1027,dc=1028,fc=1029,kl=1030,pc=1031,mc=1033,_r=33776,vr=33777,xr=33778,yr=33779,Za=35840,Ja=35841,Ka=35842,$a=35843,ja=36196,Qa=37492,to=37496,eo=37808,no=37809,io=37810,so=37811,ro=37812,ao=37813,oo=37814,co=37815,lo=37816,ho=37817,uo=37818,fo=37819,po=37820,mo=37821,Mr=36492,go=36494,_o=36495,Hl=36283,vo=36284,xo=36285,yo=36286,Sr=2300,Mo=2301,ia=2302,Ac=2400,Rc=2401,Cc=2402,Gh=3200,Wh=3201,gc=0,Xh=1,wn="",Me="srgb",hs="srgb-linear",Kr="linear",ge="srgb",Pi=7680,Ic=519,qh=512,Yh=513,Zh=514,Vl=515,Jh=516,Kh=517,$h=518,jh=519,Pc=35044,Gl=35048,Lc="300 es",On=2e3,br=2001,ei=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){if(this._listeners===void 0)return!1;let n=this._listeners;return n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){if(this._listeners===void 0)return;let r=this._listeners[t];if(r!==void 0){let s=r.indexOf(e);s!==-1&&r.splice(s,1)}}dispatchEvent(t){if(this._listeners===void 0)return;let n=this._listeners[t.type];if(n!==void 0){t.target=this;let r=n.slice(0);for(let s=0,a=r.length;s<a;s++)r[s].call(this,t);t.target=null}}},Oe=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],sa=Math.PI/180,So=180/Math.PI;Dt=class i{constructor(t=0,e=0){i.prototype.isVector2=!0,this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6],this.y=r[1]*e+r[4]*n+r[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(ze(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),r=Math.sin(e),s=this.x-t.x,a=this.y-t.y;return this.x=s*n-a*r+t.x,this.y=s*r+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},te=class i{constructor(t,e,n,r,s,a,o,c,l){i.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,r,s,a,o,c,l)}set(t,e,n,r,s,a,o,c,l){let u=this.elements;return u[0]=t,u[1]=r,u[2]=o,u[3]=e,u[4]=s,u[5]=c,u[6]=n,u[7]=a,u[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,r=e.elements,s=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],u=n[4],h=n[7],d=n[2],p=n[5],g=n[8],v=r[0],m=r[3],f=r[6],w=r[1],b=r[4],x=r[7],N=r[2],R=r[5],T=r[8];return s[0]=a*v+o*w+c*N,s[3]=a*m+o*b+c*R,s[6]=a*f+o*x+c*T,s[1]=l*v+u*w+h*N,s[4]=l*m+u*b+h*R,s[7]=l*f+u*x+h*T,s[2]=d*v+p*w+g*N,s[5]=d*m+p*b+g*R,s[8]=d*f+p*x+g*T,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],r=t[2],s=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8];return e*a*u-e*o*l-n*s*u+n*o*c+r*s*l-r*a*c}invert(){let t=this.elements,e=t[0],n=t[1],r=t[2],s=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8],h=u*a-o*l,d=o*c-u*s,p=l*s-a*c,g=e*h+n*d+r*p;if(g===0)return this.set(0,0,0,0,0,0,0,0,0);let v=1/g;return t[0]=h*v,t[1]=(r*l-u*n)*v,t[2]=(o*n-r*a)*v,t[3]=d*v,t[4]=(u*e-r*c)*v,t[5]=(r*s-o*e)*v,t[6]=p*v,t[7]=(n*c-l*e)*v,t[8]=(a*e-n*s)*v,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,r,s,a,o){let c=Math.cos(s),l=Math.sin(s);return this.set(n*c,n*l,-n*(c*a+l*o)+a+t,-r*l,r*c,-r*(-l*a+c*o)+o+e,0,0,1),this}scale(t,e){return this.premultiply(aa.makeScale(t,e)),this}rotate(t){return this.premultiply(aa.makeRotation(-t)),this}translate(t,e){return this.premultiply(aa.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let r=0;r<9;r++)if(e[r]!==n[r])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},aa=new te;Uc={};ce={enabled:!0,workingColorSpace:hs,spaces:{},convert:function(i,t,e){return this.enabled===!1||t===e||!t||!e||(this.spaces[t].transfer===ge&&(i.r=Bn(i.r),i.g=Bn(i.g),i.b=Bn(i.b)),this.spaces[t].primaries!==this.spaces[e].primaries&&(i.applyMatrix3(this.spaces[t].toXYZ),i.applyMatrix3(this.spaces[e].fromXYZ)),this.spaces[e].transfer===ge&&(i.r=Ki(i.r),i.g=Ki(i.g),i.b=Ki(i.b))),i},fromWorkingColorSpace:function(i,t){return this.convert(i,this.workingColorSpace,t)},toWorkingColorSpace:function(i,t){return this.convert(i,t,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===wn?Kr:this.spaces[i].transfer},getLuminanceCoefficients:function(i,t=this.workingColorSpace){return i.fromArray(this.spaces[t].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,t,e){return i.copy(this.spaces[t].toXYZ).multiply(this.spaces[e].fromXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace}};Dc=[.64,.33,.3,.6,.15,.06],Nc=[.2126,.7152,.0722],Fc=[.3127,.329],Oc=new te().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Bc=new te().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);ce.define({[hs]:{primaries:Dc,whitePoint:Fc,transfer:Kr,toXYZ:Oc,fromXYZ:Bc,luminanceCoefficients:Nc,workingColorSpaceConfig:{unpackColorSpace:Me},outputColorSpaceConfig:{drawingBufferColorSpace:Me}},[Me]:{primaries:Dc,whitePoint:Fc,transfer:ge,toXYZ:Oc,fromXYZ:Bc,luminanceCoefficients:Nc,outputColorSpaceConfig:{drawingBufferColorSpace:Me}}});bo=class{static getDataURL(t){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let e;if(t instanceof HTMLCanvasElement)e=t;else{Li===void 0&&(Li=Er("canvas")),Li.width=t.width,Li.height=t.height;let n=Li.getContext("2d");t instanceof ImageData?n.putImageData(t,0,0):n.drawImage(t,0,0,t.width,t.height),e=Li}return e.width>2048||e.height>2048?(console.warn("THREE.ImageUtils.getDataURL: Image converted to jpg for performance reasons",t),e.toDataURL("image/jpeg",.6)):e.toDataURL("image/png")}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=Er("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let r=n.getImageData(0,0,t.width,t.height),s=r.data;for(let a=0;a<s.length;a++)s[a]=Bn(s[a]/255)*255;return n.putImageData(r,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(Bn(e[n]/255)*255):e[n]=Bn(e[n]);return{data:e,width:t.width,height:t.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},su=0,wr=class{constructor(t=null){this.isSource=!0,Object.defineProperty(this,"id",{value:su++}),this.uuid=us(),this.data=t,this.dataReady=!0,this.version=0}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},r=this.data;if(r!==null){let s;if(Array.isArray(r)){s=[];for(let a=0,o=r.length;a<o;a++)r[a].isDataTexture?s.push(oa(r[a].image)):s.push(oa(r[a]))}else s=oa(r);n.url=s}return e||(t.images[this.uuid]=n),n}};ru=0,ke=class i extends ei{constructor(t=i.DEFAULT_IMAGE,e=i.DEFAULT_MAPPING,n=vi,r=vi,s=Tn,a=Fn,o=Mn,c=zn,l=i.DEFAULT_ANISOTROPY,u=wn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:ru++}),this.uuid=us(),this.name="",this.source=new wr(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=r,this.magFilter=s,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new Dt(0,0),this.repeat=new Dt(1,1),this.center=new Dt(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new te,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.version=0,this.onUpdate=null,this.isRenderTargetTexture=!1,this.pmremVersion=0}get image(){return this.source.data}set image(t=null){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.6,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==Ll)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case Ls:t.x=t.x-Math.floor(t.x);break;case vi:t.x=t.x<0?0:1;break;case Ya:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case Ls:t.y=t.y-Math.floor(t.y);break;case vi:t.y=t.y<0?0:1;break;case Ya:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};ke.DEFAULT_IMAGE=null;ke.DEFAULT_MAPPING=Ll;ke.DEFAULT_ANISOTROPY=1;ye=class i{constructor(t=0,e=0,n=0,r=1){i.prototype.isVector4=!0,this.x=t,this.y=e,this.z=n,this.w=r}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,r){return this.x=t,this.y=e,this.z=n,this.w=r,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,r=this.z,s=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*r+a[12]*s,this.y=a[1]*e+a[5]*n+a[9]*r+a[13]*s,this.z=a[2]*e+a[6]*n+a[10]*r+a[14]*s,this.w=a[3]*e+a[7]*n+a[11]*r+a[15]*s,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){this.w=2*Math.acos(t.w);let e=Math.sqrt(1-t.w*t.w);return e<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/e,this.y=t.y/e,this.z=t.z/e),this}setAxisAngleFromRotationMatrix(t){let e,n,r,s,c=t.elements,l=c[0],u=c[4],h=c[8],d=c[1],p=c[5],g=c[9],v=c[2],m=c[6],f=c[10];if(Math.abs(u-d)<.01&&Math.abs(h-v)<.01&&Math.abs(g-m)<.01){if(Math.abs(u+d)<.1&&Math.abs(h+v)<.1&&Math.abs(g+m)<.1&&Math.abs(l+p+f-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let b=(l+1)/2,x=(p+1)/2,N=(f+1)/2,R=(u+d)/4,T=(h+v)/4,L=(g+m)/4;return b>x&&b>N?b<.01?(n=0,r=.707106781,s=.707106781):(n=Math.sqrt(b),r=R/n,s=T/n):x>N?x<.01?(n=.707106781,r=0,s=.707106781):(r=Math.sqrt(x),n=R/r,s=L/r):N<.01?(n=.707106781,r=.707106781,s=0):(s=Math.sqrt(N),n=T/s,r=L/s),this.set(n,r,s,e),this}let w=Math.sqrt((m-g)*(m-g)+(h-v)*(h-v)+(d-u)*(d-u));return Math.abs(w)<.001&&(w=1),this.x=(m-g)/w,this.y=(h-v)/w,this.z=(d-u)/w,this.w=Math.acos((l+p+f-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this.w=Math.max(t.w,Math.min(e.w,this.w)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this.w=Math.max(t,Math.min(e,this.w)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Eo=class extends ei{constructor(t=1,e=1,n={}){super(),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=1,this.scissor=new ye(0,0,t,e),this.scissorTest=!1,this.viewport=new ye(0,0,t,e);let r={width:t,height:e,depth:1};n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Tn,depthBuffer:!0,stencilBuffer:!1,resolveDepthBuffer:!0,resolveStencilBuffer:!0,depthTexture:null,samples:0,count:1},n);let s=new ke(r,n.mapping,n.wrapS,n.wrapT,n.magFilter,n.minFilter,n.format,n.type,n.anisotropy,n.colorSpace);s.flipY=!1,s.generateMipmaps=n.generateMipmaps,s.internalFormat=n.internalFormat,this.textures=[];let a=n.count;for(let o=0;o<a;o++)this.textures[o]=s.clone(),this.textures[o].isRenderTargetTexture=!0;this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.depthTexture=n.depthTexture,this.samples=n.samples}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let r=0,s=this.textures.length;r<s;r++)this.textures[r].image.width=t,this.textures[r].image.height=e,this.textures[r].image.depth=n;this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let n=0,r=t.textures.length;n<r;n++)this.textures[n]=t.textures[n].clone(),this.textures[n].isRenderTargetTexture=!0;let e=Object.assign({},t.texture.image);return this.texture.source=new wr(e),this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,t.depthTexture!==null&&(this.depthTexture=t.depthTexture.clone()),this.samples=t.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},kn=class extends Eo{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},Tr=class extends ke{constructor(t=null,e=1,n=1,r=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:r},this.magFilter=on,this.minFilter=on,this.wrapR=vi,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}},wo=class extends ke{constructor(t=null,e=1,n=1,r=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:r},this.magFilter=on,this.minFilter=on,this.wrapR=vi,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},$e=class{constructor(t=0,e=0,n=0,r=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=r}static slerpFlat(t,e,n,r,s,a,o){let c=n[r+0],l=n[r+1],u=n[r+2],h=n[r+3],d=s[a+0],p=s[a+1],g=s[a+2],v=s[a+3];if(o===0){t[e+0]=c,t[e+1]=l,t[e+2]=u,t[e+3]=h;return}if(o===1){t[e+0]=d,t[e+1]=p,t[e+2]=g,t[e+3]=v;return}if(h!==v||c!==d||l!==p||u!==g){let m=1-o,f=c*d+l*p+u*g+h*v,w=f>=0?1:-1,b=1-f*f;if(b>Number.EPSILON){let N=Math.sqrt(b),R=Math.atan2(N,f*w);m=Math.sin(m*R)/N,o=Math.sin(o*R)/N}let x=o*w;if(c=c*m+d*x,l=l*m+p*x,u=u*m+g*x,h=h*m+v*x,m===1-o){let N=1/Math.sqrt(c*c+l*l+u*u+h*h);c*=N,l*=N,u*=N,h*=N}}t[e]=c,t[e+1]=l,t[e+2]=u,t[e+3]=h}static multiplyQuaternionsFlat(t,e,n,r,s,a){let o=n[r],c=n[r+1],l=n[r+2],u=n[r+3],h=s[a],d=s[a+1],p=s[a+2],g=s[a+3];return t[e]=o*g+u*h+c*p-l*d,t[e+1]=c*g+u*d+l*h-o*p,t[e+2]=l*g+u*p+o*d-c*h,t[e+3]=u*g-o*h-c*d-l*p,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,r){return this._x=t,this._y=e,this._z=n,this._w=r,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,r=t._y,s=t._z,a=t._order,o=Math.cos,c=Math.sin,l=o(n/2),u=o(r/2),h=o(s/2),d=c(n/2),p=c(r/2),g=c(s/2);switch(a){case"XYZ":this._x=d*u*h+l*p*g,this._y=l*p*h-d*u*g,this._z=l*u*g+d*p*h,this._w=l*u*h-d*p*g;break;case"YXZ":this._x=d*u*h+l*p*g,this._y=l*p*h-d*u*g,this._z=l*u*g-d*p*h,this._w=l*u*h+d*p*g;break;case"ZXY":this._x=d*u*h-l*p*g,this._y=l*p*h+d*u*g,this._z=l*u*g+d*p*h,this._w=l*u*h-d*p*g;break;case"ZYX":this._x=d*u*h-l*p*g,this._y=l*p*h+d*u*g,this._z=l*u*g-d*p*h,this._w=l*u*h+d*p*g;break;case"YZX":this._x=d*u*h+l*p*g,this._y=l*p*h+d*u*g,this._z=l*u*g-d*p*h,this._w=l*u*h-d*p*g;break;case"XZY":this._x=d*u*h-l*p*g,this._y=l*p*h-d*u*g,this._z=l*u*g+d*p*h,this._w=l*u*h+d*p*g;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,r=Math.sin(n);return this._x=t.x*r,this._y=t.y*r,this._z=t.z*r,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],r=e[4],s=e[8],a=e[1],o=e[5],c=e[9],l=e[2],u=e[6],h=e[10],d=n+o+h;if(d>0){let p=.5/Math.sqrt(d+1);this._w=.25/p,this._x=(u-c)*p,this._y=(s-l)*p,this._z=(a-r)*p}else if(n>o&&n>h){let p=2*Math.sqrt(1+n-o-h);this._w=(u-c)/p,this._x=.25*p,this._y=(r+a)/p,this._z=(s+l)/p}else if(o>h){let p=2*Math.sqrt(1+o-n-h);this._w=(s-l)/p,this._x=(r+a)/p,this._y=.25*p,this._z=(c+u)/p}else{let p=2*Math.sqrt(1+h-n-o);this._w=(a-r)/p,this._x=(s+l)/p,this._y=(c+u)/p,this._z=.25*p}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<Number.EPSILON?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(ze(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let r=Math.min(1,e/n);return this.slerp(t,r),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,r=t._y,s=t._z,a=t._w,o=e._x,c=e._y,l=e._z,u=e._w;return this._x=n*u+a*o+r*l-s*c,this._y=r*u+a*c+s*o-n*l,this._z=s*u+a*l+n*c-r*o,this._w=a*u-n*o-r*c-s*l,this._onChangeCallback(),this}slerp(t,e){if(e===0)return this;if(e===1)return this.copy(t);let n=this._x,r=this._y,s=this._z,a=this._w,o=a*t._w+n*t._x+r*t._y+s*t._z;if(o<0?(this._w=-t._w,this._x=-t._x,this._y=-t._y,this._z=-t._z,o=-o):this.copy(t),o>=1)return this._w=a,this._x=n,this._y=r,this._z=s,this;let c=1-o*o;if(c<=Number.EPSILON){let p=1-e;return this._w=p*a+e*this._w,this._x=p*n+e*this._x,this._y=p*r+e*this._y,this._z=p*s+e*this._z,this.normalize(),this}let l=Math.sqrt(c),u=Math.atan2(l,o),h=Math.sin((1-e)*u)/l,d=Math.sin(e*u)/l;return this._w=a*h+this._w*d,this._x=n*h+this._x*d,this._y=r*h+this._y*d,this._z=s*h+this._z*d,this._onChangeCallback(),this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),r=Math.sqrt(1-n),s=Math.sqrt(n);return this.set(r*Math.sin(t),r*Math.cos(t),s*Math.sin(e),s*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},V=class i{constructor(t=0,e=0,n=0){i.prototype.isVector3=!0,this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(zc.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(zc.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,r=this.z,s=t.elements;return this.x=s[0]*e+s[3]*n+s[6]*r,this.y=s[1]*e+s[4]*n+s[7]*r,this.z=s[2]*e+s[5]*n+s[8]*r,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,r=this.z,s=t.elements,a=1/(s[3]*e+s[7]*n+s[11]*r+s[15]);return this.x=(s[0]*e+s[4]*n+s[8]*r+s[12])*a,this.y=(s[1]*e+s[5]*n+s[9]*r+s[13])*a,this.z=(s[2]*e+s[6]*n+s[10]*r+s[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,r=this.z,s=t.x,a=t.y,o=t.z,c=t.w,l=2*(a*r-o*n),u=2*(o*e-s*r),h=2*(s*n-a*e);return this.x=e+c*l+a*h-o*u,this.y=n+c*u+o*l-s*h,this.z=r+c*h+s*u-a*l,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,r=this.z,s=t.elements;return this.x=s[0]*e+s[4]*n+s[8]*r,this.y=s[1]*e+s[5]*n+s[9]*r,this.z=s[2]*e+s[6]*n+s[10]*r,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=Math.max(t.x,Math.min(e.x,this.x)),this.y=Math.max(t.y,Math.min(e.y,this.y)),this.z=Math.max(t.z,Math.min(e.z,this.z)),this}clampScalar(t,e){return this.x=Math.max(t,Math.min(e,this.x)),this.y=Math.max(t,Math.min(e,this.y)),this.z=Math.max(t,Math.min(e,this.z)),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Math.max(t,Math.min(e,n)))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,r=t.y,s=t.z,a=e.x,o=e.y,c=e.z;return this.x=r*c-s*o,this.y=s*a-n*c,this.z=n*o-r*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return ca.copy(this).projectOnVector(t),this.sub(ca)}reflect(t){return this.sub(ca.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(ze(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,r=this.z-t.z;return e*e+n*n+r*r}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let r=Math.sin(e)*t;return this.x=r*Math.sin(n),this.y=Math.cos(e)*t,this.z=r*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),r=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=r,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},ca=new V,zc=new $e,Hn=class{constructor(t=new V(1/0,1/0,1/0),e=new V(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(vn.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(vn.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=vn.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let s=n.getAttribute("position");if(e===!0&&s!==void 0&&t.isInstancedMesh!==!0)for(let a=0,o=s.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,vn):vn.fromBufferAttribute(s,a),vn.applyMatrix4(t.matrixWorld),this.expandByPoint(vn);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),qs.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),qs.copy(n.boundingBox)),qs.applyMatrix4(t.matrixWorld),this.union(qs)}let r=t.children;for(let s=0,a=r.length;s<a;s++)this.expandByObject(r[s],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return this.clampPoint(t.center,vn),vn.distanceToSquared(t.center)<=t.radius*t.radius}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty())return!1;this.getCenter(ys),Ys.subVectors(this.max,ys),Ui.subVectors(t.a,ys),Di.subVectors(t.b,ys),Ni.subVectors(t.c,ys),qn.subVectors(Di,Ui),Yn.subVectors(Ni,Di),ci.subVectors(Ui,Ni);let e=[0,-qn.z,qn.y,0,-Yn.z,Yn.y,0,-ci.z,ci.y,qn.z,0,-qn.x,Yn.z,0,-Yn.x,ci.z,0,-ci.x,-qn.y,qn.x,0,-Yn.y,Yn.x,0,-ci.y,ci.x,0];return!la(e,Ui,Di,Ni,Ys)||(e=[1,0,0,0,1,0,0,0,1],!la(e,Ui,Di,Ni,Ys))?!1:(Zs.crossVectors(qn,Yn),e=[Zs.x,Zs.y,Zs.z],la(e,Ui,Di,Ni,Ys))}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,vn).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(vn).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(Rn[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),Rn[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),Rn[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),Rn[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),Rn[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),Rn[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),Rn[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),Rn[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(Rn),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}},Rn=[new V,new V,new V,new V,new V,new V,new V,new V],vn=new V,qs=new Hn,Ui=new V,Di=new V,Ni=new V,qn=new V,Yn=new V,ci=new V,ys=new V,Ys=new V,Zs=new V,li=new V;au=new Hn,Ms=new V,ha=new V,yi=class{constructor(t=new V,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):au.setFromPoints(t).getCenter(n);let r=0;for(let s=0,a=t.length;s<a;s++)r=Math.max(r,n.distanceToSquared(t[s]));return this.radius=Math.sqrt(r),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;Ms.subVectors(t,this.center);let e=Ms.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),r=(n-this.radius)*.5;this.center.addScaledVector(Ms,r/n),this.radius+=r}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(ha.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(Ms.copy(t.center).add(ha)),this.expandByPoint(Ms.copy(t.center).sub(ha))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}},Cn=new V,ua=new V,Js=new V,Zn=new V,da=new V,Ks=new V,fa=new V,To=class{constructor(t=new V,e=new V(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,Cn)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=Cn.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(Cn.copy(this.origin).addScaledVector(this.direction,e),Cn.distanceToSquared(t))}distanceSqToSegment(t,e,n,r){ua.copy(t).add(e).multiplyScalar(.5),Js.copy(e).sub(t).normalize(),Zn.copy(this.origin).sub(ua);let s=t.distanceTo(e)*.5,a=-this.direction.dot(Js),o=Zn.dot(this.direction),c=-Zn.dot(Js),l=Zn.lengthSq(),u=Math.abs(1-a*a),h,d,p,g;if(u>0)if(h=a*c-o,d=a*o-c,g=s*u,h>=0)if(d>=-g)if(d<=g){let v=1/u;h*=v,d*=v,p=h*(h+a*d+2*o)+d*(a*h+d+2*c)+l}else d=s,h=Math.max(0,-(a*d+o)),p=-h*h+d*(d+2*c)+l;else d=-s,h=Math.max(0,-(a*d+o)),p=-h*h+d*(d+2*c)+l;else d<=-g?(h=Math.max(0,-(-a*s+o)),d=h>0?-s:Math.min(Math.max(-s,-c),s),p=-h*h+d*(d+2*c)+l):d<=g?(h=0,d=Math.min(Math.max(-s,-c),s),p=d*(d+2*c)+l):(h=Math.max(0,-(a*s+o)),d=h>0?s:Math.min(Math.max(-s,-c),s),p=-h*h+d*(d+2*c)+l);else d=a>0?-s:s,h=Math.max(0,-(a*d+o)),p=-h*h+d*(d+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,h),r&&r.copy(ua).addScaledVector(Js,d),p}intersectSphere(t,e){Cn.subVectors(t.center,this.origin);let n=Cn.dot(this.direction),r=Cn.dot(Cn)-n*n,s=t.radius*t.radius;if(r>s)return null;let a=Math.sqrt(s-r),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,e):this.at(o,e)}intersectsSphere(t){return this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,r,s,a,o,c,l=1/this.direction.x,u=1/this.direction.y,h=1/this.direction.z,d=this.origin;return l>=0?(n=(t.min.x-d.x)*l,r=(t.max.x-d.x)*l):(n=(t.max.x-d.x)*l,r=(t.min.x-d.x)*l),u>=0?(s=(t.min.y-d.y)*u,a=(t.max.y-d.y)*u):(s=(t.max.y-d.y)*u,a=(t.min.y-d.y)*u),n>a||s>r||((s>n||isNaN(n))&&(n=s),(a<r||isNaN(r))&&(r=a),h>=0?(o=(t.min.z-d.z)*h,c=(t.max.z-d.z)*h):(o=(t.max.z-d.z)*h,c=(t.min.z-d.z)*h),n>c||o>r)||((o>n||n!==n)&&(n=o),(c<r||r!==r)&&(r=c),r<0)?null:this.at(n>=0?n:r,e)}intersectsBox(t){return this.intersectBox(t,Cn)!==null}intersectTriangle(t,e,n,r,s){da.subVectors(e,t),Ks.subVectors(n,t),fa.crossVectors(da,Ks);let a=this.direction.dot(fa),o;if(a>0){if(r)return null;o=1}else if(a<0)o=-1,a=-a;else return null;Zn.subVectors(this.origin,t);let c=o*this.direction.dot(Ks.crossVectors(Zn,Ks));if(c<0)return null;let l=o*this.direction.dot(da.cross(Zn));if(l<0||c+l>a)return null;let u=-o*Zn.dot(fa);return u<0?null:this.at(u/a,s)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},me=class i{constructor(t,e,n,r,s,a,o,c,l,u,h,d,p,g,v,m){i.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,r,s,a,o,c,l,u,h,d,p,g,v,m)}set(t,e,n,r,s,a,o,c,l,u,h,d,p,g,v,m){let f=this.elements;return f[0]=t,f[4]=e,f[8]=n,f[12]=r,f[1]=s,f[5]=a,f[9]=o,f[13]=c,f[2]=l,f[6]=u,f[10]=h,f[14]=d,f[3]=p,f[7]=g,f[11]=v,f[15]=m,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){let e=this.elements,n=t.elements,r=1/Fi.setFromMatrixColumn(t,0).length(),s=1/Fi.setFromMatrixColumn(t,1).length(),a=1/Fi.setFromMatrixColumn(t,2).length();return e[0]=n[0]*r,e[1]=n[1]*r,e[2]=n[2]*r,e[3]=0,e[4]=n[4]*s,e[5]=n[5]*s,e[6]=n[6]*s,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,r=t.y,s=t.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(r),l=Math.sin(r),u=Math.cos(s),h=Math.sin(s);if(t.order==="XYZ"){let d=a*u,p=a*h,g=o*u,v=o*h;e[0]=c*u,e[4]=-c*h,e[8]=l,e[1]=p+g*l,e[5]=d-v*l,e[9]=-o*c,e[2]=v-d*l,e[6]=g+p*l,e[10]=a*c}else if(t.order==="YXZ"){let d=c*u,p=c*h,g=l*u,v=l*h;e[0]=d+v*o,e[4]=g*o-p,e[8]=a*l,e[1]=a*h,e[5]=a*u,e[9]=-o,e[2]=p*o-g,e[6]=v+d*o,e[10]=a*c}else if(t.order==="ZXY"){let d=c*u,p=c*h,g=l*u,v=l*h;e[0]=d-v*o,e[4]=-a*h,e[8]=g+p*o,e[1]=p+g*o,e[5]=a*u,e[9]=v-d*o,e[2]=-a*l,e[6]=o,e[10]=a*c}else if(t.order==="ZYX"){let d=a*u,p=a*h,g=o*u,v=o*h;e[0]=c*u,e[4]=g*l-p,e[8]=d*l+v,e[1]=c*h,e[5]=v*l+d,e[9]=p*l-g,e[2]=-l,e[6]=o*c,e[10]=a*c}else if(t.order==="YZX"){let d=a*c,p=a*l,g=o*c,v=o*l;e[0]=c*u,e[4]=v-d*h,e[8]=g*h+p,e[1]=h,e[5]=a*u,e[9]=-o*u,e[2]=-l*u,e[6]=p*h+g,e[10]=d-v*h}else if(t.order==="XZY"){let d=a*c,p=a*l,g=o*c,v=o*l;e[0]=c*u,e[4]=-h,e[8]=l*u,e[1]=d*h+v,e[5]=a*u,e[9]=p*h-g,e[2]=g*h-p,e[6]=o*u,e[10]=v*h+d}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(ou,t,cu)}lookAt(t,e,n){let r=this.elements;return rn.subVectors(t,e),rn.lengthSq()===0&&(rn.z=1),rn.normalize(),Jn.crossVectors(n,rn),Jn.lengthSq()===0&&(Math.abs(n.z)===1?rn.x+=1e-4:rn.z+=1e-4,rn.normalize(),Jn.crossVectors(n,rn)),Jn.normalize(),$s.crossVectors(rn,Jn),r[0]=Jn.x,r[4]=$s.x,r[8]=rn.x,r[1]=Jn.y,r[5]=$s.y,r[9]=rn.y,r[2]=Jn.z,r[6]=$s.z,r[10]=rn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,r=e.elements,s=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],u=n[1],h=n[5],d=n[9],p=n[13],g=n[2],v=n[6],m=n[10],f=n[14],w=n[3],b=n[7],x=n[11],N=n[15],R=r[0],T=r[4],L=r[8],E=r[12],S=r[1],C=r[5],tt=r[9],U=r[13],Y=r[2],X=r[6],$=r[10],ot=r[14],W=r[3],mt=r[7],Tt=r[11],yt=r[15];return s[0]=a*R+o*S+c*Y+l*W,s[4]=a*T+o*C+c*X+l*mt,s[8]=a*L+o*tt+c*$+l*Tt,s[12]=a*E+o*U+c*ot+l*yt,s[1]=u*R+h*S+d*Y+p*W,s[5]=u*T+h*C+d*X+p*mt,s[9]=u*L+h*tt+d*$+p*Tt,s[13]=u*E+h*U+d*ot+p*yt,s[2]=g*R+v*S+m*Y+f*W,s[6]=g*T+v*C+m*X+f*mt,s[10]=g*L+v*tt+m*$+f*Tt,s[14]=g*E+v*U+m*ot+f*yt,s[3]=w*R+b*S+x*Y+N*W,s[7]=w*T+b*C+x*X+N*mt,s[11]=w*L+b*tt+x*$+N*Tt,s[15]=w*E+b*U+x*ot+N*yt,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],r=t[8],s=t[12],a=t[1],o=t[5],c=t[9],l=t[13],u=t[2],h=t[6],d=t[10],p=t[14],g=t[3],v=t[7],m=t[11],f=t[15];return g*(+s*c*h-r*l*h-s*o*d+n*l*d+r*o*p-n*c*p)+v*(+e*c*p-e*l*d+s*a*d-r*a*p+r*l*u-s*c*u)+m*(+e*l*h-e*o*p-s*a*h+n*a*p+s*o*u-n*l*u)+f*(-r*o*u-e*c*h+e*o*d+r*a*h-n*a*d+n*c*u)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let r=this.elements;return t.isVector3?(r[12]=t.x,r[13]=t.y,r[14]=t.z):(r[12]=t,r[13]=e,r[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],r=t[2],s=t[3],a=t[4],o=t[5],c=t[6],l=t[7],u=t[8],h=t[9],d=t[10],p=t[11],g=t[12],v=t[13],m=t[14],f=t[15],w=h*m*l-v*d*l+v*c*p-o*m*p-h*c*f+o*d*f,b=g*d*l-u*m*l-g*c*p+a*m*p+u*c*f-a*d*f,x=u*v*l-g*h*l+g*o*p-a*v*p-u*o*f+a*h*f,N=g*h*c-u*v*c-g*o*d+a*v*d+u*o*m-a*h*m,R=e*w+n*b+r*x+s*N;if(R===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let T=1/R;return t[0]=w*T,t[1]=(v*d*s-h*m*s-v*r*p+n*m*p+h*r*f-n*d*f)*T,t[2]=(o*m*s-v*c*s+v*r*l-n*m*l-o*r*f+n*c*f)*T,t[3]=(h*c*s-o*d*s-h*r*l+n*d*l+o*r*p-n*c*p)*T,t[4]=b*T,t[5]=(u*m*s-g*d*s+g*r*p-e*m*p-u*r*f+e*d*f)*T,t[6]=(g*c*s-a*m*s-g*r*l+e*m*l+a*r*f-e*c*f)*T,t[7]=(a*d*s-u*c*s+u*r*l-e*d*l-a*r*p+e*c*p)*T,t[8]=x*T,t[9]=(g*h*s-u*v*s-g*n*p+e*v*p+u*n*f-e*h*f)*T,t[10]=(a*v*s-g*o*s+g*n*l-e*v*l-a*n*f+e*o*f)*T,t[11]=(u*o*s-a*h*s-u*n*l+e*h*l+a*n*p-e*o*p)*T,t[12]=N*T,t[13]=(u*v*r-g*h*r+g*n*d-e*v*d-u*n*m+e*h*m)*T,t[14]=(g*o*r-a*v*r-g*n*c+e*v*c+a*n*m-e*o*m)*T,t[15]=(a*h*r-u*o*r+u*n*c-e*h*c-a*n*d+e*o*d)*T,this}scale(t){let e=this.elements,n=t.x,r=t.y,s=t.z;return e[0]*=n,e[4]*=r,e[8]*=s,e[1]*=n,e[5]*=r,e[9]*=s,e[2]*=n,e[6]*=r,e[10]*=s,e[3]*=n,e[7]*=r,e[11]*=s,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],r=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,r))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),r=Math.sin(e),s=1-n,a=t.x,o=t.y,c=t.z,l=s*a,u=s*o;return this.set(l*a+n,l*o-r*c,l*c+r*o,0,l*o+r*c,u*o+n,u*c-r*a,0,l*c-r*o,u*c+r*a,s*c*c+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,r,s,a){return this.set(1,n,s,0,t,1,a,0,e,r,1,0,0,0,0,1),this}compose(t,e,n){let r=this.elements,s=e._x,a=e._y,o=e._z,c=e._w,l=s+s,u=a+a,h=o+o,d=s*l,p=s*u,g=s*h,v=a*u,m=a*h,f=o*h,w=c*l,b=c*u,x=c*h,N=n.x,R=n.y,T=n.z;return r[0]=(1-(v+f))*N,r[1]=(p+x)*N,r[2]=(g-b)*N,r[3]=0,r[4]=(p-x)*R,r[5]=(1-(d+f))*R,r[6]=(m+w)*R,r[7]=0,r[8]=(g+b)*T,r[9]=(m-w)*T,r[10]=(1-(d+v))*T,r[11]=0,r[12]=t.x,r[13]=t.y,r[14]=t.z,r[15]=1,this}decompose(t,e,n){let r=this.elements,s=Fi.set(r[0],r[1],r[2]).length(),a=Fi.set(r[4],r[5],r[6]).length(),o=Fi.set(r[8],r[9],r[10]).length();this.determinant()<0&&(s=-s),t.x=r[12],t.y=r[13],t.z=r[14],xn.copy(this);let l=1/s,u=1/a,h=1/o;return xn.elements[0]*=l,xn.elements[1]*=l,xn.elements[2]*=l,xn.elements[4]*=u,xn.elements[5]*=u,xn.elements[6]*=u,xn.elements[8]*=h,xn.elements[9]*=h,xn.elements[10]*=h,e.setFromRotationMatrix(xn),n.x=s,n.y=a,n.z=o,this}makePerspective(t,e,n,r,s,a,o=On){let c=this.elements,l=2*s/(e-t),u=2*s/(n-r),h=(e+t)/(e-t),d=(n+r)/(n-r),p,g;if(o===On)p=-(a+s)/(a-s),g=-2*a*s/(a-s);else if(o===br)p=-a/(a-s),g=-a*s/(a-s);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=l,c[4]=0,c[8]=h,c[12]=0,c[1]=0,c[5]=u,c[9]=d,c[13]=0,c[2]=0,c[6]=0,c[10]=p,c[14]=g,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,r,s,a,o=On){let c=this.elements,l=1/(e-t),u=1/(n-r),h=1/(a-s),d=(e+t)*l,p=(n+r)*u,g,v;if(o===On)g=(a+s)*h,v=-2*h;else if(o===br)g=s*h,v=-1*h;else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=2*l,c[4]=0,c[8]=0,c[12]=-d,c[1]=0,c[5]=2*u,c[9]=0,c[13]=-p,c[2]=0,c[6]=0,c[10]=v,c[14]=-g,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let r=0;r<16;r++)if(e[r]!==n[r])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Fi=new V,xn=new me,ou=new V(0,0,0),cu=new V(1,1,1),Jn=new V,$s=new V,rn=new V,kc=new me,Hc=new $e,je=class i{constructor(t=0,e=0,n=0,r=i.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=r}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,r=this._order){return this._x=t,this._y=e,this._z=n,this._order=r,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let r=t.elements,s=r[0],a=r[4],o=r[8],c=r[1],l=r[5],u=r[9],h=r[2],d=r[6],p=r[10];switch(e){case"XYZ":this._y=Math.asin(ze(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,p),this._z=Math.atan2(-a,s)):(this._x=Math.atan2(d,l),this._z=0);break;case"YXZ":this._x=Math.asin(-ze(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,p),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-h,s),this._z=0);break;case"ZXY":this._x=Math.asin(ze(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-h,p),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,s));break;case"ZYX":this._y=Math.asin(-ze(h,-1,1)),Math.abs(h)<.9999999?(this._x=Math.atan2(d,p),this._z=Math.atan2(c,s)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(ze(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-u,l),this._y=Math.atan2(-h,s)):(this._x=0,this._y=Math.atan2(o,p));break;case"XZY":this._z=Math.asin(-ze(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,l),this._y=Math.atan2(o,s)):(this._x=Math.atan2(-u,p),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return kc.makeRotationFromQuaternion(t),this.setFromRotationMatrix(kc,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Hc.setFromEuler(this),this.setFromQuaternion(Hc,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};je.DEFAULT_ORDER="XYZ";Ar=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},lu=0,Vc=new V,Oi=new $e,In=new me,js=new V,Ss=new V,hu=new V,uu=new $e,Gc=new V(1,0,0),Wc=new V(0,1,0),Xc=new V(0,0,1),qc={type:"added"},du={type:"removed"},Bi={type:"childadded",child:null},pa={type:"childremoved",child:null},Xe=class i extends ei{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:lu++}),this.uuid=us(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let t=new V,e=new je,n=new $e,r=new V(1,1,1);function s(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(s),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:r},modelViewMatrix:{value:new me},normalMatrix:{value:new te}}),this.matrix=new me,this.matrixWorld=new me,this.matrixAutoUpdate=i.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=i.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new Ar,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Oi.setFromAxisAngle(t,e),this.quaternion.multiply(Oi),this}rotateOnWorldAxis(t,e){return Oi.setFromAxisAngle(t,e),this.quaternion.premultiply(Oi),this}rotateX(t){return this.rotateOnAxis(Gc,t)}rotateY(t){return this.rotateOnAxis(Wc,t)}rotateZ(t){return this.rotateOnAxis(Xc,t)}translateOnAxis(t,e){return Vc.copy(t).applyQuaternion(this.quaternion),this.position.add(Vc.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Gc,t)}translateY(t){return this.translateOnAxis(Wc,t)}translateZ(t){return this.translateOnAxis(Xc,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(In.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?js.copy(t):js.set(t,e,n);let r=this.parent;this.updateWorldMatrix(!0,!1),Ss.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?In.lookAt(Ss,js,this.up):In.lookAt(js,Ss,this.up),this.quaternion.setFromRotationMatrix(In),r&&(In.extractRotation(r.matrixWorld),Oi.setFromRotationMatrix(In),this.quaternion.premultiply(Oi.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(qc),Bi.child=t,this.dispatchEvent(Bi),Bi.child=null):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(du),pa.child=t,this.dispatchEvent(pa),pa.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),In.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),In.multiply(t.parent.matrixWorld)),t.applyMatrix4(In),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(qc),Bi.child=t,this.dispatchEvent(Bi),Bi.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,r=this.children.length;n<r;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let r=this.children;for(let s=0,a=r.length;s<a;s++)r[s].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ss,t,hu),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ss,uu,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}traverse(t){t(this);let e=this.children;for(let n=0,r=e.length;n<r;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,r=e.length;n<r;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,r=e.length;n<r;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e){let n=this.parent;if(t===!0&&n!==null&&n.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),e===!0){let r=this.children;for(let s=0,a=r.length;s<a;s++)r[s].updateWorldMatrix(!1,!0)}}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.6,type:"Object",generator:"Object3D.toJSON"});let r={};r.uuid=this.uuid,r.type=this.type,this.name!==""&&(r.name=this.name),this.castShadow===!0&&(r.castShadow=!0),this.receiveShadow===!0&&(r.receiveShadow=!0),this.visible===!1&&(r.visible=!1),this.frustumCulled===!1&&(r.frustumCulled=!1),this.renderOrder!==0&&(r.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(r.userData=this.userData),r.layers=this.layers.mask,r.matrix=this.matrix.toArray(),r.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(r.matrixAutoUpdate=!1),this.isInstancedMesh&&(r.type="InstancedMesh",r.count=this.count,r.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(r.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(r.type="BatchedMesh",r.perObjectFrustumCulled=this.perObjectFrustumCulled,r.sortObjects=this.sortObjects,r.drawRanges=this._drawRanges,r.reservedRanges=this._reservedRanges,r.visibility=this._visibility,r.active=this._active,r.bounds=this._bounds.map(o=>({boxInitialized:o.boxInitialized,boxMin:o.box.min.toArray(),boxMax:o.box.max.toArray(),sphereInitialized:o.sphereInitialized,sphereRadius:o.sphere.radius,sphereCenter:o.sphere.center.toArray()})),r.maxInstanceCount=this._maxInstanceCount,r.maxVertexCount=this._maxVertexCount,r.maxIndexCount=this._maxIndexCount,r.geometryInitialized=this._geometryInitialized,r.geometryCount=this._geometryCount,r.matricesTexture=this._matricesTexture.toJSON(t),this._colorsTexture!==null&&(r.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(r.boundingSphere={center:r.boundingSphere.center.toArray(),radius:r.boundingSphere.radius}),this.boundingBox!==null&&(r.boundingBox={min:r.boundingBox.min.toArray(),max:r.boundingBox.max.toArray()}));function s(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(t)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?r.background=this.background.toJSON():this.background.isTexture&&(r.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(r.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){r.geometry=s(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,u=c.length;l<u;l++){let h=c[l];s(t.shapes,h)}else s(t.shapes,c)}}if(this.isSkinnedMesh&&(r.bindMode=this.bindMode,r.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(s(t.skeletons,this.skeleton),r.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(s(t.materials,this.material[c]));r.material=o}else r.material=s(t.materials,this.material);if(this.children.length>0){r.children=[];for(let o=0;o<this.children.length;o++)r.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){r.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];r.animations.push(s(t.animations,c))}}if(e){let o=a(t.geometries),c=a(t.materials),l=a(t.textures),u=a(t.images),h=a(t.shapes),d=a(t.skeletons),p=a(t.animations),g=a(t.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),u.length>0&&(n.images=u),h.length>0&&(n.shapes=h),d.length>0&&(n.skeletons=d),p.length>0&&(n.animations=p),g.length>0&&(n.nodes=g)}return n.object=r,n;function a(o){let c=[];for(let l in o){let u=o[l];delete u.metadata,c.push(u)}return c}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let r=t.children[n];this.add(r.clone())}return this}};Xe.DEFAULT_UP=new V(0,1,0);Xe.DEFAULT_MATRIX_AUTO_UPDATE=!0;Xe.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;yn=new V,Pn=new V,ma=new V,Ln=new V,zi=new V,ki=new V,Yc=new V,ga=new V,_a=new V,va=new V,xa=new ye,ya=new ye,Ma=new ye,gi=class i{constructor(t=new V,e=new V,n=new V){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,r){r.subVectors(n,e),yn.subVectors(t,e),r.cross(yn);let s=r.lengthSq();return s>0?r.multiplyScalar(1/Math.sqrt(s)):r.set(0,0,0)}static getBarycoord(t,e,n,r,s){yn.subVectors(r,e),Pn.subVectors(n,e),ma.subVectors(t,e);let a=yn.dot(yn),o=yn.dot(Pn),c=yn.dot(ma),l=Pn.dot(Pn),u=Pn.dot(ma),h=a*l-o*o;if(h===0)return s.set(0,0,0),null;let d=1/h,p=(l*c-o*u)*d,g=(a*u-o*c)*d;return s.set(1-p-g,g,p)}static containsPoint(t,e,n,r){return this.getBarycoord(t,e,n,r,Ln)===null?!1:Ln.x>=0&&Ln.y>=0&&Ln.x+Ln.y<=1}static getInterpolation(t,e,n,r,s,a,o,c){return this.getBarycoord(t,e,n,r,Ln)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(s,Ln.x),c.addScaledVector(a,Ln.y),c.addScaledVector(o,Ln.z),c)}static getInterpolatedAttribute(t,e,n,r,s,a){return xa.setScalar(0),ya.setScalar(0),Ma.setScalar(0),xa.fromBufferAttribute(t,e),ya.fromBufferAttribute(t,n),Ma.fromBufferAttribute(t,r),a.setScalar(0),a.addScaledVector(xa,s.x),a.addScaledVector(ya,s.y),a.addScaledVector(Ma,s.z),a}static isFrontFacing(t,e,n,r){return yn.subVectors(n,e),Pn.subVectors(t,e),yn.cross(Pn).dot(r)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,r){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[r]),this}setFromAttributeAndIndices(t,e,n,r){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,r),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return yn.subVectors(this.c,this.b),Pn.subVectors(this.a,this.b),yn.cross(Pn).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return i.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return i.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,r,s){return i.getInterpolation(t,this.a,this.b,this.c,e,n,r,s)}containsPoint(t){return i.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return i.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,r=this.b,s=this.c,a,o;zi.subVectors(r,n),ki.subVectors(s,n),ga.subVectors(t,n);let c=zi.dot(ga),l=ki.dot(ga);if(c<=0&&l<=0)return e.copy(n);_a.subVectors(t,r);let u=zi.dot(_a),h=ki.dot(_a);if(u>=0&&h<=u)return e.copy(r);let d=c*h-u*l;if(d<=0&&c>=0&&u<=0)return a=c/(c-u),e.copy(n).addScaledVector(zi,a);va.subVectors(t,s);let p=zi.dot(va),g=ki.dot(va);if(g>=0&&p<=g)return e.copy(s);let v=p*l-c*g;if(v<=0&&l>=0&&g<=0)return o=l/(l-g),e.copy(n).addScaledVector(ki,o);let m=u*g-p*h;if(m<=0&&h-u>=0&&p-g>=0)return Yc.subVectors(s,r),o=(h-u)/(h-u+(p-g)),e.copy(r).addScaledVector(Yc,o);let f=1/(m+v+d);return a=v*f,o=d*f,e.copy(n).addScaledVector(zi,a).addScaledVector(ki,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},Xl={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Kn={h:0,s:0,l:0},Qs={h:0,s:0,l:0};Jt=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let r=t;r&&r.isColor?this.copy(r):typeof r=="number"?this.setHex(r):typeof r=="string"&&this.setStyle(r)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=Me){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,ce.toWorkingColorSpace(this,e),this}setRGB(t,e,n,r=ce.workingColorSpace){return this.r=t,this.g=e,this.b=n,ce.toWorkingColorSpace(this,r),this}setHSL(t,e,n,r=ce.workingColorSpace){if(t=Qh(t,1),e=ze(e,0,1),n=ze(n,0,1),e===0)this.r=this.g=this.b=n;else{let s=n<=.5?n*(1+e):n+e-n*e,a=2*n-s;this.r=Sa(a,s,t+1/3),this.g=Sa(a,s,t),this.b=Sa(a,s,t-1/3)}return ce.toWorkingColorSpace(this,r),this}setStyle(t,e=Me){function n(s){s!==void 0&&parseFloat(s)<1&&console.warn("THREE.Color: Alpha component of "+t+" will be ignored.")}let r;if(r=/^(\w+)\(([^\)]*)\)/.exec(t)){let s,a=r[1],o=r[2];switch(a){case"rgb":case"rgba":if(s=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(s[4]),this.setRGB(Math.min(255,parseInt(s[1],10))/255,Math.min(255,parseInt(s[2],10))/255,Math.min(255,parseInt(s[3],10))/255,e);if(s=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(s[4]),this.setRGB(Math.min(100,parseInt(s[1],10))/100,Math.min(100,parseInt(s[2],10))/100,Math.min(100,parseInt(s[3],10))/100,e);break;case"hsl":case"hsla":if(s=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(o))return n(s[4]),this.setHSL(parseFloat(s[1])/360,parseFloat(s[2])/100,parseFloat(s[3])/100,e);break;default:console.warn("THREE.Color: Unknown color model "+t)}}else if(r=/^\#([A-Fa-f\d]+)$/.exec(t)){let s=r[1],a=s.length;if(a===3)return this.setRGB(parseInt(s.charAt(0),16)/15,parseInt(s.charAt(1),16)/15,parseInt(s.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(s,16),e);console.warn("THREE.Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=Me){let n=Xl[t.toLowerCase()];return n!==void 0?this.setHex(n,e):console.warn("THREE.Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=Bn(t.r),this.g=Bn(t.g),this.b=Bn(t.b),this}copyLinearToSRGB(t){return this.r=Ki(t.r),this.g=Ki(t.g),this.b=Ki(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=Me){return ce.fromWorkingColorSpace(Be.copy(this),t),Math.round(ze(Be.r*255,0,255))*65536+Math.round(ze(Be.g*255,0,255))*256+Math.round(ze(Be.b*255,0,255))}getHexString(t=Me){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=ce.workingColorSpace){ce.fromWorkingColorSpace(Be.copy(this),e);let n=Be.r,r=Be.g,s=Be.b,a=Math.max(n,r,s),o=Math.min(n,r,s),c,l,u=(o+a)/2;if(o===a)c=0,l=0;else{let h=a-o;switch(l=u<=.5?h/(a+o):h/(2-a-o),a){case n:c=(r-s)/h+(r<s?6:0);break;case r:c=(s-n)/h+2;break;case s:c=(n-r)/h+4;break}c/=6}return t.h=c,t.s=l,t.l=u,t}getRGB(t,e=ce.workingColorSpace){return ce.fromWorkingColorSpace(Be.copy(this),e),t.r=Be.r,t.g=Be.g,t.b=Be.b,t}getStyle(t=Me){ce.fromWorkingColorSpace(Be.copy(this),t);let e=Be.r,n=Be.g,r=Be.b;return t!==Me?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${r.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(r*255)})`}offsetHSL(t,e,n){return this.getHSL(Kn),this.setHSL(Kn.h+t,Kn.s+e,Kn.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Kn),t.getHSL(Qs);let n=ra(Kn.h,Qs.h,e),r=ra(Kn.s,Qs.s,e),s=ra(Kn.l,Qs.l,e);return this.setHSL(n,r,s),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,r=this.b,s=t.elements;return this.r=s[0]*e+s[3]*n+s[6]*r,this.g=s[1]*e+s[4]*n+s[7]*r,this.b=s[2]*e+s[5]*n+s[8]*r,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Be=new Jt;Jt.NAMES=Xl;fu=0,ni=class extends ei{static get type(){return"Material"}get type(){return this.constructor.type}set type(t){}constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:fu++}),this.uuid=us(),this.name="",this.blending=Zi,this.side=ti,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Fa,this.blendDst=Oa,this.blendEquation=mi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Jt(0,0,0),this.blendAlpha=0,this.depthFunc=ji,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Ic,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Pi,this.stencilZFail=Pi,this.stencilZPass=Pi,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){console.warn(`THREE.Material: parameter '${e}' has value of undefined.`);continue}let r=this[e];if(r===void 0){console.warn(`THREE.Material: '${e}' is not a property of THREE.${this.type}.`);continue}r&&r.isColor?r.set(n):r&&r.isVector3&&n&&n.isVector3?r.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.6,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,this.name!==""&&(n.name=this.name),this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&this.emissiveIntensity!==1&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(n.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.shadowSide!==null&&(n.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),this.blending!==Zi&&(n.blending=this.blending),this.side!==ti&&(n.side=this.side),this.vertexColors===!0&&(n.vertexColors=!0),this.opacity<1&&(n.opacity=this.opacity),this.transparent===!0&&(n.transparent=!0),this.blendSrc!==Fa&&(n.blendSrc=this.blendSrc),this.blendDst!==Oa&&(n.blendDst=this.blendDst),this.blendEquation!==mi&&(n.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(n.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(n.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(n.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(n.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(n.blendAlpha=this.blendAlpha),this.depthFunc!==ji&&(n.depthFunc=this.depthFunc),this.depthTest===!1&&(n.depthTest=this.depthTest),this.depthWrite===!1&&(n.depthWrite=this.depthWrite),this.colorWrite===!1&&(n.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(n.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==Ic&&(n.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(n.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(n.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==Pi&&(n.stencilFail=this.stencilFail),this.stencilZFail!==Pi&&(n.stencilZFail=this.stencilZFail),this.stencilZPass!==Pi&&(n.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(n.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(n.rotation=this.rotation),this.polygonOffset===!0&&(n.polygonOffset=!0),this.polygonOffsetFactor!==0&&(n.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(n.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(n.linewidth=this.linewidth),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.dithering===!0&&(n.dithering=!0),this.alphaTest>0&&(n.alphaTest=this.alphaTest),this.alphaHash===!0&&(n.alphaHash=!0),this.alphaToCoverage===!0&&(n.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(n.premultipliedAlpha=!0),this.forceSinglePass===!0&&(n.forceSinglePass=!0),this.wireframe===!0&&(n.wireframe=!0),this.wireframeLinewidth>1&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(n.flatShading=!0),this.visible===!1&&(n.visible=!1),this.toneMapped===!1&&(n.toneMapped=!1),this.fog===!1&&(n.fog=!1),Object.keys(this.userData).length>0&&(n.userData=this.userData);function r(s){let a=[];for(let o in s){let c=s[o];delete c.metadata,a.push(c)}return a}if(e){let s=r(t.textures),a=r(t.images);s.length>0&&(n.textures=s),a.length>0&&(n.images=a)}return n}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let r=e.length;n=new Array(r);for(let s=0;s!==r;++s)n[s]=e[s].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}onBuild(){console.warn("Material: onBuild() has been removed.")}},qe=class extends ni{static get type(){return"MeshBasicMaterial"}constructor(t){super(),this.isMeshBasicMaterial=!0,this.color=new Jt(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new je,this.combine=oc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},we=new V,tr=new Dt,Ne=class{constructor(t,e,n=!1){if(Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Pc,this.updateRanges=[],this.gpuType=An,this.version=0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let r=0,s=this.itemSize;r<s;r++)this.array[t+r]=e.array[n+r];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)tr.fromBufferAttribute(this,e),tr.applyMatrix3(t),this.setXY(e,tr.x,tr.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)we.fromBufferAttribute(this,e),we.applyMatrix3(t),this.setXYZ(e,we.x,we.y,we.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)we.fromBufferAttribute(this,e),we.applyMatrix4(t),this.setXYZ(e,we.x,we.y,we.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)we.fromBufferAttribute(this,e),we.applyNormalMatrix(t),this.setXYZ(e,we.x,we.y,we.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)we.fromBufferAttribute(this,e),we.transformDirection(t),this.setXYZ(e,we.x,we.y,we.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=xs(n,this.array)),n}setComponent(t,e,n){return this.normalized&&(n=Ke(n,this.array)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=xs(e,this.array)),e}setX(t,e){return this.normalized&&(e=Ke(e,this.array)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=xs(e,this.array)),e}setY(t,e){return this.normalized&&(e=Ke(e,this.array)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=xs(e,this.array)),e}setZ(t,e){return this.normalized&&(e=Ke(e,this.array)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=xs(e,this.array)),e}setW(t,e){return this.normalized&&(e=Ke(e,this.array)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=Ke(e,this.array),n=Ke(n,this.array)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,r){return t*=this.itemSize,this.normalized&&(e=Ke(e,this.array),n=Ke(n,this.array),r=Ke(r,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=r,this}setXYZW(t,e,n,r,s){return t*=this.itemSize,this.normalized&&(e=Ke(e,this.array),n=Ke(n,this.array),r=Ke(r,this.array),s=Ke(s,this.array)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=r,this.array[t+3]=s,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(t.name=this.name),this.usage!==Pc&&(t.usage=this.usage),t}},Rr=class extends Ne{constructor(t,e,n){super(new Uint16Array(t),e,n)}},Cr=class extends Ne{constructor(t,e,n){super(new Uint32Array(t),e,n)}},he=class extends Ne{constructor(t,e,n){super(new Float32Array(t),e,n)}},pu=0,dn=new me,ba=new Xe,Hi=new V,an=new Hn,bs=new Hn,Le=new V,Ye=class i extends ei{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:pu++}),this.uuid=us(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Wl(t)?Cr:Rr)(t,1):this.index=t,this}setIndirect(t){return this.indirect=t,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let s=new te().getNormalMatrix(t);n.applyNormalMatrix(s),n.needsUpdate=!0}let r=this.attributes.tangent;return r!==void 0&&(r.transformDirection(t),r.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(t){return dn.makeRotationFromQuaternion(t),this.applyMatrix4(dn),this}rotateX(t){return dn.makeRotationX(t),this.applyMatrix4(dn),this}rotateY(t){return dn.makeRotationY(t),this.applyMatrix4(dn),this}rotateZ(t){return dn.makeRotationZ(t),this.applyMatrix4(dn),this}translate(t,e,n){return dn.makeTranslation(t,e,n),this.applyMatrix4(dn),this}scale(t,e,n){return dn.makeScale(t,e,n),this.applyMatrix4(dn),this}lookAt(t){return ba.lookAt(t),ba.updateMatrix(),this.applyMatrix4(ba.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Hi).negate(),this.translate(Hi.x,Hi.y,Hi.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let r=0,s=t.length;r<s;r++){let a=t[r];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new he(n,3))}else{for(let n=0,r=e.count;n<r;n++){let s=t[n];e.setXYZ(n,s.x,s.y,s.z||0)}t.length>e.count&&console.warn("THREE.BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Hn);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new V(-1/0,-1/0,-1/0),new V(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,r=e.length;n<r;n++){let s=e[n];an.setFromBufferAttribute(s),this.morphTargetsRelative?(Le.addVectors(this.boundingBox.min,an.min),this.boundingBox.expandByPoint(Le),Le.addVectors(this.boundingBox.max,an.max),this.boundingBox.expandByPoint(Le)):(this.boundingBox.expandByPoint(an.min),this.boundingBox.expandByPoint(an.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new yi);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new V,1/0);return}if(t){let n=this.boundingSphere.center;if(an.setFromBufferAttribute(t),e)for(let s=0,a=e.length;s<a;s++){let o=e[s];bs.setFromBufferAttribute(o),this.morphTargetsRelative?(Le.addVectors(an.min,bs.min),an.expandByPoint(Le),Le.addVectors(an.max,bs.max),an.expandByPoint(Le)):(an.expandByPoint(bs.min),an.expandByPoint(bs.max))}an.getCenter(n);let r=0;for(let s=0,a=t.count;s<a;s++)Le.fromBufferAttribute(t,s),r=Math.max(r,n.distanceToSquared(Le));if(e)for(let s=0,a=e.length;s<a;s++){let o=e[s],c=this.morphTargetsRelative;for(let l=0,u=o.count;l<u;l++)Le.fromBufferAttribute(o,l),c&&(Hi.fromBufferAttribute(t,l),Le.add(Hi)),r=Math.max(r,n.distanceToSquared(Le))}this.boundingSphere.radius=Math.sqrt(r),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,r=e.normal,s=e.uv;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new Ne(new Float32Array(4*n.count),4));let a=this.getAttribute("tangent"),o=[],c=[];for(let L=0;L<n.count;L++)o[L]=new V,c[L]=new V;let l=new V,u=new V,h=new V,d=new Dt,p=new Dt,g=new Dt,v=new V,m=new V;function f(L,E,S){l.fromBufferAttribute(n,L),u.fromBufferAttribute(n,E),h.fromBufferAttribute(n,S),d.fromBufferAttribute(s,L),p.fromBufferAttribute(s,E),g.fromBufferAttribute(s,S),u.sub(l),h.sub(l),p.sub(d),g.sub(d);let C=1/(p.x*g.y-g.x*p.y);isFinite(C)&&(v.copy(u).multiplyScalar(g.y).addScaledVector(h,-p.y).multiplyScalar(C),m.copy(h).multiplyScalar(p.x).addScaledVector(u,-g.x).multiplyScalar(C),o[L].add(v),o[E].add(v),o[S].add(v),c[L].add(m),c[E].add(m),c[S].add(m))}let w=this.groups;w.length===0&&(w=[{start:0,count:t.count}]);for(let L=0,E=w.length;L<E;++L){let S=w[L],C=S.start,tt=S.count;for(let U=C,Y=C+tt;U<Y;U+=3)f(t.getX(U+0),t.getX(U+1),t.getX(U+2))}let b=new V,x=new V,N=new V,R=new V;function T(L){N.fromBufferAttribute(r,L),R.copy(N);let E=o[L];b.copy(E),b.sub(N.multiplyScalar(N.dot(E))).normalize(),x.crossVectors(R,E);let C=x.dot(c[L])<0?-1:1;a.setXYZW(L,b.x,b.y,b.z,C)}for(let L=0,E=w.length;L<E;++L){let S=w[L],C=S.start,tt=S.count;for(let U=C,Y=C+tt;U<Y;U+=3)T(t.getX(U+0)),T(t.getX(U+1)),T(t.getX(U+2))}}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0)n=new Ne(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let d=0,p=n.count;d<p;d++)n.setXYZ(d,0,0,0);let r=new V,s=new V,a=new V,o=new V,c=new V,l=new V,u=new V,h=new V;if(t)for(let d=0,p=t.count;d<p;d+=3){let g=t.getX(d+0),v=t.getX(d+1),m=t.getX(d+2);r.fromBufferAttribute(e,g),s.fromBufferAttribute(e,v),a.fromBufferAttribute(e,m),u.subVectors(a,s),h.subVectors(r,s),u.cross(h),o.fromBufferAttribute(n,g),c.fromBufferAttribute(n,v),l.fromBufferAttribute(n,m),o.add(u),c.add(u),l.add(u),n.setXYZ(g,o.x,o.y,o.z),n.setXYZ(v,c.x,c.y,c.z),n.setXYZ(m,l.x,l.y,l.z)}else for(let d=0,p=e.count;d<p;d+=3)r.fromBufferAttribute(e,d+0),s.fromBufferAttribute(e,d+1),a.fromBufferAttribute(e,d+2),u.subVectors(a,s),h.subVectors(r,s),u.cross(h),n.setXYZ(d+0,u.x,u.y,u.z),n.setXYZ(d+1,u.x,u.y,u.z),n.setXYZ(d+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)Le.fromBufferAttribute(t,e),Le.normalize(),t.setXYZ(e,Le.x,Le.y,Le.z)}toNonIndexed(){function t(o,c){let l=o.array,u=o.itemSize,h=o.normalized,d=new l.constructor(c.length*u),p=0,g=0;for(let v=0,m=c.length;v<m;v++){o.isInterleavedBufferAttribute?p=c[v]*o.data.stride+o.offset:p=c[v]*u;for(let f=0;f<u;f++)d[g++]=l[p++]}return new Ne(d,u,h)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new i,n=this.index.array,r=this.attributes;for(let o in r){let c=r[o],l=t(c,n);e.setAttribute(o,l)}let s=this.morphAttributes;for(let o in s){let c=[],l=s[o];for(let u=0,h=l.length;u<h;u++){let d=l[u],p=t(d,n);c.push(p)}e.morphAttributes[o]=c}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];e.addGroup(l.start,l.count,l.materialIndex)}return e}toJSON(){let t={metadata:{version:4.6,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.type,this.name!==""&&(t.name=this.name),Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(t[l]=c[l]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let c in n){let l=n[c];t.data.attributes[c]=l.toJSON(t.data)}let r={},s=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],u=[];for(let h=0,d=l.length;h<d;h++){let p=l[h];u.push(p.toJSON(t.data))}u.length>0&&(r[c]=u,s=!0)}s&&(t.data.morphAttributes=r,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere={center:o.center.toArray(),radius:o.radius}),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone(e));let r=t.attributes;for(let l in r){let u=r[l];this.setAttribute(l,u.clone(e))}let s=t.morphAttributes;for(let l in s){let u=[],h=s[l];for(let d=0,p=h.length;d<p;d++)u.push(h[d].clone(e));this.morphAttributes[l]=u}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let l=0,u=a.length;l<u;l++){let h=a[l];this.addGroup(h.start,h.count,h.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=t.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},Zc=new me,hi=new To,er=new yi,Jc=new V,nr=new V,ir=new V,sr=new V,Ea=new V,rr=new V,Kc=new V,ar=new V,qt=class extends Xe{constructor(t=new Ye,e=new qe){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=t.morphTargetInfluences.slice()),t.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary)),this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let r=e[n[0]];if(r!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let s=0,a=r.length;s<a;s++){let o=r[s].name||String(s);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=s}}}}getVertexPosition(t,e){let n=this.geometry,r=n.attributes.position,s=n.morphAttributes.position,a=n.morphTargetsRelative;e.fromBufferAttribute(r,t);let o=this.morphTargetInfluences;if(s&&o){rr.set(0,0,0);for(let c=0,l=s.length;c<l;c++){let u=o[c],h=s[c];u!==0&&(Ea.fromBufferAttribute(h,t),a?rr.addScaledVector(Ea,u):rr.addScaledVector(Ea.sub(e),u))}e.add(rr)}return e}raycast(t,e){let n=this.geometry,r=this.material,s=this.matrixWorld;r!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),er.copy(n.boundingSphere),er.applyMatrix4(s),hi.copy(t.ray).recast(t.near),!(er.containsPoint(hi.origin)===!1&&(hi.intersectSphere(er,Jc)===null||hi.origin.distanceToSquared(Jc)>(t.far-t.near)**2))&&(Zc.copy(s).invert(),hi.copy(t.ray).applyMatrix4(Zc),!(n.boundingBox!==null&&hi.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,hi)))}_computeIntersections(t,e,n){let r,s=this.geometry,a=this.material,o=s.index,c=s.attributes.position,l=s.attributes.uv,u=s.attributes.uv1,h=s.attributes.normal,d=s.groups,p=s.drawRange;if(o!==null)if(Array.isArray(a))for(let g=0,v=d.length;g<v;g++){let m=d[g],f=a[m.materialIndex],w=Math.max(m.start,p.start),b=Math.min(o.count,Math.min(m.start+m.count,p.start+p.count));for(let x=w,N=b;x<N;x+=3){let R=o.getX(x),T=o.getX(x+1),L=o.getX(x+2);r=or(this,f,t,n,l,u,h,R,T,L),r&&(r.faceIndex=Math.floor(x/3),r.face.materialIndex=m.materialIndex,e.push(r))}}else{let g=Math.max(0,p.start),v=Math.min(o.count,p.start+p.count);for(let m=g,f=v;m<f;m+=3){let w=o.getX(m),b=o.getX(m+1),x=o.getX(m+2);r=or(this,a,t,n,l,u,h,w,b,x),r&&(r.faceIndex=Math.floor(m/3),e.push(r))}}else if(c!==void 0)if(Array.isArray(a))for(let g=0,v=d.length;g<v;g++){let m=d[g],f=a[m.materialIndex],w=Math.max(m.start,p.start),b=Math.min(c.count,Math.min(m.start+m.count,p.start+p.count));for(let x=w,N=b;x<N;x+=3){let R=x,T=x+1,L=x+2;r=or(this,f,t,n,l,u,h,R,T,L),r&&(r.faceIndex=Math.floor(x/3),r.face.materialIndex=m.materialIndex,e.push(r))}}else{let g=Math.max(0,p.start),v=Math.min(c.count,p.start+p.count);for(let m=g,f=v;m<f;m+=3){let w=m,b=m+1,x=m+2;r=or(this,a,t,n,l,u,h,w,b,x),r&&(r.faceIndex=Math.floor(m/3),e.push(r))}}}};Mi=class i extends Ye{constructor(t=1,e=1,n=1,r=1,s=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:r,heightSegments:s,depthSegments:a};let o=this;r=Math.floor(r),s=Math.floor(s),a=Math.floor(a);let c=[],l=[],u=[],h=[],d=0,p=0;g("z","y","x",-1,-1,n,e,t,a,s,0),g("z","y","x",1,-1,n,e,-t,a,s,1),g("x","z","y",1,1,t,n,e,r,a,2),g("x","z","y",1,-1,t,n,-e,r,a,3),g("x","y","z",1,-1,t,e,n,r,s,4),g("x","y","z",-1,-1,t,e,-n,r,s,5),this.setIndex(c),this.setAttribute("position",new he(l,3)),this.setAttribute("normal",new he(u,3)),this.setAttribute("uv",new he(h,2));function g(v,m,f,w,b,x,N,R,T,L,E){let S=x/T,C=N/L,tt=x/2,U=N/2,Y=R/2,X=T+1,$=L+1,ot=0,W=0,mt=new V;for(let Tt=0;Tt<$;Tt++){let yt=Tt*C-U;for(let kt=0;kt<X;kt++){let Ut=kt*S-tt;mt[v]=Ut*w,mt[m]=yt*b,mt[f]=Y,l.push(mt.x,mt.y,mt.z),mt[v]=0,mt[m]=0,mt[f]=R>0?1:-1,u.push(mt.x,mt.y,mt.z),h.push(kt/T),h.push(1-Tt/L),ot+=1}}for(let Tt=0;Tt<L;Tt++)for(let yt=0;yt<T;yt++){let kt=d+yt+X*Tt,Ut=d+yt+X*(Tt+1),rt=d+(yt+1)+X*(Tt+1),pt=d+(yt+1)+X*Tt;c.push(kt,Ut,pt),c.push(Ut,rt,pt),W+=6}o.addGroup(p,W,E),p+=W,d+=ot}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};_u={clone:is,merge:Ge},vu=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,xu=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Qe=class extends ni{static get type(){return"ShaderMaterial"}constructor(t){super(),this.isShaderMaterial=!0,this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=vu,this.fragmentShader=xu,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=is(t.uniforms),this.uniformsGroups=gu(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let r in this.uniforms){let a=this.uniforms[r].value;a&&a.isTexture?e.uniforms[r]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[r]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[r]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[r]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[r]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[r]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[r]={type:"m4",value:a.toArray()}:e.uniforms[r]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let r in this.extensions)this.extensions[r]===!0&&(n[r]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}},Ir=class extends Xe{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new me,this.projectionMatrix=new me,this.projectionMatrixInverse=new me,this.coordinateSystem=On}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(t,e){super.updateWorldMatrix(t,e),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},$n=new V,$c=new Dt,jc=new Dt,We=class extends Ir{constructor(t=50,e=1,n=.1,r=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=r,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=So*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(sa*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return So*2*Math.atan(Math.tan(sa*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){$n.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set($n.x,$n.y).multiplyScalar(-t/$n.z),$n.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set($n.x,$n.y).multiplyScalar(-t/$n.z)}getViewSize(t,e){return this.getViewBounds(t,$c,jc),e.subVectors(jc,$c)}setViewOffset(t,e,n,r,s,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=r,this.view.width=s,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(sa*.5*this.fov)/this.zoom,n=2*e,r=this.aspect*n,s=-.5*r,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;s+=a.offsetX*r/c,e-=a.offsetY*n/l,r*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(s+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(s,s+r,e,e-n,t,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},Vi=-90,Gi=1,Ao=class extends Xe{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let r=new We(Vi,Gi,t,e);r.layers=this.layers,this.add(r);let s=new We(Vi,Gi,t,e);s.layers=this.layers,this.add(s);let a=new We(Vi,Gi,t,e);a.layers=this.layers,this.add(a);let o=new We(Vi,Gi,t,e);o.layers=this.layers,this.add(o);let c=new We(Vi,Gi,t,e);c.layers=this.layers,this.add(c);let l=new We(Vi,Gi,t,e);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,r,s,a,o,c]=e;for(let l of e)this.remove(l);if(t===On)n.up.set(0,1,0),n.lookAt(1,0,0),r.up.set(0,1,0),r.lookAt(-1,0,0),s.up.set(0,0,-1),s.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(t===br)n.up.set(0,-1,0),n.lookAt(-1,0,0),r.up.set(0,-1,0),r.lookAt(1,0,0),s.up.set(0,0,1),s.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let l of e)this.add(l),l.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:r}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[s,a,o,c,l,u]=this.children,h=t.getRenderTarget(),d=t.getActiveCubeFace(),p=t.getActiveMipmapLevel(),g=t.xr.enabled;t.xr.enabled=!1;let v=n.texture.generateMipmaps;n.texture.generateMipmaps=!1,t.setRenderTarget(n,0,r),t.render(e,s),t.setRenderTarget(n,1,r),t.render(e,a),t.setRenderTarget(n,2,r),t.render(e,o),t.setRenderTarget(n,3,r),t.render(e,c),t.setRenderTarget(n,4,r),t.render(e,l),n.texture.generateMipmaps=v,t.setRenderTarget(n,5,r),t.render(e,u),t.setRenderTarget(h,d,p),t.xr.enabled=g,n.texture.needsPMREMUpdate=!0}},Pr=class extends ke{constructor(t,e,n,r,s,a,o,c,l,u){t=t!==void 0?t:[],e=e!==void 0?e:Qi,super(t,e,n,r,s,a,o,c,l,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},Ro=class extends kn{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},r=[n,n,n,n,n,n];this.texture=new Pr(r,e.mapping,e.wrapS,e.wrapT,e.magFilter,e.minFilter,e.format,e.type,e.anisotropy,e.colorSpace),this.texture.isRenderTargetTexture=!0,this.texture.generateMipmaps=e.generateMipmaps!==void 0?e.generateMipmaps:!1,this.texture.minFilter=e.minFilter!==void 0?e.minFilter:Tn}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},r=new Mi(5,5,5),s=new Qe({name:"CubemapFromEquirect",uniforms:is(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:De,blending:jn});s.uniforms.tEquirect.value=e;let a=new qt(r,s),o=e.minFilter;return e.minFilter===Fn&&(e.minFilter=Tn),new Ao(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e,n,r){let s=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,r);t.setRenderTarget(s)}},wa=new V,yu=new V,Mu=new te,Dn=class{constructor(t=new V(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,r){return this.normal.set(t,e,n),this.constant=r,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let r=wa.subVectors(n,e).cross(yu.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(r,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e){let n=t.delta(wa),r=this.normal.dot(n);if(r===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let s=-(t.start.dot(this.normal)+this.constant)/r;return s<0||s>1?null:e.copy(t.start).addScaledVector(n,s)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||Mu.getNormalMatrix(t),r=this.coplanarPoint(wa).applyMatrix4(t),s=this.normal.applyMatrix3(n).normalize();return this.constant=-r.dot(s),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}},ui=new yi,cr=new V,Ds=class{constructor(t=new Dn,e=new Dn,n=new Dn,r=new Dn,s=new Dn,a=new Dn){this.planes=[t,e,n,r,s,a]}set(t,e,n,r,s,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(r),o[4].copy(s),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=On){let n=this.planes,r=t.elements,s=r[0],a=r[1],o=r[2],c=r[3],l=r[4],u=r[5],h=r[6],d=r[7],p=r[8],g=r[9],v=r[10],m=r[11],f=r[12],w=r[13],b=r[14],x=r[15];if(n[0].setComponents(c-s,d-l,m-p,x-f).normalize(),n[1].setComponents(c+s,d+l,m+p,x+f).normalize(),n[2].setComponents(c+a,d+u,m+g,x+w).normalize(),n[3].setComponents(c-a,d-u,m-g,x-w).normalize(),n[4].setComponents(c-o,d-h,m-v,x-b).normalize(),e===On)n[5].setComponents(c+o,d+h,m+v,x+b).normalize();else if(e===br)n[5].setComponents(o,h,v,b).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),ui.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),ui.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(ui)}intersectsSprite(t){return ui.center.set(0,0,0),ui.radius=.7071067811865476,ui.applyMatrix4(t.matrixWorld),this.intersectsSphere(ui)}intersectsSphere(t){let e=this.planes,n=t.center,r=-t.radius;for(let s=0;s<6;s++)if(e[s].distanceToPoint(n)<r)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let r=e[n];if(cr.x=r.normal.x>0?t.max.x:t.min.x,cr.y=r.normal.y>0?t.max.y:t.min.y,cr.z=r.normal.z>0?t.max.z:t.min.z,r.distanceToPoint(cr)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};Fe=class i extends Ye{constructor(t=1,e=1,n=1,r=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:r};let s=t/2,a=e/2,o=Math.floor(n),c=Math.floor(r),l=o+1,u=c+1,h=t/o,d=e/c,p=[],g=[],v=[],m=[];for(let f=0;f<u;f++){let w=f*d-a;for(let b=0;b<l;b++){let x=b*h-s;g.push(x,-w,0),v.push(0,0,1),m.push(b/o),m.push(1-f/c)}}for(let f=0;f<c;f++)for(let w=0;w<o;w++){let b=w+l*f,x=w+l*(f+1),N=w+1+l*(f+1),R=w+1+l*f;p.push(b,x,R),p.push(x,N,R)}this.setIndex(p),this.setAttribute("position",new he(g,3)),this.setAttribute("normal",new he(v,3)),this.setAttribute("uv",new he(m,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.widthSegments,t.heightSegments)}},bu=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Eu=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,wu=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Tu=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Au=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Ru=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Cu=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	reflectedLight.indirectDiffuse *= ambientOcclusion;
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		reflectedLight.indirectSpecular *= computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
	#endif
#endif`,Iu=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Pu=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec3 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 ).rgb;
	}
#endif`,Lu=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Uu=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Du=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Nu=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,Fu=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Ou=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,Bu=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,zu=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,ku=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Hu=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Vu=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,Gu=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,Wu=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec3 vColor;
#endif`,Xu=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif
#ifdef USE_BATCHING_COLOR
	vec3 batchingColor = getBatchingColor( getIndirectIndex( gl_DrawID ) );
	vColor.xyz *= batchingColor.xyz;
#endif`,qu=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
vec3 inverseTransformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( vec4( dir, 0.0 ) * matrix ).xyz );
}
mat3 transposeMat3( const in mat3 m ) {
	mat3 tmp;
	tmp[ 0 ] = vec3( m[ 0 ].x, m[ 1 ].x, m[ 2 ].x );
	tmp[ 1 ] = vec3( m[ 0 ].y, m[ 1 ].y, m[ 2 ].y );
	tmp[ 2 ] = vec3( m[ 0 ].z, m[ 1 ].z, m[ 2 ].z );
	return tmp;
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,Yu=`#ifdef ENVMAP_TYPE_CUBE_UV
	#define cubeUV_minMipLevel 4.0
	#define cubeUV_minTileSize 16.0
	float getFace( vec3 direction ) {
		vec3 absDirection = abs( direction );
		float face = - 1.0;
		if ( absDirection.x > absDirection.z ) {
			if ( absDirection.x > absDirection.y )
				face = direction.x > 0.0 ? 0.0 : 3.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		} else {
			if ( absDirection.z > absDirection.y )
				face = direction.z > 0.0 ? 2.0 : 5.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		}
		return face;
	}
	vec2 getUV( vec3 direction, float face ) {
		vec2 uv;
		if ( face == 0.0 ) {
			uv = vec2( direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 1.0 ) {
			uv = vec2( - direction.x, - direction.z ) / abs( direction.y );
		} else if ( face == 2.0 ) {
			uv = vec2( - direction.x, direction.y ) / abs( direction.z );
		} else if ( face == 3.0 ) {
			uv = vec2( - direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 4.0 ) {
			uv = vec2( - direction.x, direction.z ) / abs( direction.y );
		} else {
			uv = vec2( direction.x, direction.y ) / abs( direction.z );
		}
		return 0.5 * ( uv + 1.0 );
	}
	vec3 bilinearCubeUV( sampler2D envMap, vec3 direction, float mipInt ) {
		float face = getFace( direction );
		float filterInt = max( cubeUV_minMipLevel - mipInt, 0.0 );
		mipInt = max( mipInt, cubeUV_minMipLevel );
		float faceSize = exp2( mipInt );
		highp vec2 uv = getUV( direction, face ) * ( faceSize - 2.0 ) + 1.0;
		if ( face > 2.0 ) {
			uv.y += faceSize;
			face -= 3.0;
		}
		uv.x += face * faceSize;
		uv.x += filterInt * 3.0 * cubeUV_minTileSize;
		uv.y += 4.0 * ( exp2( CUBEUV_MAX_MIP ) - faceSize );
		uv.x *= CUBEUV_TEXEL_WIDTH;
		uv.y *= CUBEUV_TEXEL_HEIGHT;
		#ifdef texture2DGradEXT
			return texture2DGradEXT( envMap, uv, vec2( 0.0 ), vec2( 0.0 ) ).rgb;
		#else
			return texture2D( envMap, uv ).rgb;
		#endif
	}
	#define cubeUV_r0 1.0
	#define cubeUV_m0 - 2.0
	#define cubeUV_r1 0.8
	#define cubeUV_m1 - 1.0
	#define cubeUV_r4 0.4
	#define cubeUV_m4 2.0
	#define cubeUV_r5 0.305
	#define cubeUV_m5 3.0
	#define cubeUV_r6 0.21
	#define cubeUV_m6 4.0
	float roughnessToMip( float roughness ) {
		float mip = 0.0;
		if ( roughness >= cubeUV_r1 ) {
			mip = ( cubeUV_r0 - roughness ) * ( cubeUV_m1 - cubeUV_m0 ) / ( cubeUV_r0 - cubeUV_r1 ) + cubeUV_m0;
		} else if ( roughness >= cubeUV_r4 ) {
			mip = ( cubeUV_r1 - roughness ) * ( cubeUV_m4 - cubeUV_m1 ) / ( cubeUV_r1 - cubeUV_r4 ) + cubeUV_m1;
		} else if ( roughness >= cubeUV_r5 ) {
			mip = ( cubeUV_r4 - roughness ) * ( cubeUV_m5 - cubeUV_m4 ) / ( cubeUV_r4 - cubeUV_r5 ) + cubeUV_m4;
		} else if ( roughness >= cubeUV_r6 ) {
			mip = ( cubeUV_r5 - roughness ) * ( cubeUV_m6 - cubeUV_m5 ) / ( cubeUV_r5 - cubeUV_r6 ) + cubeUV_m5;
		} else {
			mip = - 2.0 * log2( 1.16 * roughness );		}
		return mip;
	}
	vec4 textureCubeUV( sampler2D envMap, vec3 sampleDir, float roughness ) {
		float mip = clamp( roughnessToMip( roughness ), cubeUV_m0, CUBEUV_MAX_MIP );
		float mipF = fract( mip );
		float mipInt = floor( mip );
		vec3 color0 = bilinearCubeUV( envMap, sampleDir, mipInt );
		if ( mipF == 0.0 ) {
			return vec4( color0, 1.0 );
		} else {
			vec3 color1 = bilinearCubeUV( envMap, sampleDir, mipInt + 1.0 );
			return vec4( mix( color0, color1, mipF ), 1.0 );
		}
	}
#endif`,Zu=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
	#ifdef FLIP_SIDED
		transformedTangent = - transformedTangent;
	#endif
#endif`,Ju=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,Ku=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,$u=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,ju=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,Qu="gl_FragColor = linearToOutputTexel( gl_FragColor );",td=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,ed=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * vec3( flipEnvMap * reflectVec.x, reflectVec.yz ) );
	#else
		vec4 envColor = vec4( 0.0 );
	#endif
	#ifdef ENVMAP_BLENDING_MULTIPLY
		outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_MIX )
		outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_ADD )
		outgoingLight += envColor.xyz * specularStrength * reflectivity;
	#endif
#endif`,nd=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	uniform mat3 envMapRotation;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,id=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,sd=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,rd=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,ad=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,od=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,cd=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,ld=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,hd=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( texture2D( gradientMap, coord ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,ud=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,dd=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,fd=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,pd=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
#if defined( USE_LIGHT_PROBES )
	uniform vec3 lightProbe[ 9 ];
#endif
vec3 shGetIrradianceAt( in vec3 normal, in vec3 shCoefficients[ 9 ] ) {
	float x = normal.x, y = normal.y, z = normal.z;
	vec3 result = shCoefficients[ 0 ] * 0.886227;
	result += shCoefficients[ 1 ] * 2.0 * 0.511664 * y;
	result += shCoefficients[ 2 ] * 2.0 * 0.511664 * z;
	result += shCoefficients[ 3 ] * 2.0 * 0.511664 * x;
	result += shCoefficients[ 4 ] * 2.0 * 0.429043 * x * y;
	result += shCoefficients[ 5 ] * 2.0 * 0.429043 * y * z;
	result += shCoefficients[ 6 ] * ( 0.743125 * z * z - 0.247708 );
	result += shCoefficients[ 7 ] * 2.0 * 0.429043 * x * z;
	result += shCoefficients[ 8 ] * 0.429043 * ( x * x - y * y );
	return result;
}
vec3 getLightProbeIrradiance( const in vec3 lightProbe[ 9 ], const in vec3 normal ) {
	vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
	vec3 irradiance = shGetIrradianceAt( worldNormal, lightProbe );
	return irradiance;
}
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
#endif`,md=`#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * worldNormal, 1.0 );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, roughness * roughness) );
			reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_CUBE_UV
				vec3 bentNormal = cross( bitangent, viewDir );
				bentNormal = normalize( cross( bentNormal, bitangent ) );
				bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
				return getIBLRadiance( viewDir, bentNormal, roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
#endif`,gd=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,_d=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,vd=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,xd=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,yd=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb * ( 1.0 - metalnessFactor );
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.0525 );material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = mix( min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = mix( vec3( 0.04 ), diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.0525 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.07, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Md=`struct PhysicalMaterial {
	vec3 diffuseColor;
	float roughness;
	vec3 specularColor;
	float specularF90;
	float dispersion;
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		float v = 0.5 / ( gv + gl );
		return saturate(v);
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = material.clearcoatRoughness;
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColor;
	float f90 = material.specularF90;
	float roughness = material.roughness;
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float V = V_GGX_SmithCorrelated_Anisotropic( material.alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( material.alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transposeMat3( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float a = roughness < 0.25 ? -339.2 * r2 + 161.4 * roughness - 25.9 : -8.48 * r2 + 14.3 * roughness - 9.95;
	float b = roughness < 0.25 ? 44.0 * r2 - 23.7 * roughness + 3.26 : 1.97 * r2 - 3.27 * roughness + 0.72;
	float DG = exp( a * dotNV + b ) + ( roughness < 0.25 ? 0.0 : 0.1 * ( roughness - 0.25 ) );
	return saturate( DG * RECIPROCAL_PI );
}
vec2 DFGApprox( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	const vec4 c0 = vec4( - 1, - 0.0275, - 0.572, 0.022 );
	const vec4 c1 = vec4( 1, 0.0425, 1.04, - 0.04 );
	vec4 r = roughness * c0 + c1;
	float a004 = min( r.x * r.x, exp2( - 9.28 * dotNV ) ) * r.x + r.y;
	vec2 fab = vec2( - 1.04, 1.04 ) * a004 + r.zw;
	return fab;
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = texture2D( ltc_1, uv );
		vec4 t2 = texture2D( ltc_2, uv );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColor * t2.x + ( vec3( 1.0 ) - material.specularColor ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseColor * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
	#endif
	reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 irradiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularIndirect += irradiance * material.sheenColor * IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
	#endif
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	vec3 cosineWeightedIrradiance = irradiance * RECIPROCAL_PI;
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.iridescence, material.iridescenceFresnel, material.roughness, singleScattering, multiScattering );
	#else
		computeMultiscattering( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.roughness, singleScattering, multiScattering );
	#endif
	vec3 totalScattering = singleScattering + multiScattering;
	vec3 diffuse = material.diffuseColor * ( 1.0 - max( max( totalScattering.r, totalScattering.g ), totalScattering.b ) );
	reflectedLight.indirectSpecular += radiance * singleScattering;
	reflectedLight.indirectSpecular += multiScattering * cosineWeightedIrradiance;
	reflectedLight.indirectDiffuse += diffuse * cosineWeightedIrradiance;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}`,Sd=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		material.iridescenceFresnel = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		material.iridescenceF0 = Schlick_to_F0( material.iridescenceFresnel, 1.0, dotNVi );
	}
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 iblIrradiance = vec3( 0.0 );
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if defined( USE_LIGHT_PROBES )
		irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );
	#endif
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	vec3 radiance = vec3( 0.0 );
	vec3 clearcoatRadiance = vec3( 0.0 );
#endif`,bd=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD ) && defined( ENVMAP_TYPE_CUBE_UV )
		iblIrradiance += getIBLIrradiance( geometryNormal );
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		radiance += getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Ed=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,wd=`#if defined( USE_LOGDEPTHBUF )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Td=`#if defined( USE_LOGDEPTHBUF )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Ad=`#ifdef USE_LOGDEPTHBUF
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Rd=`#ifdef USE_LOGDEPTHBUF
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Cd=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Id=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Pd=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Ld=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Ud=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Dd=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Nd=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Fd=`#if defined( USE_MORPHCOLORS )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Od=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Bd=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,zd=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,kd=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Hd=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Vd=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Gd=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Wd=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,Xd=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,qd=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,Yd=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Zd=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Jd=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,Kd=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,$d=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return depth * ( near - far ) - near;
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return ( near * far ) / ( ( far - near ) * depth - far );
}`,jd=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Qd=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,tf=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,ef=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,nf=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,sf=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,rf=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform sampler2D pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	float texture2DCompare( sampler2D depths, vec2 uv, float compare ) {
		return step( compare, unpackRGBAToDepth( texture2D( depths, uv ) ) );
	}
	vec2 texture2DDistribution( sampler2D shadow, vec2 uv ) {
		return unpackRGBATo2Half( texture2D( shadow, uv ) );
	}
	float VSMShadow (sampler2D shadow, vec2 uv, float compare ){
		float occlusion = 1.0;
		vec2 distribution = texture2DDistribution( shadow, uv );
		float hard_shadow = step( compare , distribution.x );
		if (hard_shadow != 1.0 ) {
			float distance = compare - distribution.x ;
			float variance = max( 0.00000, distribution.y * distribution.y );
			float softness_probability = variance / (variance + distance * distance );			softness_probability = clamp( ( softness_probability - 0.3 ) / ( 0.95 - 0.3 ), 0.0, 1.0 );			occlusion = clamp( max( hard_shadow, softness_probability ), 0.0, 1.0 );
		}
		return occlusion;
	}
	float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
		float shadow = 1.0;
		shadowCoord.xyz /= shadowCoord.w;
		shadowCoord.z += shadowBias;
		bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
		bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
		if ( frustumTest ) {
		#if defined( SHADOWMAP_TYPE_PCF )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx0 = - texelSize.x * shadowRadius;
			float dy0 = - texelSize.y * shadowRadius;
			float dx1 = + texelSize.x * shadowRadius;
			float dy1 = + texelSize.y * shadowRadius;
			float dx2 = dx0 / 2.0;
			float dy2 = dy0 / 2.0;
			float dx3 = dx1 / 2.0;
			float dy3 = dy1 / 2.0;
			shadow = (
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy1 ), shadowCoord.z )
			) * ( 1.0 / 17.0 );
		#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx = texelSize.x;
			float dy = texelSize.y;
			vec2 uv = shadowCoord.xy;
			vec2 f = fract( uv * shadowMapSize + 0.5 );
			uv -= f * texelSize;
			shadow = (
				texture2DCompare( shadowMap, uv, shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( dx, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( 0.0, dy ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + texelSize, shadowCoord.z ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, 0.0 ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 0.0 ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, dy ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( 0.0, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 0.0, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( texture2DCompare( shadowMap, uv + vec2( dx, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( dx, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( mix( texture2DCompare( shadowMap, uv + vec2( -dx, -dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, -dy ), shadowCoord.z ),
						  f.x ),
					 mix( texture2DCompare( shadowMap, uv + vec2( -dx, 2.0 * dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 2.0 * dy ), shadowCoord.z ),
						  f.x ),
					 f.y )
			) * ( 1.0 / 9.0 );
		#elif defined( SHADOWMAP_TYPE_VSM )
			shadow = VSMShadow( shadowMap, shadowCoord.xy, shadowCoord.z );
		#else
			shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );
		#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	vec2 cubeToUV( vec3 v, float texelSizeY ) {
		vec3 absV = abs( v );
		float scaleToCube = 1.0 / max( absV.x, max( absV.y, absV.z ) );
		absV *= scaleToCube;
		v *= scaleToCube * ( 1.0 - 2.0 * texelSizeY );
		vec2 planar = v.xy;
		float almostATexel = 1.5 * texelSizeY;
		float almostOne = 1.0 - almostATexel;
		if ( absV.z >= almostOne ) {
			if ( v.z > 0.0 )
				planar.x = 4.0 - v.x;
		} else if ( absV.x >= almostOne ) {
			float signX = sign( v.x );
			planar.x = v.z * signX + 2.0 * signX;
		} else if ( absV.y >= almostOne ) {
			float signY = sign( v.y );
			planar.x = v.x + 2.0 * signY + 2.0;
			planar.y = v.z * signY - 2.0;
		}
		return vec2( 0.125, 0.25 ) * planar + vec2( 0.375, 0.75 );
	}
	float getPointShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		
		float lightToPositionLength = length( lightToPosition );
		if ( lightToPositionLength - shadowCameraFar <= 0.0 && lightToPositionLength - shadowCameraNear >= 0.0 ) {
			float dp = ( lightToPositionLength - shadowCameraNear ) / ( shadowCameraFar - shadowCameraNear );			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			vec2 texelSize = vec2( 1.0 ) / ( shadowMapSize * vec2( 4.0, 2.0 ) );
			#if defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )
				vec2 offset = vec2( - 1, 1 ) * shadowRadius * texelSize.y;
				shadow = (
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxx, texelSize.y ), dp )
				) * ( 1.0 / 9.0 );
			#else
				shadow = texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp );
			#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
#endif`,af=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,of=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	vec3 shadowWorldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,cf=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,lf=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,hf=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,uf=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,df=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,ff=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,pf=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,mf=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,gf=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,_f=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = inverseTransformDirection( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseColor, material.specularColor, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,vf=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
		
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
		
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		
		#else
		
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,xf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,yf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Mf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Sf=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,bf=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Ef=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,wf=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Tf=`#ifdef ENVMAP_TYPE_CUBE
	uniform samplerCube envMap;
#elif defined( ENVMAP_TYPE_CUBE_UV )
	uniform sampler2D envMap;
#endif
uniform float flipEnvMap;
uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <cube_uv_reflection_fragment>
void main() {
	#ifdef ENVMAP_TYPE_CUBE
		vec4 texColor = textureCube( envMap, backgroundRotation * vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ) );
	#elif defined( ENVMAP_TYPE_CUBE_UV )
		vec4 texColor = textureCubeUV( envMap, backgroundRotation * vWorldDirection, backgroundBlurriness );
	#else
		vec4 texColor = vec4( 0.0, 0.0, 0.0, 1.0 );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Af=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Rf=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Cf=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,If=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	float fragCoordZ = 0.5 * vHighPrecisionZW[0] / vHighPrecisionZW[1] + 0.5;
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Pf=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Lf=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main () {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = packDepthToRGBA( dist );
}`,Uf=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Df=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Nf=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Ff=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Of=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Bf=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,zf=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,kf=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Hf=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Vf=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Gf=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,Wf=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <packing>
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( packNormalToRGB( normal ), diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Xf=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,qf=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Yf=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Zf=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <cube_uv_reflection_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
		float sheenEnergyComp = 1.0 - 0.157 * max3( material.sheenColor );
		outgoingLight = outgoingLight * sheenEnergyComp + sheenSpecularDirect + sheenSpecularIndirect;
	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Jf=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Kf=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,$f=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,jf=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Qf=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,tp=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <packing>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,ep=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,np=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,ee={alphahash_fragment:bu,alphahash_pars_fragment:Eu,alphamap_fragment:wu,alphamap_pars_fragment:Tu,alphatest_fragment:Au,alphatest_pars_fragment:Ru,aomap_fragment:Cu,aomap_pars_fragment:Iu,batching_pars_vertex:Pu,batching_vertex:Lu,begin_vertex:Uu,beginnormal_vertex:Du,bsdfs:Nu,iridescence_fragment:Fu,bumpmap_pars_fragment:Ou,clipping_planes_fragment:Bu,clipping_planes_pars_fragment:zu,clipping_planes_pars_vertex:ku,clipping_planes_vertex:Hu,color_fragment:Vu,color_pars_fragment:Gu,color_pars_vertex:Wu,color_vertex:Xu,common:qu,cube_uv_reflection_fragment:Yu,defaultnormal_vertex:Zu,displacementmap_pars_vertex:Ju,displacementmap_vertex:Ku,emissivemap_fragment:$u,emissivemap_pars_fragment:ju,colorspace_fragment:Qu,colorspace_pars_fragment:td,envmap_fragment:ed,envmap_common_pars_fragment:nd,envmap_pars_fragment:id,envmap_pars_vertex:sd,envmap_physical_pars_fragment:md,envmap_vertex:rd,fog_vertex:ad,fog_pars_vertex:od,fog_fragment:cd,fog_pars_fragment:ld,gradientmap_pars_fragment:hd,lightmap_pars_fragment:ud,lights_lambert_fragment:dd,lights_lambert_pars_fragment:fd,lights_pars_begin:pd,lights_toon_fragment:gd,lights_toon_pars_fragment:_d,lights_phong_fragment:vd,lights_phong_pars_fragment:xd,lights_physical_fragment:yd,lights_physical_pars_fragment:Md,lights_fragment_begin:Sd,lights_fragment_maps:bd,lights_fragment_end:Ed,logdepthbuf_fragment:wd,logdepthbuf_pars_fragment:Td,logdepthbuf_pars_vertex:Ad,logdepthbuf_vertex:Rd,map_fragment:Cd,map_pars_fragment:Id,map_particle_fragment:Pd,map_particle_pars_fragment:Ld,metalnessmap_fragment:Ud,metalnessmap_pars_fragment:Dd,morphinstance_vertex:Nd,morphcolor_vertex:Fd,morphnormal_vertex:Od,morphtarget_pars_vertex:Bd,morphtarget_vertex:zd,normal_fragment_begin:kd,normal_fragment_maps:Hd,normal_pars_fragment:Vd,normal_pars_vertex:Gd,normal_vertex:Wd,normalmap_pars_fragment:Xd,clearcoat_normal_fragment_begin:qd,clearcoat_normal_fragment_maps:Yd,clearcoat_pars_fragment:Zd,iridescence_pars_fragment:Jd,opaque_fragment:Kd,packing:$d,premultiplied_alpha_fragment:jd,project_vertex:Qd,dithering_fragment:tf,dithering_pars_fragment:ef,roughnessmap_fragment:nf,roughnessmap_pars_fragment:sf,shadowmap_pars_fragment:rf,shadowmap_pars_vertex:af,shadowmap_vertex:of,shadowmask_pars_fragment:cf,skinbase_vertex:lf,skinning_pars_vertex:hf,skinning_vertex:uf,skinnormal_vertex:df,specularmap_fragment:ff,specularmap_pars_fragment:pf,tonemapping_fragment:mf,tonemapping_pars_fragment:gf,transmission_fragment:_f,transmission_pars_fragment:vf,uv_pars_fragment:xf,uv_pars_vertex:yf,uv_vertex:Mf,worldpos_vertex:Sf,background_vert:bf,background_frag:Ef,backgroundCube_vert:wf,backgroundCube_frag:Tf,cube_vert:Af,cube_frag:Rf,depth_vert:Cf,depth_frag:If,distanceRGBA_vert:Pf,distanceRGBA_frag:Lf,equirect_vert:Uf,equirect_frag:Df,linedashed_vert:Nf,linedashed_frag:Ff,meshbasic_vert:Of,meshbasic_frag:Bf,meshlambert_vert:zf,meshlambert_frag:kf,meshmatcap_vert:Hf,meshmatcap_frag:Vf,meshnormal_vert:Gf,meshnormal_frag:Wf,meshphong_vert:Xf,meshphong_frag:qf,meshphysical_vert:Yf,meshphysical_frag:Zf,meshtoon_vert:Jf,meshtoon_frag:Kf,points_vert:$f,points_frag:jf,shadow_vert:Qf,shadow_frag:tp,sprite_vert:ep,sprite_frag:np},Ot={common:{diffuse:{value:new Jt(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new te},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new te}},envmap:{envMap:{value:null},envMapRotation:{value:new te},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new te}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new te}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new te},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new te},normalScale:{value:new Dt(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new te},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new te}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new te}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new te}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Jt(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new Jt(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0},uvTransform:{value:new te}},sprite:{diffuse:{value:new Jt(16777215)},opacity:{value:1},center:{value:new Dt(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new te},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0}}},En={basic:{uniforms:Ge([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.fog]),vertexShader:ee.meshbasic_vert,fragmentShader:ee.meshbasic_frag},lambert:{uniforms:Ge([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,Ot.lights,{emissive:{value:new Jt(0)}}]),vertexShader:ee.meshlambert_vert,fragmentShader:ee.meshlambert_frag},phong:{uniforms:Ge([Ot.common,Ot.specularmap,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,Ot.lights,{emissive:{value:new Jt(0)},specular:{value:new Jt(1118481)},shininess:{value:30}}]),vertexShader:ee.meshphong_vert,fragmentShader:ee.meshphong_frag},standard:{uniforms:Ge([Ot.common,Ot.envmap,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.roughnessmap,Ot.metalnessmap,Ot.fog,Ot.lights,{emissive:{value:new Jt(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:ee.meshphysical_vert,fragmentShader:ee.meshphysical_frag},toon:{uniforms:Ge([Ot.common,Ot.aomap,Ot.lightmap,Ot.emissivemap,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.gradientmap,Ot.fog,Ot.lights,{emissive:{value:new Jt(0)}}]),vertexShader:ee.meshtoon_vert,fragmentShader:ee.meshtoon_frag},matcap:{uniforms:Ge([Ot.common,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,Ot.fog,{matcap:{value:null}}]),vertexShader:ee.meshmatcap_vert,fragmentShader:ee.meshmatcap_frag},points:{uniforms:Ge([Ot.points,Ot.fog]),vertexShader:ee.points_vert,fragmentShader:ee.points_frag},dashed:{uniforms:Ge([Ot.common,Ot.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:ee.linedashed_vert,fragmentShader:ee.linedashed_frag},depth:{uniforms:Ge([Ot.common,Ot.displacementmap]),vertexShader:ee.depth_vert,fragmentShader:ee.depth_frag},normal:{uniforms:Ge([Ot.common,Ot.bumpmap,Ot.normalmap,Ot.displacementmap,{opacity:{value:1}}]),vertexShader:ee.meshnormal_vert,fragmentShader:ee.meshnormal_frag},sprite:{uniforms:Ge([Ot.sprite,Ot.fog]),vertexShader:ee.sprite_vert,fragmentShader:ee.sprite_frag},background:{uniforms:{uvTransform:{value:new te},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:ee.background_vert,fragmentShader:ee.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new te}},vertexShader:ee.backgroundCube_vert,fragmentShader:ee.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:ee.cube_vert,fragmentShader:ee.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:ee.equirect_vert,fragmentShader:ee.equirect_frag},distanceRGBA:{uniforms:Ge([Ot.common,Ot.displacementmap,{referencePosition:{value:new V},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:ee.distanceRGBA_vert,fragmentShader:ee.distanceRGBA_frag},shadow:{uniforms:Ge([Ot.lights,Ot.fog,{color:{value:new Jt(0)},opacity:{value:1}}]),vertexShader:ee.shadow_vert,fragmentShader:ee.shadow_frag}};En.physical={uniforms:Ge([En.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new te},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new te},clearcoatNormalScale:{value:new Dt(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new te},dispersion:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new te},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new te},sheen:{value:0},sheenColor:{value:new Jt(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new te},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new te},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new te},transmissionSamplerSize:{value:new Dt},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new te},attenuationDistance:{value:0},attenuationColor:{value:new Jt(0)},specularColor:{value:new Jt(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new te},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new te},anisotropyVector:{value:new Dt},anisotropyMap:{value:null},anisotropyMapTransform:{value:new te}}]),vertexShader:ee.meshphysical_vert,fragmentShader:ee.meshphysical_frag};lr={r:0,b:0,g:0},di=new je,ip=new me;Lr=class extends Ir{constructor(t=-1,e=1,n=1,r=-1,s=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=r,this.near=s,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,r,s,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=r,this.view.width=s,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,r=(this.top+this.bottom)/2,s=n-t,a=n+t,o=r+e,c=r-e;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;s+=l*this.view.offsetX,a=s+l*this.view.width,o-=u*this.view.offsetY,c=o-u*this.view.height}this.projectionMatrix.makeOrthographic(s,a,o,c,this.near,this.far,this.coordinateSystem),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},qi=4,Qc=[.125,.215,.35,.446,.526,.582],_i=20,Ta=new Lr,tl=new Jt,Aa=null,Ra=0,Ca=0,Ia=!1,pi=(1+Math.sqrt(5))/2,Wi=1/pi,el=[new V(-pi,Wi,0),new V(pi,Wi,0),new V(-Wi,0,pi),new V(Wi,0,pi),new V(0,pi,-Wi),new V(0,pi,Wi),new V(-1,1,-1),new V(1,1,-1),new V(-1,1,1),new V(1,1,1)],ss=class{constructor(t){this._renderer=t,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(t,e=0,n=.1,r=100){Aa=this._renderer.getRenderTarget(),Ra=this._renderer.getActiveCubeFace(),Ca=this._renderer.getActiveMipmapLevel(),Ia=this._renderer.xr.enabled,this._renderer.xr.enabled=!1,this._setSize(256);let s=this._allocateTargets();return s.depthBuffer=!0,this._sceneToCubeUV(t,n,r,s),e>0&&this._blur(s,0,0,e),this._applyPMREM(s),this._cleanup(s),s}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=sl(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=il(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(t){this._lodMax=Math.floor(Math.log2(t)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let t=0;t<this._lodPlanes.length;t++)this._lodPlanes[t].dispose()}_cleanup(t){this._renderer.setRenderTarget(Aa,Ra,Ca),this._renderer.xr.enabled=Ia,t.scissorTest=!1,hr(t,0,0,t.width,t.height)}_fromTexture(t,e){t.mapping===Qi||t.mapping===ts?this._setSize(t.image.length===0?16:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4),Aa=this._renderer.getRenderTarget(),Ra=this._renderer.getActiveCubeFace(),Ca=this._renderer.getActiveMipmapLevel(),Ia=this._renderer.xr.enabled,this._renderer.xr.enabled=!1;let n=e||this._allocateTargets();return this._textureToCubeUV(t,n),this._applyPMREM(n),this._cleanup(n),n}_allocateTargets(){let t=3*Math.max(this._cubeSize,112),e=4*this._cubeSize,n={magFilter:Tn,minFilter:Tn,generateMipmaps:!1,type:Hs,format:Mn,colorSpace:hs,depthBuffer:!1},r=nl(t,e,n);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==t||this._pingPongRenderTarget.height!==e){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=nl(t,e,n);let{_lodMax:s}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=hp(s)),this._blurMaterial=up(s,t,e)}return r}_compileMaterial(t){let e=new qt(this._lodPlanes[0],t);this._renderer.compile(e,Ta)}_sceneToCubeUV(t,e,n,r){let o=new We(90,1,e,n),c=[1,-1,1,1,1,1],l=[1,1,1,-1,-1,-1],u=this._renderer,h=u.autoClear,d=u.toneMapping;u.getClearColor(tl),u.toneMapping=Qn,u.autoClear=!1;let p=new qe({name:"PMREM.Background",side:De,depthWrite:!1,depthTest:!1}),g=new qt(new Mi,p),v=!1,m=t.background;m?m.isColor&&(p.color.copy(m),t.background=null,v=!0):(p.color.copy(tl),v=!0);for(let f=0;f<6;f++){let w=f%3;w===0?(o.up.set(0,c[f],0),o.lookAt(l[f],0,0)):w===1?(o.up.set(0,0,c[f]),o.lookAt(0,l[f],0)):(o.up.set(0,c[f],0),o.lookAt(0,0,l[f]));let b=this._cubeSize;hr(r,w*b,f>2?b:0,b,b),u.setRenderTarget(r),v&&u.render(g,o),u.render(t,o)}g.geometry.dispose(),g.material.dispose(),u.toneMapping=d,u.autoClear=h,t.background=m}_textureToCubeUV(t,e){let n=this._renderer,r=t.mapping===Qi||t.mapping===ts;r?(this._cubemapMaterial===null&&(this._cubemapMaterial=sl()),this._cubemapMaterial.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=il());let s=r?this._cubemapMaterial:this._equirectMaterial,a=new qt(this._lodPlanes[0],s),o=s.uniforms;o.envMap.value=t;let c=this._cubeSize;hr(e,0,0,3*c,2*c),n.setRenderTarget(e),n.render(a,Ta)}_applyPMREM(t){let e=this._renderer,n=e.autoClear;e.autoClear=!1;let r=this._lodPlanes.length;for(let s=1;s<r;s++){let a=Math.sqrt(this._sigmas[s]*this._sigmas[s]-this._sigmas[s-1]*this._sigmas[s-1]),o=el[(r-s-1)%el.length];this._blur(t,s-1,s,a,o)}e.autoClear=n}_blur(t,e,n,r,s){let a=this._pingPongRenderTarget;this._halfBlur(t,a,e,n,r,"latitudinal",s),this._halfBlur(a,t,n,n,r,"longitudinal",s)}_halfBlur(t,e,n,r,s,a,o){let c=this._renderer,l=this._blurMaterial;a!=="latitudinal"&&a!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let u=3,h=new qt(this._lodPlanes[r],l),d=l.uniforms,p=this._sizeLods[n]-1,g=isFinite(s)?Math.PI/(2*p):2*Math.PI/(2*_i-1),v=s/g,m=isFinite(s)?1+Math.floor(u*v):_i;m>_i&&console.warn(`sigmaRadians, ${s}, is too large and will clip, as it requested ${m} samples when the maximum is set to ${_i}`);let f=[],w=0;for(let T=0;T<_i;++T){let L=T/v,E=Math.exp(-L*L/2);f.push(E),T===0?w+=E:T<m&&(w+=2*E)}for(let T=0;T<f.length;T++)f[T]=f[T]/w;d.envMap.value=t.texture,d.samples.value=m,d.weights.value=f,d.latitudinal.value=a==="latitudinal",o&&(d.poleAxis.value=o);let{_lodMax:b}=this;d.dTheta.value=g,d.mipInt.value=b-n;let x=this._sizeLods[r],N=3*x*(r>b-qi?r-b+qi:0),R=4*(this._cubeSize-x);hr(e,N,R,3*x,2*x),c.setRenderTarget(e),c.render(h,Ta)}};Ur=class extends ke{constructor(t,e,n,r,s,a,o,c,l,u=Ji){if(u!==Ji&&u!==ns)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");n===void 0&&u===Ji&&(n=xi),n===void 0&&u===ns&&(n=es),super(null,r,s,a,o,c,u,n,l),this.isDepthTexture=!0,this.image={width:t,height:e},this.magFilter=o!==void 0?o:on,this.minFilter=c!==void 0?c:on,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return this.compareFunction!==null&&(e.compareFunction=this.compareFunction),e}},Zl=new ke,rl=new Ur(1,1),Jl=new Tr,Kl=new wo,$l=new Pr,al=[],ol=[],cl=new Float32Array(16),ll=new Float32Array(9),hl=new Float32Array(4);Co=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=Bp(e.type)}},Io=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=sm(e.type)}},Po=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let r=this.seq;for(let s=0,a=r.length;s!==a;++s){let o=r[s];o.setValue(t,e[o.id],n)}}},Pa=/(\w+)(\])?(\[|\.)?/g;$i=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let r=0;r<n;++r){let s=t.getActiveUniform(e,r),a=t.getUniformLocation(e,s.name);rm(s,a,this)}}setValue(t,e,n,r){let s=this.map[e];s!==void 0&&s.setValue(t,n,r)}setOptional(t,e,n){let r=e[n];r!==void 0&&this.setValue(t,n,r)}static upload(t,e,n,r){for(let s=0,a=e.length;s!==a;++s){let o=e[s],c=n[o.id];c.needsUpdate!==!1&&o.setValue(t,c.value,r)}}static seqWithValue(t,e){let n=[];for(let r=0,s=t.length;r!==s;++r){let a=t[r];a.id in e&&n.push(a)}return n}};am=37297,om=0;fl=new te;ur=new V;gm=/^[ \t]*#include +<([\w\d./]+)>/gm;_m=new Map;xm=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;Am=0,Uo=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t){let e=t.vertexShader,n=t.fragmentShader,r=this._getShaderStage(e),s=this._getShaderStage(n),a=this._getShaderCacheForMaterial(t);return a.has(r)===!1&&(a.add(r),r.usedTimes++),a.has(s)===!1&&(a.add(s),s.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderID(t){return this._getShaderStage(t.vertexShader).id}getFragmentShaderID(t){return this._getShaderStage(t.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new Do(t),e.set(t,n)),n}},Do=class{constructor(t){this.id=Am++,this.code=t,this.usedTimes=0}};Dm=0;No=class extends ni{static get type(){return"MeshDepthMaterial"}constructor(t){super(),this.isMeshDepthMaterial=!0,this.depthPacking=Gh,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},Fo=class extends ni{static get type(){return"MeshDistanceMaterial"}constructor(t){super(),this.isMeshDistanceMaterial=!0,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}},Bm=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,zm=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
#include <packing>
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = unpackRGBATo2Half( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution ) );
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = unpackRGBAToDepth( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution ) );
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( squared_mean - mean * mean );
	gl_FragColor = pack2HalfToRGBA( vec2( mean, std_dev ) );
}`;Hm={[Ba]:za,[ka]:Ga,[Ha]:Wa,[ji]:Va,[za]:Ba,[Ga]:ka,[Wa]:Ha,[Va]:ji};Oo=class extends We{constructor(t=[]){super(),this.isArrayCamera=!0,this.cameras=t}},le=class extends Xe{constructor(){super(),this.isGroup=!0,this.type="Group"}},qm={type:"move"},Rs=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new le,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new le,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new V,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new V),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new le,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new V,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new V),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let r=null,s=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(l&&t.hand){a=!0;for(let v of t.hand.values()){let m=e.getJointPose(v,n),f=this._getHandJoint(l,v);m!==null&&(f.matrix.fromArray(m.transform.matrix),f.matrix.decompose(f.position,f.rotation,f.scale),f.matrixWorldNeedsUpdate=!0,f.jointRadius=m.radius),f.visible=m!==null}let u=l.joints["index-finger-tip"],h=l.joints["thumb-tip"],d=u.position.distanceTo(h.position),p=.02,g=.005;l.inputState.pinching&&d>p+g?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!l.inputState.pinching&&d<=p-g&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else c!==null&&t.gripSpace&&(s=e.getPose(t.gripSpace,n),s!==null&&(c.matrix.fromArray(s.transform.matrix),c.matrix.decompose(c.position,c.rotation,c.scale),c.matrixWorldNeedsUpdate=!0,s.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(s.linearVelocity)):c.hasLinearVelocity=!1,s.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(s.angularVelocity)):c.hasAngularVelocity=!1));o!==null&&(r=e.getPose(t.targetRaySpace,n),r===null&&s!==null&&(r=s),r!==null&&(o.matrix.fromArray(r.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,r.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(r.linearVelocity)):o.hasLinearVelocity=!1,r.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(r.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(qm)))}return o!==null&&(o.visible=r!==null),c!==null&&(c.visible=s!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new le;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},Ym=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,Zm=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Bo=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e,n){if(this.texture===null){let r=new ke,s=t.properties.get(r);s.__webglTexture=e.texture,(e.depthNear!=n.depthNear||e.depthFar!=n.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=r}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new Qe({vertexShader:Ym,fragmentShader:Zm,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new qt(new Fe(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},zo=class extends ei{constructor(t,e){super();let n=this,r=null,s=1,a=null,o="local-floor",c=1,l=null,u=null,h=null,d=null,p=null,g=null,v=new Bo,m=e.getContextAttributes(),f=null,w=null,b=[],x=[],N=new Dt,R=null,T=new We;T.viewport=new ye;let L=new We;L.viewport=new ye;let E=[T,L],S=new Oo,C=null,tt=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(rt){let pt=b[rt];return pt===void 0&&(pt=new Rs,b[rt]=pt),pt.getTargetRaySpace()},this.getControllerGrip=function(rt){let pt=b[rt];return pt===void 0&&(pt=new Rs,b[rt]=pt),pt.getGripSpace()},this.getHand=function(rt){let pt=b[rt];return pt===void 0&&(pt=new Rs,b[rt]=pt),pt.getHandSpace()};function U(rt){let pt=x.indexOf(rt.inputSource);if(pt===-1)return;let ht=b[pt];ht!==void 0&&(ht.update(rt.inputSource,rt.frame,l||a),ht.dispatchEvent({type:rt.type,data:rt.inputSource}))}function Y(){r.removeEventListener("select",U),r.removeEventListener("selectstart",U),r.removeEventListener("selectend",U),r.removeEventListener("squeeze",U),r.removeEventListener("squeezestart",U),r.removeEventListener("squeezeend",U),r.removeEventListener("end",Y),r.removeEventListener("inputsourceschange",X);for(let rt=0;rt<b.length;rt++){let pt=x[rt];pt!==null&&(x[rt]=null,b[rt].disconnect(pt))}C=null,tt=null,v.reset(),t.setRenderTarget(f),p=null,d=null,h=null,r=null,w=null,Ut.stop(),n.isPresenting=!1,t.setPixelRatio(R),t.setSize(N.width,N.height,!1),n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(rt){s=rt,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(rt){o=rt,n.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(rt){l=rt},this.getBaseLayer=function(){return d!==null?d:p},this.getBinding=function(){return h},this.getFrame=function(){return g},this.getSession=function(){return r},this.setSession=async function(rt){if(r=rt,r!==null){if(f=t.getRenderTarget(),r.addEventListener("select",U),r.addEventListener("selectstart",U),r.addEventListener("selectend",U),r.addEventListener("squeeze",U),r.addEventListener("squeezestart",U),r.addEventListener("squeezeend",U),r.addEventListener("end",Y),r.addEventListener("inputsourceschange",X),m.xrCompatible!==!0&&await e.makeXRCompatible(),R=t.getPixelRatio(),t.getSize(N),r.renderState.layers===void 0){let pt={antialias:m.antialias,alpha:!0,depth:m.depth,stencil:m.stencil,framebufferScaleFactor:s};p=new XRWebGLLayer(r,e,pt),r.updateRenderState({baseLayer:p}),t.setPixelRatio(1),t.setSize(p.framebufferWidth,p.framebufferHeight,!1),w=new kn(p.framebufferWidth,p.framebufferHeight,{format:Mn,type:zn,colorSpace:t.outputColorSpace,stencilBuffer:m.stencil})}else{let pt=null,ht=null,_t=null;m.depth&&(_t=m.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,pt=m.stencil?ns:Ji,ht=m.stencil?es:xi);let it={colorFormat:e.RGBA8,depthFormat:_t,scaleFactor:s};h=new XRWebGLBinding(r,e),d=h.createProjectionLayer(it),r.updateRenderState({layers:[d]}),t.setPixelRatio(1),t.setSize(d.textureWidth,d.textureHeight,!1),w=new kn(d.textureWidth,d.textureHeight,{format:Mn,type:zn,depthTexture:new Ur(d.textureWidth,d.textureHeight,ht,void 0,void 0,void 0,void 0,void 0,void 0,pt),stencilBuffer:m.stencil,colorSpace:t.outputColorSpace,samples:m.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1})}w.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await r.requestReferenceSpace(o),Ut.setContext(r),Ut.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(r!==null)return r.environmentBlendMode},this.getDepthTexture=function(){return v.getDepthTexture()};function X(rt){for(let pt=0;pt<rt.removed.length;pt++){let ht=rt.removed[pt],_t=x.indexOf(ht);_t>=0&&(x[_t]=null,b[_t].disconnect(ht))}for(let pt=0;pt<rt.added.length;pt++){let ht=rt.added[pt],_t=x.indexOf(ht);if(_t===-1){for(let Wt=0;Wt<b.length;Wt++)if(Wt>=x.length){x.push(ht),_t=Wt;break}else if(x[Wt]===null){x[Wt]=ht,_t=Wt;break}if(_t===-1)break}let it=b[_t];it&&it.connect(ht)}}let $=new V,ot=new V;function W(rt,pt,ht){$.setFromMatrixPosition(pt.matrixWorld),ot.setFromMatrixPosition(ht.matrixWorld);let _t=$.distanceTo(ot),it=pt.projectionMatrix.elements,Wt=ht.projectionMatrix.elements,K=it[14]/(it[10]-1),at=it[14]/(it[10]+1),j=(it[9]+1)/it[5],et=(it[9]-1)/it[5],I=(it[8]-1)/it[0],Pt=(Wt[8]+1)/Wt[0],vt=K*I,Nt=K*Pt,A=_t/(-I+Pt),J=A*-I;if(pt.matrixWorld.decompose(rt.position,rt.quaternion,rt.scale),rt.translateX(J),rt.translateZ(A),rt.matrixWorld.compose(rt.position,rt.quaternion,rt.scale),rt.matrixWorldInverse.copy(rt.matrixWorld).invert(),it[10]===-1)rt.projectionMatrix.copy(pt.projectionMatrix),rt.projectionMatrixInverse.copy(pt.projectionMatrixInverse);else{let q=K+A,y=at+A,_=vt-J,P=Nt+(_t-J),z=j*at/y*q,F=et*at/y*q;rt.projectionMatrix.makePerspective(_,P,z,F,q,y),rt.projectionMatrixInverse.copy(rt.projectionMatrix).invert()}}function mt(rt,pt){pt===null?rt.matrixWorld.copy(rt.matrix):rt.matrixWorld.multiplyMatrices(pt.matrixWorld,rt.matrix),rt.matrixWorldInverse.copy(rt.matrixWorld).invert()}this.updateCamera=function(rt){if(r===null)return;let pt=rt.near,ht=rt.far;v.texture!==null&&(v.depthNear>0&&(pt=v.depthNear),v.depthFar>0&&(ht=v.depthFar)),S.near=L.near=T.near=pt,S.far=L.far=T.far=ht,(C!==S.near||tt!==S.far)&&(r.updateRenderState({depthNear:S.near,depthFar:S.far}),C=S.near,tt=S.far),T.layers.mask=rt.layers.mask|2,L.layers.mask=rt.layers.mask|4,S.layers.mask=T.layers.mask|L.layers.mask;let _t=rt.parent,it=S.cameras;mt(S,_t);for(let Wt=0;Wt<it.length;Wt++)mt(it[Wt],_t);it.length===2?W(S,T,L):S.projectionMatrix.copy(T.projectionMatrix),Tt(rt,S,_t)};function Tt(rt,pt,ht){ht===null?rt.matrix.copy(pt.matrixWorld):(rt.matrix.copy(ht.matrixWorld),rt.matrix.invert(),rt.matrix.multiply(pt.matrixWorld)),rt.matrix.decompose(rt.position,rt.quaternion,rt.scale),rt.updateMatrixWorld(!0),rt.projectionMatrix.copy(pt.projectionMatrix),rt.projectionMatrixInverse.copy(pt.projectionMatrixInverse),rt.isPerspectiveCamera&&(rt.fov=So*2*Math.atan(1/rt.projectionMatrix.elements[5]),rt.zoom=1)}this.getCamera=function(){return S},this.getFoveation=function(){if(!(d===null&&p===null))return c},this.setFoveation=function(rt){c=rt,d!==null&&(d.fixedFoveation=rt),p!==null&&p.fixedFoveation!==void 0&&(p.fixedFoveation=rt)},this.hasDepthSensing=function(){return v.texture!==null},this.getDepthSensingMesh=function(){return v.getMesh(S)};let yt=null;function kt(rt,pt){if(u=pt.getViewerPose(l||a),g=pt,u!==null){let ht=u.views;p!==null&&(t.setRenderTargetFramebuffer(w,p.framebuffer),t.setRenderTarget(w));let _t=!1;ht.length!==S.cameras.length&&(S.cameras.length=0,_t=!0);for(let Wt=0;Wt<ht.length;Wt++){let K=ht[Wt],at=null;if(p!==null)at=p.getViewport(K);else{let et=h.getViewSubImage(d,K);at=et.viewport,Wt===0&&(t.setRenderTargetTextures(w,et.colorTexture,d.ignoreDepthValues?void 0:et.depthStencilTexture),t.setRenderTarget(w))}let j=E[Wt];j===void 0&&(j=new We,j.layers.enable(Wt),j.viewport=new ye,E[Wt]=j),j.matrix.fromArray(K.transform.matrix),j.matrix.decompose(j.position,j.quaternion,j.scale),j.projectionMatrix.fromArray(K.projectionMatrix),j.projectionMatrixInverse.copy(j.projectionMatrix).invert(),j.viewport.set(at.x,at.y,at.width,at.height),Wt===0&&(S.matrix.copy(j.matrix),S.matrix.decompose(S.position,S.quaternion,S.scale)),_t===!0&&S.cameras.push(j)}let it=r.enabledFeatures;if(it&&it.includes("depth-sensing")){let Wt=h.getDepthInformation(ht[0]);Wt&&Wt.isValid&&Wt.texture&&v.init(t,Wt,r.renderState)}}for(let ht=0;ht<b.length;ht++){let _t=x[ht],it=b[ht];_t!==null&&it!==void 0&&it.update(_t,pt,l||a)}yt&&yt(rt,pt),pt.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:pt}),g=null}let Ut=new Yl;Ut.setAnimationLoop(kt),this.setAnimationLoop=function(rt){yt=rt},this.dispose=function(){}}},fi=new je,Jm=new me;Dr=class{constructor(t={}){let{canvas:e=tu(),context:n=null,depth:r=!0,stencil:s=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:h=!1,reverseDepthBuffer:d=!1}=t;this.isWebGLRenderer=!0;let p;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");p=n.getContextAttributes().alpha}else p=a;let g=new Uint32Array(4),v=new Int32Array(4),m=null,f=null,w=[],b=[];this.domElement=e,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this._outputColorSpace=Me,this.toneMapping=Qn,this.toneMappingExposure=1;let x=this,N=!1,R=0,T=0,L=null,E=-1,S=null,C=new ye,tt=new ye,U=null,Y=new Jt(0),X=0,$=e.width,ot=e.height,W=1,mt=null,Tt=null,yt=new ye(0,0,$,ot),kt=new ye(0,0,$,ot),Ut=!1,rt=new Ds,pt=!1,ht=!1,_t=new me,it=new me,Wt=new V,K=new ye,at={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},j=!1;function et(){return L===null?W:1}let I=n;function Pt(M,O){return e.getContext(M,O)}try{let M={alpha:!0,depth:r,stencil:s,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:u,failIfMajorPerformanceCaveat:h};if("setAttribute"in e&&e.setAttribute("data-engine","three.js r170"),e.addEventListener("webglcontextlost",dt,!1),e.addEventListener("webglcontextrestored",At,!1),e.addEventListener("webglcontextcreationerror",wt,!1),I===null){let O="webgl2";if(I=Pt(O,M),I===null)throw Pt(O)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}}catch(M){throw console.error("THREE.WebGLRenderer: "+M.message),M}let vt,Nt,A,J,q,y,_,P,z,F,H,st,ut,gt,bt,lt,ft,ct,It,xt,zt,Ct,Yt,B;function Mt(){vt=new fp(I),vt.init(),Ct=new Xm(I,vt),Nt=new op(I,vt,t,Ct),A=new Vm(I,vt),Nt.reverseDepthBuffer&&d&&A.buffers.depth.setReversed(!0),J=new gp(I),q=new Cm,y=new Wm(I,vt,A,q,Nt,Ct,J),_=new lp(x),P=new dp(x),z=new Su(I),Yt=new rp(I,z),F=new pp(I,z,J,Yt),H=new vp(I,F,z,J),It=new _p(I,Nt,y),lt=new cp(q),st=new Rm(x,_,P,vt,Nt,Yt,lt),ut=new Km(x,q),gt=new Pm,bt=new Om(vt),ct=new sp(x,_,P,A,H,p,c),ft=new km(x,H,Nt),B=new $m(I,J,Nt,A),xt=new ap(I,vt,J),zt=new mp(I,vt,J),J.programs=st.programs,x.capabilities=Nt,x.extensions=vt,x.properties=q,x.renderLists=gt,x.shadowMap=ft,x.state=A,x.info=J}Mt();let G=new zo(x,I);this.xr=G,this.getContext=function(){return I},this.getContextAttributes=function(){return I.getContextAttributes()},this.forceContextLoss=function(){let M=vt.get("WEBGL_lose_context");M&&M.loseContext()},this.forceContextRestore=function(){let M=vt.get("WEBGL_lose_context");M&&M.restoreContext()},this.getPixelRatio=function(){return W},this.setPixelRatio=function(M){M!==void 0&&(W=M,this.setSize($,ot,!1))},this.getSize=function(M){return M.set($,ot)},this.setSize=function(M,O,Z=!0){if(G.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}$=M,ot=O,e.width=Math.floor(M*W),e.height=Math.floor(O*W),Z===!0&&(e.style.width=M+"px",e.style.height=O+"px"),this.setViewport(0,0,M,O)},this.getDrawingBufferSize=function(M){return M.set($*W,ot*W).floor()},this.setDrawingBufferSize=function(M,O,Z){$=M,ot=O,W=Z,e.width=Math.floor(M*Z),e.height=Math.floor(O*Z),this.setViewport(0,0,M,O)},this.getCurrentViewport=function(M){return M.copy(C)},this.getViewport=function(M){return M.copy(yt)},this.setViewport=function(M,O,Z,Q){M.isVector4?yt.set(M.x,M.y,M.z,M.w):yt.set(M,O,Z,Q),A.viewport(C.copy(yt).multiplyScalar(W).round())},this.getScissor=function(M){return M.copy(kt)},this.setScissor=function(M,O,Z,Q){M.isVector4?kt.set(M.x,M.y,M.z,M.w):kt.set(M,O,Z,Q),A.scissor(tt.copy(kt).multiplyScalar(W).round())},this.getScissorTest=function(){return Ut},this.setScissorTest=function(M){A.setScissorTest(Ut=M)},this.setOpaqueSort=function(M){mt=M},this.setTransparentSort=function(M){Tt=M},this.getClearColor=function(M){return M.copy(ct.getClearColor())},this.setClearColor=function(){ct.setClearColor.apply(ct,arguments)},this.getClearAlpha=function(){return ct.getClearAlpha()},this.setClearAlpha=function(){ct.setClearAlpha.apply(ct,arguments)},this.clear=function(M=!0,O=!0,Z=!0){let Q=0;if(M){let k=!1;if(L!==null){let St=L.texture.format;k=St===mc||St===pc||St===fc}if(k){let St=L.texture.type,Rt=St===zn||St===xi||St===Us||St===es||St===hc||St===uc,Lt=ct.getClearColor(),Bt=ct.getClearAlpha(),Ht=Lt.r,Xt=Lt.g,Ft=Lt.b;Rt?(g[0]=Ht,g[1]=Xt,g[2]=Ft,g[3]=Bt,I.clearBufferuiv(I.COLOR,0,g)):(v[0]=Ht,v[1]=Xt,v[2]=Ft,v[3]=Bt,I.clearBufferiv(I.COLOR,0,v))}else Q|=I.COLOR_BUFFER_BIT}O&&(Q|=I.DEPTH_BUFFER_BIT),Z&&(Q|=I.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),I.clear(Q)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){e.removeEventListener("webglcontextlost",dt,!1),e.removeEventListener("webglcontextrestored",At,!1),e.removeEventListener("webglcontextcreationerror",wt,!1),gt.dispose(),bt.dispose(),q.dispose(),_.dispose(),P.dispose(),H.dispose(),Yt.dispose(),B.dispose(),st.dispose(),G.dispose(),G.removeEventListener("sessionstart",tn),G.removeEventListener("sessionend",Ie),_e.stop()};function dt(M){M.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),N=!0}function At(){console.log("THREE.WebGLRenderer: Context Restored."),N=!1;let M=J.autoReset,O=ft.enabled,Z=ft.autoUpdate,Q=ft.needsUpdate,k=ft.type;Mt(),J.autoReset=M,ft.enabled=O,ft.autoUpdate=Z,ft.needsUpdate=Q,ft.type=k}function wt(M){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",M.statusMessage)}function Zt(M){let O=M.target;O.removeEventListener("dispose",Zt),$t(O)}function $t(M){pe(M),q.remove(M)}function pe(M){let O=q.get(M).programs;O!==void 0&&(O.forEach(function(Z){st.releaseProgram(Z)}),M.isShaderMaterial&&st.releaseShaderCache(M))}this.renderBufferDirect=function(M,O,Z,Q,k,St){O===null&&(O=at);let Rt=k.isMesh&&k.matrixWorld.determinant()<0,Lt=D(M,O,Z,Q,k);A.setMaterial(Q,Rt);let Bt=Z.index,Ht=1;if(Q.wireframe===!0){if(Bt=F.getWireframeAttribute(Z),Bt===void 0)return;Ht=2}let Xt=Z.drawRange,Ft=Z.attributes.position,Qt=Xt.start*Ht,re=(Xt.start+Xt.count)*Ht;St!==null&&(Qt=Math.max(Qt,St.start*Ht),re=Math.min(re,(St.start+St.count)*Ht)),Bt!==null?(Qt=Math.max(Qt,0),re=Math.min(re,Bt.count)):Ft!=null&&(Qt=Math.max(Qt,0),re=Math.min(re,Ft.count));let de=re-Qt;if(de<0||de===1/0)return;Yt.setup(k,Q,Lt,Z,Bt);let Ue,ae=xt;if(Bt!==null&&(Ue=z.get(Bt),ae=zt,ae.setIndex(Ue)),k.isMesh)Q.wireframe===!0?(A.setLineWidth(Q.wireframeLinewidth*et()),ae.setMode(I.LINES)):ae.setMode(I.TRIANGLES);else if(k.isLine){let Gt=Q.linewidth;Gt===void 0&&(Gt=1),A.setLineWidth(Gt*et()),k.isLineSegments?ae.setMode(I.LINES):k.isLineLoop?ae.setMode(I.LINE_LOOP):ae.setMode(I.LINE_STRIP)}else k.isPoints?ae.setMode(I.POINTS):k.isSprite&&ae.setMode(I.TRIANGLES);if(k.isBatchedMesh)if(k._multiDrawInstances!==null)ae.renderMultiDrawInstances(k._multiDrawStarts,k._multiDrawCounts,k._multiDrawCount,k._multiDrawInstances);else if(vt.get("WEBGL_multi_draw"))ae.renderMultiDraw(k._multiDrawStarts,k._multiDrawCounts,k._multiDrawCount);else{let Gt=k._multiDrawStarts,hn=k._multiDrawCounts,oe=k._multiDrawCount,nn=Bt?z.get(Bt).bytesPerElement:1,Ii=q.get(Q).currentProgram.getUniforms();for(let sn=0;sn<oe;sn++)Ii.setValue(I,"_gl_DrawID",sn),ae.render(Gt[sn]/nn,hn[sn])}else if(k.isInstancedMesh)ae.renderInstances(Qt,de,k.count);else if(Z.isInstancedBufferGeometry){let Gt=Z._maxInstanceCount!==void 0?Z._maxInstanceCount:1/0,hn=Math.min(Z.instanceCount,Gt);ae.renderInstances(Qt,de,hn)}else ae.render(Qt,de)};function ie(M,O,Z){M.transparent===!0&&M.side===Nn&&M.forceSinglePass===!1?(M.side=De,M.needsUpdate=!0,_n(M,O,Z),M.side=ti,M.needsUpdate=!0,_n(M,O,Z),M.side=Nn):_n(M,O,Z)}this.compile=function(M,O,Z=null){Z===null&&(Z=M),f=bt.get(Z),f.init(O),b.push(f),Z.traverseVisible(function(k){k.isLight&&k.layers.test(O.layers)&&(f.pushLight(k),k.castShadow&&f.pushShadow(k))}),M!==Z&&M.traverseVisible(function(k){k.isLight&&k.layers.test(O.layers)&&(f.pushLight(k),k.castShadow&&f.pushShadow(k))}),f.setupLights();let Q=new Set;return M.traverse(function(k){if(!(k.isMesh||k.isPoints||k.isLine||k.isSprite))return;let St=k.material;if(St)if(Array.isArray(St))for(let Rt=0;Rt<St.length;Rt++){let Lt=St[Rt];ie(Lt,Z,k),Q.add(Lt)}else ie(St,Z,k),Q.add(St)}),b.pop(),f=null,Q},this.compileAsync=function(M,O,Z=null){let Q=this.compile(M,O,Z);return new Promise(k=>{function St(){if(Q.forEach(function(Rt){q.get(Rt).currentProgram.isReady()&&Q.delete(Rt)}),Q.size===0){k(M);return}setTimeout(St,10)}vt.get("KHR_parallel_shader_compile")!==null?St():setTimeout(St,10)})};let Ee=null;function Ae(M){Ee&&Ee(M)}function tn(){_e.stop()}function Ie(){_e.start()}let _e=new Yl;_e.setAnimationLoop(Ae),typeof self<"u"&&_e.setContext(self),this.setAnimationLoop=function(M){Ee=M,G.setAnimationLoop(M),M===null?_e.stop():_e.start()},G.addEventListener("sessionstart",tn),G.addEventListener("sessionend",Ie),this.render=function(M,O){if(O!==void 0&&O.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(N===!0)return;if(M.matrixWorldAutoUpdate===!0&&M.updateMatrixWorld(),O.parent===null&&O.matrixWorldAutoUpdate===!0&&O.updateMatrixWorld(),G.enabled===!0&&G.isPresenting===!0&&(G.cameraAutoUpdate===!0&&G.updateCamera(O),O=G.getCamera()),M.isScene===!0&&M.onBeforeRender(x,M,O,L),f=bt.get(M,b.length),f.init(O),b.push(f),it.multiplyMatrices(O.projectionMatrix,O.matrixWorldInverse),rt.setFromProjectionMatrix(it),ht=this.localClippingEnabled,pt=lt.init(this.clippingPlanes,ht),m=gt.get(M,w.length),m.init(),w.push(m),G.enabled===!0&&G.isPresenting===!0){let St=x.xr.getDepthSensingMesh();St!==null&&en(St,O,-1/0,x.sortObjects)}en(M,O,0,x.sortObjects),m.finish(),x.sortObjects===!0&&m.sort(mt,Tt),j=G.enabled===!1||G.isPresenting===!1||G.hasDepthSensing()===!1,j&&ct.addToRenderList(m,M),this.info.render.frame++,pt===!0&&lt.beginShadows();let Z=f.state.shadowsArray;ft.render(Z,M,O),pt===!0&&lt.endShadows(),this.info.autoReset===!0&&this.info.reset();let Q=m.opaque,k=m.transmissive;if(f.setupLights(),O.isArrayCamera){let St=O.cameras;if(k.length>0)for(let Rt=0,Lt=St.length;Rt<Lt;Rt++){let Bt=St[Rt];Ws(Q,k,M,Bt)}j&&ct.render(M);for(let Rt=0,Lt=St.length;Rt<Lt;Rt++){let Bt=St[Rt];Pe(m,M,Bt,Bt.viewport)}}else k.length>0&&Ws(Q,k,M,O),j&&ct.render(M),Pe(m,M,O);L!==null&&(y.updateMultisampleRenderTarget(L),y.updateRenderTargetMipmap(L)),M.isScene===!0&&M.onAfterRender(x,M,O),Yt.resetDefaultState(),E=-1,S=null,b.pop(),b.length>0?(f=b[b.length-1],pt===!0&&lt.setGlobalState(x.clippingPlanes,f.state.camera)):f=null,w.pop(),w.length>0?m=w[w.length-1]:m=null};function en(M,O,Z,Q){if(M.visible===!1)return;if(M.layers.test(O.layers)){if(M.isGroup)Z=M.renderOrder;else if(M.isLOD)M.autoUpdate===!0&&M.update(O);else if(M.isLight)f.pushLight(M),M.castShadow&&f.pushShadow(M);else if(M.isSprite){if(!M.frustumCulled||rt.intersectsSprite(M)){Q&&K.setFromMatrixPosition(M.matrixWorld).applyMatrix4(it);let Rt=H.update(M),Lt=M.material;Lt.visible&&m.push(M,Rt,Lt,Z,K.z,null)}}else if((M.isMesh||M.isLine||M.isPoints)&&(!M.frustumCulled||rt.intersectsObject(M))){let Rt=H.update(M),Lt=M.material;if(Q&&(M.boundingSphere!==void 0?(M.boundingSphere===null&&M.computeBoundingSphere(),K.copy(M.boundingSphere.center)):(Rt.boundingSphere===null&&Rt.computeBoundingSphere(),K.copy(Rt.boundingSphere.center)),K.applyMatrix4(M.matrixWorld).applyMatrix4(it)),Array.isArray(Lt)){let Bt=Rt.groups;for(let Ht=0,Xt=Bt.length;Ht<Xt;Ht++){let Ft=Bt[Ht],Qt=Lt[Ft.materialIndex];Qt&&Qt.visible&&m.push(M,Rt,Qt,Z,K.z,Ft)}}else Lt.visible&&m.push(M,Rt,Lt,Z,K.z,null)}}let St=M.children;for(let Rt=0,Lt=St.length;Rt<Lt;Rt++)en(St[Rt],O,Z,Q)}function Pe(M,O,Z,Q){let k=M.opaque,St=M.transmissive,Rt=M.transparent;f.setupLightsView(Z),pt===!0&&lt.setGlobalState(x.clippingPlanes,Z),Q&&A.viewport(C.copy(Q)),k.length>0&&Ci(k,O,Z),St.length>0&&Ci(St,O,Z),Rt.length>0&&Ci(Rt,O,Z),A.buffers.depth.setTest(!0),A.buffers.depth.setMask(!0),A.buffers.color.setMask(!0),A.setPolygonOffset(!1)}function Ws(M,O,Z,Q){if((Z.isScene===!0?Z.overrideMaterial:null)!==null)return;f.state.transmissionRenderTarget[Q.id]===void 0&&(f.state.transmissionRenderTarget[Q.id]=new kn(1,1,{generateMipmaps:!0,type:vt.has("EXT_color_buffer_half_float")||vt.has("EXT_color_buffer_float")?Hs:zn,minFilter:Fn,samples:4,stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,colorSpace:ce.workingColorSpace}));let St=f.state.transmissionRenderTarget[Q.id],Rt=Q.viewport||C;St.setSize(Rt.z,Rt.w);let Lt=x.getRenderTarget();x.setRenderTarget(St),x.getClearColor(Y),X=x.getClearAlpha(),X<1&&x.setClearColor(16777215,.5),x.clear(),j&&ct.render(Z);let Bt=x.toneMapping;x.toneMapping=Qn;let Ht=Q.viewport;if(Q.viewport!==void 0&&(Q.viewport=void 0),f.setupLightsView(Q),pt===!0&&lt.setGlobalState(x.clippingPlanes,Q),Ci(M,Z,Q),y.updateMultisampleRenderTarget(St),y.updateRenderTargetMipmap(St),vt.has("WEBGL_multisampled_render_to_texture")===!1){let Xt=!1;for(let Ft=0,Qt=O.length;Ft<Qt;Ft++){let re=O[Ft],de=re.object,Ue=re.geometry,ae=re.material,Gt=re.group;if(ae.side===Nn&&de.layers.test(Q.layers)){let hn=ae.side;ae.side=De,ae.needsUpdate=!0,be(de,Z,Q,Ue,ae,Gt),ae.side=hn,ae.needsUpdate=!0,Xt=!0}}Xt===!0&&(y.updateMultisampleRenderTarget(St),y.updateRenderTargetMipmap(St))}x.setRenderTarget(Lt),x.setClearColor(Y,X),Ht!==void 0&&(Q.viewport=Ht),x.toneMapping=Bt}function Ci(M,O,Z){let Q=O.isScene===!0?O.overrideMaterial:null;for(let k=0,St=M.length;k<St;k++){let Rt=M[k],Lt=Rt.object,Bt=Rt.geometry,Ht=Q===null?Rt.material:Q,Xt=Rt.group;Lt.layers.test(Z.layers)&&be(Lt,O,Z,Bt,Ht,Xt)}}function be(M,O,Z,Q,k,St){M.onBeforeRender(x,O,Z,Q,k,St),M.modelViewMatrix.multiplyMatrices(Z.matrixWorldInverse,M.matrixWorld),M.normalMatrix.getNormalMatrix(M.modelViewMatrix),k.onBeforeRender(x,O,Z,Q,M,St),k.transparent===!0&&k.side===Nn&&k.forceSinglePass===!1?(k.side=De,k.needsUpdate=!0,x.renderBufferDirect(Z,O,Q,k,M,St),k.side=ti,k.needsUpdate=!0,x.renderBufferDirect(Z,O,Q,k,M,St),k.side=Nn):x.renderBufferDirect(Z,O,Q,k,M,St),M.onAfterRender(x,O,Z,Q,k,St)}function _n(M,O,Z){O.isScene!==!0&&(O=at);let Q=q.get(M),k=f.state.lights,St=f.state.shadowsArray,Rt=k.state.version,Lt=st.getParameters(M,k.state,St,O,Z),Bt=st.getProgramCacheKey(Lt),Ht=Q.programs;Q.environment=M.isMeshStandardMaterial?O.environment:null,Q.fog=O.fog,Q.envMap=(M.isMeshStandardMaterial?P:_).get(M.envMap||Q.environment),Q.envMapRotation=Q.environment!==null&&M.envMap===null?O.environmentRotation:M.envMapRotation,Ht===void 0&&(M.addEventListener("dispose",Zt),Ht=new Map,Q.programs=Ht);let Xt=Ht.get(Bt);if(Xt!==void 0){if(Q.currentProgram===Xt&&Q.lightsStateVersion===Rt)return Je(M,Lt),Xt}else Lt.uniforms=st.getUniforms(M),M.onBeforeCompile(Lt,x),Xt=st.acquireProgram(Lt,Bt),Ht.set(Bt,Xt),Q.uniforms=Lt.uniforms;let Ft=Q.uniforms;return(!M.isShaderMaterial&&!M.isRawShaderMaterial||M.clipping===!0)&&(Ft.clippingPlanes=lt.uniform),Je(M,Lt),Q.needsLights=Et(M),Q.lightsStateVersion=Rt,Q.needsLights&&(Ft.ambientLightColor.value=k.state.ambient,Ft.lightProbe.value=k.state.probe,Ft.directionalLights.value=k.state.directional,Ft.directionalLightShadows.value=k.state.directionalShadow,Ft.spotLights.value=k.state.spot,Ft.spotLightShadows.value=k.state.spotShadow,Ft.rectAreaLights.value=k.state.rectArea,Ft.ltc_1.value=k.state.rectAreaLTC1,Ft.ltc_2.value=k.state.rectAreaLTC2,Ft.pointLights.value=k.state.point,Ft.pointLightShadows.value=k.state.pointShadow,Ft.hemisphereLights.value=k.state.hemi,Ft.directionalShadowMap.value=k.state.directionalShadowMap,Ft.directionalShadowMatrix.value=k.state.directionalShadowMatrix,Ft.spotShadowMap.value=k.state.spotShadowMap,Ft.spotLightMatrix.value=k.state.spotLightMatrix,Ft.spotLightMap.value=k.state.spotLightMap,Ft.pointShadowMap.value=k.state.pointShadowMap,Ft.pointShadowMatrix.value=k.state.pointShadowMatrix),Q.currentProgram=Xt,Q.uniformsList=null,Xt}function Ze(M){if(M.uniformsList===null){let O=M.currentProgram.getUniforms();M.uniformsList=$i.seqWithValue(O.seq,M.uniforms)}return M.uniformsList}function Je(M,O){let Z=q.get(M);Z.outputColorSpace=O.outputColorSpace,Z.batching=O.batching,Z.batchingColor=O.batchingColor,Z.instancing=O.instancing,Z.instancingColor=O.instancingColor,Z.instancingMorph=O.instancingMorph,Z.skinning=O.skinning,Z.morphTargets=O.morphTargets,Z.morphNormals=O.morphNormals,Z.morphColors=O.morphColors,Z.morphTargetsCount=O.morphTargetsCount,Z.numClippingPlanes=O.numClippingPlanes,Z.numIntersection=O.numClipIntersection,Z.vertexAlphas=O.vertexAlphas,Z.vertexTangents=O.vertexTangents,Z.toneMapping=O.toneMapping}function D(M,O,Z,Q,k){O.isScene!==!0&&(O=at),y.resetTextureUnits();let St=O.fog,Rt=Q.isMeshStandardMaterial?O.environment:null,Lt=L===null?x.outputColorSpace:L.isXRRenderTarget===!0?L.texture.colorSpace:hs,Bt=(Q.isMeshStandardMaterial?P:_).get(Q.envMap||Rt),Ht=Q.vertexColors===!0&&!!Z.attributes.color&&Z.attributes.color.itemSize===4,Xt=!!Z.attributes.tangent&&(!!Q.normalMap||Q.anisotropy>0),Ft=!!Z.morphAttributes.position,Qt=!!Z.morphAttributes.normal,re=!!Z.morphAttributes.color,de=Qn;Q.toneMapped&&(L===null||L.isXRRenderTarget===!0)&&(de=x.toneMapping);let Ue=Z.morphAttributes.position||Z.morphAttributes.normal||Z.morphAttributes.color,ae=Ue!==void 0?Ue.length:0,Gt=q.get(Q),hn=f.state.lights;if(pt===!0&&(ht===!0||M!==S)){let un=M===S&&Q.id===E;lt.setState(Q,M,un)}let oe=!1;Q.version===Gt.__version?(Gt.needsLights&&Gt.lightsStateVersion!==hn.state.version||Gt.outputColorSpace!==Lt||k.isBatchedMesh&&Gt.batching===!1||!k.isBatchedMesh&&Gt.batching===!0||k.isBatchedMesh&&Gt.batchingColor===!0&&k.colorTexture===null||k.isBatchedMesh&&Gt.batchingColor===!1&&k.colorTexture!==null||k.isInstancedMesh&&Gt.instancing===!1||!k.isInstancedMesh&&Gt.instancing===!0||k.isSkinnedMesh&&Gt.skinning===!1||!k.isSkinnedMesh&&Gt.skinning===!0||k.isInstancedMesh&&Gt.instancingColor===!0&&k.instanceColor===null||k.isInstancedMesh&&Gt.instancingColor===!1&&k.instanceColor!==null||k.isInstancedMesh&&Gt.instancingMorph===!0&&k.morphTexture===null||k.isInstancedMesh&&Gt.instancingMorph===!1&&k.morphTexture!==null||Gt.envMap!==Bt||Q.fog===!0&&Gt.fog!==St||Gt.numClippingPlanes!==void 0&&(Gt.numClippingPlanes!==lt.numPlanes||Gt.numIntersection!==lt.numIntersection)||Gt.vertexAlphas!==Ht||Gt.vertexTangents!==Xt||Gt.morphTargets!==Ft||Gt.morphNormals!==Qt||Gt.morphColors!==re||Gt.toneMapping!==de||Gt.morphTargetsCount!==ae)&&(oe=!0):(oe=!0,Gt.__version=Q.version);let nn=Gt.currentProgram;oe===!0&&(nn=_n(Q,O,k));let Ii=!1,sn=!1,_s=!1,ve=nn.getUniforms(),bn=Gt.uniforms;if(A.useProgram(nn.program)&&(Ii=!0,sn=!0,_s=!0),Q.id!==E&&(E=Q.id,sn=!0),Ii||S!==M){A.buffers.depth.getReversed()?(_t.copy(M.projectionMatrix),nu(_t),iu(_t),ve.setValue(I,"projectionMatrix",_t)):ve.setValue(I,"projectionMatrix",M.projectionMatrix),ve.setValue(I,"viewMatrix",M.matrixWorldInverse);let Wn=ve.map.cameraPosition;Wn!==void 0&&Wn.setValue(I,Wt.setFromMatrixPosition(M.matrixWorld)),Nt.logarithmicDepthBuffer&&ve.setValue(I,"logDepthBufFC",2/(Math.log(M.far+1)/Math.LN2)),(Q.isMeshPhongMaterial||Q.isMeshToonMaterial||Q.isMeshLambertMaterial||Q.isMeshBasicMaterial||Q.isMeshStandardMaterial||Q.isShaderMaterial)&&ve.setValue(I,"isOrthographic",M.isOrthographicCamera===!0),S!==M&&(S=M,sn=!0,_s=!0)}if(k.isSkinnedMesh){ve.setOptional(I,k,"bindMatrix"),ve.setOptional(I,k,"bindMatrixInverse");let un=k.skeleton;un&&(un.boneTexture===null&&un.computeBoneTexture(),ve.setValue(I,"boneTexture",un.boneTexture,y))}k.isBatchedMesh&&(ve.setOptional(I,k,"batchingTexture"),ve.setValue(I,"batchingTexture",k._matricesTexture,y),ve.setOptional(I,k,"batchingIdTexture"),ve.setValue(I,"batchingIdTexture",k._indirectTexture,y),ve.setOptional(I,k,"batchingColorTexture"),k._colorsTexture!==null&&ve.setValue(I,"batchingColorTexture",k._colorsTexture,y));let vs=Z.morphAttributes;if((vs.position!==void 0||vs.normal!==void 0||vs.color!==void 0)&&It.update(k,Z,nn),(sn||Gt.receiveShadow!==k.receiveShadow)&&(Gt.receiveShadow=k.receiveShadow,ve.setValue(I,"receiveShadow",k.receiveShadow)),Q.isMeshGouraudMaterial&&Q.envMap!==null&&(bn.envMap.value=Bt,bn.flipEnvMap.value=Bt.isCubeTexture&&Bt.isRenderTargetTexture===!1?-1:1),Q.isMeshStandardMaterial&&Q.envMap===null&&O.environment!==null&&(bn.envMapIntensity.value=O.environmentIntensity),sn&&(ve.setValue(I,"toneMappingExposure",x.toneMappingExposure),Gt.needsLights&&nt(bn,_s),St&&Q.fog===!0&&ut.refreshFogUniforms(bn,St),ut.refreshMaterialUniforms(bn,Q,W,ot,f.state.transmissionRenderTarget[M.id]),$i.upload(I,Ze(Gt),bn,y)),Q.isShaderMaterial&&Q.uniformsNeedUpdate===!0&&($i.upload(I,Ze(Gt),bn,y),Q.uniformsNeedUpdate=!1),Q.isSpriteMaterial&&ve.setValue(I,"center",k.center),ve.setValue(I,"modelViewMatrix",k.modelViewMatrix),ve.setValue(I,"normalMatrix",k.normalMatrix),ve.setValue(I,"modelMatrix",k.matrixWorld),Q.isShaderMaterial||Q.isRawShaderMaterial){let un=Q.uniformsGroups;for(let Wn=0,Xn=un.length;Wn<Xn;Wn++){let Sc=un[Wn];B.update(Sc,nn),B.bind(Sc,nn)}}return nn}function nt(M,O){M.ambientLightColor.needsUpdate=O,M.lightProbe.needsUpdate=O,M.directionalLights.needsUpdate=O,M.directionalLightShadows.needsUpdate=O,M.pointLights.needsUpdate=O,M.pointLightShadows.needsUpdate=O,M.spotLights.needsUpdate=O,M.spotLightShadows.needsUpdate=O,M.rectAreaLights.needsUpdate=O,M.hemisphereLights.needsUpdate=O}function Et(M){return M.isMeshLambertMaterial||M.isMeshToonMaterial||M.isMeshPhongMaterial||M.isMeshStandardMaterial||M.isShadowMaterial||M.isShaderMaterial&&M.lights===!0}this.getActiveCubeFace=function(){return R},this.getActiveMipmapLevel=function(){return T},this.getRenderTarget=function(){return L},this.setRenderTargetTextures=function(M,O,Z){q.get(M.texture).__webglTexture=O,q.get(M.depthTexture).__webglTexture=Z;let Q=q.get(M);Q.__hasExternalTextures=!0,Q.__autoAllocateDepthBuffer=Z===void 0,Q.__autoAllocateDepthBuffer||vt.has("WEBGL_multisampled_render_to_texture")===!0&&(console.warn("THREE.WebGLRenderer: Render-to-texture extension was disabled because an external texture was provided"),Q.__useRenderToTexture=!1)},this.setRenderTargetFramebuffer=function(M,O){let Z=q.get(M);Z.__webglFramebuffer=O,Z.__useDefaultFramebuffer=O===void 0},this.setRenderTarget=function(M,O=0,Z=0){L=M,R=O,T=Z;let Q=!0,k=null,St=!1,Rt=!1;if(M){let Bt=q.get(M);if(Bt.__useDefaultFramebuffer!==void 0)A.bindFramebuffer(I.FRAMEBUFFER,null),Q=!1;else if(Bt.__webglFramebuffer===void 0)y.setupRenderTarget(M);else if(Bt.__hasExternalTextures)y.rebindTextures(M,q.get(M.texture).__webglTexture,q.get(M.depthTexture).__webglTexture);else if(M.depthBuffer){let Ft=M.depthTexture;if(Bt.__boundDepthTexture!==Ft){if(Ft!==null&&q.has(Ft)&&(M.width!==Ft.image.width||M.height!==Ft.image.height))throw new Error("WebGLRenderTarget: Attached DepthTexture is initialized to the incorrect size.");y.setupDepthRenderbuffer(M)}}let Ht=M.texture;(Ht.isData3DTexture||Ht.isDataArrayTexture||Ht.isCompressedArrayTexture)&&(Rt=!0);let Xt=q.get(M).__webglFramebuffer;M.isWebGLCubeRenderTarget?(Array.isArray(Xt[O])?k=Xt[O][Z]:k=Xt[O],St=!0):M.samples>0&&y.useMultisampledRTT(M)===!1?k=q.get(M).__webglMultisampledFramebuffer:Array.isArray(Xt)?k=Xt[Z]:k=Xt,C.copy(M.viewport),tt.copy(M.scissor),U=M.scissorTest}else C.copy(yt).multiplyScalar(W).floor(),tt.copy(kt).multiplyScalar(W).floor(),U=Ut;if(A.bindFramebuffer(I.FRAMEBUFFER,k)&&Q&&A.drawBuffers(M,k),A.viewport(C),A.scissor(tt),A.setScissorTest(U),St){let Bt=q.get(M.texture);I.framebufferTexture2D(I.FRAMEBUFFER,I.COLOR_ATTACHMENT0,I.TEXTURE_CUBE_MAP_POSITIVE_X+O,Bt.__webglTexture,Z)}else if(Rt){let Bt=q.get(M.texture),Ht=O||0;I.framebufferTextureLayer(I.FRAMEBUFFER,I.COLOR_ATTACHMENT0,Bt.__webglTexture,Z||0,Ht)}E=-1},this.readRenderTargetPixels=function(M,O,Z,Q,k,St,Rt){if(!(M&&M.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Lt=q.get(M).__webglFramebuffer;if(M.isWebGLCubeRenderTarget&&Rt!==void 0&&(Lt=Lt[Rt]),Lt){A.bindFramebuffer(I.FRAMEBUFFER,Lt);try{let Bt=M.texture,Ht=Bt.format,Xt=Bt.type;if(!Nt.textureFormatReadable(Ht)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(!Nt.textureTypeReadable(Xt)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}O>=0&&O<=M.width-Q&&Z>=0&&Z<=M.height-k&&I.readPixels(O,Z,Q,k,Ct.convert(Ht),Ct.convert(Xt),St)}finally{let Bt=L!==null?q.get(L).__webglFramebuffer:null;A.bindFramebuffer(I.FRAMEBUFFER,Bt)}}},this.readRenderTargetPixelsAsync=async function(M,O,Z,Q,k,St,Rt){if(!(M&&M.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Lt=q.get(M).__webglFramebuffer;if(M.isWebGLCubeRenderTarget&&Rt!==void 0&&(Lt=Lt[Rt]),Lt){let Bt=M.texture,Ht=Bt.format,Xt=Bt.type;if(!Nt.textureFormatReadable(Ht))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(!Nt.textureTypeReadable(Xt))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");if(O>=0&&O<=M.width-Q&&Z>=0&&Z<=M.height-k){A.bindFramebuffer(I.FRAMEBUFFER,Lt);let Ft=I.createBuffer();I.bindBuffer(I.PIXEL_PACK_BUFFER,Ft),I.bufferData(I.PIXEL_PACK_BUFFER,St.byteLength,I.STREAM_READ),I.readPixels(O,Z,Q,k,Ct.convert(Ht),Ct.convert(Xt),0);let Qt=L!==null?q.get(L).__webglFramebuffer:null;A.bindFramebuffer(I.FRAMEBUFFER,Qt);let re=I.fenceSync(I.SYNC_GPU_COMMANDS_COMPLETE,0);return I.flush(),await eu(I,re,4),I.bindBuffer(I.PIXEL_PACK_BUFFER,Ft),I.getBufferSubData(I.PIXEL_PACK_BUFFER,0,St),I.deleteBuffer(Ft),I.deleteSync(re),St}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")}},this.copyFramebufferToTexture=function(M,O=null,Z=0){M.isTexture!==!0&&(Ts("WebGLRenderer: copyFramebufferToTexture function signature has changed."),O=arguments[0]||null,M=arguments[1]);let Q=Math.pow(2,-Z),k=Math.floor(M.image.width*Q),St=Math.floor(M.image.height*Q),Rt=O!==null?O.x:0,Lt=O!==null?O.y:0;y.setTexture2D(M,0),I.copyTexSubImage2D(I.TEXTURE_2D,Z,0,0,Rt,Lt,k,St),A.unbindTexture()},this.copyTextureToTexture=function(M,O,Z=null,Q=null,k=0){M.isTexture!==!0&&(Ts("WebGLRenderer: copyTextureToTexture function signature has changed."),Q=arguments[0]||null,M=arguments[1],O=arguments[2],k=arguments[3]||0,Z=null);let St,Rt,Lt,Bt,Ht,Xt,Ft,Qt,re,de=M.isCompressedTexture?M.mipmaps[k]:M.image;Z!==null?(St=Z.max.x-Z.min.x,Rt=Z.max.y-Z.min.y,Lt=Z.isBox3?Z.max.z-Z.min.z:1,Bt=Z.min.x,Ht=Z.min.y,Xt=Z.isBox3?Z.min.z:0):(St=de.width,Rt=de.height,Lt=de.depth||1,Bt=0,Ht=0,Xt=0),Q!==null?(Ft=Q.x,Qt=Q.y,re=Q.z):(Ft=0,Qt=0,re=0);let Ue=Ct.convert(O.format),ae=Ct.convert(O.type),Gt;O.isData3DTexture?(y.setTexture3D(O,0),Gt=I.TEXTURE_3D):O.isDataArrayTexture||O.isCompressedArrayTexture?(y.setTexture2DArray(O,0),Gt=I.TEXTURE_2D_ARRAY):(y.setTexture2D(O,0),Gt=I.TEXTURE_2D),I.pixelStorei(I.UNPACK_FLIP_Y_WEBGL,O.flipY),I.pixelStorei(I.UNPACK_PREMULTIPLY_ALPHA_WEBGL,O.premultiplyAlpha),I.pixelStorei(I.UNPACK_ALIGNMENT,O.unpackAlignment);let hn=I.getParameter(I.UNPACK_ROW_LENGTH),oe=I.getParameter(I.UNPACK_IMAGE_HEIGHT),nn=I.getParameter(I.UNPACK_SKIP_PIXELS),Ii=I.getParameter(I.UNPACK_SKIP_ROWS),sn=I.getParameter(I.UNPACK_SKIP_IMAGES);I.pixelStorei(I.UNPACK_ROW_LENGTH,de.width),I.pixelStorei(I.UNPACK_IMAGE_HEIGHT,de.height),I.pixelStorei(I.UNPACK_SKIP_PIXELS,Bt),I.pixelStorei(I.UNPACK_SKIP_ROWS,Ht),I.pixelStorei(I.UNPACK_SKIP_IMAGES,Xt);let _s=M.isDataArrayTexture||M.isData3DTexture,ve=O.isDataArrayTexture||O.isData3DTexture;if(M.isRenderTargetTexture||M.isDepthTexture){let bn=q.get(M),vs=q.get(O),un=q.get(bn.__renderTarget),Wn=q.get(vs.__renderTarget);A.bindFramebuffer(I.READ_FRAMEBUFFER,un.__webglFramebuffer),A.bindFramebuffer(I.DRAW_FRAMEBUFFER,Wn.__webglFramebuffer);for(let Xn=0;Xn<Lt;Xn++)_s&&I.framebufferTextureLayer(I.READ_FRAMEBUFFER,I.COLOR_ATTACHMENT0,q.get(M).__webglTexture,k,Xt+Xn),M.isDepthTexture?(ve&&I.framebufferTextureLayer(I.DRAW_FRAMEBUFFER,I.COLOR_ATTACHMENT0,q.get(O).__webglTexture,k,re+Xn),I.blitFramebuffer(Bt,Ht,St,Rt,Ft,Qt,St,Rt,I.DEPTH_BUFFER_BIT,I.NEAREST)):ve?I.copyTexSubImage3D(Gt,k,Ft,Qt,re+Xn,Bt,Ht,St,Rt):I.copyTexSubImage2D(Gt,k,Ft,Qt,re+Xn,Bt,Ht,St,Rt);A.bindFramebuffer(I.READ_FRAMEBUFFER,null),A.bindFramebuffer(I.DRAW_FRAMEBUFFER,null)}else ve?M.isDataTexture||M.isData3DTexture?I.texSubImage3D(Gt,k,Ft,Qt,re,St,Rt,Lt,Ue,ae,de.data):O.isCompressedArrayTexture?I.compressedTexSubImage3D(Gt,k,Ft,Qt,re,St,Rt,Lt,Ue,de.data):I.texSubImage3D(Gt,k,Ft,Qt,re,St,Rt,Lt,Ue,ae,de):M.isDataTexture?I.texSubImage2D(I.TEXTURE_2D,k,Ft,Qt,St,Rt,Ue,ae,de.data):M.isCompressedTexture?I.compressedTexSubImage2D(I.TEXTURE_2D,k,Ft,Qt,de.width,de.height,Ue,de.data):I.texSubImage2D(I.TEXTURE_2D,k,Ft,Qt,St,Rt,Ue,ae,de);I.pixelStorei(I.UNPACK_ROW_LENGTH,hn),I.pixelStorei(I.UNPACK_IMAGE_HEIGHT,oe),I.pixelStorei(I.UNPACK_SKIP_PIXELS,nn),I.pixelStorei(I.UNPACK_SKIP_ROWS,Ii),I.pixelStorei(I.UNPACK_SKIP_IMAGES,sn),k===0&&O.generateMipmaps&&I.generateMipmap(Gt),A.unbindTexture()},this.copyTextureToTexture3D=function(M,O,Z=null,Q=null,k=0){return M.isTexture!==!0&&(Ts("WebGLRenderer: copyTextureToTexture3D function signature has changed."),Z=arguments[0]||null,Q=arguments[1]||null,M=arguments[2],O=arguments[3],k=arguments[4]||0),Ts('WebGLRenderer: copyTextureToTexture3D function has been deprecated. Use "copyTextureToTexture" instead.'),this.copyTextureToTexture(M,O,Z,Q,k)},this.initRenderTarget=function(M){q.get(M).__webglFramebuffer===void 0&&y.setupRenderTarget(M)},this.initTexture=function(M){M.isCubeTexture?y.setTextureCube(M,0):M.isData3DTexture?y.setTexture3D(M,0):M.isDataArrayTexture||M.isCompressedArrayTexture?y.setTexture2DArray(M,0):y.setTexture2D(M,0),A.unbindTexture()},this.resetState=function(){R=0,T=0,L=null,A.reset(),Yt.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return On}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorspace=ce._getDrawingBufferColorSpace(t),e.unpackColorSpace=ce._getUnpackColorSpace()}},Nr=class i{constructor(t,e=1,n=1e3){this.isFog=!0,this.name="",this.color=new Jt(t),this.near=e,this.far=n}clone(){return new i(this.color,this.near,this.far)}toJSON(){return{type:"Fog",name:this.name,color:this.color.getHex(),near:this.near,far:this.far}}},rs=class extends Xe{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new je,this.environmentIntensity=1,this.environmentRotation=new je,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),t.background!==null&&(this.background=t.background.clone()),t.environment!==null&&(this.environment=t.environment.clone()),t.fog!==null&&(this.fog=t.fog.clone()),this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),t.overrideMaterial!==null&&(this.overrideMaterial=t.overrideMaterial.clone()),this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(e.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(e.object.backgroundIntensity=this.backgroundIntensity),e.object.backgroundRotation=this.backgroundRotation.toArray(),this.environmentIntensity!==1&&(e.object.environmentIntensity=this.environmentIntensity),e.object.environmentRotation=this.environmentRotation.toArray(),e}},ko=class extends ke{constructor(t=null,e=1,n=1,r,s,a,o,c,l=on,u=on,h,d){super(null,a,o,c,l,u,r,s,h,d),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},Fr=class extends Ne{constructor(t,e,n,r=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=r}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},Xi=new me,bl=new me,dr=[],El=new Hn,jm=new me,Es=new qt,ws=new yi,ii=class extends qt{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new Fr(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let r=0;r<n;r++)this.setMatrixAt(r,jm)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new Hn),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Xi),El.copy(t.boundingBox).applyMatrix4(Xi),this.boundingBox.union(El)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new yi),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Xi),ws.copy(t.boundingSphere).applyMatrix4(Xi),this.boundingSphere.union(ws)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),t.morphTexture!==null&&(this.morphTexture=t.morphTexture.clone()),t.instanceColor!==null&&(this.instanceColor=t.instanceColor.clone()),this.count=t.count,t.boundingBox!==null&&(this.boundingBox=t.boundingBox.clone()),t.boundingSphere!==null&&(this.boundingSphere=t.boundingSphere.clone()),this}getColorAt(t,e){e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){e.fromArray(this.instanceMatrix.array,t*16)}getMorphAt(t,e){let n=e.morphTargetInfluences,r=this.morphTexture.source.data.data,s=n.length+1,a=t*s+1;for(let o=0;o<n.length;o++)n[o]=r[a+o]}raycast(t,e){let n=this.matrixWorld,r=this.count;if(Es.geometry=this.geometry,Es.material=this.material,Es.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),ws.copy(this.boundingSphere),ws.applyMatrix4(n),t.ray.intersectsSphere(ws)!==!1))for(let s=0;s<r;s++){this.getMatrixAt(s,Xi),bl.multiplyMatrices(n,Xi),Es.matrixWorld=bl,Es.raycast(t,dr);for(let a=0,o=dr.length;a<o;a++){let c=dr[a];c.instanceId=s,c.object=this,e.push(c)}dr.length=0}}setColorAt(t,e){this.instanceColor===null&&(this.instanceColor=new Fr(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),e.toArray(this.instanceColor.array,t*3)}setMatrixAt(t,e){e.toArray(this.instanceMatrix.array,t*16)}setMorphAt(t,e){let n=e.morphTargetInfluences,r=n.length+1;this.morphTexture===null&&(this.morphTexture=new ko(new Float32Array(r*this.count),r,this.count,dc,An));let s=this.morphTexture.source.data.data,a=0;for(let l=0;l<n.length;l++)a+=n[l];let o=this.geometry.morphTargetsRelative?1:1-a,c=r*t;s[c]=o,s.set(n,c+1)}updateMorphTargets(){}dispose(){return this.dispatchEvent({type:"dispose"}),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this}},cn=class extends ke{constructor(t,e,n,r,s,a,o,c,l){super(t,e,n,r,s,a,o,c,l),this.isCanvasTexture=!0,this.needsUpdate=!0}},fn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200}getPoint(){return console.warn("THREE.Curve: .getPoint() not implemented."),null}getPointAt(t,e){let n=this.getUtoTmapping(t);return this.getPoint(n,e)}getPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return e}getSpacedPoints(t=5){let e=[];for(let n=0;n<=t;n++)e.push(this.getPointAt(n/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],n,r=this.getPoint(0),s=0;e.push(0);for(let a=1;a<=t;a++)n=this.getPoint(a/t),s+=n.distanceTo(r),e.push(s),r=n;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e){let n=this.getLengths(),r=0,s=n.length,a;e?a=e:a=t*n[s-1];let o=0,c=s-1,l;for(;o<=c;)if(r=Math.floor(o+(c-o)/2),l=n[r]-a,l<0)o=r+1;else if(l>0)c=r-1;else{c=r;break}if(r=c,n[r]===a)return r/(s-1);let u=n[r],d=n[r+1]-u,p=(a-u)/d;return(r+p)/(s-1)}getTangent(t,e){let r=t-1e-4,s=t+1e-4;r<0&&(r=0),s>1&&(s=1);let a=this.getPoint(r),o=this.getPoint(s),c=e||(a.isVector2?new Dt:new V);return c.copy(o).sub(a).normalize(),c}getTangentAt(t,e){let n=this.getUtoTmapping(t);return this.getTangent(n,e)}computeFrenetFrames(t,e){let n=new V,r=[],s=[],a=[],o=new V,c=new me;for(let p=0;p<=t;p++){let g=p/t;r[p]=this.getTangentAt(g,new V)}s[0]=new V,a[0]=new V;let l=Number.MAX_VALUE,u=Math.abs(r[0].x),h=Math.abs(r[0].y),d=Math.abs(r[0].z);u<=l&&(l=u,n.set(1,0,0)),h<=l&&(l=h,n.set(0,1,0)),d<=l&&n.set(0,0,1),o.crossVectors(r[0],n).normalize(),s[0].crossVectors(r[0],o),a[0].crossVectors(r[0],s[0]);for(let p=1;p<=t;p++){if(s[p]=s[p-1].clone(),a[p]=a[p-1].clone(),o.crossVectors(r[p-1],r[p]),o.length()>Number.EPSILON){o.normalize();let g=Math.acos(ze(r[p-1].dot(r[p]),-1,1));s[p].applyMatrix4(c.makeRotationAxis(o,g))}a[p].crossVectors(r[p],s[p])}if(e===!0){let p=Math.acos(ze(s[0].dot(s[t]),-1,1));p/=t,r[0].dot(o.crossVectors(s[0],s[t]))>0&&(p=-p);for(let g=1;g<=t;g++)s[g].applyMatrix4(c.makeRotationAxis(r[g],p*g)),a[g].crossVectors(r[g],s[g])}return{tangents:r,normals:s,binormals:a}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}toJSON(){let t={metadata:{version:4.6,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this}},Ns=class extends fn{constructor(t=0,e=0,n=1,r=1,s=0,a=Math.PI*2,o=!1,c=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=n,this.yRadius=r,this.aStartAngle=s,this.aEndAngle=a,this.aClockwise=o,this.aRotation=c}getPoint(t,e=new Dt){let n=e,r=Math.PI*2,s=this.aEndAngle-this.aStartAngle,a=Math.abs(s)<Number.EPSILON;for(;s<0;)s+=r;for(;s>r;)s-=r;s<Number.EPSILON&&(a?s=0:s=r),this.aClockwise===!0&&!a&&(s===r?s=-r:s=s-r);let o=this.aStartAngle+t*s,c=this.aX+this.xRadius*Math.cos(o),l=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),h=Math.sin(this.aRotation),d=c-this.aX,p=l-this.aY;c=d*u-p*h+this.aX,l=d*h+p*u+this.aY}return n.set(c,l)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},Ho=class extends Ns{constructor(t,e,n,r,s,a){super(t,e,n,n,r,s,a),this.isArcCurve=!0,this.type="ArcCurve"}};fr=new V,La=new vc,Ua=new vc,Da=new vc,Si=class extends fn{constructor(t=[],e=!1,n="centripetal",r=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=n,this.tension=r}getPoint(t,e=new V){let n=e,r=this.points,s=r.length,a=(s-(this.closed?0:1))*t,o=Math.floor(a),c=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/s)+1)*s:c===0&&o===s-1&&(o=s-2,c=1);let l,u;this.closed||o>0?l=r[(o-1)%s]:(fr.subVectors(r[0],r[1]).add(r[0]),l=fr);let h=r[o%s],d=r[(o+1)%s];if(this.closed||o+2<s?u=r[(o+2)%s]:(fr.subVectors(r[s-1],r[s-2]).add(r[s-1]),u=fr),this.curveType==="centripetal"||this.curveType==="chordal"){let p=this.curveType==="chordal"?.5:.25,g=Math.pow(l.distanceToSquared(h),p),v=Math.pow(h.distanceToSquared(d),p),m=Math.pow(d.distanceToSquared(u),p);v<1e-4&&(v=1),g<1e-4&&(g=v),m<1e-4&&(m=v),La.initNonuniformCatmullRom(l.x,h.x,d.x,u.x,g,v,m),Ua.initNonuniformCatmullRom(l.y,h.y,d.y,u.y,g,v,m),Da.initNonuniformCatmullRom(l.z,h.z,d.z,u.z,g,v,m)}else this.curveType==="catmullrom"&&(La.initCatmullRom(l.x,h.x,d.x,u.x,this.tension),Ua.initCatmullRom(l.y,h.y,d.y,u.y,this.tension),Da.initCatmullRom(l.z,h.z,d.z,u.z,this.tension));return n.set(La.calc(c),Ua.calc(c),Da.calc(c)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let r=t.points[e];this.points.push(r.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let r=this.points[e];t.points.push(r.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let r=t.points[e];this.points.push(new V().fromArray(r))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};Or=class extends fn{constructor(t=new Dt,e=new Dt,n=new Dt,r=new Dt){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=n,this.v3=r}getPoint(t,e=new Dt){let n=e,r=this.v0,s=this.v1,a=this.v2,o=this.v3;return n.set(Is(t,r.x,s.x,a.x,o.x),Is(t,r.y,s.y,a.y,o.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},Vo=class extends fn{constructor(t=new V,e=new V,n=new V,r=new V){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=n,this.v3=r}getPoint(t,e=new V){let n=e,r=this.v0,s=this.v1,a=this.v2,o=this.v3;return n.set(Is(t,r.x,s.x,a.x,o.x),Is(t,r.y,s.y,a.y,o.y),Is(t,r.z,s.z,a.z,o.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},Br=class extends fn{constructor(t=new Dt,e=new Dt){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new Dt){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new Dt){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Go=class extends fn{constructor(t=new V,e=new V){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new V){let n=e;return t===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(t).add(this.v1)),n}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new V){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},zr=class extends fn{constructor(t=new Dt,e=new Dt,n=new Dt){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new Dt){let n=e,r=this.v0,s=this.v1,a=this.v2;return n.set(Cs(t,r.x,s.x,a.x),Cs(t,r.y,s.y,a.y)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},kr=class extends fn{constructor(t=new V,e=new V,n=new V){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=n}getPoint(t,e=new V){let n=e,r=this.v0,s=this.v1,a=this.v2;return n.set(Cs(t,r.x,s.x,a.x),Cs(t,r.y,s.y,a.y),Cs(t,r.z,s.z,a.z)),n}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Hr=class extends fn{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new Dt){let n=e,r=this.points,s=(r.length-1)*t,a=Math.floor(s),o=s-a,c=r[a===0?a:a-1],l=r[a],u=r[a>r.length-2?r.length-1:a+1],h=r[a>r.length-3?r.length-1:a+2];return n.set(wl(o,c.x,l.x,u.x,h.x),wl(o,c.y,l.y,u.y,h.y)),n}copy(t){super.copy(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let r=t.points[e];this.points.push(r.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,n=this.points.length;e<n;e++){let r=this.points[e];t.points.push(r.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,n=t.points.length;e<n;e++){let r=t.points[e];this.points.push(new Dt().fromArray(r))}return this}},Vr=Object.freeze({__proto__:null,ArcCurve:Ho,CatmullRomCurve3:Si,CubicBezierCurve:Or,CubicBezierCurve3:Vo,EllipseCurve:Ns,LineCurve:Br,LineCurve3:Go,QuadraticBezierCurve:zr,QuadraticBezierCurve3:kr,SplineCurve:Hr}),Wo=class extends fn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let n=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Vr[n](e,t))}return this}getPoint(t,e){let n=t*this.getLength(),r=this.getCurveLengths(),s=0;for(;s<r.length;){if(r[s]>=n){let a=r[s]-n,o=this.curves[s],c=o.getLength(),l=c===0?0:1-a/c;return o.getPointAt(l,e)}s++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let n=0,r=this.curves.length;n<r;n++)e+=this.curves[n].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let n=0;n<=t;n++)e.push(this.getPoint(n/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],n;for(let r=0,s=this.curves;r<s.length;r++){let a=s[r],o=a.isEllipseCurve?t*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?t*a.points.length:t,c=a.getPoints(o);for(let l=0;l<c.length;l++){let u=c[l];n&&n.equals(u)||(e.push(u),n=u)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let r=t.curves[e];this.curves.push(r.clone())}return this.autoClose=t.autoClose,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,n=this.curves.length;e<n;e++){let r=this.curves[e];t.curves.push(r.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,n=t.curves.length;e<n;e++){let r=t.curves[e];this.curves.push(new Vr[r.type]().fromJSON(r))}return this}},Gr=class extends Wo{constructor(t){super(),this.type="Path",this.currentPoint=new Dt,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,n=t.length;e<n;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let n=new Br(this.currentPoint.clone(),new Dt(t,e));return this.curves.push(n),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,n,r){let s=new zr(this.currentPoint.clone(),new Dt(t,e),new Dt(n,r));return this.curves.push(s),this.currentPoint.set(n,r),this}bezierCurveTo(t,e,n,r,s,a){let o=new Or(this.currentPoint.clone(),new Dt(t,e),new Dt(n,r),new Dt(s,a));return this.curves.push(o),this.currentPoint.set(s,a),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),n=new Hr(e);return this.curves.push(n),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,n,r,s,a){let o=this.currentPoint.x,c=this.currentPoint.y;return this.absarc(t+o,e+c,n,r,s,a),this}absarc(t,e,n,r,s,a){return this.absellipse(t,e,n,n,r,s,a),this}ellipse(t,e,n,r,s,a,o,c){let l=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(t+l,e+u,n,r,s,a,o,c),this}absellipse(t,e,n,r,s,a,o,c){let l=new Ns(t,e,n,r,s,a,o,c);if(this.curves.length>0){let h=l.getPoint(0);h.equals(this.currentPoint)||this.lineTo(h.x,h.y)}this.curves.push(l);let u=l.getPoint(1);return this.currentPoint.copy(u),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},as=class i extends Ye{constructor(t=1,e=32,n=0,r=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:r},e=Math.max(3,e);let s=[],a=[],o=[],c=[],l=new V,u=new Dt;a.push(0,0,0),o.push(0,0,1),c.push(.5,.5);for(let h=0,d=3;h<=e;h++,d+=3){let p=n+h/e*r;l.x=t*Math.cos(p),l.y=t*Math.sin(p),a.push(l.x,l.y,l.z),o.push(0,0,1),u.x=(a[d]/t+1)/2,u.y=(a[d+1]/t+1)/2,c.push(u.x,u.y)}for(let h=1;h<=e;h++)s.push(h,h+1,0);this.setIndex(s),this.setAttribute("position",new he(a,3)),this.setAttribute("normal",new he(o,3)),this.setAttribute("uv",new he(c,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.segments,t.thetaStart,t.thetaLength)}},Te=class i extends Ye{constructor(t=1,e=1,n=1,r=32,s=1,a=!1,o=0,c=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:r,heightSegments:s,openEnded:a,thetaStart:o,thetaLength:c};let l=this;r=Math.floor(r),s=Math.floor(s);let u=[],h=[],d=[],p=[],g=0,v=[],m=n/2,f=0;w(),a===!1&&(t>0&&b(!0),e>0&&b(!1)),this.setIndex(u),this.setAttribute("position",new he(h,3)),this.setAttribute("normal",new he(d,3)),this.setAttribute("uv",new he(p,2));function w(){let x=new V,N=new V,R=0,T=(e-t)/n;for(let L=0;L<=s;L++){let E=[],S=L/s,C=S*(e-t)+t;for(let tt=0;tt<=r;tt++){let U=tt/r,Y=U*c+o,X=Math.sin(Y),$=Math.cos(Y);N.x=C*X,N.y=-S*n+m,N.z=C*$,h.push(N.x,N.y,N.z),x.set(X,T,$).normalize(),d.push(x.x,x.y,x.z),p.push(U,1-S),E.push(g++)}v.push(E)}for(let L=0;L<r;L++)for(let E=0;E<s;E++){let S=v[E][L],C=v[E+1][L],tt=v[E+1][L+1],U=v[E][L+1];(t>0||E!==0)&&(u.push(S,C,U),R+=3),(e>0||E!==s-1)&&(u.push(C,tt,U),R+=3)}l.addGroup(f,R,0),f+=R}function b(x){let N=g,R=new Dt,T=new V,L=0,E=x===!0?t:e,S=x===!0?1:-1;for(let tt=1;tt<=r;tt++)h.push(0,m*S,0),d.push(0,S,0),p.push(.5,.5),g++;let C=g;for(let tt=0;tt<=r;tt++){let Y=tt/r*c+o,X=Math.cos(Y),$=Math.sin(Y);T.x=E*$,T.y=m*S,T.z=E*X,h.push(T.x,T.y,T.z),d.push(0,S,0),R.x=X*.5+.5,R.y=$*.5*S+.5,p.push(R.x,R.y),g++}for(let tt=0;tt<r;tt++){let U=N+tt,Y=C+tt;x===!0?u.push(Y,Y+1,U):u.push(Y+1,Y,U),L+=3}l.addGroup(f,L,x===!0?1:2),f+=L}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},Fs=class i extends Te{constructor(t=1,e=1,n=32,r=1,s=!1,a=0,o=Math.PI*2){super(0,t,e,n,r,s,a,o),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:r,openEnded:s,thetaStart:a,thetaLength:o}}static fromJSON(t){return new i(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},Xo=class i extends Ye{constructor(t=[],e=[],n=1,r=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:t,indices:e,radius:n,detail:r};let s=[],a=[];o(r),l(n),u(),this.setAttribute("position",new he(s,3)),this.setAttribute("normal",new he(s.slice(),3)),this.setAttribute("uv",new he(a,2)),r===0?this.computeVertexNormals():this.normalizeNormals();function o(w){let b=new V,x=new V,N=new V;for(let R=0;R<e.length;R+=3)p(e[R+0],b),p(e[R+1],x),p(e[R+2],N),c(b,x,N,w)}function c(w,b,x,N){let R=N+1,T=[];for(let L=0;L<=R;L++){T[L]=[];let E=w.clone().lerp(x,L/R),S=b.clone().lerp(x,L/R),C=R-L;for(let tt=0;tt<=C;tt++)tt===0&&L===R?T[L][tt]=E:T[L][tt]=E.clone().lerp(S,tt/C)}for(let L=0;L<R;L++)for(let E=0;E<2*(R-L)-1;E++){let S=Math.floor(E/2);E%2===0?(d(T[L][S+1]),d(T[L+1][S]),d(T[L][S])):(d(T[L][S+1]),d(T[L+1][S+1]),d(T[L+1][S]))}}function l(w){let b=new V;for(let x=0;x<s.length;x+=3)b.x=s[x+0],b.y=s[x+1],b.z=s[x+2],b.normalize().multiplyScalar(w),s[x+0]=b.x,s[x+1]=b.y,s[x+2]=b.z}function u(){let w=new V;for(let b=0;b<s.length;b+=3){w.x=s[b+0],w.y=s[b+1],w.z=s[b+2];let x=m(w)/2/Math.PI+.5,N=f(w)/Math.PI+.5;a.push(x,1-N)}g(),h()}function h(){for(let w=0;w<a.length;w+=6){let b=a[w+0],x=a[w+2],N=a[w+4],R=Math.max(b,x,N),T=Math.min(b,x,N);R>.9&&T<.1&&(b<.2&&(a[w+0]+=1),x<.2&&(a[w+2]+=1),N<.2&&(a[w+4]+=1))}}function d(w){s.push(w.x,w.y,w.z)}function p(w,b){let x=w*3;b.x=t[x+0],b.y=t[x+1],b.z=t[x+2]}function g(){let w=new V,b=new V,x=new V,N=new V,R=new Dt,T=new Dt,L=new Dt;for(let E=0,S=0;E<s.length;E+=9,S+=6){w.set(s[E+0],s[E+1],s[E+2]),b.set(s[E+3],s[E+4],s[E+5]),x.set(s[E+6],s[E+7],s[E+8]),R.set(a[S+0],a[S+1]),T.set(a[S+2],a[S+3]),L.set(a[S+4],a[S+5]),N.copy(w).add(b).add(x).divideScalar(3);let C=m(N);v(R,S+0,w,C),v(T,S+2,b,C),v(L,S+4,x,C)}}function v(w,b,x,N){N<0&&w.x===1&&(a[b]=w.x-1),x.x===0&&x.z===0&&(a[b]=N/2/Math.PI+.5)}function m(w){return Math.atan2(w.z,-w.x)}function f(w){return Math.atan2(-w.y,Math.sqrt(w.x*w.x+w.z*w.z))}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.vertices,t.indices,t.radius,t.details)}},si=class extends Gr{constructor(t){super(t),this.uuid=us(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let n=0,r=this.holes.length;n<r;n++)e[n]=this.holes[n].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let r=t.holes[e];this.holes.push(r.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,n=this.holes.length;e<n;e++){let r=this.holes[e];t.holes.push(r.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,n=t.holes.length;e<n;e++){let r=t.holes[e];this.holes.push(new Gr().fromJSON(r))}return this}},a0={triangulate:function(i,t,e=2){let n=t&&t.length,r=n?t[0]*e:i.length,s=jl(i,0,r,e,!0),a=[];if(!s||s.next===s.prev)return a;let o,c,l,u,h,d,p;if(n&&(s=u0(i,t,s,e)),i.length>80*e){o=l=i[0],c=u=i[1];for(let g=e;g<r;g+=e)h=i[g],d=i[g+1],h<o&&(o=h),d<c&&(c=d),h>l&&(l=h),d>u&&(u=d);p=Math.max(l-o,u-c),p=p!==0?32767/p:0}return Os(s,a,e,o,c,p,0),a}};Ps=class i{static area(t){let e=t.length,n=0;for(let r=e-1,s=0;s<e;r=s++)n+=t[r].x*t[s].y-t[s].x*t[r].y;return n*.5}static isClockWise(t){return i.area(t)<0}static triangulateShape(t,e){let n=[],r=[],s=[];Al(t),Rl(n,t);let a=t.length;e.forEach(Al);for(let c=0;c<e.length;c++)r.push(a),a+=e[c].length,Rl(n,e[c]);let o=a0.triangulate(n,r);for(let c=0;c<o.length;c+=3)s.push(o.slice(c,c+3));return s}};Ei=class i extends Ye{constructor(t=new si([new Dt(.5,.5),new Dt(-.5,.5),new Dt(-.5,-.5),new Dt(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let n=this,r=[],s=[];for(let o=0,c=t.length;o<c;o++){let l=t[o];a(l)}this.setAttribute("position",new he(r,3)),this.setAttribute("uv",new he(s,2)),this.computeVertexNormals();function a(o){let c=[],l=e.curveSegments!==void 0?e.curveSegments:12,u=e.steps!==void 0?e.steps:1,h=e.depth!==void 0?e.depth:1,d=e.bevelEnabled!==void 0?e.bevelEnabled:!0,p=e.bevelThickness!==void 0?e.bevelThickness:.2,g=e.bevelSize!==void 0?e.bevelSize:p-.1,v=e.bevelOffset!==void 0?e.bevelOffset:0,m=e.bevelSegments!==void 0?e.bevelSegments:3,f=e.extrudePath,w=e.UVGenerator!==void 0?e.UVGenerator:b0,b,x=!1,N,R,T,L;f&&(b=f.getSpacedPoints(u),x=!0,d=!1,N=f.computeFrenetFrames(u,!1),R=new V,T=new V,L=new V),d||(m=0,p=0,g=0,v=0);let E=o.extractPoints(l),S=E.shape,C=E.holes;if(!Ps.isClockWise(S)){S=S.reverse();for(let j=0,et=C.length;j<et;j++){let I=C[j];Ps.isClockWise(I)&&(C[j]=I.reverse())}}let U=Ps.triangulateShape(S,C),Y=S;for(let j=0,et=C.length;j<et;j++){let I=C[j];S=S.concat(I)}function X(j,et,I){return et||console.error("THREE.ExtrudeGeometry: vec does not exist"),j.clone().addScaledVector(et,I)}let $=S.length,ot=U.length;function W(j,et,I){let Pt,vt,Nt,A=j.x-et.x,J=j.y-et.y,q=I.x-j.x,y=I.y-j.y,_=A*A+J*J,P=A*y-J*q;if(Math.abs(P)>Number.EPSILON){let z=Math.sqrt(_),F=Math.sqrt(q*q+y*y),H=et.x-J/z,st=et.y+A/z,ut=I.x-y/F,gt=I.y+q/F,bt=((ut-H)*y-(gt-st)*q)/(A*y-J*q);Pt=H+A*bt-j.x,vt=st+J*bt-j.y;let lt=Pt*Pt+vt*vt;if(lt<=2)return new Dt(Pt,vt);Nt=Math.sqrt(lt/2)}else{let z=!1;A>Number.EPSILON?q>Number.EPSILON&&(z=!0):A<-Number.EPSILON?q<-Number.EPSILON&&(z=!0):Math.sign(J)===Math.sign(y)&&(z=!0),z?(Pt=-J,vt=A,Nt=Math.sqrt(_)):(Pt=A,vt=J,Nt=Math.sqrt(_/2))}return new Dt(Pt/Nt,vt/Nt)}let mt=[];for(let j=0,et=Y.length,I=et-1,Pt=j+1;j<et;j++,I++,Pt++)I===et&&(I=0),Pt===et&&(Pt=0),mt[j]=W(Y[j],Y[I],Y[Pt]);let Tt=[],yt,kt=mt.concat();for(let j=0,et=C.length;j<et;j++){let I=C[j];yt=[];for(let Pt=0,vt=I.length,Nt=vt-1,A=Pt+1;Pt<vt;Pt++,Nt++,A++)Nt===vt&&(Nt=0),A===vt&&(A=0),yt[Pt]=W(I[Pt],I[Nt],I[A]);Tt.push(yt),kt=kt.concat(yt)}for(let j=0;j<m;j++){let et=j/m,I=p*Math.cos(et*Math.PI/2),Pt=g*Math.sin(et*Math.PI/2)+v;for(let vt=0,Nt=Y.length;vt<Nt;vt++){let A=X(Y[vt],mt[vt],Pt);_t(A.x,A.y,-I)}for(let vt=0,Nt=C.length;vt<Nt;vt++){let A=C[vt];yt=Tt[vt];for(let J=0,q=A.length;J<q;J++){let y=X(A[J],yt[J],Pt);_t(y.x,y.y,-I)}}}let Ut=g+v;for(let j=0;j<$;j++){let et=d?X(S[j],kt[j],Ut):S[j];x?(T.copy(N.normals[0]).multiplyScalar(et.x),R.copy(N.binormals[0]).multiplyScalar(et.y),L.copy(b[0]).add(T).add(R),_t(L.x,L.y,L.z)):_t(et.x,et.y,0)}for(let j=1;j<=u;j++)for(let et=0;et<$;et++){let I=d?X(S[et],kt[et],Ut):S[et];x?(T.copy(N.normals[j]).multiplyScalar(I.x),R.copy(N.binormals[j]).multiplyScalar(I.y),L.copy(b[j]).add(T).add(R),_t(L.x,L.y,L.z)):_t(I.x,I.y,h/u*j)}for(let j=m-1;j>=0;j--){let et=j/m,I=p*Math.cos(et*Math.PI/2),Pt=g*Math.sin(et*Math.PI/2)+v;for(let vt=0,Nt=Y.length;vt<Nt;vt++){let A=X(Y[vt],mt[vt],Pt);_t(A.x,A.y,h+I)}for(let vt=0,Nt=C.length;vt<Nt;vt++){let A=C[vt];yt=Tt[vt];for(let J=0,q=A.length;J<q;J++){let y=X(A[J],yt[J],Pt);x?_t(y.x,y.y+b[u-1].y,b[u-1].x+I):_t(y.x,y.y,h+I)}}}rt(),pt();function rt(){let j=r.length/3;if(d){let et=0,I=$*et;for(let Pt=0;Pt<ot;Pt++){let vt=U[Pt];it(vt[2]+I,vt[1]+I,vt[0]+I)}et=u+m*2,I=$*et;for(let Pt=0;Pt<ot;Pt++){let vt=U[Pt];it(vt[0]+I,vt[1]+I,vt[2]+I)}}else{for(let et=0;et<ot;et++){let I=U[et];it(I[2],I[1],I[0])}for(let et=0;et<ot;et++){let I=U[et];it(I[0]+$*u,I[1]+$*u,I[2]+$*u)}}n.addGroup(j,r.length/3-j,0)}function pt(){let j=r.length/3,et=0;ht(Y,et),et+=Y.length;for(let I=0,Pt=C.length;I<Pt;I++){let vt=C[I];ht(vt,et),et+=vt.length}n.addGroup(j,r.length/3-j,1)}function ht(j,et){let I=j.length;for(;--I>=0;){let Pt=I,vt=I-1;vt<0&&(vt=j.length-1);for(let Nt=0,A=u+m*2;Nt<A;Nt++){let J=$*Nt,q=$*(Nt+1),y=et+Pt+J,_=et+vt+J,P=et+vt+q,z=et+Pt+q;Wt(y,_,P,z)}}}function _t(j,et,I){c.push(j),c.push(et),c.push(I)}function it(j,et,I){K(j),K(et),K(I);let Pt=r.length/3,vt=w.generateTopUV(n,r,Pt-3,Pt-2,Pt-1);at(vt[0]),at(vt[1]),at(vt[2])}function Wt(j,et,I,Pt){K(j),K(et),K(Pt),K(et),K(I),K(Pt);let vt=r.length/3,Nt=w.generateSideWallUV(n,r,vt-6,vt-3,vt-2,vt-1);at(Nt[0]),at(Nt[1]),at(Nt[3]),at(Nt[1]),at(Nt[2]),at(Nt[3])}function K(j){r.push(c[j*3+0]),r.push(c[j*3+1]),r.push(c[j*3+2])}function at(j){s.push(j.x),s.push(j.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,n=this.parameters.options;return E0(e,n,t)}static fromJSON(t,e){let n=[];for(let s=0,a=t.shapes.length;s<a;s++){let o=e[t.shapes[s]];n.push(o)}let r=t.options.extrudePath;return r!==void 0&&(t.options.extrudePath=new Vr[r.type]().fromJSON(r)),new i(n,t.options)}},b0={generateTopUV:function(i,t,e,n,r){let s=t[e*3],a=t[e*3+1],o=t[n*3],c=t[n*3+1],l=t[r*3],u=t[r*3+1];return[new Dt(s,a),new Dt(o,c),new Dt(l,u)]},generateSideWallUV:function(i,t,e,n,r,s){let a=t[e*3],o=t[e*3+1],c=t[e*3+2],l=t[n*3],u=t[n*3+1],h=t[n*3+2],d=t[r*3],p=t[r*3+1],g=t[r*3+2],v=t[s*3],m=t[s*3+1],f=t[s*3+2];return Math.abs(o-u)<Math.abs(a-l)?[new Dt(a,1-c),new Dt(l,1-h),new Dt(d,1-g),new Dt(v,1-f)]:[new Dt(o,1-c),new Dt(u,1-h),new Dt(p,1-g),new Dt(m,1-f)]}};Wr=class i extends Xo{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,r=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],s=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(r,s,t,e),this.type="IcosahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new i(t.radius,t.detail)}},Xr=class i extends Ye{constructor(t=.5,e=1,n=32,r=1,s=0,a=Math.PI*2){super(),this.type="RingGeometry",this.parameters={innerRadius:t,outerRadius:e,thetaSegments:n,phiSegments:r,thetaStart:s,thetaLength:a},n=Math.max(3,n),r=Math.max(1,r);let o=[],c=[],l=[],u=[],h=t,d=(e-t)/r,p=new V,g=new Dt;for(let v=0;v<=r;v++){for(let m=0;m<=n;m++){let f=s+m/n*a;p.x=h*Math.cos(f),p.y=h*Math.sin(f),c.push(p.x,p.y,p.z),l.push(0,0,1),g.x=(p.x/e+1)/2,g.y=(p.y/e+1)/2,u.push(g.x,g.y)}h+=d}for(let v=0;v<r;v++){let m=v*(n+1);for(let f=0;f<n;f++){let w=f+m,b=w,x=w+n+1,N=w+n+2,R=w+1;o.push(b,x,R),o.push(x,N,R)}}this.setIndex(o),this.setAttribute("position",new he(c,3)),this.setAttribute("normal",new he(l,3)),this.setAttribute("uv",new he(u,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.innerRadius,t.outerRadius,t.thetaSegments,t.phiSegments,t.thetaStart,t.thetaLength)}},He=class i extends Ye{constructor(t=1,e=32,n=16,r=0,s=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:r,phiLength:s,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,u=[],h=new V,d=new V,p=[],g=[],v=[],m=[];for(let f=0;f<=n;f++){let w=[],b=f/n,x=0;f===0&&a===0?x=.5/e:f===n&&c===Math.PI&&(x=-.5/e);for(let N=0;N<=e;N++){let R=N/e;h.x=-t*Math.cos(r+R*s)*Math.sin(a+b*o),h.y=t*Math.cos(a+b*o),h.z=t*Math.sin(r+R*s)*Math.sin(a+b*o),g.push(h.x,h.y,h.z),d.copy(h).normalize(),v.push(d.x,d.y,d.z),m.push(R+x,1-b),w.push(l++)}u.push(w)}for(let f=0;f<n;f++)for(let w=0;w<e;w++){let b=u[f][w+1],x=u[f][w],N=u[f+1][w],R=u[f+1][w+1];(f!==0||a>0)&&p.push(b,x,R),(f!==n-1||c<Math.PI)&&p.push(x,N,R)}this.setIndex(p),this.setAttribute("position",new he(g,3)),this.setAttribute("normal",new he(v,3)),this.setAttribute("uv",new he(m,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}},wi=class i extends Ye{constructor(t=1,e=.4,n=12,r=48,s=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:r,arc:s},n=Math.floor(n),r=Math.floor(r);let a=[],o=[],c=[],l=[],u=new V,h=new V,d=new V;for(let p=0;p<=n;p++)for(let g=0;g<=r;g++){let v=g/r*s,m=p/n*Math.PI*2;h.x=(t+e*Math.cos(m))*Math.cos(v),h.y=(t+e*Math.cos(m))*Math.sin(v),h.z=e*Math.sin(m),o.push(h.x,h.y,h.z),u.x=t*Math.cos(v),u.y=t*Math.sin(v),d.subVectors(h,u).normalize(),c.push(d.x,d.y,d.z),l.push(g/r),l.push(p/n)}for(let p=1;p<=n;p++)for(let g=1;g<=r;g++){let v=(r+1)*p+g-1,m=(r+1)*(p-1)+g-1,f=(r+1)*(p-1)+g,w=(r+1)*p+g;a.push(v,m,w),a.push(m,f,w)}this.setIndex(a),this.setAttribute("position",new he(o,3)),this.setAttribute("normal",new he(c,3)),this.setAttribute("uv",new he(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc)}},os=class i extends Ye{constructor(t=new kr(new V(-1,-1,0),new V(-1,1,0),new V(1,1,0)),e=64,n=1,r=8,s=!1){super(),this.type="TubeGeometry",this.parameters={path:t,tubularSegments:e,radius:n,radialSegments:r,closed:s};let a=t.computeFrenetFrames(e,s);this.tangents=a.tangents,this.normals=a.normals,this.binormals=a.binormals;let o=new V,c=new V,l=new Dt,u=new V,h=[],d=[],p=[],g=[];v(),this.setIndex(g),this.setAttribute("position",new he(h,3)),this.setAttribute("normal",new he(d,3)),this.setAttribute("uv",new he(p,2));function v(){for(let b=0;b<e;b++)m(b);m(s===!1?e:0),w(),f()}function m(b){u=t.getPointAt(b/e,u);let x=a.normals[b],N=a.binormals[b];for(let R=0;R<=r;R++){let T=R/r*Math.PI*2,L=Math.sin(T),E=-Math.cos(T);c.x=E*x.x+L*N.x,c.y=E*x.y+L*N.y,c.z=E*x.z+L*N.z,c.normalize(),d.push(c.x,c.y,c.z),o.x=u.x+n*c.x,o.y=u.y+n*c.y,o.z=u.z+n*c.z,h.push(o.x,o.y,o.z)}}function f(){for(let b=1;b<=e;b++)for(let x=1;x<=r;x++){let N=(r+1)*(b-1)+(x-1),R=(r+1)*b+(x-1),T=(r+1)*b+x,L=(r+1)*(b-1)+x;g.push(N,R,L),g.push(R,T,L)}}function w(){for(let b=0;b<=e;b++)for(let x=0;x<=r;x++)l.x=b/e,l.y=x/r,p.push(l.x,l.y)}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON();return t.path=this.parameters.path.toJSON(),t}static fromJSON(t){return new i(new Vr[t.path.type]().fromJSON(t.path),t.tubularSegments,t.radius,t.radialSegments,t.closed)}},se=class extends ni{static get type(){return"MeshStandardMaterial"}constructor(t){super(),this.isMeshStandardMaterial=!0,this.defines={STANDARD:""},this.color=new Jt(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Jt(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=gc,this.normalScale=new Dt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new je,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},cs=class extends ni{static get type(){return"MeshLambertMaterial"}constructor(t){super(),this.isMeshLambertMaterial=!0,this.color=new Jt(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Jt(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=gc,this.normalScale=new Dt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new je,this.combine=oc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}};ls=class{constructor(t,e,n,r){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=r!==void 0?r:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,r=e[n],s=e[n-1];n:{t:{let a;e:{i:if(!(t<r)){for(let o=n+2;;){if(r===void 0){if(t<s)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(s=r,r=e[++n],t<r)break t}a=e.length;break e}if(!(t>=s)){let o=e[1];t<o&&(n=2,s=o);for(let c=n-2;;){if(s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(r=s,s=e[--n-1],t>=s)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(r=e[n],s=e[n-1],s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(r===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,s,r)}return this.interpolate_(n,s,t,r)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,r=this.valueSize,s=t*r;for(let a=0;a!==r;++a)e[a]=n[s+a];return e}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},Zo=class extends ls{constructor(t,e,n,r){super(t,e,n,r),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Ac,endingEnd:Ac}}intervalChanged_(t,e,n){let r=this.parameterPositions,s=t-2,a=t+1,o=r[s],c=r[a];if(o===void 0)switch(this.getSettings_().endingStart){case Rc:s=t,o=2*e-n;break;case Cc:s=r.length-2,o=e+r[s]-r[s+1];break;default:s=t,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case Rc:a=t,c=2*n-e;break;case Cc:a=1,c=n+r[1]-r[0];break;default:a=t-1,c=e}let l=(n-e)*.5,u=this.valueSize;this._weightPrev=l/(e-o),this._weightNext=l/(c-n),this._offsetPrev=s*u,this._offsetNext=a*u}interpolate_(t,e,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,u=this._offsetPrev,h=this._offsetNext,d=this._weightPrev,p=this._weightNext,g=(n-e)/(r-e),v=g*g,m=v*g,f=-d*m+2*d*v-d*g,w=(1+d)*m+(-1.5-2*d)*v+(-.5+d)*g+1,b=(-1-p)*m+(1.5+p)*v+.5*g,x=p*m-p*v;for(let N=0;N!==o;++N)s[N]=f*a[u+N]+w*a[l+N]+b*a[c+N]+x*a[h+N];return s}},Jo=class extends ls{constructor(t,e,n,r){super(t,e,n,r)}interpolate_(t,e,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,u=(n-e)/(r-e),h=1-u;for(let d=0;d!==o;++d)s[d]=a[l+d]*h+a[c+d]*u;return s}},Ko=class extends ls{constructor(t,e,n,r){super(t,e,n,r)}interpolate_(t){return this.copySampleValue_(t-1)}},Sn=class{constructor(t,e,n,r){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=gr(e,this.TimeBufferType),this.values=gr(n,this.ValueBufferType),this.setInterpolation(r||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:gr(t.times,Array),values:gr(t.values,Array)};let r=t.getInterpolation();r!==t.DefaultInterpolation&&(n.interpolation=r)}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Ko(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new Jo(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new Zo(this.times,this.values,this.getValueSize(),t)}setInterpolation(t){let e;switch(t){case Sr:e=this.InterpolantFactoryMethodDiscrete;break;case Mo:e=this.InterpolantFactoryMethodLinear;break;case ia:e=this.InterpolantFactoryMethodSmooth;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return console.warn("THREE.KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Sr;case this.InterpolantFactoryMethodLinear:return Mo;case this.InterpolantFactoryMethodSmooth:return ia}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,r=e.length;n!==r;++n)e[n]+=t}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,r=e.length;n!==r;++n)e[n]*=t}return this}trim(t,e){let n=this.times,r=n.length,s=0,a=r-1;for(;s!==r&&n[s]<t;)++s;for(;a!==-1&&n[a]>e;)--a;if(++a,s!==0||a!==r){s>=a&&(a=Math.max(a,1),s=a-1);let o=this.getValueSize();this.times=n.slice(s,a),this.values=this.values.slice(s*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,r=this.values,s=n.length;s===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==s;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,o,c),t=!1;break}if(a!==null&&a>c){console.error("THREE.KeyframeTrack: Out of order keys.",this,o,c,a),t=!1;break}a=c}if(r!==void 0&&w0(r))for(let o=0,c=r.length;o!==c;++o){let l=r[o];if(isNaN(l)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,o,l),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),r=this.getInterpolation()===ia,s=t.length-1,a=1;for(let o=1;o<s;++o){let c=!1,l=t[o],u=t[o+1];if(l!==u&&(o!==1||l!==t[0]))if(r)c=!0;else{let h=o*n,d=h-n,p=h+n;for(let g=0;g!==n;++g){let v=e[h+g];if(v!==e[d+g]||v!==e[p+g]){c=!0;break}}}if(c){if(o!==a){t[a]=t[o];let h=o*n,d=a*n;for(let p=0;p!==n;++p)e[d+p]=e[h+p]}++a}}if(s>0){t[a]=t[s];for(let o=s*n,c=a*n,l=0;l!==n;++l)e[c+l]=e[o+l];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,r=new n(this.name,t,e);return r.createInterpolant=this.createInterpolant,r}};Sn.prototype.TimeBufferType=Float32Array;Sn.prototype.ValueBufferType=Float32Array;Sn.prototype.DefaultInterpolation=Mo;Ti=class extends Sn{constructor(t,e,n){super(t,e,n)}};Ti.prototype.ValueTypeName="bool";Ti.prototype.ValueBufferType=Array;Ti.prototype.DefaultInterpolation=Sr;Ti.prototype.InterpolantFactoryMethodLinear=void 0;Ti.prototype.InterpolantFactoryMethodSmooth=void 0;$o=class extends Sn{};$o.prototype.ValueTypeName="color";jo=class extends Sn{};jo.prototype.ValueTypeName="number";Qo=class extends ls{constructor(t,e,n,r){super(t,e,n,r)}interpolate_(t,e,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-e)/(r-e),l=t*o;for(let u=l+o;l!==u;l+=4)$e.slerpFlat(s,0,a,l-o,a,l,c);return s}},qr=class extends Sn{InterpolantFactoryMethodLinear(t){return new Qo(this.times,this.values,this.getValueSize(),t)}};qr.prototype.ValueTypeName="quaternion";qr.prototype.InterpolantFactoryMethodSmooth=void 0;Ai=class extends Sn{constructor(t,e,n){super(t,e,n)}};Ai.prototype.ValueTypeName="string";Ai.prototype.ValueBufferType=Array;Ai.prototype.DefaultInterpolation=Sr;Ai.prototype.InterpolantFactoryMethodLinear=void 0;Ai.prototype.InterpolantFactoryMethodSmooth=void 0;tc=class extends Sn{};tc.prototype.ValueTypeName="vector";ec=class{constructor(t,e,n){let r=this,s=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this.itemStart=function(u){o++,s===!1&&r.onStart!==void 0&&r.onStart(u,a,o),s=!0},this.itemEnd=function(u){a++,r.onProgress!==void 0&&r.onProgress(u,a,o),a===o&&(s=!1,r.onLoad!==void 0&&r.onLoad())},this.itemError=function(u){r.onError!==void 0&&r.onError(u)},this.resolveURL=function(u){return c?c(u):u},this.setURLModifier=function(u){return c=u,this},this.addHandler=function(u,h){return l.push(u,h),this},this.removeHandler=function(u){let h=l.indexOf(u);return h!==-1&&l.splice(h,2),this},this.getHandler=function(u){for(let h=0,d=l.length;h<d;h+=2){let p=l[h],g=l[h+1];if(p.global&&(p.lastIndex=0),p.test(u))return g}return null}}},T0=new ec,nc=class{constructor(t){this.manager=t!==void 0?t:T0,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(t,e){let n=this;return new Promise(function(r,s){n.load(t,r,e,s)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}};nc.DEFAULT_MATERIAL_NAME="__DEFAULT";Yr=class extends Xe{constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new Jt(t),this.intensity=e}dispose(){}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,this.groundColor!==void 0&&(e.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(e.object.distance=this.distance),this.angle!==void 0&&(e.object.angle=this.angle),this.decay!==void 0&&(e.object.decay=this.decay),this.penumbra!==void 0&&(e.object.penumbra=this.penumbra),this.shadow!==void 0&&(e.object.shadow=this.shadow.toJSON()),this.target!==void 0&&(e.object.target=this.target.uuid),e}},Zr=class extends Yr{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Xe.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Jt(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}},Na=new me,Cl=new V,Il=new V,ic=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Dt(512,512),this.map=null,this.mapPass=null,this.matrix=new me,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Ds,this._frameExtents=new Dt(1,1),this._viewportCount=1,this._viewports=[new ye(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera,n=this.matrix;Cl.setFromMatrixPosition(t.matrixWorld),e.position.copy(Cl),Il.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(Il),e.updateMatrixWorld(),Na.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),this._frustum.setFromProjectionMatrix(Na),n.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),n.multiply(Na)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.mapSize.copy(t.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return this.intensity!==1&&(t.intensity=this.intensity),this.bias!==0&&(t.bias=this.bias),this.normalBias!==0&&(t.normalBias=this.normalBias),this.radius!==1&&(t.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(t.mapSize=this.mapSize.toArray()),t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},sc=class extends ic{constructor(){super(new Lr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},ks=class extends Yr{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Xe.DEFAULT_UP),this.updateMatrix(),this.target=new Xe,this.shadow=new sc}dispose(){this.shadow.dispose()}copy(t){return super.copy(t),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}},xc="\\[\\]\\.:\\/",A0=new RegExp("["+xc+"]","g"),yc="[^"+xc+"]",R0="[^"+xc.replace("\\.","")+"]",C0=/((?:WC+[\/:])*)/.source.replace("WC",yc),I0=/(WCOD+)?/.source.replace("WCOD",R0),P0=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",yc),L0=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",yc),U0=new RegExp("^"+C0+I0+P0+L0+"$"),D0=["material","materials","bones","map"],rc=class{constructor(t,e,n){let r=n||xe.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,r)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,r=this._bindings[n];r!==void 0&&r.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let r=this._targetGroup.nCachedObjects_,s=n.length;r!==s;++r)n[r].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},xe=class i{constructor(t,e,n){this.path=e,this.parsedPath=n||i.parseTrackName(e),this.node=i.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new i.Composite(t,e,n):new i(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(A0,"")}static parseTrackName(t){let e=U0.exec(t);if(e===null)throw new Error("PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},r=n.nodeName&&n.nodeName.lastIndexOf(".");if(r!==void 0&&r!==-1){let s=n.nodeName.substring(r+1);D0.indexOf(s)!==-1&&(n.nodeName=n.nodeName.substring(0,r),n.objectName=s)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(s){for(let a=0;a<s.length;a++){let o=s[a];if(o.name===e||o.uuid===e)return o;let c=n(o.children);if(c)return c}return null},r=n(t.children);if(r)return r}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)t[e++]=n[r]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,r=e.propertyName,s=e.propertyIndex;if(t||(t=i.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let l=e.objectIndex;switch(n){case"materials":if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let u=0;u<t.length;u++)if(t[u].name===l){l=u;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(l!==void 0){if(t[l]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[l]}}let a=t[r];if(a===void 0){let l=e.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+l+"."+r+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.needsUpdate!==void 0?o=this.Versioning.NeedsUpdate:t.matrixWorldNeedsUpdate!==void 0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(s!==void 0){if(r==="morphTargetInfluences"){if(!t.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[s]!==void 0&&(s=t.morphTargetDictionary[s])}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=s}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=r;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};xe.Composite=rc;xe.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};xe.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};xe.prototype.GetterByBindingType=[xe.prototype._getValue_direct,xe.prototype._getValue_array,xe.prototype._getValue_arrayElement,xe.prototype._getValue_toArray];xe.prototype.SetterByBindingTypeAndVersioning=[[xe.prototype._setValue_direct,xe.prototype._setValue_direct_setNeedsUpdate,xe.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[xe.prototype._setValue_array,xe.prototype._setValue_array_setNeedsUpdate,xe.prototype._setValue_array_setMatrixWorldNeedsUpdate],[xe.prototype._setValue_arrayElement,xe.prototype._setValue_arrayElement_setNeedsUpdate,xe.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[xe.prototype._setValue_fromArray,xe.prototype._setValue_fromArray_setNeedsUpdate,xe.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];X0=new Float32Array(1);typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"170"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="170")});var fe,Kt,Vt,ne,ri,nh,pn,ue,mn,eh,Vn,ai,Gn,ps,ms=ea(()=>{fs();fe=(i=0,t=0,e=0)=>new V(i,t,e),Kt=(i,t=0,e=1)=>Math.max(t,Math.min(e,i)),Vt=(i,t,e)=>i+(t-i)*e,ne=i=>(i=Kt(i),i*i*(3-2*i)),ri=i=>1-(1-Kt(i))**3,nh=i=>Kt(i)**2,pn=i=>{i=Kt(i);let t=1.9;return 1+(t+1)*(i-1)**3+t*(i-1)**2},ue=(i,t,e)=>Kt((i-t)/(e-t)),mn=i=>{let t=i*1103515245+12345>>>0;return()=>{t=t+1831565813>>>0;let e=Math.imul(t^t>>>15,1|t);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296}},eh=Math.PI/180,Vn=i=>Math.log(Math.tan(Math.PI/4+i*eh/2))/eh,ai=i=>((i+150+540)%360+360)%360-180,Gn=i=>-Vn(i),ps=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
`});var lh={};fh(lh,{hud:()=>V0});function V0(i,t,e,{P:n,O:r,G:s,act:a,fl:o,real:c,peso:l,TL:u}){let h=t/1920,d="#1a1730",p=T=>`${Math.round(T*h)}px Li`;i.lineJoin="round";let g=(T,L,E,S,C="#fff",tt={})=>{i.font=p(S),i.textAlign=tt.al||"center",i.textBaseline="middle",i.lineWidth=S*.24*h,i.strokeStyle=d,i.fillStyle="rgba(10,8,30,.45)",i.save(),i.globalAlpha*=.8,i.fillText(T,L,E+S*.1*h),i.restore(),i.strokeText(T,L,E+S*.03*h),i.fillStyle=C,i.fillText(T,L,E)},v=(T,L,E,S,C,tt,U=.86)=>{i.save(),i.globalAlpha*=U,i.fillStyle=tt,i.beginPath(),i.roundRect(T,L,E,S,C),i.fill(),i.restore()},m=T=>T>=999.95?Math.floor(T/1e3)+","+String((T%1e3).toFixed(1)).padStart(5,"0")+" KG":T>=1?T.toFixed(1)+" KG":T>=.0095?Math.round(T*1e3)+" G":(T*1e3).toFixed(T*1e3<1?1:0)+" G",f=T=>Math.round(T).toLocaleString("en-US"),w={US:"UNITED STATES",CD:"DR CONGO",KR:"SOUTH KOREA",NL:"NETHERLANDS",RU:"RUSSIA",VA:"VATICAN CITY",GL:"GREENLAND"},b=T=>w[T]||s[T].n.toUpperCase(),x=(T,L,E,S)=>{let C=o[T],tt=S*.667;i.save(),i.beginPath(),i.roundRect(L,E,S,tt,8*h),i.lineWidth=7*h,i.strokeStyle="#fff",i.stroke(),i.clip();let U=C.width/C.height,Y=U>1.5?C.height*1.5:C.width,X=U>1.5?C.height:C.width/1.5;i.drawImage(C,(C.width-Y)/2,(C.height-X)/2,Y,X,L,E,S,tt),i.restore()},N=(T,L,E)=>Math.min(pn((T-L)/.28),1-ne((T-E+.16)/.16)),R=n.cards.filter(T=>!T.vivo||1).map(T=>({t:T.t0+.9,c:T.c,k:s[T.c].w})).sort((T,L)=>T.t-L.t);return(T,L)=>{let E=0;for(let U of n.cards){if(T<U.t0||T>U.t1)continue;E=1;let Y=N(T,U.t0,U.t1),X=s[U.c].w,$=U.vivo?0:ri((T-U.t0)/.7),ot=U.vivo?Math.min(X,c(T)):X*$;i.save(),i.translate(56*h,(48-300*(1-Y))*h);let W=560*h,mt=236*h;v(0,8*h,W,mt,30*h,"#000",.28),v(0,0,W,mt,30*h,d,.9),i.lineWidth=6*h,i.strokeStyle="#ffd84a",i.beginPath(),i.roundRect(0,0,W,mt,30*h),i.stroke(),x(U.c,26*h,26*h,108*h),i.textAlign="left";let Tt=50;i.font=p(Tt);let yt=b(U.c);for(;i.measureText(yt).width>380*h;)Tt-=2,i.font=p(Tt);g(yt,158*h,U.sub?50*h:62*h,Tt,"#fff",{al:"left"}),U.sub&&g(U.sub,158*h,90*h,25,"#9fe0ff",{al:"left"});let kt=U.vivo||$<1?1+.02*Math.sin(T*40):1;g(m(ot),30*h,146*h,86*kt,ot>1300?"#ff5a5a":"#ffd84a",{al:"left"});let Ut=f(X*1e6)+" PEOPLE";(!U.vivo||T>U.t0+5)&&g(Ut,32*h,207*h,30,"#cfd6ee",{al:"left"}),i.restore()}let S=n.ov.find(U=>U[0]=="gente"&&T>U[1]&&T<U[2]);if((E||S)&&T<r.tB){let U=c(T),Y=t-92*h,X=170*h,$=e-340*h;v(Y-12*h,X-12*h,64*h,$+24*h,30*h,d,.86);let ot=mt=>X+$-$*Kt(mt/1600),W=U>1300?"#ff4d5a":U>900?"#ffc83d":"#4ccf6a";if(i.fillStyle="#3a3558",i.beginPath(),i.roundRect(Y,X,40*h,$,18*h),i.fill(),i.save(),i.beginPath(),i.roundRect(Y,X,40*h,$,18*h),i.clip(),i.fillStyle=W,i.fillRect(Y,ot(U),40*h,$),i.restore(),i.strokeStyle="#ff4d5a",i.lineWidth=7*h,i.beginPath(),i.moveTo(Y-24*h,ot(1477)),i.lineTo(Y+56*h,ot(1477)),i.stroke(),g("1,477",Y-30*h,ot(1477),36,"#ff6b6b",{al:"right"}),U<1390){let mt=null;for(let Tt of R)Tt.t<=T&&(!mt||Tt.k>mt.k)&&(mt=Tt);mt&&mt.k>U+2&&(x(mt.c,Y-70*h,ot(mt.k)-17*h,50*h),i.strokeStyle="#fff",i.lineWidth=4*h,i.beginPath(),i.moveTo(Y-14*h,ot(mt.k)),i.lineTo(Y+40*h,ot(mt.k)),i.stroke())}}if(S&&T<n.A("f14")+.6){let U=r.cuenta(T),Y=r.crowd.slice(0,U).reduce(($,ot)=>$+s[ot].w,0),X=N(T,S[1],S[2]);i.save(),i.translate(56*h,(48-260*(1-X))*h),v(0,0,560*h,206*h,30*h,d,.9),i.strokeStyle="#ffd84a",i.lineWidth=6*h,i.beginPath(),i.roundRect(0,0,560*h,206*h,30*h),i.stroke(),g(U+(U==1?" COUNTRY":" COUNTRIES"),32*h,58*h,56,"#fff",{al:"left"}),g(m(Y),30*h,146*h,96,"#ffd84a",{al:"left"}),i.restore()}for(let U of n.ov){if(T<U[1]||T>U[2])continue;let Y=N(T,U[1],U[2]);if(U[0]=="serie"){let[,X,$,ot,W,mt,Tt]=U,yt=ne(ue(T,mt,Tt)),kt=W.length-1,Ut=yt*kt,rt=Math.min(kt-1,Math.floor(Ut)),pt=Ut-rt,ht=Math.round(Vt(W[rt][0],W[rt+1][0],pt)),_t=Vt(W[rt][1],W[rt+1][1],pt);i.save(),i.translate(t/2,(118-260*(1-Y))*h),v(-430*h,-84*h,860*h,190*h,34*h,d,.9),g(ht,-225*h,-2*h,120,ht>2026?"#9fe0ff":"#fff"),g(_t.toFixed(1)+" KG",190*h,-2*h,92,_t>=W[0][1]?"#ffd84a":"#ff8a8a"),g(ht>2026?"UN PROJECTION":b(ot),0,78*h,30,"#cfd6ee"),i.restore()}if(U[0]=="cuenta"){let X=ne(ue(T,U[1],U[2]-1)),$=U[4]*X;i.save(),i.translate(t/2,(112-260*(1-Y))*h),v(-560*h,-80*h,1120*h,186*h,34*h,d,.9),g(f($*1e9/1e6)+" MILLION",0,-4*h,112,"#ffd84a"),g(U[5],0,74*h,34,"#cfd6ee"),i.restore()}if(U[0]=="mundo"){let X=ne(ue(T,U[3],U[4])),$=[[1950,2.49],[1960,3.02],[1970,3.7],[1980,4.45],[1990,5.33],[2e3,6.17],[2010,7.02],[2020,7.89],[2026,8.3]],ot=Vt(1950,2026,X),W=8.3;for(let mt=1;mt<$.length;mt++)if(ot<=$[mt][0]){W=Vt($[mt-1][1],$[mt][1],ue(ot,$[mt-1][0],$[mt][0]));break}i.save(),i.translate(t/2,(118-260*(1-Y))*h),v(-450*h,-84*h,900*h,170*h,34*h,d,.9),g(Math.round(ot),-250*h,0,120,"#fff"),g((f(W*100)*1,""),0,0,1),g(f(Math.round(W*100)*10)+" KG",180*h,0,96,"#ffd84a"),i.restore()}if(U[0]=="dias"){let X=Math.min(11,1+Math.floor((T-U[1]-.3)/.27)),$=1476.626+.0352*Math.max(0,X);T>U[1]+.1&&(i.save(),i.translate(t/2,(118-260*(1-Y))*h),v(-470*h,-84*h,940*h,176*h,34*h,d,.9),x("IN",-440*h,-44*h,110*h),g("DAY "+Math.max(1,X),-170*h,0,96,"#fff"),g($.toFixed(3).replace("1","1,")+" KG",210*h,0,76,$>1477?"#ff5a5a":"#ffd84a"),i.restore())}}let C=r.bal;if(C&&T>C.t0&&T<C.t1){let[U,Y]=C.val(T),X=T>C.d0,$=X?Vt(2026,2100,ne(ue(T,C.d0,C.d1))):C.an(T);g(Math.round($),t/2,120*h,170,X?"#9fe0ff":"#fff"),X&&g("UN PROJECTION",t/2,218*h,34,"#cfd6ee");for(let[W,mt,Tt]of[["CN",U,.17],["IN",X?Vt(1477,1505,ne(ue(T,C.d0,C.d1))):Y,.83]])X&&W=="IN"||(v(Tt*t-190*h,54*h,380*h,150*h,28*h,d,.9),x(W,Tt*t-165*h,84*h,96*h),g(f(mt),Tt*t+60*h,112*h,86,W=="IN"?"#ffb03a":"#ff7a7a"),g("KG",Tt*t+60*h,174*h,30,"#cfd6ee"));C.an(T)>=2022.9&&!X&&g("INDIA TAKES THE LEAD!",t/2,e*.9,84,"#ffb03a")}for(let U of n.rot){if(T<U.t0||T>U.t1)continue;let Y=(T-U.t0)/.26,X=pn(Y),$=ne((U.t1-T)/.14);i.save(),i.globalAlpha=$,U.fin&&v(0,e*.5-105*h,t,200*h,0,d,.55*Kt(Y));let ot=U.k,W=U.x*t;i.font=p(ot);let mt=i.measureText(U.s).width*1.05,Tt=(E||S&&T<n.A("f14")+.6)&&U.y<.3,yt=Tt?650*h:t*.03,kt=(E||S)&&!U.mundo?t-190*h:t*.97;(Tt||mt>kt-yt)&&(mt>kt-yt&&(ot*=(kt-yt)/mt,mt=kt-yt),W=Math.max(yt+mt/2,Math.min(kt-mt/2,W))),i.translate(W,U.y*e),i.rotate(U.r||0);let Ut=Math.max(.02,X)*(1+.012*Math.sin(T*5));i.scale(Ut,Ut),g(U.s,0,0,ot,U.c||"#fff"),i.restore()}T<0;let tt=T-r.tB;tt>=0&&tt<.35&&(i.save(),i.globalAlpha=.85*(1-tt/.35),i.fillStyle="#fff",i.fillRect(0,0,t,e),i.restore())}}var hh=ea(()=>{ms()});fs();ms();fs();var Mc=(i,t=0,e=1)=>Math.max(t,Math.min(e,i)),ih={grito:{r:1.16,p:.62,ce:[1.18,-.3],b:"grito"},panico:{r:1.12,p:.66,ce:[1.12,-.38],b:"onda"},susto:{r:1.14,p:.6,ce:[1.2,-.22],b:"o"},miedo:{r:1.04,p:.78,ce:[1.05,-.34],b:"dientes"},dientes:{r:1.1,p:.55,ce:[1.12,-.3],b:"dientes"},mareo:{r:1.05,esp:1,ce:[1,-.2],b:"onda"},enfado:{r:1,p:.95,pa:.3,ce:[.62,.52,1.35],b:"enf",ira:1},orgullo:{r:1,p:1,pa:.42,ce:[.92,-.06],asim:1,b:"media"},listo:{r:1,p:1,pa:.36,ce:[.95,.1],asim:1,b:"media"},duda:{r:1,p:.95,pa:.12,ce:[1.05,.05],asim:1.5,b:"plana"},ilusion:{r:1.08,p:1.22,br:1,ce:[1.12,-.12],b:"son"},euforia:{fel:1,r:1.05,ce:[1.15,-.1],b:"gran"},feliz:{fel:1,r:1.05,ce:[1.15,-.1],b:"gran"},atento:{r:1,p:1,ce:[1,-.05],b:"plana"},mira:{r:1.05,p:.95,ce:[1.1,-.12],b:"op"},asco:{r:.98,p:.85,pa:.34,pb:.22,ce:[.72,.18],b:"dientes"},verguenza:{r:1,p:1,pa:.25,ce:[1,-.28],b:"chica",col:1}},N0=(()=>{let i;return()=>(i||(i=document.createElement("canvas"),i.width=i.height=1024),i)})();function oi(i,t,e){if(!e.hal)return sh(i,t,e);let n=N0(),r=n.getContext("2d");sh(r,t,e),i.clearRect(0,0,1024,1024),i.filter="brightness(0) invert(1)";for(let s=0;s<16;s++){let a=s*Math.PI/8;i.drawImage(n,Math.cos(a)*11,Math.sin(a)*11)}i.filter="none",i.drawImage(n,0,0)}function sh(i,t,e){let n=ih[t]||ih.atento,r=e.t,s="#15121f";i.clearRect(0,0,1024,1024),i.lineCap="round",i.lineJoin="round";let a=1+.22*Math.exp(-e.u*11)*Math.cos(e.u*30),o=122*n.r*a,c=404,l=163,u=(r+e.sd*1.7)%3.1,h=!["grito","susto","dientes","panico"].includes(t)&&u<.13?Math.sin(u/.13*Math.PI):0;if(n.col||t=="ilusion"){i.fillStyle="rgba(255,70,90,.42)";for(let w of[-1,1])i.beginPath(),i.ellipse(512+w*330,560,70,44,0,0,7),i.fill()}for(let w of[-1,1]){let b=512+w*l,x=n.asim&&w>0;if(n.fel)i.strokeStyle=s,i.lineWidth=40,i.beginPath(),i.arc(b,c+50,o*.8,Math.PI*1.12,Math.PI*1.88),i.stroke();else{let C=o*1.1;if(i.save(),i.fillStyle=s,i.beginPath(),i.ellipse(b,c,o+17,C+17,0,0,7),i.fill(),i.beginPath(),i.ellipse(b,c,o-3,C-3,0,0,7),i.clip(),i.fillStyle="#fffdf8",i.fillRect(b-o,c-C,2*o,2*C),i.fillStyle="rgba(120,110,170,.20)",i.beginPath(),i.ellipse(b,c-C*.98,o*1.2,C*.42,0,0,7),i.fill(),n.esp){i.strokeStyle=s,i.lineWidth=15,i.beginPath();for(let U=0;U<90;U++){let Y=U*.21+r*9*w,X=U/90*o*.86;i[U?"lineTo":"moveTo"](b+Math.cos(Y)*X,c+Math.sin(Y)*X)}i.stroke()}else{let U=58*n.p,Y=Mc(e.mx,-1,1)*(o-U*.95),X=-Mc(e.my,-1,1)*(C-U)*.92,$=t=="grito"||t=="panico"?Math.sin(r*50+w)*3:0,ot=b+Y+$,W=c+X;i.fillStyle=s,i.beginPath(),i.ellipse(ot,W,U,U*1.08,0,0,7),i.fill(),i.fillStyle="#fff",i.beginPath(),i.ellipse(ot-U*.32,W-U*.38,U*.34,U*.36,0,0,7),i.fill(),i.beginPath(),i.arc(ot+U*.36,W+U*.4,U*.15,0,7),i.fill(),n.br&&(i.beginPath(),i.arc(ot+U*.3,W-U*.1,U*.17,0,7),i.fill())}let tt=Math.max((n.pa||0)*(x?1.35:n.asim?.35:1),h);tt>.01&&(i.fillStyle="rgba(40,30,60,.92)",i.save(),i.translate(b,c-C),i.rotate(t=="enfado"?-w*.26:0),i.fillStyle=s,i.fillRect(-o*1.4,-60,o*2.8,60+2*C*tt),i.fillStyle=e.pc||"#f3e9e6",i.fillRect(-o*1.4,-60,o*2.8,46+2*C*tt-0),i.restore()),n.pb&&(i.fillStyle=s,i.fillRect(b-o,c+C-2*C*n.pb-14,2*o,14),i.fillStyle="#f3e9e6",i.fillRect(b-o,c+C-2*C*n.pb,2*o,400)),i.restore()}let[N,R,T=1]=n.ce,L=x?n.asim>1?1.28:1.12:1;i.save(),i.translate(b,c-o*1.1-52*N*L-(t=="grito"?8*Math.sin(r*40):0)),i.rotate(-w*R+(x?-.16:0)),i.fillStyle=s,i.beginPath();let E=86,S=17*T;i.moveTo(-E,S*.4),i.quadraticCurveTo(0,-S*2.1,E,S*.4),i.quadraticCurveTo(E+14,S*1.5,E-6,S*1.6),i.quadraticCurveTo(0,-S*.2,-E+6,S*1.6),i.quadraticCurveTo(-E-14,S*1.5,-E,S*.4),i.fill(),i.restore()}let d=e.h,p=512+Mc(e.mx,-1,1)*14,g=678,v=(w,b,x={})=>{i.save(),i.translate(p,g+(x.dy||0));let N=()=>{i.beginPath(),i.moveTo(-w,-b*.42),i.bezierCurveTo(-w*.6,-b*(x.top||.72),w*.6,-b*(x.top||.72),w,-b*.42),i.bezierCurveTo(w*1.12,b*.75,w*.55,b,0,b),i.bezierCurveTo(-w*.55,b,-w*1.12,b*.75,-w,-b*.42),i.closePath()};N(),i.fillStyle="#5a0d1c",i.fill(),i.save(),i.clip(),i.fillStyle="#ff5d74",i.beginPath(),i.ellipse(0,b*1.02,w*.74,b*.62,0,0,7),i.fill(),i.fillStyle="rgba(255,255,255,.35)",i.beginPath(),i.ellipse(-w*.2,b*.62,w*.2,b*.08,0,0,7),i.fill(),i.fillStyle="#fff",i.fillRect(-w*1.2,-b*.9,w*2.4,b*(x.di||.52)),i.restore(),N(),i.strokeStyle=s,i.lineWidth=20,i.stroke(),i.restore()},m=w=>{i.strokeStyle=s,i.lineWidth=24,i.beginPath(),w(),i.stroke()},f=n.b;if(f=="grito")v(112+6*Math.sin(r*37),142+10*Math.sin(r*31),{dy:22,di:.4,top:1});else if(d>.05){let w={enf:116,gran:138,son:112,dientes:104,onda:100}[f]||94;v(w*(1-.12*d),34+92*d*(f=="gran"||f=="onda"?1.1:1),{dy:4,top:f=="enf"||f=="onda"?1.15:.62})}else if(f=="gran")v(140,92+8*Math.sin(r*9),{dy:-16,top:.4});else if(f=="o")v(52,74+4*Math.sin(r*24),{top:1.1,di:.3,dy:8});else if(f=="op")v(42,40,{top:1,di:.3});else if(f=="dientes"){i.save(),i.translate(p,g);let w=118,b=46,x=Math.sin(r*46)*3;i.beginPath(),i.roundRect(-w,-b+x,2*w,2*b,40),i.fillStyle="#fff",i.fill(),i.save(),i.clip(),i.strokeStyle="#6a627c",i.lineWidth=7,i.beginPath();for(let N=-3;N<4;N++)i.moveTo(N*34,-b),i.lineTo(N*34,b+4);i.moveTo(-w,x),i.lineTo(w,x),i.stroke(),i.restore(),i.strokeStyle=s,i.lineWidth=20,i.beginPath(),i.roundRect(-w,-b+x,2*w,2*b,40),i.stroke(),i.restore()}else f=="son"?m(()=>i.arc(p,g-70,108,Math.PI*.18,Math.PI*.82)):f=="media"?m(()=>{i.moveTo(p-84,g+6),i.quadraticCurveTo(p+30,g+40,p+104,g-34),i.moveTo(p+92,g-52),i.quadraticCurveTo(p+122,g-40,p+118,g-14)}):f=="enf"?m(()=>{i.moveTo(p-86,g+34),i.quadraticCurveTo(p,g-52,p+86,g+34)}):f=="onda"?m(()=>{for(let w=0;w<=24;w++)i[w?"lineTo":"moveTo"](p-96+w*8,g+14*Math.sin(w*.9+r*20))}):f=="chica"?m(()=>{i.moveTo(p-44,g+4),i.quadraticCurveTo(p,g-16,p+44,g+4)}):m(()=>{i.moveTo(p-66,g),i.lineTo(p+66,g-(t=="duda"?16:0))});if(n.ira){i.save(),i.translate(790,215),i.rotate(.2),i.scale(1+.12*Math.sin(r*16),1+.12*Math.sin(r*16)),i.strokeStyle="#e80c2a",i.lineWidth=19;for(let w=0;w<4;w++)i.rotate(Math.PI/2),i.beginPath(),i.moveTo(14,50),i.quadraticCurveTo(14,14,50,14),i.stroke();i.restore()}if(["panico","miedo","grito"].includes(t))for(let w=0;w<3;w++){let b=(r*1.5+w*.37)%1;i.globalAlpha=1-b,i.fillStyle="#bfe9ff",i.strokeStyle="#3f8fd0",i.lineWidth=7;let x=[190,850,802][w],N=[300,330,210][w]+b*130;i.beginPath(),i.moveTo(x,N-38),i.quadraticCurveTo(x+26,N,x,N+18),i.quadraticCurveTo(x-26,N,x,N-38),i.fill(),i.stroke(),i.globalAlpha=1}}ms();var ta=Math.PI/180,F0=6371/111;function O0(i,t,e,n){let r=n*ta,s=Math.hypot(i,t);if(s<1e-7)return[e,n];let a=2*Math.asin(Math.min(1,s/(2*F0))),o=Math.asin(Math.cos(a)*Math.sin(r)+t*Math.sin(a)*Math.cos(r)/s);return[e+Math.atan2(i*Math.sin(a),s*Math.cos(r)*Math.cos(a)-t*Math.sin(r)*Math.sin(a))/ta,o/ta]}var B0=new se({color:"#20203a",roughness:.6}),z0=new se({color:"#f7f3ea",roughness:.45}),k0=new Te(1,1,1,10),H0=new He(1,14,10);function gs(i,t,e,n){let r=t.map(N=>{let R=new si;for(let T=0;T<N.length;T+=2)R[T?"lineTo":"moveTo"](N[T],N[T+1]);return R}),s=new Ei(r,{depth:e,bevelEnabled:n>0,bevelThickness:n,bevelSize:n*.8,bevelOffset:-n*.35,bevelSegments:2,curveSegments:1}),a=s.attributes.position,o=s.attributes.uv,c=a.count,l=new Float32Array(c*3),[u,h,d,p]=i.b,g=d-u,v=p-h,m=1.5,f=g/v,w=f>m?1:f/m,b=f>m?m/f:1,x=Vn(i.la);for(let N=0;N<c;N++){let R=a.getX(N),T=a.getY(N),[L,E]=O0(R,T,i.lo,i.la);l[3*N]=L-i.lo-R,l[3*N+1]=Vn(Kt(E,-84,84))-x-T,o.setXY(N,.5+((R-u)/g-.5)*w,.5+((T-h)/v-.5)*b)}return s.morphAttributes.position=[new Ne(l,3)],s.morphTargetsRelative=!0,s}var Vs=class{constructor(t,e,n,r,s={}){this.c=t,this.g=e,this.k=s.k||1,this.S=Math.sqrt(e.a),this.poco=s.poco;let a=Kt(this.S/12,4e-4,1.15);this.dep=a*(s.poco?1.1:1),this.bev=a*.26;let o=this.G=new le;o.visible=!1,r.add(o);let c=this.B=new le;o.add(c),this.mF=new se({map:n,roughness:.5,metalness:0}),this.mL=new se({color:"#fff6e6",roughness:.5}),this.par=[];let l=s.piezas?e.p.map(p=>[p]):[e.p];for(let p of l){let g=new qt(gs(e,p,this.dep,this.bev),[this.mF,this.mL]);g.morphTargetInfluences=[0],g.castShadow=g.receiveShadow=!s.poco||!0,g.frustumCulled=!1,c.add(g),this.par.push(g)}let[u,h,d]=e.f;if(this.fs=Math.max(d*2.35,this.S*.42)*(s.cara||1),!s.poco){let p=this.cv=document.createElement("canvas");p.width=p.height=512,this.x=p.getContext("2d"),this.x.scale(.5,.5),this.tx=new cn(p),this.tx.colorSpace=Me,this.tx.generateMipmaps=!0,this.tx.minFilter=Fn}this.fm=new qe({map:this.tx||null,transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-2}),this.F=new qt(new Fe(1,1),this.fm),this.F.position.set(u,h-(1024/2-1024*.47)/1024*0,this.dep+this.bev+.03*a+.01*this.S),this.F.scale.setScalar(this.fs),this.F.renderOrder=2,c.add(this.F),s.poco||(this.L=[0,1].map(p=>{let g=new qt(k0,B0),v=new qt(H0,z0);return g.castShadow=v.castShadow=!0,o.add(g,v),[g,v]})),this.pl=s.pata??Kt(this.S*.17,0,3.4),this.base=Math.min(e.pie[0][1],e.pie[1][1]),this.seg=[],this.ex=[[-9,"atento"]],this.lk=[[-9,0,0]],this.X=ai(e.lo),this.Z=Gn(e.la),this.sd=t.charCodeAt(0)*.13+t.charCodeAt(1)*.37}en(t){let e=null;for(let n of this.seg)if(n.t<=t)e=n;else break;return e}add(t,e){return this.seg.push({t,f:e}),this.seg.sort((n,r)=>n.t-r.t),this}est(t){let e=this.en(t);return e?e.f(t):null}expr(...t){for(let e=0;e<t.length;e+=2)this.ex.push([t[e],t[e+1]]);return this.ex.sort((e,n)=>e[0]-n[0]),this}mira(...t){for(let e=0;e<t.length;e+=3)this.lk.push([t[e],t[e+1],t[e+2]]);return this.lk.sort((e,n)=>e[0]-n[0]),this}pon(t,e){let n=this.est(t);if(!n||n.v===0)return this.G.visible=!1,null;let r=n.f||0,s=(n.k??1)*this.k,a=this.G,o=this.B;a.visible=!0;let c=n.sq||0,l=this.poco||n.sin?0:this.pl*(1-r),u=1-c,h=1+c*.55;for(let p=0;p<this.par.length;p++){let g=this.par[p];g.morphTargetInfluences[0]=n.m||0;let v=n.pz&&n.pz(p);v?(g.visible=v[3]>.001,g.position.set(v[0],v[1],v[2]),g.scale.setScalar(Math.max(v[3],.001))):(g.visible=!0,g.position.set(0,0,0),g.scale.setScalar(1))}a.position.set(n.p[0],n.p[1],n.p[2]),a.scale.setScalar(s),a.rotation.set(0,(n.ry||0)*(1-r),0);let d=l-this.base*u;if(o.position.set(0,Vt(d,0,r)+(n.dy||0)/s,0),o.rotation.set(-Math.PI/2*r+(n.rx||0),0,n.rz||0,"XZY"),o.scale.set(h,u,1),n.rz){let p=(this.g.b[1]+this.g.b[3])/2*u,g=Math.cos(n.rz),v=Math.sin(n.rz);o.position.x+=v*p,o.position.y+=p-g*p}if(this.L)for(let p=0;p<2;p++){let[g,v]=this.L[p],m=l>.02&&!n.vol;if(g.visible=v.visible=m,!m)continue;let f=this.g.pie[p][0]*h,w=n.pie?n.pie[p]:[0,0],b=f,x=this.g.pie[p][1]*u+d+(n.dy||0)/s+this.pl*.25,N=f+w[0]*this.pl,R=w[1]*this.pl+0,T=this.S*.028+.05,L=this.dep*.5,E=b-N,S=Math.max(.01,x-R-T),C=Math.hypot(E,S);g.position.set((b+N)/2,R+T+S/2,L),g.scale.set(T,C,T),g.rotation.z=-Math.atan2(E,S),v.position.set(N+T*.2,R+T*1.05,L+T*1),v.scale.set(T*1.7,T*1.15,T*2.5)}if(this.F.scale.setScalar(this.fs*Vt(1,.85/Math.cos(this.g.la*ta),n.m||0)),this.x){let p=this.ex[0];for(let w of this.ex)w[0]<=t&&(p=w);let g=this.lk[0],v=g;for(let w of this.lk)w[0]<=t&&(v=g,g=w);let m=ne((t-g[0])/.18),f=e||0;this.F.visible=r<.98||n.cara,oi(this.x,p[1],{t,u:Math.max(0,t-p[0]),h:f,mx:Vt(v[1],g[1],m)+.05*Math.sin(t*1.3+this.sd),my:Vt(v[2],g[2],m),sd:this.sd,hal:1}),this.tx.needsUpdate=!0}return n}centro(){return this.B.localToWorld(fe((this.g.b[0]+this.g.b[2])/2,(this.g.b[1]+this.g.b[3])/2,this.dep))}};fs();ms();fs();var Gs=new V;function gn(i,t,e,n,r,s){let a=2*Math.PI*r/4,o=Math.max(s-2*r,0),c=Math.PI/4;Gs.copy(t),Gs[n]=0,Gs.normalize();let l=.5*a/(a+o),u=1-Gs.angleTo(i)/c;return Math.sign(Gs[e])===1?u*l:o/(a+o)+l+l*(1-u)}var Ve=class extends Mi{constructor(t=1,e=1,n=1,r=2,s=.1){if(r=r*2+1,s=Math.min(t/2,e/2,n/2,s),super(1,1,1,r,r,r),r===1)return;let a=this.toNonIndexed();this.index=null,this.attributes.position=a.attributes.position,this.attributes.normal=a.attributes.normal,this.attributes.uv=a.attributes.uv;let o=new V,c=new V,l=new V(t,e,n).divideScalar(2).subScalar(s),u=this.attributes.position.array,h=this.attributes.normal.array,d=this.attributes.uv.array,p=u.length/6,g=new V,v=.5/r;for(let m=0,f=0;m<u.length;m+=3,f+=2)switch(o.fromArray(u,m),c.copy(o),c.x-=Math.sign(c.x)*v,c.y-=Math.sign(c.y)*v,c.z-=Math.sign(c.z)*v,c.normalize(),u[m+0]=l.x*Math.sign(o.x)+c.x*s,u[m+1]=l.y*Math.sign(o.y)+c.y*s,u[m+2]=l.z*Math.sign(o.z)+c.z*s,h[m+0]=c.x,h[m+1]=c.y,h[m+2]=c.z,Math.floor(m/p)){case 0:g.set(1,0,0),d[f+0]=gn(g,c,"z","y",s,n),d[f+1]=1-gn(g,c,"y","z",s,e);break;case 1:g.set(-1,0,0),d[f+0]=1-gn(g,c,"z","y",s,n),d[f+1]=1-gn(g,c,"y","z",s,e);break;case 2:g.set(0,1,0),d[f+0]=1-gn(g,c,"x","z",s,t),d[f+1]=gn(g,c,"z","x",s,n);break;case 3:g.set(0,-1,0),d[f+0]=1-gn(g,c,"x","z",s,t),d[f+1]=1-gn(g,c,"z","x",s,n);break;case 4:g.set(0,0,1),d[f+0]=1-gn(g,c,"x","y",s,t),d[f+1]=1-gn(g,c,"y","x",s,e);break;case 5:g.set(0,0,-1),d[f+0]=gn(g,c,"x","y",s,t),d[f+1]=1-gn(g,c,"y","x",s,e);break}}};var jt=22,ln=15;function rh(i,t,e){let n={t:{value:0},uN:{value:0},nC:{value:new ye(0,0,40,0)},noche:{value:e.noche},hum:{value:0},cie:{value:0}},r={U:n},s=new qt(new He(900,40,24),new Qe({side:De,depthWrite:!1,uniforms:n,vertexShader:"varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:ps+`varying vec3 p;uniform float t,cie,uN;
 void main(){vec3 q=normalize(p);float y=max(q.y,0.);vec3 a=mix(vec3(.62,.86,1.),vec3(.10,.42,.92),pow(y,.55)),b=mix(vec3(1.,.62,.32),vec3(.30,.18,.55),pow(y,.45)),c=mix(vec3(.30,.33,.48),vec3(.06,.07,.16),pow(y,.5));
 vec3 k=cie<1.?mix(a,b,cie):mix(b,c,cie-1.);vec2 u=q.xz/(q.y+.18)*1.3;float n=fbm(u+vec2(t*.012,0.)),m=smoothstep(.50,.80,n)*smoothstep(.02,.16,q.y);vec3 nu=cie<1.?mix(vec3(1.),vec3(1.,.74,.62),cie):mix(vec3(1.,.74,.62),vec3(.24,.25,.36),cie-1.);k=mix(k,nu,m*.85);
 k=mix(k,vec3(.02,.03,.09),uN*.9);gl_FragColor=vec4(k,1.);
#include <colorspace_fragment>
}`}));i.add(s),r.cielo=s;let a=v=>{let m=new cs({map:v});return m.onBeforeCompile=f=>{Object.assign(f.uniforms,n),f.vertexShader=f.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),f.fragmentShader=f.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t,uN;uniform vec4 nC;uniform sampler2D noche;`+ps).replace("#include <map_fragment>",`#include <map_fragment>
  vec3 q=diffuseColor.rgb;float ag=smoothstep(.0,.05,q.b-q.r*1.25)*step(q.g*.9,q.b*1.25);float lu=dot(q,vec3(.3,.6,.1));q=mix(vec3(lu),q,1.22);
  vec3 mar=mix(vec3(.012,.115,.30),vec3(.05,.52,.66),smoothstep(.02,.20,lu));q=mix(q*1.45+.012,mar*1.25,ag*.80);
  float cam=length(cameraPosition-vW);float ce=smoothstep(330.,40.,cam);vec2 w=vW.xz;float o=vn(w*.55+vec2(t*.55,t*.3))+.6*vn(w*1.3-vec2(t*.7,-t*.4));float oo=smoothstep(.98,1.32,o);q+=ag*ce*(vec3(.30,.55,.62)*oo*.34+vec3(-.01,.0,.03)*(o-.8));
  q+=(1.-ag)*ce*(vn(w*3.1)-.5)*.045;
  float nn=uN;if(nn>.001){float lon=mod(vW.x-150.+540.,360.)-180.;float la=2.*atan(exp(-vW.z*.0174533))-1.5707963;vec2 uv=vec2((lon+180.)/360.,la/3.14159265+.5);float l=texture2D(noche,uv).r;l=smoothstep(.10,.46,l);vec3 no=q*vec3(.10,.13,.26)+vec3(1.,.72,.30)*l*3.4;q=mix(q,no,nn);}
  diffuseColor.rgb=q;`)},m},o=new Fe(180,215.04278,1,1),c=a(e.m0),l=a(e.m1),u=-(139.58661673-75.45612902)/2;for(let[v,m]of[[60,c],[420,c],[-300,c],[240,l],[-120,l]]){let f=new qt(o,m);f.rotation.x=-Math.PI/2,f.position.set(v,0,u),f.receiveShadow=!0,i.add(f)}{let v=new qt(new Fe(1080,320),new cs({color:"#ffffff"}));v.material.onBeforeCompile=m=>{Object.assign(m.uniforms,n),m.vertexShader=m.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),m.fragmentShader=m.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t,uN;`+ps).replace("#include <map_fragment>","vec2 w=vW.xz;float d=-139.6-vW.z;float n=fbm(w*.11)*.75+fbm(w*.4)*.35;float hi=smoothstep(.0,.09,n+d*.022-.62);vec3 c=mix(vec3(.035,.40,.55),vec3(.90,.96,1.),hi);c=mix(c,c*vec3(.10,.13,.26),uN);diffuseColor.rgb=c;")},v.rotation.x=-Math.PI/2,v.position.set(0,0,-139.58661673-160),i.add(v)}let h=new qt(new Fe(3e3,3e3),new cs({color:"#0d5a86"}));h.material.onBeforeCompile=v=>{v.uniforms.t=n.t,v.vertexShader=v.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),v.fragmentShader=v.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t;`+ps).replace("#include <map_fragment>","float ce=smoothstep(330.,40.,length(cameraPosition-vW));vec2 w=vW.xz;float o=vn(w*.55+vec2(t*.55,t*.3))+.6*vn(w*1.3-vec2(t*.7,-t*.4));diffuseColor.rgb+=ce*(vec3(.30,.55,.62)*smoothstep(.98,1.32,o)*.34+vec3(-.01,.0,.03)*(o-.8));")},h.rotation.x=-Math.PI/2,h.position.y=-.4,i.add(h),r.fo=h;let d=new ks("#fff1da",2.9);d.castShadow=!0,d.shadow.mapSize.set(2048,2048),d.shadow.bias=-4e-4,d.shadow.normalBias=.06,d.shadow.radius=3,i.add(d,d.target),r.sol=d;let p=new Zr("#cfe8ff","#5a7f96",1.25);i.add(p),r.he=p;let g=new ks("#9fc8ff",.55);g.position.set(60,40,80),i.add(g),r.re=g;{let v=new rs;v.add(new qt(new He(50,24,12),new Qe({side:De,vertexShader:"varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:"varying vec3 p;void main(){vec3 c=mix(vec3(.35,.5,.6),vec3(.55,.75,1.),smoothstep(-.1,.6,p.y));c+=vec3(3.5)*smoothstep(.88,.95,dot(normalize(p),normalize(vec3(-.5,.75,.6))));gl_FragColor=vec4(c,1.);}"})));let m=new ss(t);i.environment=m.fromScene(v,.04).texture,i.environmentIntensity=.42}return r}var Ri=(i,t={})=>new se({color:i,roughness:.42,metalness:0,...t});function ah(i){let t={},e=new le;i.add(e),t.G=e;let n=(K,at,j,et=0,I=0,Pt=0)=>{let vt=new qt(K,at);return vt.position.set(et,I,Pt),vt.castShadow=vt.receiveShadow=!0,j.add(vt),vt},r=t.rojo=Ri("#e8323c",{roughness:.32}),s=Ri("#fff2dc"),a=Ri("#2a2740"),o=Ri("#c9d2de",{metalness:.75,roughness:.28}),c=Ri("#ffc83d",{roughness:.35}),l=t.C=new le;e.add(l),n(new Ve(27,18.6,17,5,2.6),r,l,0,9.2,0),n(new Ve(28.4,2.6,18.4,4,1.1),s,l,0,1.2,0),n(new Ve(28,1.5,18,4,.7),s,l,0,17.6,0);for(let K of[-10,10])for(let at of[-6,6])n(new Te(2.2,2.6,2,18),a,l,K,-.4,at);let u=t.D=new le;u.position.set(0,5.9,8.62),u.scale.setScalar(.86),l.add(u),n(new wi(5.3,.55,14,48),c,u);let h=document.createElement("canvas");h.width=h.height=1024;let d=h.getContext("2d");d.fillStyle="#fffaf0",d.fillRect(0,0,1024,1024);let p=K=>Math.PI*(.75+1.5*K/1600),g=(K,at,j,et,I)=>{d.strokeStyle=j,d.lineWidth=I,d.beginPath(),d.arc(512,512,et,p(K),p(at)),d.stroke()};g(0,900,"#4ccf6a",440,46),g(900,1300,"#ffc83d",440,46),g(1300,1600,"#f0303c",440,46),d.fillStyle="#22203a",d.textAlign="center",d.textBaseline="middle";for(let K=0;K<=1600;K+=50){let at=p(K),j=K%200==0?74:K%100==0?50:28;d.strokeStyle="#22203a",d.lineWidth=K%200==0?13:7,d.beginPath(),d.moveTo(512+Math.cos(at)*468,512+Math.sin(at)*468),d.lineTo(512+Math.cos(at)*(468-j),512+Math.sin(at)*(468-j)),d.stroke(),K%200==0&&(d.font="74px Li",d.fillText(K,512+Math.cos(at)*322,512+Math.sin(at)*330))}{let K=p(1477);d.strokeStyle="#b00018",d.lineWidth=16,d.beginPath(),d.moveTo(512+Math.cos(K)*500,512+Math.sin(K)*500),d.lineTo(512+Math.cos(K)*370,512+Math.sin(K)*370),d.stroke()}d.font="84px Li",d.fillStyle="#e8323c",d.fillText("KG",512,770);let v=new cn(h);v.colorSpace=Me,v.anisotropy=8,n(new as(5.3,56),new se({map:v,roughness:.6}),u,0,0,.05);let m=t.N=new le;m.position.z=.35,u.add(m);{let K=new si;K.moveTo(-.28,-1.1),K.lineTo(.28,-1.1),K.lineTo(.05,4.4),K.lineTo(-.05,4.4),n(new Ei(K,{depth:.14,bevelEnabled:!1}),Ri("#d8101f"),m);let at=n(new Te(.62,.62,.4,22),a,m,0,0,.1);at.rotation.x=Math.PI/2}let f=document.createElement("canvas");f.width=f.height=1024;let w=f.getContext("2d"),b=new cn(f);b.colorSpace=Me;let x=t.F=new qt(new Fe(9.2,9.2),new qe({map:b,transparent:!0,depthWrite:!1}));x.position.set(0,14,8.75),x.renderOrder=2,l.add(x);let N=document.createElement("canvas");N.width=1024,N.height=300;{let K=N.getContext("2d");K.fillStyle="#ffd84a",K.fillRect(0,0,1024,300),K.strokeStyle="#22203a",K.lineWidth=26,K.strokeRect(13,13,998,274),K.fillStyle="#22203a",K.textAlign="center",K.textBaseline="middle",K.font="148px Li",K.fillText("MAX 1,477 KG",512,160)}let R=new cn(N);R.colorSpace=Me,R.anisotropy=8;let T=t.Ca=new le;T.position.set(19.8,9.5,7),T.rotation.y=-.12,e.add(T),n(new Ve(11,3.4,.5,3,.2),a,T),n(new Fe(10.7,3.13),new se({map:R,roughness:.6}),T,0,0,.27),n(new Te(.35,.35,12,10),a,T,0,-6,-.3);let L=t.Si=new le;L.position.set(-11.2,18.6,5.6),l.add(L),n(new Te(1.1,1.3,.7,18),a,L),t.siM=new se({color:"#ff5a4a",emissive:"#ff1a10",emissiveIntensity:0,transparent:!0,opacity:.9,roughness:.2}),n(new He(1,18,12,0,7,0,1.6),t.siM,L,0,.35,0);let E=t.mu=new le;e.add(E);let S=(K,at,j)=>{let et=[];for(let I=0;I<=at*14;I++){let Pt=I/14*Math.PI*2;et.push(fe(Math.cos(Pt)*K,I/(at*14)*j,Math.sin(Pt)*K))}return new os(new Si(et),at*18,.34,8)};n(S(3.4,4,1),o,E),n(new Te(2,2,1,20),a,E,0,.5,0);let C=t.Pl=new le;e.add(C);let tt=new Te(ln,ln*.97,1.1,64,1),U=new Xr(0,ln-.7,64,8);U.rotateX(-Math.PI/2);let Y=K=>{let at=K.attributes.position,j=new Float32Array(at.count*3);for(let et=0;et<at.count;et++){let I=Math.hypot(at.getX(et),at.getZ(et))/ln;j[3*et+1]=-(1-I*I)}return K.morphAttributes.position=[new Ne(j,3)],K.morphTargetsRelative=!0,K};t.dm=[];let X=(K,at,j)=>{let et=n(Y(K),at,C,0,j,0);return et.morphTargetInfluences=[0],t.dm.push(et),et};X(tt,o,-.55);{let K=document.createElement("canvas");K.width=K.height=512;let at=K.getContext("2d");at.fillStyle="#39364f",at.fillRect(0,0,512,512),at.fillStyle="#4b4866";for(let et=0;et<16;et++)for(let I=0;I<16;I++)at.save(),at.translate(et*32+16,I*32+16),at.rotate((et+I)%2?.78:-.78),at.beginPath(),at.roundRect(-11,-3,22,6,3),at.fill(),at.restore();let j=new cn(K);j.wrapS=j.wrapT=Ls,j.repeat.set(2.2,2.2),j.colorSpace=Me,X(U,new se({map:j,roughness:.75}),.04)}{let K=document.createElement("canvas");K.width=1024,K.height=32;let at=K.getContext("2d");for(let I=0;I<64;I++)at.fillStyle=I%2?"#ffc83d":"#22203a",at.beginPath(),at.moveTo(I*32,0),at.lineTo(I*32+32,0),at.lineTo(I*32+16,32),at.lineTo(I*32-16,32),at.fill();let j=new cn(K);j.colorSpace=Me;let et=n(new Te(ln+.12,ln+.12,1.3,64,1,!0),new se({map:j,roughness:.5}),C,0,-.55,0)}let $=document.createElement("canvas");$.width=$.height=1024;let ot=$.getContext("2d"),W=new cn($),mt=t.Gr=new qt(new Fe(26,17.5),new qe({map:W,transparent:!0,depthWrite:!1}));mt.position.set(0,9.2,8.68),mt.renderOrder=1,l.add(mt);let Tt=mn(77),yt=[];for(let K=0;K<13;K++){let at=[[80+Tt()*864,K%3==2?1024:0]],j=K%3==2?-Math.PI/2:Math.PI/2;for(let et=0;et<16;et++){j+=(Tt()-.5)*1.5;let I=at[at.length-1];at.push([I[0]+Math.cos(j)*46,I[1]+Math.sin(j)*46+(K%3==2?-14:14)])}yt.push([Tt()*.75,at])}let kt=-1,Ut=K=>{let at=Math.round(K*80);if(at!=kt){kt=at,ot.clearRect(0,0,1024,1024);for(let[j,et]of[["rgba(255,190,170,.55)",22],["#1a0a18",11]]){ot.strokeStyle=j,ot.lineWidth=et,ot.lineJoin="miter";for(let[I,Pt]of yt){let vt=Kt((K-I*.8)/.25)*(Pt.length-1);if(!(vt<=0)){ot.beginPath(),ot.moveTo(...Pt[0]);for(let Nt=1;Nt<=vt;Nt++)ot.lineTo(...Pt[Nt]);ot.stroke()}}}W.needsUpdate=!0}};t.dk=new le,i.add(t.dk);let rt=["#c98a4b","#b9783c","#d59a5a"].map(K=>Ri(K,{roughness:.8}));for(let K of[-1,1]){for(let at=0;at<31;at++)n(new Ve(4.5,.9,24,2,.2),rt[at%3],t.dk,K*(19.5+at*4.7),jt-.45,0);for(let at of[33,56,80,110,142])for(let j of[-9,9])n(new Te(1,1.2,jt+4,12),a,t.dk,K*at,jt/2-3,j),n(new wi(1.6,.5,8,20),s,t.dk,K*at,.5,j).rotation.x=Math.PI/2}let pt={t:{value:0}};t.eu=pt;let ht=new qt(new Fe(70,56),new Qe({transparent:!0,depthWrite:!1,uniforms:pt,vertexShader:"varying vec2 u;void main(){u=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:ps+"varying vec2 u;uniform float t;void main(){vec2 q=max(abs(u)-vec2(12.,7.),0.);float d=length(q)-2.6;float n=fbm(u*.5+t*.2);float a=0.;for(int i=0;i<3;i++){float r=mod(t*1.6+float(i)*3.4,10.2);a+=smoothstep(.55,.0,abs(d-r-n*1.6+.6))*(1.-r/10.2);}a+=smoothstep(1.4,.0,d-n*1.2);gl_FragColor=vec4(vec3(.93,.99,1.),clamp(a,0.,1.)*.8);}"}));ht.rotation.x=-Math.PI/2,ht.position.y=.06,i.add(ht),t.pon=(K,at)=>{let j=at.s,et=at.j||0;pt.t.value=K;let I=1-.13*j-.05*at.gol,Pt=1+.075*j+.03*at.gol,vt=et*Math.sin(K*61)*.35,Nt=et*Math.sin(K*47+1)*.2;l.scale.set(Pt,I,Pt),e.position.set(vt,-.9*j+(at.hun||0)+.18*Math.sin(K*1.3),Nt),e.rotation.z=.006*Math.sin(K*1.1)+et*.012*Math.sin(K*39);let A=jt-.55-(5*j+.9*at.gol)+0,J=18.2*I;C.position.y=A,E.position.y=J,E.scale.y=Math.max(.15,A-1-J);let q=1.1*j**2*2.1+.5*at.gol;for(let y of t.dm)y.morphTargetInfluences[0]=q;t.yp=(y,_)=>e.position.y+A+.08-q*Math.max(0,1-(y*y+_*_)/ln/ln),m.rotation.z=Math.PI*1.25*1-1.5*Math.PI*at.w/1600-Math.PI/2,r.color.setRGB(.8+.12*j,.045+.03*(1-j),.055),r.emissive.setRGB(.35*j*j*(.6+.4*Math.sin(K*9)),0,0),t.siM.emissiveIntensity=at.sir?1.5+1.5*Math.sin(K*14):0,Ut(at.gri||0),oi(w,at.ex,{t:K,u:at.exu,h:at.h||0,mx:at.mx||0,my:at.my||0,sd:2,hal:1,pc:"#f7b9a8"}),b.needsUpdate=!0};let _t=t.Z=new le;_t.visible=!1,i.add(_t);let it=mn(5);t.tz=[];let Wt=(K,at,j,et,I=0)=>{_t.add(K),K.castShadow=!0,t.tz.push({o:K,p:at,v:j,w:et,t0:I})};for(let K=0;K<20;K++){let at=K%5==0,j=new qt(new Ve(3+it()*6,2.5+it()*4,2+it()*5,2,.5),at?s:r);Wt(j,fe((it()-.5)*22,3+it()*14,(it()-.5)*12),fe((it()-.5)*46,16+it()*30,(it()-.35)*34),fe(it()*6-3,it()*6-3,it()*6-3))}for(let K=0;K<8;K++){let at=new si;at.absarc(0,0,ln,K*Math.PI/4,(K+1)*Math.PI/4),at.lineTo(0,0);let j=new Ei(at,{depth:1,bevelEnabled:!1});j.rotateX(-Math.PI/2);let et=(K+.5)*Math.PI/4;Wt(new qt(j,o),fe(0,17,0),fe(Math.cos(et)*24,18+it()*12,-Math.sin(et)*24),fe(it()*3-1.5,it()*2,it()*3-1.5))}for(let K=0;K<3;K++){let at=new qt(S(1.6,5,7),o);Wt(at,fe(K*3-3,14,3),fe((K-1)*20,38+K*5,14),fe(3+K,2,4))}{let K=u.clone(!0);K.position.set(0,0,0);let at=new le;at.add(K),Wt(at,fe(0,7,9),fe(9,30,30),fe(2.2,1,3.3)),t.dTz=at}return t}function oh(i,t=1500){let e=new Wr(1,1),n=new se({roughness:.6}),r=new ii(e,n,t);r.instanceMatrix.setUsage(Gl),r.frustumCulled=!1,r.setColorAt(0,new Jt(1,1,1)),i.add(r);let s=new me,a=new $e,o=new Jt;return{I:r,pon(c,l){let u=0,h=(d,p,g,v,m)=>{u>=t||v<=.001||(s.compose(fe(d,p,g),a,fe(v,v,v)),r.setMatrixAt(u,s),o.set(m),r.setColorAt(u,o),u++)};for(let d of l){let p=c-d.t;if(p<0||p>(d.d||2.2))continue;let g=mn(Math.floor(d.t*97)+3),v=d.n||40,m=d.f||1,f={polvo:["#fff","#e9f3fb","#cfe3ee"],agua:["#eafcff","#9fe4f5","#ffffff"],chispa:["#ffd84a","#ff9a2a","#fff3b0"],vapor:["#fff","#f0f4f8"],confeti:["#ff4d5a","#ffc83d","#4ccf6a","#3fa9ff","#b06cff","#fff"],tuerca:["#aab3c2","#8d96a8"]}[d.k];for(let w=0;w<v;w++){let b=g()*6.283,x=g(),N=g(),R=f[Math.floor(g()*f.length)],T=g(),L=g();if(d.k=="polvo"){let E=(d.r||6)*(.6+.4*x)+ri(p/1.2)*9*m*N,S=(.5+T*1.1)*m*(1-Kt(p/1.25))*Kt(p*12);h(d.x+Math.cos(b)*E,d.y+.4+ri(p)*2.4*N*m,d.z+Math.sin(b)*E*.6,S,R)}else if(d.k=="vapor"){let E=(p*1.2+L)%1,S=Kt(p*4)*Kt(((d.d||2.2)-p)*3);h(d.x+(d.dx||1)*E*9*(.6+x)+(x-.5)*3,d.y+E*4*N,d.z+(N-.5)*3,(.4+E*1.5)*(1-E)*S*m,R)}else{let E=(d.k=="confeti"?.9:.6)+.5*x,S=Math.cos(b)*(4+14*N)*m,C=Math.sin(b)*(4+14*N)*m*.7,tt=(12+22*x)*m*E,U=d.k=="confeti"?14:34,Y=d.y+tt*p-U*p*p/2;if(Y<(d.sue??-.5))continue;h(d.x+S*p+(d.r||0)*Math.cos(b),Y,d.z+C*p+(d.r||0)*Math.sin(b)*.6,(d.k=="chispa"?.16:d.k=="tuerca"?.5:.22+.4*T)*m**.5*(1-.6*Kt(p/(d.d||2.2))),R)}}}r.count=u,r.instanceMatrix.needsUpdate=!0,r.instanceColor&&(r.instanceColor.needsUpdate=!0)}}}ms();function ch(i,t,e,n){let r={};for(let D of i.L)r[D.id]=D;let s=D=>r[D].a,a=D=>r[D].b,o=(D,nt)=>r[D].w[Math.min(nt,r[D].w.length-1)],c=[],l=[],u=[],h=[],d=[],p=[],g=[],v=[[-9,"atento"]],m=[],f=[],w=[[0,0]],b=[],x=[],N=t,R=D=>t[D].w,T={L:r,A:s,B:a,cam:c,cargas:l,golpes:u,parts:h,rot:d,cards:p,sbE:v,sbL:m,sfx:f,mood:w,noche:b,ov:x,reg:g},L=(D,nt,Et=1,M={})=>f.push({t:+D.toFixed(3),n:nt,g:Et,...M}),E=(D,nt,Et=0,M=0,O=null)=>{u.push([D,nt]),nt>.25&&h.push({t:D,k:"polvo",x:Et,y:O??jt,z:M,r:4+nt*4,n:20+nt*40|0,f:.6+nt*.6}),L(D,nt>1.1?"boom":nt>.5?"pisada":"paso",Kt(.35+nt*.5,.2,1.1))},S=n.suelo,C=t,tt=D=>(C[D].b[2]-C[D].b[0])*e[D].k,U=D=>(C[D].b[3]-C[D].b[1])*e[D].k+e[D].pl*e[D].k,Y=(D,nt)=>({sq:.012*Math.sin(D*2.6+nt)}),X=(D,nt,Et,M,O={})=>e[D].add(nt,Z=>{let Q=n.habla(e[D].c,Z),k=O.f2?O.f2(Z):{};return{p:[Et,O.y??S(Et,M),M],...Y(Z,e[D].sd),dy:Q*U(D)*.02,rz:.02*Math.sin(Z*1.7+e[D].sd)+(Q>.05?.03*Math.sin(Z*9):0),k:O.k,...k}}),$={pisa:{p:.62,a:.05,h:.9,r:.075,g:.75},corre:{p:.2,a:.03,h:.8,r:.12,g:.12},puntas:{p:.3,a:.015,h:.4,r:.03,g:0},pato:{p:.32,a:.02,h:.5,r:.17,g:.2},marcha:{p:.4,a:.03,h:1.1,r:.05,g:.4},tranqui:{p:.5,a:.02,h:.5,r:.05,g:.25}},ot=(D,nt,Et,M,O,Z,Q,k="tranqui",St={})=>{let Rt=$[k],Lt=Math.max(1,Math.round((Et-nt)/Rt.p)),Bt=(Et-nt)/Lt,Ht=U(D);if(Rt.g&&!St.mudo)for(let Xt=1;Xt<=Lt;Xt++){let Ft=Xt/Lt;E(nt+Xt*Bt-.03,Rt.g*Kt(Ht/30,.08,1)*(St.g||1),Vt(M,Z,Ft),Vt(O,Q,Ft)+2)}e[D].add(nt,Xt=>{let Ft=Kt((Xt-nt)/Bt,0,Lt-1e-4),Qt=Math.floor(Ft),re=Ft-Qt,de=k=="pisa"?ne(Kt(re*1.5)):re,Ue=(Qt+de)/Lt,ae=Qt%2?1:-1,Gt=Math.sin(Math.PI*Kt(re*1.35)),hn=Vt(M,Z,Ue),oe=Vt(O,Q,Ue),nn=Math.sign(Z-M)||1;return{p:[hn,St.y??S(hn,oe),oe],dy:Gt*Ht*Rt.a,rz:ae*Rt.r*Math.sin(Math.PI*re)-(k=="corre"?.14*nn:0),sq:.05*Math.exp(-re*9)*(Qt>0?1:0),pie:ae>0?[[0,Gt*Rt.h],[0,0]]:[[0,0],[0,Gt*Rt.h]],k:St.k}})},W=(D,nt,Et,M,O,Z,Q,k={})=>{let St=k.h??Math.max(6,U(D)*.45),Rt=Et-nt;L(nt,k.snd||"salto",.5),e[D].add(nt-.18,Lt=>{let Bt=ue(Lt,nt-.18,nt),Ht=(Lt-nt)/Rt;if(Ht<0)return{p:[M,k.y0??S(M,O),O],sq:.16*Bt,k:k.k};if(Ht<1){let Qt=k.y0??S(M,O),re=k.y1??S(Z,Q),de=k.pesado?Ht**1.5:Ht;return{p:[Vt(M,Z,Ht),Vt(Qt,re,Ht)+St*4*de*(1-de)+0,Vt(O,Q,Ht)],sq:-.07*Math.sin(Math.PI*Ht),rz:(k.gira||0)*Math.PI*2*ne(Ht),vol:k.gira?1:0,pie:[[-.2,.3],[.2,.3]],k:k.k}}let Xt=Lt-Et,Ft=(k.sq??.2)*Math.exp(-Xt*6)*Math.cos(Xt*17);return{p:[Z,k.y1??S(Z,Q),Q],sq:Ft,rz:0,k:k.k}})},mt=(D,nt,Et={})=>{let M=e[D];L(nt,"pop",.6),M.add(nt,O=>{let Z=pn((O-nt)/.55);return{p:[M.X,.12+1.6*Math.sin(Math.PI*Kt((O-nt)/.55)),M.Z],f:1,m:1,k:Math.max(.02,Z)/M.k,cara:1}})},Tt=(D,nt,Et,M,O,Z={})=>{let Q=e[D],k=Et-nt,St=Z.h??46;L(nt,"vuelo",.6,{d:k}),Q.add(nt,Rt=>{let Lt=Kt((Rt-nt)/k),Bt=ne(Lt),Ht=1-ne(Lt/(Z.pf||.32)),Xt=1-ne((Lt-(Z.m0||0))/(Z.m1||.6)),Ft=Rt-Et;return Lt>=1?{p:[M,S(M,O),O],sq:(Z.sq??.2)*Math.exp(-Ft*6)*Math.cos(Ft*17),k:1}:{p:[Vt(Q.X,M,Bt),Vt(.12,S(M,O),Bt)+St*4*Bt*(1-Bt),Vt(Q.Z,O,Bt)],f:Ht,m:Xt,k:Vt(1/Q.k,1,ne(Lt*1.4)),rz:(Z.gira||0)*6.283*ne(Lt),pie:[[-.2,.3],[.2,.3]]}})},yt=(D,nt)=>e[D].add(nt,()=>({v:0})),kt=(D,nt,Et,M=0)=>l.push({t:D,c:nt,k:Et,d:M}),Ut=(D,nt)=>l.push({t:D,c:nt,k:0,d:0,fin:1}),rt=(D,nt,Et,M={})=>{E(D,Et,M.x||0,M.z||0),kt(D,nt,M.kg??R(nt),0),L(D+.02,"aguja",.35),Et>.6&&L(D+.05,"muelle",.5*Et)},pt=(D,nt,Et,M={})=>p.push({t0:D,t1:nt,c:Et,...M}),ht=(D,nt,Et,M={})=>d.push({t0:D,t1:nt,s:Et,...M}),_t=(...D)=>{for(let nt=0;nt<D.length;nt+=2)v.push([D[nt],D[nt+1]]);v.sort((nt,Et)=>nt[0]-Et[0])},it=(D,nt,Et,M,O,Z=6,Q=0,k={})=>c.push({t:D,x:nt,y:Et,z:M,d:O,el:Z,az:Q,...k}),Wt=(D,nt,Et,M={})=>{let O=(M.x??e[nt]?.X??ai(C[nt].lo))+(M.dx||0),Z=(M.z??Gn(C[nt].la))+(M.dz||0);it(D,O,0,Z,Et/1.02,M.el??58,M.az??0,{vz:-Et*.018,...M})},K=(D,nt,Et={})=>it(D,Et.x||0,Et.y??26,Et.z||0,nt,Et.el??5,Et.az??0,{vd:-nt*.012,...Et}),at=(D,nt={})=>it(D,nt.x??0,nt.y??13.5,8,nt.d??36,nt.el??3,nt.az??0,{vd:-.6,...nt}),j=(D,nt={})=>it(D,0,6.4,8,nt.d??23,2,0,{vd:-.7,...nt}),et=(D,nt,Et={})=>{let M=U(nt);it(D,Et.x||0,jt+M*(Et.yy??.5),0,Math.max(M*1.75,tt(nt)*1.05,Et.min||16)*(Et.f||1.12),Et.el??3,Et.az??0,{vd:-.35,...Et})},I=40,Pt=a("a3")+.55;e.CA.add(0,()=>({v:0})),ot("CA",0,s("a3")-.15,-88,0,-34,0,"pisa",{g:1.5}),X("CA",s("a3")-.15,-34,0),e.CA.expr(0,"orgullo",s("a3")-.1,"feliz",Pt+.35,"duda",s("a5")+.2,"verguenza",s("a7"),"feliz").mira(0,.8,-.5,s("a3"),.6,-.4,s("a5"),0,.1),it(0,-84,31,0,70,-2,-20,{vx:9.5,vd:3}),it(a("a1")-1.4,-22,25,0,104,4,-6,{f:1.1,vx:2}),at(s("a2")-.05,{x:-1}),_t(0,"susto",s("a2")-.1,"panico",Pt+.7,"duda",s("a7"),"orgullo",s("a9")-.1,"miedo"),m.push([0,-1,.7],[Pt,0,.8],[s("a4"),0,.2],[s("a7"),0,0]),K(s("a3")-.1,100,{y:31,x:-10}),W("CA",a("a3")-.2,Pt,-34,0,0,0,{h:15,pesado:1,sq:.26}),rt(Pt,"CA",1.5),ht(Pt,Pt+.6,"THUD!",{x:.5,y:.2,k:150,c:"#ffd84a",r:-.06}),j(Pt+.62),pt(Pt+.7,s("a7")-.1,"CA"),et(s("a4")-.05,"CA",{f:1,yy:.42}),at(s("a4")-.02,{f:0}),et(s("a5")-.1,"CA",{f:1.02,yy:.45}),ht(o("a1",2),a("a1")+.4,"CANADA",{x:.5,y:.15,k:130}),ht(o("a1",4),a("a1")+.4,"2ND BIGGEST COUNTRY ON EARTH",{x:.5,y:.235,k:46,c:"#ffd84a"}),X("CA",Pt+1.2,0,0),n.ola(s("a7"),s("a8")+.6),it(s("a7")-.15,20,0,-22,235,64,0,{f:1,vd:-6,vx:-5});let vt=o("a7",11);ht(s("a7")+.4,vt-.1,"EVERY COUNTRY ON EARTH",{x:.5,y:.13,k:92}),it(vt-.25,19.8,10.2,8,27,3,-8,{vd:-.8,f:0}),it(vt+2,3.6,4.5,8,10,2,0,{vd:-.7}),it(o("a7",20)-.12,19.8,10.4,8,22,2,14,{vd:-1.2,vaz:-4}),ht(o("a7",20)-.05,a("a7")+.2,"NOT ONE GRAM MORE",{x:.5,y:.16,k:80,c:"#ff5a5a"}),j(s("a8")-.05,{d:20}),f.push({t:s("a8"),n:"sirena",g:.35,d:a("a8")-s("a8")}),x.push(["sir",s("a8")-.1,s("a9")+.2]),x.push(["ag",s("a8")+.2,a("a8")-.2,1477]),ht(o("a8",6),a("a8")+.1,"WHO?",{x:.16,y:.2,k:150,c:"#ffd84a"}),at(s("a9")-.1),Ut(s("a7"),"CA"),K(s("b1")-.25,46,{y:28,f:.7}),n.lluvia(s("b1")+.2,o("b1",7)),rt(o("b1",7)+.35,"x1",.7,{kg:1}),ht(s("b1")+.5,a("b1")+.9,"1,000,000 PEOPLE",{x:.33,y:.16,k:92}),ht(o("b1",7),a("b1")+.9,"= 1 KG",{x:.7,y:.16,k:112,c:"#ffd84a"}),_t(s("b1"),"ilusion",s("b3")-.1,"susto",s("b4")-.1,"grito",a("b4")+.3,"atento"),m.push([s("b1"),0,1],[s("b5"),-.8,.3]),yt("CA",s("a7")),Ut(s("b2")-.1,"x1"),it(s("b2")-.1,0,jt+3,0,15,4,0,{vd:-.7}),ht(o("b2",1),a("b2")+.3,"YOU: 1 MILLIGRAM",{x:.5,y:.17,k:92}),n.uno(s("b2")-.1,a("b2")+.45),it(s("b3")-.1,0,36,0,104,1,0,{vd:3,f:.8}),n.globo({t0:s("b3")-.1,t1:a("b4")+.5,y:[92,52,47],k:19}),ht(o("b3",4),a("b4")+.2,"8,300 KG",{x:.22,y:.3,k:140,c:"#ff5a5a"}),at(s("b4")-.1);let Nt=["RU","GL","AU","KZ","CA"],A=[-150,-108,-76,-52,-28];e.AU.k=e.AU.k;for(let D=0;D<5;D++){let nt=Nt[D],Et=s("b5")-.5+D*.14;e[nt].add(Et-.05,M=>{let O=M-Et;return{p:[A[D],jt+(O<.35?14*(1-O/.35)**2:0),-3-D*.2],sq:.14*Math.exp(-Math.max(0,O-.35)*6)*Math.cos((O-.35)*16)*(O>.35?1:0)+.01*Math.sin(M*2+D),rz:.02*Math.sin(M*1.6+D)}}),e[nt].expr(Et,"orgullo",a("b5")-1.1,D%2?"susto":"miedo"),yt(nt,s("c1")-.12),E(Et+.35,.5,A[D],0)}it(s("b5")-.35,-28,33,0,86,3,-10,{f:0,vx:-17}),it(o("b5",7)-.1,-150,40,0,92,2,14,{vx:15});let J=s("c1")-.12;X("CA",J,0,0),kt(J,"CA",R("CA")),et(J,"CA",{f:.95,yy:.42}),pt(J,a("c1")+.1,"CA"),ht(o("c1",14),a("c1")+.35,"CALIFORNIA: 39.4 KG",{x:.72,y:.86,k:54,c:"#ffd84a"}),e.CA.expr(J,"duda",s("c3"),"verguenza").mira(J,0,.1),Wt(s("c2")-.1,"CA",118,{f:.9,z:Gn(58),el:66,az:-4}),b.push([s("c2")+.2,s("c3")-.1,"CA"]),n.contorno("CA",s("c2"),s("c3")-.1),ht(o("c2",9),a("c2")+.3,"ALMOST EVERYONE LIVES HERE",{x:.5,y:.8,k:62,c:"#ffd84a"}),et(s("c3")-.1,"CA",{f:.9,yy:.4});let q=a("c4")+.62;for(let D=0;D<3;D++)W("AU",s("c4")-.1+D*.52,s("c4")+.32+D*.52,-92+D*18,0,-74+D*18,0,{h:12,sq:.14});E(s("c4")+.32,.5,-74),E(s("c4")+.84,.5,-56),E(s("c4")+1.36,.5,-38),X("AU",s("c4")+1.6,-38,0),W("AU",q-.55,q,-38,0,0,0,{h:15,sq:.24}),e.AU.expr(s("c4"),"orgullo",q+.5,"susto",s("c5")-.1,"grito",a("c5")+.2,"duda",s("c8")-.1,"enfado"),W("CA",q-.12,q+.75,0,0,58,-6,{h:26,gira:-1,y1:jt}),e.CA.expr(q-.1,"panico",q+1,"mareo"),X("CA",q+1.4,58,-6,{y:jt}),Ut(q-.1,"CA"),rt(q,"AU",1.2),pt(q+.3,s("c6")+1.4,"AU"),L(q+.76,"boing",.6),K(s("c4")-.15,116,{y:29,x:-16,f:0,vx:3}),et(s("c5")-.12,"AU",{f:.95}),_t(s("c4"),"atento",q,"dientes",q+.7,"listo"),W("AU",o("c6",2)-.1,o("c6",2)+.75,0,0,44,-2,{h:16}),X("AU",o("c6",2)+1.3,44,-2),Ut(o("c6",2)-.05,"AU"),E(o("c6",2)+.75,.7,44),yt("CA",o("c6",2)-.2);let y=s("c7")-.25;ot("NP",o("c6",3),y-.5,-44,1,-17,1,"marcha"),W("NP",y-.42,y,-17,1,0,1,{h:7}),rt(y,"NP",.8),pt(y+.1,s("c10")-.1,"NP"),e.NP.expr(o("c6",3),"feliz",s("c7")-.1,"orgullo",s("c9")-.1,"listo").mira(s("c8"),.9,.2),e.AU.mira(o("c6",2)+.8,-.9,-.1),K(o("c6",3)-.1,66,{y:26,x:-14,vx:4}),et(s("c7")-.3,"NP",{min:18,f:1,yy:.45}),ht(o("c6",7),a("c6")+.5,"52\xD7 SMALLER",{x:.5,y:.17,k:84,c:"#ffd84a"}),it(s("c8")-.05,41,36,-2,56,3,8,{}),et(s("c9")-.1,"NP",{min:16,f:.95,yy:.45}),_t(y,"dientes",y+.8,"ilusion"),X("NP",y+.7,0,1),yt("AU",s("c10")-.1),yt("NP",s("c10")-.1),Ut(s("c10")-.1,"NP"),mt("GL",s("c10")+.35),Wt(s("c10")-.1,"GL",185,{f:0,dz:34,el:62,vz:-3}),e.GL.expr(s("c10")-.1,"orgullo",a("c11")+1.2,"susto",s("c12")+5,"verguenza"),ht(o("c10",7),a("c11")+.2,"GREENLAND",{x:.5,y:.84,k:120});let _=a("c11")+1.15;Tt("GL",s("c11")-.1,_,0,0,{h:70,m0:.35,m1:.55,pf:.3}),it(s("c11")+.35,28,62,-60,150,16,8,{f:.9}),it(_-.85,0,30,0,74,4,0,{f:.8}),rt(_,"GL",.15),X("GL",_+.8,0,0),pt(o("c12",14)-.1,s("c14")-.1,"GL",{sub:"TERRITORY OF DENMARK"}),ht(_+.1,_+.9,"plink",{x:.62,y:.3,k:70,c:"#ffffff"}),et(s("c12")+1.2,"GL",{f:1.05,yy:.45}),_t(_-.6,"miedo",_+.4,"duda",s("c13")-.1,"listo",a("c13")+.6,"atento"),j(o("c12",14)-.35,{d:21}),et(a("c12")-.35,"GL",{f:1}),at(s("c13")-.1,{d:31});let P=a("c14")+.62;yt("GL",s("c14")-.1),Ut(s("c14")-.1,"GL");for(let D=0;D<4;D++)W("MN",s("c14")-.3+D*.44,s("c14")+.06+D*.44,-84+D*14,0,-70+D*14,0,{h:7,sq:.12}),E(s("c14")+.06+D*.44,.3,-70+D*14);X("MN",s("c14")+1.5,-28,0),W("MN",P-.5,P,-28,0,0,0,{h:12}),rt(P,"MN",.5),pt(P+.2,s("c16")-.05,"MN"),X("MN",P+.8,0,0),e.MN.expr(0,"euforia",o("c15",5),"verguenza"),K(s("c14")-.12,84,{y:28,x:-22,vx:6,f:0}),et(P-.1,"MN",{f:1.15}),n.ciudad(o("c15",5),a("c15")+.4);let z=a("c16")+.62;yt("MN",s("c16")-.12),Ut(s("c16")-.12,"MN"),ot("KZ",s("c16")-.1,z-.6,-70,0,-26,0,"marcha"),W("KZ",z-.5,z,-26,0,0,0,{h:10}),rt(z,"KZ",.9),pt(z+.25,o("c17",3)+1.6,"KZ"),e.KZ.expr(s("c16")-.2,"orgullo",s("c17")+.6,"duda",s("c18"),"susto"),K(s("c16")-.12,92,{y:28,x:-18,vx:5,f:0}),et(z-.1,"KZ",{f:1.12}),W("KZ",o("c17",3),o("c17",3)+.8,0,0,42,-2,{h:13}),Ut(o("c17",3)+.1,"KZ"),X("KZ",o("c17",3)+1.4,42,-2),e.KZ.mira(o("c17",3)+.8,-.9,-.2);let F=a("c17")+.55;e.NL.add(o("c17",4)-.2,D=>{let nt=ue(D,o("c17",4)-.2,F-.45);return{p:[Vt(-60,-17,nt),jt,2],vol:1,rz:-nt*14,dy:Math.abs(Math.sin(D*9))*.4}}),W("NL",F-.42,F,-17,2,0,2,{h:7}),rt(F,"NL",.7),pt(F+.1,s("d1")-.1,"NL"),X("NL",F+.6,0,2),e.NL.expr(0,"euforia"),K(o("c17",4)-.1,60,{y:26,x:-14,vx:5}),et(F-.15,"NL",{min:17,f:1,yy:.45}),ht(o("c17",7),a("c17")+.4,"65\xD7 SMALLER",{x:.5,y:.17,k:84,c:"#ffd84a"}),at(s("c19")-.1),_t(F,"dientes",F+.7,"atento",s("c19")-.1,"listo",a("c19")+.3,"atento"),yt("KZ",s("d1")-.1),yt("NL",s("d1")-.1),Ut(s("d1")-.1,"NL"),e.RU.X=ai(100),Wt(s("d1")-.1,"RU",215,{f:0,z:Gn(58),x:ai(100),el:60,vz:-6}),mt("RU",o("d1",2)),e.RU.expr(0,"orgullo",s("d1")-.1,"orgullo",a("d5")+.5,"feliz",s("d7")-.2,"mira",s("d10")-.3,"duda",s("d11")-.2,"grito",s("d13")-.2,"duda",s("d15")-.2,"miedo"),e.RU.add(s("d2")-.15,D=>{let nt=D-s("d2")+.15;return{p:[-66,jt+(nt<.4?40*(1-nt/.4)**2:0),0],sq:nt>.4?.15*Math.exp(-(nt-.4)*5)*Math.cos((nt-.4)*15):-.05,rz:.012*Math.sin(D*1.5)}}),E(s("d2")+.25,1.5,-66),it(s("d2")-.15,-60,38,0,88,-3,-10,{});let H=a("d4")+.6;ot("RU",s("d3")-.05,s("d4")-.1,-66,0,-46,0,"pisa",{g:1.6}),it(s("d3")-.1,-34,34,0,128,2,-14,{f:.6,vx:4}),ht(o("d3",1),a("d3")+.6,"11 TIME ZONES",{x:.5,y:.14,k:88}),X("RU",s("d4")-.1,-46,0),at(s("d4")-.1,{d:33}),_t(s("d3"),"panico",s("d4")-.1,"miedo"),W("RU",H-.6,H,-46,0,0,0,{h:16,pesado:1,sq:.26}),K(a("d4")+.02,150,{y:34,x:-8}),rt(H,"RU",1.9),h.push({t:H,k:"agua",x:0,y:0,z:10,r:16,n:90,f:1.5}),pt(H+.3,s("d6")+.3,"RU"),X("RU",H+1,0,0),et(s("d5")+.1,"RU",{f:.86,yy:.42}),_t(H,"grito",H+1,"dientes");let st=-24;e.BD.expr(0,"feliz",s("d8")-.1,"ilusion",s("d10")+.5,"verguenza",s("d12")-.1,"listo").mira(s("d6"),.8,.7,s("d10")+.6,0,0,s("d12"),.6,.1),ot("BD",a("d5")-.2,s("d6")+.3,-44,8,st,8,"corre"),X("BD",s("d6")+.3,st,8),e.RU.mira(s("d7")-.4,-.8,-.9,s("d10")-.3,-.1,-.8),it(s("d6")-.1,st+3,jt+3.4,8,19,3,0,{vd:-.4}),it(s("d7")-.1,-8,34,0,82,6,-6,{}),it(s("d8")-.1,st+2,jt+3.2,8,16,2,0,{}),Wt(s("d9")-.1,"RU",205,{f:0,z:Gn(60),x:ai(98),el:66,vz:-3}),n.suelto("RU",s("d9")-.1,s("d10")-1),n.relleno(o("d9",5),o("d9",8)+.6,a("d9")+1.3),ht(o("d9",3),a("d9")+1.3,"115\xD7",{x:.5,y:.86,k:170,c:"#ffd84a"});let ut=s("d10")-.03;W("RU",ut-1,ut-.35,0,0,62,-4,{h:18}),E(ut-.35,.9,62),Ut(ut-.95,"RU"),X("RU",ut+.4,62,-4),e.RU.mira(ut-.3,-.8,-.6),W("BD",ut-.5,ut,st,8,0,2,{h:16,sq:.3}),X("BD",ut+.9,0,2),rt(ut,"BD",2),h.push({t:ut,k:"agua",x:0,y:0,z:10,r:15,n:110,f:1.8},{t:ut,k:"chispa",x:0,y:jt-2,z:8,r:12,n:40,f:.9}),pt(ut+.15,s("d13")-.1,"BD"),it(ut-.98,2,30,2,82,4,0,{f:0}),it(ut+.03,0,20,4,62,3,0,{vd:-1}),_t(ut,"grito",a("d10")+.5,"mareo"),ht(ut,ut+.6,"BOOM!",{x:.5,y:.2,k:170,c:"#ff5a5a",r:.05}),it(s("d11")-.1,60,40,-4,70,2,8,{}),it(s("d12")-.1,0,jt+3,2,19,3,0,{}),yt("RU",s("d13")-.1),yt("BD",s("d13")-.1),Ut(s("d13")-.1,"BD"),n.densidad(s("d13")-.1,s("d14")-.1,o("d13",5),o("d13",12)),it(s("d13")-.1,-14,5,400,46,13,0,{vd:-.5}),it(o("d13",7)-.15,14,5,400,46,13,0,{f:.45,vd:-.4}),it(a("d13")-.5,0,6,400,74,12,0,{f:.5}),ht(o("d13",5),s("d14")-.15,"9",{x:.29,y:.17,k:170,mundo:1}),ht(o("d13",12),s("d14")-.15,"1,366",{x:.71,y:.17,k:170,c:"#ffd84a",mundo:1}),Wt(s("d14")-.1,"RU",205,{f:0,z:Gn(60),x:ai(98),el:62,vz:-4}),n.suelto("RU",s("d14")-.1,s("d15")-.1),n.lleno(s("d14")+.3,a("d14")+.6),x.push(["cuenta",s("d14")+.3,a("d14")+.7,0,22.4,"PEOPLE IN RUSSIA AT THAT DENSITY"]),e.RU.add(s("d15")-.1,D=>({p:[0,S(0,0),0],...Y(D,1)})),et(s("d15")-.1,"RU",{f:.8,yy:.42}),kt(s("d15")-.1,"RU",R("RU")),Ut(s("e1")-.15,"RU"),yt("RU",s("e1")-.15);let gt=[["JP",-26],["EG",-40],["BD",-51],["PH",-60],["VN",-70]];for(let[D,nt]of gt)e[D]&&!e[D].poco&&(e[D].add(s("e1")-.15,Et=>({p:[nt,jt,0],...Y(Et,nt),rz:.05*Math.sin(Et*2.2+nt)})),e[D].expr(s("e1")-.15,"listo"));K(s("e1")-.15,76,{y:28,x:-26,vx:4,f:0}),_t(s("e1")-.1,"miedo"),m.push([s("e1"),-.9,.6],[s("e2"),0,.8]);let bt=s("e2")+1.05;e.JP.add(s("e2")-.1,D=>({p:[-20,jt,0],rz:-.42*Math.sin(Math.PI*Kt((D-s("e2"))/.85))})),e.JP.expr(s("e2")-.1,"feliz",s("e3"),"atento",o("e3",7),"miedo",s("e4")-.1,"verguenza"),W("JP",bt-.42,bt,-20,0,0,0,{h:9}),rt(bt,"JP",1.1),pt(bt+.1,o("e3",7),"JP"),X("JP",bt+.7,0,0),et(s("e2")-.1,"JP",{x:-12,f:1.35}),et(s("e3")-.2,"JP",{f:1.1}),ht(o("e3",4),o("e3",7)-.1,"RUSSIA: 45\xD7 BIGGER",{x:.72,y:.2,k:60,c:"#ffd84a"});let lt=o("e3",7),ft=a("e3")+.9;x.push(["serie",lt,s("e5")-.9,"JP",[[2010,128.1],[2026,122.4],[2100,76.8]],lt+.2,ft]),e.JP.add(lt,D=>{let nt=n.serie([[0,128.1],[.25,122.4],[1,76.8]],ue(D,lt+.2,ft));return{p:[0,S(0,0),0],k:Math.sqrt(nt/122.4),sq:.02*Math.sin(D*9)}});let ct=s("e5")-.02;yt("JP",ct-.45),Ut(ct-.45,"JP"),ot("EG",ct-1.5,ct-.46,-46,0,-18,0,"tranqui"),W("EG",ct-.42,ct,-18,0,0,0,{h:9}),rt(ct,"EG",1.1),pt(ct+.1,s("e6")-.1,"EG"),e.EG.expr(ct-1.5,"orgullo"),X("EG",ct+.7,0,0),et(ct-.9,"EG",{x:-3,f:1.2}),et(ct+.05,"EG",{f:1.12}),Wt(s("e6")-.1,"EG",22,{f:0,el:70,x:e.EG.X+.7,z:Gn(27)}),b.push([s("e6")-.05,s("e7")-.1,"EG"]),n.contorno("EG",s("e6"),s("e7")-.1),ht(o("e6",5),a("e6")+.4,"THE NILE",{x:.72,y:.42,k:80,c:"#ffd84a"}),yt("EG",s("e6")-.1),yt("BD",s("e6")-.1),Ut(s("e6")-.1,"EG");let It=s("e7")+.5,xt=e.PH.par.length,zt=D=>It+.35+D*((a("e8")+.3-It)/xt);e.PH.expr(0,"feliz",s("e8"),"verguenza",s("e9"),"orgullo"),e.PH.add(s("e7")-.1,D=>({p:[0,S(0,0),0],rz:0,pz:nt=>{let Et=(D-zt(nt)+.5)/.5;return nt==0&&Et<0?[-26,0,0,1]:Et<=0?[-24-nt*.9,Math.abs(Math.sin(D*7+nt))*1.2-e.PH.g.p[nt][1]*0,0,1]:Et<1?[(-24-nt*.9)*(1-Et),14*Et*(1-Et)*2,0,1]:[0,0,0,1]}}));for(let D=0;D<xt;D++)kt(zt(D),"PH"+D,R("PH")*(D==0?.5:.5/(xt-1))),(D%3==0||D<4)&&E(zt(D),D==0?.6:.2);X("PH",a("e8")+.5,0,0),it(s("e7")-.1,-12,30,0,56,4,0,{vx:2.4}),at(s("e8")-.1,{d:40,y:18}),_t(s("e7"),"susto",s("e8")-.1,"grito",a("e8")+.2,"mareo"),et(s("e9")-.1,"PH",{f:1.15}),pt(s("e9")-.1,s("e10")-.05,"PH");for(let D=0;D<xt;D++)Ut(s("e10")-.1,"PH"+D);yt("PH",s("e10")-.1),e.ID.expr(0,"orgullo",s("e12"),"verguenza");let Ct=a("e10")+.75,Yt=e.ID.par.length;it(s("e10")-.1,0,58,0,78,2,-10,{}),e.ID.add(s("e10")-.1,D=>{let nt=D<Ct-.35?26+Math.sin(D*2):26*(1-nh((D-Ct+.35)/.35));return{p:[0,S(0,0)+nt,0],pz:Et=>{let M=Math.sin(Et*7.3);return[0,(1-Kt((D-Ct+.35-Math.abs(M)*0)/.35))*(2+2*Math.sin(D*3+Et)),0,1]},vol:1,sq:D>Ct?.2*Math.exp(-(D-Ct)*6)*Math.cos((D-Ct)*17):0}}),K(Ct-.6,88,{y:28}),rt(Ct,"ID",2.1),h.push({t:Ct,k:"agua",x:0,y:0,z:10,r:15,n:110,f:1.8},{t:Ct,k:"tuerca",x:0,y:jt-3,z:8,r:12,n:9,f:1}),X("ID",Ct+.8,0,0),pt(Ct+.3,s("e12")-.05,"ID"),et(s("e11")+.5,"ID",{f:.95}),ht(o("e11",1),o("e11",4),"17,000 ISLANDS",{x:.5,y:.13,k:88,c:"#ffd84a"}),at(s("e12")-.1,{d:34,y:16}),_t(Ct,"grito",s("e12")-.1,"mareo",s("f1"),"feliz"),yt("ID",s("f1")-.1),Ut(s("f1")-.1,"ID");let B=n.crowd,Mt=[[s("f2")-.05,1],[o("f6",0)+.2,2],[o("f6",3)+.1,3],[o("f6",5)+.1,6],[a("f6")+.2,10],[s("f7")+.6,20],[s("f8")+.7,50],[s("f9")+3.2,100],[a("f12")+.3,100],[s("f13")+1.1,142]];n.gente(Mt,s("f14")+.55,s("f2")-.45);let G=D=>B.slice(0,D).reduce((nt,Et)=>nt+R(Et),0);for(let D=1;D<Mt.length;D++)Mt[D][1]>Mt[D-1][1]&&l.push({t:Mt[D-1][0],c:"g"+D,k:G(Mt[D][1])-G(Mt[D-1][1]),d:Mt[D][0]-Mt[D-1][0]+.2});for(let D=1;D<Mt.length;D++)Ut(s("f14")+.7,"g"+D);K(s("f1")-.1,60,{y:23,f:.8}),m.push([s("f1"),0,.5]),it(s("f2")-.4,0,jt+1.4,2,7.5,4,0,{}),at(s("f3")-.1,{d:34,y:16}),_t(s("f3")-.1,"duda",s("f6"),"listo",s("f9"),"dientes",s("f12"),"miedo",s("f14")-.1,"grito",s("f14")+1.9,"mareo"),it(s("f4")-.1,0,jt+1.4,2,8,5,0,{}),pt(o("f4",2)-.1,s("f6")-.2,"VA"),it(s("f6")-.1,0,jt+2,0,17,10,0,{vd:1.2}),it(o("f6",6)-.1,0,jt+2.5,0,30,14,0,{f:.6,vd:2.5}),K(s("f8")-.1,54,{y:26,el:14,f:.7,vd:2}),x.push(["gente",s("f6")-.1,s("f14")+.7]),it(s("f9")+2.9,0,25,0,62,12,-16,{f:.5,vaz:4}),e.US.expr(0,"listo",s("f11"),"orgullo",s("g5")-.1,"enfado",a("g5")+.4,"duda",s("g5c")+1.6,"susto"),ot("US",s("f10")-.75,s("f10")-0,96,-4,42,-4,"pisa",{g:.6}),X("US",s("f10"),42,-4),e.US.mira(s("f10"),-.7,-.4),it(s("f10")-.1,40,36,-4,76,3,10,{}),it(s("f11")-.1,16,28,0,104,6,6,{}),ht(o("f11",5),a("f11")+.4,"105 COUNTRIES = 1 USA",{x:.5,y:.12,k:84,c:"#ffd84a"}),it(s("f12")-.1,0,26,0,58,9,0,{vd:-2}),["50?","80?","120?"].forEach((D,nt)=>ht(a("f12")+.15+nt*.45,a("f12")+.6+nt*.45,D,{x:.3+.2*nt,y:.2,k:130,c:"#fff"})),K(s("f13")-.1,72,{y:28,el:12,vd:2.4}),ht(s("f13")+.1,a("f13")+1,"142 COUNTRIES",{x:.5,y:.13,k:130,c:"#ffd84a"}),at(s("f14")-.1,{d:34,y:16}),K(s("f14")+.5,92,{y:32}),L(s("f14")+.55,"boing",1),u.push([s("f14")+.55,1.2]),h.push({t:s("f14")+.6,k:"confeti",x:0,y:jt,z:0,n:120,f:1.2});let dt=a("g2")-.35;yt("US",s("g1")-.1),K(s("g1")-.1,78,{y:27,f:0}),_t(s("g1")-.1,"atento"),e.NG.expr(0,"euforia",o("g4",4),"ilusion");for(let D=0;D<4;D++)W("NG",s("g2")-.35+D*.46,s("g2")+.03+D*.46,-66+D*12,0,-54+D*12,0,{h:6,sq:.1,gira:D==2?1:0});W("NG",dt+.02,dt+.45,-18,0,0,0,{h:9}),rt(dt+.45,"NG",1.3),pt(dt+.6,o("g4",0)-.1,"NG"),X("NG",dt+1.1,0,0),it(s("g2")-.12,-30,29,0,58,4,-8,{vx:8}),et(dt+.3,"NG",{f:1.25}),ht(o("g3",3),a("g3")+.3,"HALF ARE UNDER 19",{x:.72,y:.2,k:64,c:"#ffd84a"});let At=s("g4")+.1,wt=o("g4",5)+.6,Zt=(D,nt,Et,M,O)=>e[D].add(nt,Z=>{let Q=Vt(M,O,ne(ue(Z,nt,Et)));return{p:[0,S(0,0),0],k:Math.sqrt(Q/M),sq:.05*Math.sin(Z*11)*(Z<Et?1:0),rz:.03*Math.sin(Z*3)}});Zt("NG",At,wt,242.4,476.7),x.push(["serie",At,s("g5")-.05,"NG",[[2026,242.4],[2100,476.7]],At,wt]),l.push({t:At,c:"NGx",k:476.7-242.4,d:wt-At}),it(At,0,33,0,66,4,0,{f:1.2,vd:1.2}),e.US.add(s("g5")-.6,D=>({p:[44,jt,-3],...Y(D,2),rz:.03*Math.sin(D*4)})),ht(o("g4",6),a("g4")+.5,"USA: 421",{x:.78,y:.86,k:70}),it(s("g5")-.12,42,37,-3,66,2,8,{}),e.US.mira(s("g5")-.2,-.8,.1);let $t=a("g5b")+.4;W("NG",$t-.75,$t-.15,0,0,-44,-3,{h:14,k:1.4}),X("NG",$t+.3,-44,-3,{k:1.4}),Ut($t-.7,"NG"),Ut($t-.7,"NGx"),ot("CD",s("g5b")-.7,$t-.5,-66,3,-22,2,"tranqui",{}),W("CD",$t-.45,$t,-22,2,0,1,{h:10}),rt($t,"CD",1.2),e.CD.expr(0,"listo",s("g5c")+1,"feliz"),it(s("g5b")-.1,-14,30,0,72,4,-4,{vx:4}),et($t+.02,"CD",{f:1.25});let pe=o("g5c",7),ie=o("g5c",11)+.7;x.push(["serie",pe-.6,s("g6")-.1,"CD",[[2026,116.5],[2100,430.7]],pe,ie]),pt($t+.2,pe-.65,"CD"),X("CD",$t+.7,0,1),Zt("CD",pe,ie,116.5,430.7),l.push({t:pe,c:"CDx",k:314,d:ie-pe}),it(pe,0,36,0,84,3,0,{f:1,vd:1}),yt("NG",s("g6")-.1),yt("CD",s("g6")-.1),Ut(s("g6")-.1,"CD"),Ut(s("g6")-.1,"CDx"),yt("US",s("g6")-.1),e.KR.expr(0,"atento",o("g6",5),"miedo",s("g7")-.1,"verguenza"),X("KR",s("g6")-.1,0,2),kt(s("g6")-.1,"KR",51.6),et(s("g6")-.1,"KR",{min:14,f:1.25});let Ee=o("g6",7),Ae=a("g6")+.6;e.KR.add(Ee,D=>{let nt=Vt(51.6,21.8,ne(ue(D,Ee,Ae)));return{p:[0,S(0,2),2],k:Math.sqrt(nt/51.6),sq:.04*Math.sin(D*15)*(D<Ae?1:0),rz:.02*Math.sin(D*3)}}),l.push({t:Ee,c:"KRx",k:-29.8,d:Ae-Ee}),x.push(["serie",Ee-.8,s("g7")-.05,"KR",[[2026,51.6],[2100,21.8]],Ee,Ae]),it(s("g7")-.1,0,jt+2.6,2,13,3,0,{}),yt("KR",s("g8")-.1),Ut(s("g8")-.1,"KR"),Ut(s("g8")-.1,"KRx"),n.globo({t0:s("g8")-.1,t1:s("g9")-.1,y:[50,50,50],k:21,crece:[s("g8")+.6,o("g8",10)+.2]}),it(s("g8")-.1,0,44,0,92,3,0,{vd:.6}),x.push(["mundo",s("g8")+.1,s("g8b")-.05,s("g8")+.6,o("g8",10)+.2]),n.hamsters(o("g8b",6),s("g9")-.1),it(o("g8b",9)-.1,0,66,0,42,10,0,{f:.6}),ht(o("g8b",9),s("g9")-.2,"+190 G EVERY DAY",{x:.5,y:.9,k:88,c:"#ffd84a"}),at(s("g9")-.1),_t(s("g8"),"susto",s("g9")-.1,"enfado",s("h1"),"dientes"),K(s("h1")-.1,120,{y:33,vd:-3,f:0}),w.push([s("h1")-1,0],[s("h1"),.35]),ht(s("h1")+.2,a("h1")+.9,"THE HEAVYWEIGHTS",{x:.5,y:.14,k:130,c:"#ffd84a"}),[["BR",-46],["PK",-72],["US",48],["CN",86]].forEach(([D,nt],Et)=>{e[D].add(s("h1")-.1,M=>{let O=M-s("h1")-.1-Et*.16;return{p:[nt,jt+(O<.35?50*(1-Kt(O/.35))**2:0),-4],sq:O>.35?.13*Math.exp(-(O-.35)*5)*Math.cos((O-.35)*15):0,rz:.02*Math.sin(M*2+Et)}}),D!="CN"&&E(s("h1")+.55+Et*.16,.8,nt)}),yt("CN",s("h1")-.05);let tn=s("h2")-.02;e.BR.expr(0,"euforia"),ot("BR",tn-1,tn-.5,-46,-2,-34,0,"corre"),W("BR",tn-.45,tn,-34,0,0,0,{h:16,gira:1}),rt(tn,"BR",1.7),pt(tn+.1,s("h3")-.8,"BR"),X("BR",tn+.9,0,0),et(tn+.05,"BR",{f:1.05});let Ie=s("h3")-.02;W("BR",Ie-.8,Ie-.2,0,0,54,-8,{h:18}),X("BR",Ie+.3,54,-8),Ut(Ie-.75,"BR"),ot("PK",Ie-1.5,Ie-.46,-72,-3,-20,0,"corre",{}),W("PK",Ie-.42,Ie,-20,0,0,0,{h:9}),rt(Ie,"PK",1.9),e.PK.expr(0,"orgullo"),pt(Ie+.1,s("h4")-.6,"PK"),X("PK",Ie+.8,0,0),it(Ie-.82,2,30,0,90,4,0,{}),et(Ie+.3,"PK",{f:1.15}),_t(tn,"grito",tn+.8,"dientes",Ie,"grito",Ie+.8,"mareo");let _e=s("h4")-.02;yt("PK",_e-.5),Ut(_e-.5,"PK"),yt("BR",_e-.7),e.US.add(_e-1.5,D=>{let nt=ue(D,_e-1.5,_e-.5);return{p:[Vt(60,24,nt),jt,-2],rz:.12,pie:[[Math.sin(D*14)*.5,0],[-Math.sin(D*14)*.5,0]]}}),W("US",_e-.45,_e,24,-2,0,0,{h:16}),rt(_e,"US",2.3),e.US.expr(_e-1.5,"orgullo",_e,"euforia",s("h5")-.1,"duda",s("h6"),"atento",s("h7")-.1,"miedo",s("h8"),"panico"),h.push({t:_e,k:"agua",x:0,y:0,z:10,r:15,n:120,f:2},{t:_e,k:"confeti",x:0,y:jt+20,z:4,n:110,f:1.2}),pt(_e+.15,s("h6")+.2,"US"),X("US",_e+.9,0,0),it(_e-1,10,32,0,100,4,6,{}),et(_e+.05,"US",{f:1.02}),at(s("h5")-.1),_t(_e,"grito",s("h5")-.1,"listo",s("h7"),"susto",s("h9")-.1,"panico"),et(s("h6")-.1,"US",{f:1.25}),ht(o("h6",0),o("h6",4)+.3,"3RD PLACE",{x:.5,y:.13,k:110,c:"#ffd84a"}),ht(o("h6",14)-.3,a("h7"),"1,064 KG GAP",{x:.72,y:.2,k:84,c:"#ff5a5a"}),et(s("h7")-.1,"US",{f:.95}),w.push([s("h6"),.35],[s("h8")-.2,1.35]),e.US.mira(s("h7")+.4,-.9,.5),e.CN.k=e.CN.k,e.CN.expr(0,"listo",s("h13")-.1,"atento",s("h16")-.1,"verguenza"),ot("CN",a("h7")+.1,s("h8")+.1,-120,-4,-78,-3,"pisa",{g:1.8}),X("CN",s("h8")+.1,-78,-3),it(s("h8")-.55,-74,38,-3,74,-3,-14,{}),at(s("h9")-.1,{d:33}),W("US",s("h9")+.15,s("h9")+.9,0,0,66,-6,{h:20,gira:-1}),X("US",s("h9")+1.4,66,-6),Ut(s("h9")+.2,"US"),e.US.mira(s("h9")+1,-.8,.2);let en=s("h10")-.15;ot("CN",a("h9")+.05,en-.35,-78,-3,-26,0,"pisa",{g:1.7}),K(a("h9")-.05,150,{y:36,x:-14,vx:5}),e.CN.add(en-.34,D=>{let nt=ue(D,en-.34,en+4.6),Et=Vt(-26,0,ne(nt*1.6));return{p:[Et,Vt(jt,S(Et,0),ne(nt*2)),0],sq:.03*Math.sin(D*4)*(1-nt),pie:[[0,.5*Math.max(0,Math.sin(nt*9.4))],[0,.5*Math.max(0,-Math.sin(nt*9.4))]]}});let Pe=[o("h10",1),o("h10",2),o("h10",3),o("h10",4)];l.push({t:en,c:"CN",k:400,d:Pe[0]-en+.1},{t:Pe[0]+.1,c:"CN2",k:400,d:Pe[1]-Pe[0]},{t:Pe[1]+.1,c:"CN3",k:400,d:Pe[2]-Pe[1]},{t:Pe[2]+.2,c:"CN4",k:212.9,d:Pe[3]-Pe[2]});for(let D of Pe)E(D+.1,1.3),h.push({t:D+.1,k:"tuerca",x:0,y:jt-4,z:8,r:12,n:6,f:1},{t:D+.1,k:"vapor",x:14,y:12,z:6,d:1.6,n:26,f:1.1},{t:D+.1,k:"vapor",x:-14,y:12,z:6,dx:-1,d:1.6,n:26,f:1.1}),L(D+.1,"crujido",.7);pt(en+.1,s("h13")-.05,"CN",{vivo:1}),j(Pe[0]-.6,{d:25,vd:-.2}),it(Pe[1]-.1,0,24,0,66,4,14,{vaz:-3}),it(Pe[2]-.1,0,30,0,92,3,-8,{vaz:3}),it(a("h10")+.05,0,34,0,112,4,0,{}),x.push(["sir",Pe[2],a("h12")+.3]),_t(en,"grito",a("h10")+.6,"dientes",s("h11")-.1,"mareo",s("h12")+1.8,"verguenza"),X("CN",en+4.7,0,0),at(s("h11")-.1,{d:32,y:14}),it(s("h12")-.1,0,31,0,100,4,0,{}),ht(o("h12",0),a("h12")+.3,"64 KG FROM THE LIMIT",{x:.5,y:.12,k:80,c:"#ff5a5a"}),et(s("h13")-.1,"CN",{f:.95,yy:.45}),w.push([s("h14")-.2,1.35],[s("h14")-.1,.4]);let Ws=o("h14",15)-.1,Ci=o("h14",26)+.2;yt("CN",s("h14")-.1),n.balancin(s("h14")-.1,s("h17")-.1,Ws,Ci,o("h15",7)-.2,o("h15",11)+.2),it(s("h14")-.1,0,18,400,96,6,0,{vd:-1.2}),it(o("h14",3)-.12,-19,25,400,58,4,-10,{vd:-1.5,vaz:1.5}),it(o("h14",10)-.12,20,24,400,50,4,10,{vd:-1.5,vaz:-1.5}),it(o("h14",15)-.12,0,18,400,96,6,0,{vd:-1}),it(o("h14",22)-.12,0,19,400,82,3,-9,{vd:-1.5,vaz:4}),it(o("h15",0)-.05,-16,20,400,66,5,-6,{f:.6});for(let D of["CN","CN2","CN3","CN4"])Ut(s("h14")-.1,D);yt("US",s("h14")-.1),at(s("h17")-.1),_t(s("h17")-.1,"ilusion",a("h17")+.3,"duda",s("i1")+.6,"susto",s("i2")-.1,"grito",s("i3"),"miedo"),w.push([s("h17")-.2,.4],[s("h17"),.2],[s("i1")-.4,.2],[s("i1")+1.2,1.75]),m.push([s("h17"),0,.1],[a("h17")+.35,-.9,.8]),it(s("i1")-.15,-70,30,0,96,-3,-12,{f:0}),e.IN.expr(0,"listo",s("i3")-.1,"feliz",s("i4"),"atento",s("i9")-.1,"feliz",n.tB-0,"grito").mira(s("i1"),.6,-.3,s("i4"),.1,-.8),e.IN.add(s("i1")-.15,D=>{let nt=ne(ue(D,s("i1")-.15,s("i1")+1.6));return{p:[Vt(-108,-72,nt),jt,0],...Y(D,3),pie:[[0,.5*Math.max(0,Math.sin(D*9))*(nt<1?1:0)],[0,.5*Math.max(0,-Math.sin(D*9))*(nt<1?1:0)]]}}),ht(o("i1",0),a("i1")+.4,"INDIA",{x:.5,y:.14,k:150,c:"#ffb03a"});for(let D=0;D<4;D++)E(s("i1")+.1+D*.4,.8,-90);at(s("i2")-.1,{d:31}),et(s("i3")-.1,"IN",{x:-72,f:1.05});let be=[o("i4",0)+.8,o("i4",2)+.3,o("i4",3)+.3,o("i4",4)+.5],_n=s("i4")-.75;ot("IN",a("i3")+.1,_n,-72,0,-24,0,"tranqui",{}),K(a("i3")+.02,126,{y:32,x:-14}),e.IN.add(_n,D=>{let nt=ue(D,_n,be[3]),Et=Vt(-24,0,ne(nt*1.3));return{p:[Et,Vt(jt,S(Et,0),ne(nt*2.4)),0],rz:.03*Math.sin(D*1.7),pie:[[0,.7*Math.max(0,Math.sin(nt*7))],[0,.7*Math.max(0,-Math.sin(nt*7))]]}}),l.push({t:_n,c:"IN",k:1e3,d:be[0]-_n},{t:be[0],c:"IN2",k:300,d:be[1]-be[0]},{t:be[1],c:"IN3",k:100,d:be[2]-be[1]},{t:be[2],c:"IN4",k:70,d:be[3]-be[2]},{t:s("i5")+.2,c:"IN5",k:6.626,d:a("i5")-s("i5")}),X("IN",be[3]+.1,0,0,{f2:D=>({sq:.01*Math.sin(D*2),dy:0})});for(let D of be)E(D-.05,1.1),h.push({t:D,k:"tuerca",x:0,y:jt-4,z:8,r:12,n:8,f:1.1},{t:D,k:"chispa",x:0,y:jt-4,z:8,r:12,n:26,f:.8},{t:D,k:"vapor",x:14,y:12,z:6,d:2.4,n:34,f:1.3},{t:D,k:"vapor",x:-14,y:12,z:6,dx:-1,d:2.4,n:34,f:1.3}),L(D,"crujido",1);x.push(["sir",be[1],s("i6")-.1]),pt(_n+.1,a("j3")+.78,"IN",{vivo:1}),j(be[0]-1,{d:25,vd:-.3}),it(be[0]+.35,0,24,0,60,2,16,{vaz:-4}),it(be[1]+.15,8,17,8,30,4,24,{vaz:-3}),it(be[2]+.1,0,30,0,96,3,-6,{vaz:2}),it(s("i5")-.1,0,12,6,54,2,0,{vd:-3}),j(o("i5",1)+.6,{d:19,vd:-.25}),_t(s("i4"),"dientes",be[1],"grito",s("i5"),"mareo",s("i6")-.1,"miedo",s("i8")+1.6,"ilusion",s("j1")+.3,"susto",s("j2")-.1,"grito",a("j2")+.5,"panico"),at(s("i6")-.1,{d:29,vd:-.35}),e.US.add(s("i7")-.2,D=>({p:[50,jt,-3],...Y(D,2)})),e.US.expr(s("i7")-.3,"susto",s("i8"),"ilusion",s("j3"),"miedo",n.tB,"panico").mira(s("i7"),-.8,.1),it(s("i7")-.1,47,37,-3,58,2,8,{}),it(s("i8")-.1,0,31,0,104,4,0,{vd:-1.5}),ht(o("i8",2),o("i8",5)+.3,"374 G LEFT",{x:.5,y:.12,k:90,c:"#ff5a5a"}),h.push({t:o("i8",7),k:"confeti",x:0,y:jt+24,z:4,n:200,f:1.4}),w.push([s("i8"),1.75],[s("i8")+2,.4]),et(s("i9")-.1,"IN",{f:.95,yy:.45});let Ze=a("j3")+.55;e.IS.expr(0,"euforia",s("j2")-.1,"susto",s("j3")-.1,"feliz",Ze+1.2,"atento",n.tB,"grito",s("j4")-.3,"verguenza").mira(s("j1"),-.3,.3,s("j4"),0,0),ot("IS",s("j1")-.6,s("j1")+.3,46,8,27,8,"corre"),X("IS",s("j1")+.3,27,8),it(s("j1")-.1,24,jt+3.4,8,17,3,4,{}),at(s("j2")-.1,{d:26,vd:-2}),u.push([s("j2"),.5]),it(s("j3")-.1,24,jt+3.2,8,15,3,0,{}),W("IS",Ze-.5,Ze,27,8,9.5,8,{h:7,sq:.15}),E(Ze,.1,9.5,8),X("IS",Ze+.6,9.5,8),l.push({t:Ze,c:"IS",k:.4024,d:1.1}),pt(Ze+.25,n.tB,"IS"),it(Ze-.45,14,28,6,36,6,8,{vd:-.4}),j(Ze+.35,{d:15,vd:-.5}),L(Ze+1.15,"tic",1),at(Ze+1.45,{d:24,vd:-.2}),n.rompe();let Je=n.tB;it(Je-.04,0,30,0,96,3,0,{vd:7}),it(Je+1.15,0,26,0,128,9,14,{vaz:-7}),it(Je+2.75,0,20,0,110,6,-6,{vaz:3}),ht(Je,Je+.9,"CRAAACK!",{x:.5,y:.22,k:210,c:"#ff5a5a",r:-.05}),L(Je,"rotura",1.2),L(Je+.05,"boom",1.2),L(Je+1.9,"splash",1),u.push([Je,3.2]),it(s("j4")-.45,8,5,10,20,7,0,{}),w.push([Je-.2,.4],[Je+2,0]),it(s("k1")-.1,4,8,8,74,9,-8,{vaz:3}),ht(o("k1",0),o("k1",2)-.05,"NOT CHINA",{x:.5,y:.14,k:100}),ht(o("k1",2),o("k1",4)-.05,"NOT INDIA",{x:.5,y:.14,k:100}),ht(o("k1",4),a("k1")+.4,"ICELAND: 402 GRAMS",{x:.5,y:.14,k:120,c:"#ffd84a"}),it(s("k2")-.1,-8,10,4,64,6,6,{}),x.push(["dias",o("k2",2),a("k2")+.3]),it(s("k3")-.1,-15,3.4,13,24,5,0,{}),it(s("k4")-.1,14,0,-20,215,60,0,{f:.7,vd:-5}),n.ola(s("k4")+.1,i.total+2),ht(s("k4")+.35,i.total+1,"HOW MUCH DOES YOUR COUNTRY WEIGH?",{x:.5,y:.5,k:92,c:"#ffd84a",fin:1});for(let D in e)e[D].seg.sort((nt,Et)=>nt.t-Et.t);c.forEach((D,nt)=>D.i=nt),c.sort((D,nt)=>D.t-nt.t||D.i-nt.i);{let D=i.L.flatMap(Et=>[Et.a,...Et.w]),nt=[];for(let Et=0;Et<c.length;Et++){let M=c[Et],O=Et+1<c.length?c[Et+1].t:i.total,Z=O-M.t;if(Z<=4.35||M.t<1||M.t>i.total-8)continue;let Q=Math.ceil(Z/3.7);for(let k=1;k<Q;k++){let St=M.t+Z*k/Q,Rt=D.filter(Ft=>Math.abs(Ft-St)<.55&&Ft-M.t>(M.f||0)+.9&&O-Ft>1.2).sort((Ft,Qt)=>Math.abs(Ft-St)-Math.abs(Qt-St))[0];if(Rt&&(St=Rt-.08),St-M.t<(M.f||0)+.8)continue;let Lt=St-M.t,Bt=k%2?.76:1.03,Ht=k%2?1:-1,Xt=M.el>40;nt.push({...M,t:St,f:0,x:M.x+(M.vx||0)*Lt,y:M.y+(M.vy||0)*Lt,z:M.z+(M.vz||0)*Lt,d:(M.d+(M.vd||0)*Lt)*Bt,el:M.el+(Xt?-6*Ht:2.5*(k%2)),az:M.az+(M.vaz||0)*Lt+(Xt?5:9)*Ht*(Et%2?1:-1),vaz:(M.vaz||0)-(Et%2?1:-1)*Ht*1.3,vd:(M.vd||0)-M.d*.008})}}for(let Et of nt)c.push(Et);c.sort((Et,M)=>Et.t-M.t)}return u.sort((D,nt)=>D[0]-nt[0]),m.sort((D,nt)=>D[0]-nt[0]),w.sort((D,nt)=>D[0]-nt[0]),T}var G0="CA AU NP GL MN KZ NL RU BD JP EG PH ID VA US NG CD KR BR PK CN IN IS".split(" ");async function uh(i,t,e){let{geo:n,tl:r,im:s,fl:a}=e,o=new Dr({antialias:!0,preserveDrawingBuffer:!0});o.setSize(i,t,!1),o.shadowMap.enabled=!0,o.shadowMap.type=ac,o.toneMapping=cc,o.toneMappingExposure=1.02;let c=new rs,l=new We(34,i/t,.5,2500);c.fog=new Nr("#bfe3ff",200,700);let u=(A,J=8)=>{let q=new ke(A);return q.colorSpace=Me,q.anisotropy=J,q.needsUpdate=!0,q},h={m0:u(s.m0),m1:u(s.m1),noche:u(s.noche),globo:u(s.globo)};h.noche.colorSpace=wn;let d=rh(c,o,h),p=ah(c),g=oh(c),v={};for(let A in a)v[A]=u(a[A],4);let m={BD:4.4,NP:4.4,NL:4.2,IS:4.2,VA:1.5,KR:4.6,NG:11,PH:11,JP:7},f={};for(let A of G0){let J=Math.sqrt(n[A].a);f[A]=new Vs(A,n[A],v[A],c,{piezas:A=="PH"||A=="ID",k:m[A]?Math.max(1,m[A]/J):1,cara:{JP:1.6,PH:1.7,ID:1.25,PK:1.2,NP:1.15,VA:1}[A],pata:A=="ID"?0:void 0})}let w={};for(let A in n)w[A]=new Vs(A,n[A],v[A],c,{poco:1});let b=Object.keys(n).filter(A=>!["GL","XK","TW","EH"].includes(A)).sort((A,J)=>n[A].w-n[J].w),x=["euforia","ilusion","atento","dientes","susto"].map((A,J)=>{let q=document.createElement("canvas");q.width=q.height=256;let y=q.getContext("2d");y.scale(.25,.25);let _=new cn(q);return _.colorSpace=Me,{e:A,x:y,t:_,i:J}});Object.values(w).forEach((A,J)=>{A.fm.map=x[J%4].t,A.fm.needsUpdate=!0,A.ci=J%4,A.fs=Math.max(A.g.f[2]*2.6,A.S*.75)});let N=0,R={crowd:b,capas:[],tB:0},T=r.ENV,L=A=>Math.round(A*60);R.habla=(A,J)=>{let q=A.toLowerCase(),y=T[q];if(!y)return 0;let _=L(J);return((y[_]||0)*2+(y[_-1]||0)+(y[_+1]||0))/4},R.suelo=(A,J)=>Math.hypot(A,J)<ln+1.5?p.yp(A,J):jt,R.serie=(A,J)=>{for(let q=1;q<A.length;q++)if(J<=A[q][0])return Vt(A[q-1][1],A[q][1],ue(J,A[q-1][0],A[q][0]));return A[A.length-1][1]};let E=(A,J,q,y=null)=>{R.capas.push({t0:A,t1:J,f:q,o:y}),y&&(y.visible=!1,c.add(y))};R.ola=(A,J)=>{for(let q in w){let y=w[q];q=="GL";let _=Math.hypot(y.X,y.Z)/150;y.add(A+_,P=>{if(P>J)return{v:0};let z=P-A-_,F=pn(z/.5);return{p:[y.X,.1+7*Math.sin(Math.PI*Kt(z/.6))+.5*Math.sin(P*3+y.X*.1),y.Z],f:1,m:1,k:Math.max(.02,F)/y.k,cara:1}})}};let S=(A,J,q=.16)=>{let y=new ii(new He(q,8,6),new se({color:"#fff",roughness:.5,emissive:"#ffffff",emissiveIntensity:.12}),A);y.frustumCulled=!1;let _=mn(9);for(let P=0;P<A;P++)y.setColorAt(P,new Jt(J[Math.floor(_()*J.length)]));return y},C=new me,tt=new $e,U=()=>{let A=new le,J=new se({color:"#ffc53a",metalness:.7,roughness:.25}),q=new qt(new Te(1.7,2,2.6,32),J);q.position.y=1.3;let y=new qt(new Te(.6,.8,.7,20),J);y.position.y=2.9;let _=new qt(new He(.85,20,14),J);_.position.y=3.6;let P=document.createElement("canvas");P.width=512,P.height=256;let z=P.getContext("2d");z.font="190px Li",z.textAlign="center",z.textBaseline="middle",z.fillStyle="#3a2200",z.fillText("1 KG",256,138);let F=u(P),H=new qt(new Te(1.86,1.9,1.3,32,1,!0,-.62,1.24),new qe({map:F,transparent:!0}));return H.position.y=1.35,A.add(q,y,_,H),A.traverse(st=>{st.isMesh&&(st.castShadow=!0)}),H.castShadow=!1,A};R.lluvia=(A,J)=>{let y=S(2600,["#ffd84a","#ff7d5a","#6fd0ff","#8be08b","#fff","#d59bff"]),_=mn(4),P=[...Array(2600)].map(()=>[_()*6.283,Math.sqrt(_()),_(),_()]),z=U(),F=new le;F.add(y,z),E(A-.2,Y(J)+2.2,H=>{let st=J+.15,ut=ne(ue(H,J-.35,st));for(let lt=0;lt<2600;lt++){let[ft,ct,It,xt]=P[lt],zt=A+xt*(J-A-.9),Ct=H-zt,Yt=R.suelo(0,0),B=Math.max(.16+It*1.3*(1-ct)*2,34-30*Ct*Ct-6*Ct),Mt=Math.cos(ft)*ct*6.2,G=Math.sin(ft)*ct*6.2,dt=Ct>0&&H<st;C.compose(fe(Vt(Mt,Mt*.24,ut),Yt+Vt(B,1.4+It*2-1,ut),Vt(G,G*.24,ut)),tt,fe(1,1,1).multiplyScalar(dt?1:1e-4)),y.setMatrixAt(lt,C)}y.instanceMatrix.needsUpdate=!0;let gt=H-st;z.visible=gt>-.05,z.position.set(0,R.suelo(0,0)+(gt<.2?3*(1-Kt(gt/.2))*Kt(gt*9):0),0);let bt=1+.3*Math.exp(-Math.max(0,gt)*7)*Math.cos(gt*18);z.scale.set(1/bt**.5,bt,1/bt**.5).multiplyScalar(1.35*Math.max(.01,pn(Kt(gt/.25))))},F)};let Y=A=>A;R.uno=(A,J)=>{let q=new qt(new He(.16,20,14),new se({color:"#ffd84a",emissive:"#ff9a10",emissiveIntensity:.6})),y=new le;y.add(q);let _=new qt(new wi(1.35,.14,12,40),new se({color:"#22203a"})),P=new qt(new Te(.13,.16,1.5,12),new se({color:"#e8323c"})),z=new qt(new as(1.3,40),new qe({color:"#cfeeff",transparent:!0,opacity:.22})),F=new qt(new He(.62,24,18),q.material);P.position.set(1.42,-1.42,0),P.rotation.z=.78,y.add(_,P,z,F);let H=document.createElement("canvas");H.width=H.height=512;let st=H.getContext("2d");st.scale(.5,.5);let ut=u(H),gt=new qt(new Fe(1.5,1.5),new qe({map:ut,transparent:!0,depthWrite:!1}));y.add(gt),E(A,J,bt=>{let lt=R.suelo(0,0),ft=bt-A;q.position.set(0,lt+.16+Math.abs(Math.sin(ft*5))*.5,0);let ct=pn(Kt((ft-.35)/.4)),It=0,xt=lt+2.9;for(let zt of[_,P,z,F,gt])zt.scale.setScalar(Math.max(.01,ct)*1.25);_.position.set(It,xt,1.4),z.position.set(It,xt,1.4),P.position.set(It+1.95,xt-1.95,1.4),F.position.set(It,xt-.1+Math.abs(Math.sin(ft*5))*.35,1),gt.position.set(It,xt-.02+Math.abs(Math.sin(ft*5))*.35,1.72),oi(st,"susto",{t:bt,u:ft,h:0,mx:.3*Math.sin(bt*3),my:0,sd:1,hal:0}),ut.needsUpdate=!0},y)};let X=new qt(new He(1,64,40),new se({map:h.globo,roughness:.55}));X.castShadow=!0;let $=document.createElement("canvas");$.width=$.height=1024;let ot=$.getContext("2d"),W=u($),mt=new qt(new Fe(1.7,1.7),new qe({map:W,transparent:!0,depthWrite:!1}));mt.position.z=1.04,mt.renderOrder=3,R.globo=A=>{let J=new le,q=X.clone(),y=mt.clone();J.add(q,y),E(A.t0,A.t1,_=>{let P=ue(_,A.t0,A.t1),z=A.crece?A.y[0]:P<.5?Vt(A.y[0],A.y[1],ri(P*2)):Vt(A.y[1],A.y[2],ne(P*2-1)),F=A.k*(A.crece?Vt(.55,1,ne(ue(_,...A.crece))):1);J.position.set(0,z+Math.sin(_*1.6)*.8,0),J.scale.setScalar(F*(1+.012*Math.sin(_*3))),q.rotation.y=_*.35,q.rotation.z=.15,oi(ot,A.crece?_>A.crece[1]?"orgullo":"ilusion":"feliz",{t:_,u:_-A.t0,h:0,mx:.4*Math.sin(_),my:-.5,sd:3,hal:1}),W.needsUpdate=!0},J)};let Tt=(A,J,q=.28)=>{let y=[],_=f[A]||w[A],P=n[A];gs(P,P.p,.1,0).attributes;let F=new le;return P.p.slice(0,8).forEach(H=>{let st=[];for(let ct=0;ct<H.length;ct+=2)st.push([H[ct],H[ct+1]]);let ut=gs(P,[H],.1,0),gt=ut.attributes.position,bt=ut.morphAttributes.position[0],lt=new Map;for(let ct=0;ct<gt.count;ct++)lt.set(gt.getX(ct).toFixed(3)+"_"+gt.getY(ct).toFixed(3),[gt.getX(ct)+bt.getX(ct),gt.getY(ct)+bt.getY(ct)]);let ft=st.map(ct=>lt.get(ct[0].toFixed(3)+"_"+ct[1].toFixed(3))).filter(Boolean).map(ct=>fe(ct[0],.35,-ct[1])).filter((ct,It,xt)=>!It||ct.distanceTo(xt[It-1])>.012);if(ft.length>1&&ft[0].distanceTo(ft[ft.length-1])<.012&&ft.pop(),ft.length>4){let ct=new Si(ft,!0,"catmullrom",.1);F.add(new qt(new os(ct,Math.max(400,Math.min(1200,ft.length*2)),q,5,!0),new qe({color:J,fog:!1})))}}),F.position.set(_.X,0,_.Z),F};R.contorno=(A,J,q)=>{let y=Tt(A,"#ffd84a",A=="EG"?.11:.32);E(J,q,_=>{y.children.forEach(P=>P.geometry.setDrawRange(0,Math.floor(P.geometry.index.count/3*ne(ue(_,J,J+1.1)))*3))},y)},R.suelto=(A,J,q)=>{let y=f[A];y.add(J,_=>_>q?{v:0}:{p:[y.X,.12,y.Z],f:1,m:1,k:1/y.k,cara:0})},R.ciudad=(A,J)=>{let q=new le,y=mn(3),_=["#ffd9a0","#ff9d7a","#9fd4ff","#fff"].map(P=>new se({color:P}));for(let P=0;P<16;P++){let z=1+y()*2.6,F=new qt(new Ve(.7,z,.7,2,.1),_[P%4]);F.position.set((y()-.5)*4.4,z/2,(y()-.5)*2),F.castShadow=!0,F.userData.d=y()*.5,q.add(F)}E(A,J,P=>{q.position.set(9,R.suelo(9,6)+.1,6),q.children.forEach(z=>{let F=Math.max(.01,pn((P-A-z.userData.d)/.35));z.scale.set(F,F,F)})},q)};let yt=(()=>{let A=null;return(J,q)=>{if(!A){let _=gs(n.RU,[n.RU.p[0]],.1,0),P=_.attributes.position,z=_.morphAttributes.position[0],F=new Map;for(let st=0;st<P.count;st++)F.set(P.getX(st).toFixed(3)+"_"+P.getY(st).toFixed(3),[P.getX(st)+z.getX(st),P.getY(st)+z.getY(st)]);A=[];let H=n.RU.p[0];for(let st=0;st<H.length;st+=2){let ut=F.get(H[st].toFixed(3)+"_"+H[st+1].toFixed(3));ut&&A.push(ut)}}let y=!1;for(let _=0,P=A.length-1;_<A.length;P=_++){let[z,F]=A[_],[H,st]=A[P];F>q!=st>q&&J<(H-z)*(q-F)/(st-F)+z&&(y=!y)}return y}})();R.relleno=(A,J,q)=>{let y=n.BD,_=[],P=3.31;for(let gt=0;gt<12&&_.length<115;gt++){_.length=0;for(let bt=42;bt<76;){let lt=Math.cos(bt*Math.PI/180),ft=P/lt,ct=Vn(bt)-Vn(n.RU.la);for(let It=-85+_.length%2*ft/2;It<100;It+=ft)yt(It,ct)&&_.push([It,ct,1/lt]);bt+=P*.98}P*=.965}let z=mn(8),F=_.map(gt=>[z(),gt]).sort((gt,bt)=>gt[0]-bt[0]).map(gt=>gt[1]).slice(0,115),H=gs(y,[y.p[0]],.25,.05);H.morphAttributes={};let st=new ii(H,[f.BD.mF,f.BD.mL],F.length);st.frustumCulled=!1,st.castShadow=!0;let ut=new $e().setFromEuler(new je(-Math.PI/2,0,0));E(A-.1,q,gt=>{F.forEach((bt,lt)=>{let ft=gt-A-(J-A)*lt/F.length,ct=ft<0?1e-4:pn(ft/.3)*.92;C.compose(fe(f.RU.X+bt[0],1.1+4*Math.max(0,1-ft/.25),f.RU.Z-bt[1]),ut,fe(ct*bt[2],ct*bt[2],ct)),st.setMatrixAt(lt,C)}),st.instanceMatrix.needsUpdate=!0},st),R.nBD=F.length},R.lleno=(A,J)=>{let q=mn(12),y=[];for(;y.length<5200;){let P=-82+q()*180,z=Vn(41+q()*36)-Vn(n.RU.la);yt(P,z)&&q()<Math.cos(60*Math.PI/180)*2&&y.push([P,z,q()])}let _=S(y.length,["#ffd84a","#ffb52e","#ff8a3a","#fff3c0"],.62);E(A,J+3,P=>{let z=ue(P,A,J-.4);y.forEach((F,H)=>{let st=Kt((z*1.05-H/y.length)*30);C.compose(fe(f.RU.X+F[0],1.4+.5*Math.abs(Math.sin(P*5+F[2]*9)),f.RU.Z-F[1]),tt,fe(1,1,1).multiplyScalar(Math.max(1e-4,st))),_.setMatrixAt(H,C)}),_.instanceMatrix.needsUpdate=!0},_),R.finLleno=J},R.densidad=(A,J,q,y)=>{let _=new le,P=new se({color:"#7ccf5a",roughness:.9}),z=new se({color:"#8a5a34",roughness:.9});for(let xt of[-1,1]){let zt=new qt(new Ve(24,1,24,3,.4),P),Ct=new qt(new Ve(24,4,24,3,.6),z);zt.position.set(xt*14,3,400),Ct.position.set(xt*14,.7,400),zt.receiveShadow=Ct.castShadow=zt.castShadow=!0,_.add(zt,Ct)}let F=mn(2);for(let xt=0;xt<26;xt++){let zt=-25+F()*22,Ct=389+F()*22,Yt=new qt(new Fs(.9,2.6,8),new se({color:"#2f8f4e"}));Yt.position.set(zt,4.8,Ct),Yt.castShadow=!0,_.add(Yt)}let H=(xt,zt,Ct)=>{let Yt=new ii(new He(Ct,10,8),new se({map:v[zt],roughness:.5}),xt);return Yt.frustumCulled=!1,Yt.castShadow=!0,_.add(Yt),Yt},st=9,ut=1366,gt=H(st,"RU",.42),bt=H(ut,"BD",.31),lt=[...Array(st)].map((xt,zt)=>[-14+(zt%3-1)*7.4+(F()-.5)*3,400+(Math.floor(zt/3)-1)*7.4+(F()-.5)*3]),ft=Math.ceil(Math.sqrt(ut)),ct=[...Array(ut)].map((xt,zt)=>[14+(zt%ft/(ft-1)-.5)*22.6,400+(Math.floor(zt/ft)/(ft-1)-.5)*22.6,F()]),It=new $e().setFromEuler(new je(0,-1.57,0));E(A,J,xt=>{lt.forEach((Ct,Yt)=>{let B=Math.max(1e-4,pn((xt-q+.5-Yt*.05)/.3));C.compose(fe(Ct[0]+Math.sin(xt*1.3+Yt*2)*1.1,3.92+Math.abs(Math.sin(xt*6+Yt))*.35,Ct[1]+Math.cos(xt+Yt)*.9),It,fe(B,B,B)),gt.setMatrixAt(Yt,C)}),gt.instanceMatrix.needsUpdate=!0;let zt=ue(xt,y-1,y+.9);ct.forEach((Ct,Yt)=>{let B=Math.max(1e-4,Kt((zt*1.03-Ct[2])*18));C.compose(fe(Ct[0],3.81+Math.abs(Math.sin(xt*7+Ct[2]*30))*.25,Ct[1]),It,fe(B,B,B)),bt.setMatrixAt(Yt,C)}),bt.instanceMatrix.needsUpdate=!0},_)},R.gente=(A,J,q)=>{let _=mn(21),P=[];for(let F=0;F<142;F++){let H=1;for(;A[H]&&A[H][1]<=F;)H++;let st=A[H-1]||A[0],ut=A[H]||A[A.length-1];P[F]=F==0?q+.4:Vt(st[0],ut[0],(F+1-st[1])/Math.max(1,ut[1]-st[1]))-.02}R.tt=P;let z=F=>{let H=0;for(;H<142&&P[H]<=F;)H++;return H};R.cuenta=z;for(let F=0;F<142;F++){let H=b[F],st=H=="VA"?f.VA:w[H],ut=F==0?1:Vt(1.7,3.3,Math.pow(F/142,.7))*(.9+.2*_()),gt=F==0?1:ut/st.S*Math.min(1,1.15*st.S/Math.max(st.g.b[2]-st.g.b[0],(st.g.b[3]-st.g.b[1])*.85)),bt=ln*.9*Math.sqrt((F+.35)/142),lt=F*2.39996,ft=F==0?0:Math.cos(lt)*bt,ct=F==0?1.5:Math.sin(lt)*bt,It=_()<.5?-1:1,xt=(_()-.5)*70,zt=(_()-.2)*50,Ct=26+_()*26,Yt=(_()-.5)*16,B=_()*6;F==0&&st.expr(0,"feliz",J-3,"dientes"),st.add(P[F]-.42,Mt=>{let G=(Mt-P[F]+.42)/.42,dt=6.5*(1-bt/ln)*ne((z(Mt)-18)/90),At=R.suelo(ft,ct)+dt;if(Mt>=J){let $t=Mt-J;return $t>2.4?{v:0}:{p:[ft+xt*$t,At+Ct*$t-22*$t*$t,ct+zt*$t],k:F?gt/st.k*st.k/st.k:1,rz:Yt*$t}}if(G<1){let $t=ft+It*(20+_.length);return{p:[Vt($t,ft,G),At+9*4*G*(1-G)+(1-G)*3,Vt(ct,ct,G)],k:F?gt/st.k:1,rz:It*(1-G)*2}}let wt=Mt-P[F],Zt=Math.max(0,Math.sin(Mt*(3+B*.35)+B));return{p:[ft,At+Zt*.35*(ut/3),ct],k:F?gt/st.k:1,sq:.2*Math.exp(-wt*7)*Math.cos(wt*18)+.03*Math.sin(Mt*5+B),rz:.1*Math.sin(Mt*2.4+B)}})}};let kt=()=>{let A=new le,J=new se({color:"#f0a95a",roughness:.8}),q=new se({color:"#fff3e2",roughness:.8}),y=new se({color:"#1c1626",roughness:.25}),_=new se({color:"#ff9aa8",roughness:.6}),P=new He(1,20,14),z=(F,H,st,ut,gt,bt,lt)=>{let ft=new qt(P,F);ft.position.set(H,st,ut),ft.scale.set(gt,bt,lt),ft.castShadow=!0,A.add(ft)};z(J,0,1,0,1.05,1.05,.95),z(q,0,.75,.35,.8,.75,.68);for(let F of[-1,1])z(J,F*.62,1.95,-.1,.3,.32,.16),z(_,F*.62,1.95,.02,.19,.21,.1),z(q,F*.42,1.02,.72,.32,.27,.26),z(y,F*.36,1.38,.8,.13,.16,.1),z(_,F*.35,.62,.95,.14,.12,.12),z(_,F*.42,.08,.7,.22,.12,.3);return z(_,0,1.2,1,.1,.08,.08),A};R.hamsters=(A,J)=>{let q=new le,y=9,_=[...Array(y)].map(()=>{let F=kt();return q.add(F),F}),P=50,z=21;E(A-.3,J,F=>{_.forEach((H,st)=>{let ut=A+st*.36,gt=(F-ut)/.4,bt=st==0?0:(st-1)/8*6.283+.4,lt=st==0?0:9.5,ft=Math.cos(bt)*lt,ct=Math.sin(bt)*lt*.8+(st==0?2:0),It=P+Math.sin(F*1.6)*.8+Math.sqrt(Math.max(0,z*z-ft*ft-ct*ct))-.4;H.visible=gt>0,H.position.set(ft,It+(gt<1?22*(1-gt)**2:Math.abs(Math.sin(F*6+st))*.7),ct);let xt=gt>1?.25*Math.exp(-(F-ut-.4)*8)*Math.cos((F-ut-.4)*20):-.1;H.scale.set(2.3*(1+xt*.5),2.3*(1-xt),2.3*(1+xt*.5)),H.rotation.y=.5*Math.sin(F*2+st)-ft*.03})},q);for(let F=0;F<y;F++)R.P0.push({t0:A+F*.36+.36,t1:A+F*.36+.74,s:"DAY "+(F+1),x:.82,y:.3,k:96,c:"#fff"})},R.P0=[];let Ut=[[1950,544,346],[1960,654,436],[1970,822,546],[1980,983,687],[1990,1154,865],[2e3,1270,1058],[2010,1352,1244],[2020,1426,1403],[2023,1423,1438],[2026,1413,1477]];R.hist=A=>{for(let J=1;J<Ut.length;J++)if(A<=Ut[J][0]){let q=ue(A,Ut[J-1][0],Ut[J][0]);return[Vt(Ut[J-1][1],Ut[J][1],q),Vt(Ut[J-1][2],Ut[J][2],q)]}return Ut[Ut.length-1].slice(1)},R.balancin=(A,J,q,y,_,P)=>{let z=new le,F=new qt(new Ve(66,1.4,8,3,.5),new se({color:"#ffc83d",roughness:.45})),H=new qt(new Fs(5,8.5,4),new se({color:"#e8323c",roughness:.4})),st=new qt(new Te(15,18,2,40),new se({color:"#f2d7a0",roughness:.9}));H.rotation.y=Math.PI/4,H.position.set(0,5,400),st.position.set(0,0,400),F.castShadow=H.castShadow=st.receiveShadow=!0,z.add(F,H,st),R.bal={t0:A,t1:J,r0:q,r1:y,d0:_,d1:P};let ut=ft=>Vt(1950,2026,ue(ft,q,y)),gt=ft=>{let[ct,It]=R.hist(ut(ft));return[Vt(ct,633,ne(ue(ft,_,P))),It]},bt=ft=>{let[ct,It]=gt(ft);return Kt((ct-It)/420,-1,1)*.13+.012*Math.sin(ft*3)};R.bal.val=gt,R.bal.an=ut;let lt=(ft,ct,It)=>f[ft].add(A,xt=>{let[...zt]=gt(xt),Ct=bt(xt),Yt=.8*Math.sqrt(zt[It]/1413),B=ct*21;return{p:[B*Math.cos(Ct)-ct*0,9.9+B*Math.sin(Ct)+.7,400],k:Yt,rz:Ct,sq:.015*Math.sin(xt*5+ct),pie:null}});lt("CN",-1,0),lt("IN",1,1),f.CN.add(J,()=>({v:0})),f.IN.add(J,()=>({v:0})),E(A,J,ft=>{F.position.set(0,9.9,400),F.rotation.z=bt(ft)},z)},R.rompe=()=>{let A=R.tB,J=y=>y<.12?y*.9:y<1.1?.108+(y-.12)*.34:.441+(y-1.1)*1.15;R.lento=J,f.IN.add(A,y=>{let _=J(y-A),P=24+10*_-32*_*_,z=-9+.6*Math.sin(y*1.8);return{p:[-_*13>-24?-_*13:-24,Math.max(P,z),-10*Kt(_)],rz:P>z?.5*_:.1*Math.sin(y*1.2),sin:0}}),f.IN.expr(A+2.6,"verguenza"),f.IS.add(A,y=>{let _=J(y-A),P=24+26*_-30*_*_,z=1.6+.4*Math.sin(y*2);return{p:[Vt(9.5,8,Kt(_)),Math.max(P,z),Vt(8,11,Kt(_))],rz:P>z?_*7.6:.06*Math.sin(y*1.7)}}),f.US.add(A+2.4,y=>({p:[50,jt,-3]}));let q=J(1.9);R.parRot=[{t:A,k:"chispa",x:0,y:14,z:6,r:8,n:160,f:1.7,d:1.8},{t:A,k:"polvo",x:0,y:14,z:6,r:8,n:110,f:2.2,d:1.5},{t:A+1.7,k:"agua",x:-10,y:0,z:8,r:16,n:240,f:2.3,d:2.4},{t:A+2.1,k:"agua",x:14,y:0,z:6,r:12,n:160,f:1.8,d:2.2}]};let rt=new qt(new Ve(9,.8,6,3,.3),new se({color:"#c98a4b",roughness:.8}));rt.castShadow=!0,rt.visible=!1,c.add(rt);let pt=new le;{let A=new qt(new Ve(15,11,9,4,2),p.rojo);A.castShadow=!0,pt.add(A);let J=p.F.clone();J.position.set(0,.4,4.7),J.scale.setScalar(.95),pt.add(J),pt.visible=!1,c.add(pt)}R.tB=r.L.find(A=>A.id=="j3").b+2.55,f.VA.L.forEach(([A,J])=>{A.visible=J.visible=!1});let ht=ch(r,n,f,R);ht.rot.push(...R.P0),ht.parts.push(...R.parRot||[]),ht.sfx.push(...R.P0.map(A=>({t:A.t0,n:"pop",g:.6}))),ht.sfx.sort((A,J)=>A.t-J.t);let _t=(A,J)=>{let q=A[0],y=0;for(let _=0;_<A.length&&A[_][0]<=J;_++)q=A[_],y=_;return[q,y]},it=A=>{let J=0,q=0,y={};for(let _ of ht.cargas)if(!(_.t>A)){if(_.fin){y[_.c]=[0,_.t,y[_.c]?y[_.c][0]*1:0];continue}y[_.c]=[_.k,_.t,0,_.d]}for(let _ in y){let[P,z,F,H]=y[_],st=A-z;H?J+=P*ne(st/H)*1:F?J+=F*Math.exp(-st*7)*Math.cos(st*6):J+=P*(1-Math.exp(-st*5.5)*Math.cos(st*12))}return Math.max(0,J)},Wt=A=>{let J=0,q={};for(let y of ht.cargas)y.t>A||(y.fin?delete q[y.c]:q[y.c]=y);for(let y in q){let _=q[y];J+=_.d?_.k*ne((A-_.t)/_.d):_.k*ri((A-_.t)/.8)}return J},K=A=>{let J=(P,z)=>({x:P.x+(P.vx||0)*z,y:P.y+(P.vy||0)*z,z:P.z+(P.vz||0)*z,d:Math.max(4,P.d+(P.vd||0)*z),el:P.el+(P.vel||0)*z,az:P.az+(P.vaz||0)*z}),q=ht.cam,y=0;for(;y+1<q.length&&q[y+1].t<=A+1e-6;)y++;let _=(P,z)=>{let F=q[P],H=J(F,z-F.t);if(!(F.f>0)||z>=F.t+F.f||P==0)return H;let st=_(P-1,z),ut=ne((z-F.t)/F.f),gt=Math.hypot(st.x-H.x,st.z-H.z),bt={};for(let lt in H)bt[lt]=Vt(st[lt],H[lt],ut);return bt.d=Math.exp(Vt(Math.log(st.d),Math.log(H.d),ut))+(gt>60?gt*.35*Math.sin(Math.PI*ut):0),bt};return _(y,A)},at=(A,J)=>{let[q,y]=_t(A,J),_=A[y+1];return _?Vt(q[1],_[1],ne(ue(J,q[0],_[0]))):q[1]},j=r.N,et=document.createElement("canvas");et.width=i,et.height=t;let I=et.getContext("2d"),vt=(await Promise.resolve().then(()=>(hh(),lh))).hud(I,i,t,{P:ht,O:R,G:n,act:f,fl:a,real:Wt,peso:it,TL:r,camara:K});function Nt(A){d.U.t.value=A;let J=A>=R.tB,q=it(A);for(let G of ht.ov)G[0]=="ag"&&A>G[1]&&A<G[2]&&(q=G[3]*ne((A-G[1])/.7)*(1-ne((A-G[2]+.35)/.35))+8*Math.sin(A*30)*ue(A,G[1]+.7,G[1]+.8));let y=Kt(q/1477,0,1.03),_=0,P=0;for(let[G,dt]of ht.golpes){let At=A-G;if(At<0)break;At<1.4&&(_+=dt*Math.exp(-At*7)*Math.cos(At*16)*.5,P+=dt*Math.exp(-At*6))}_=Kt(_,-1.2,1.2);let[z,F]=_t(ht.sbE,A),[H]=_t(ht.sbL,A),st=A<Y(ht.A("h8"))?0:A<ht.A("i3")?.32*ue(A,ht.A("h10"),ht.B("h10")+.4):Vt(.32,1,ue(A,ht.A("i4"),ht.B("i5"))),ut=ht.ov.some(G=>G[0]=="sir"&&A>G[1]&&A<G[2]),gt=A>ht.A("i5")&&A<R.tB;if(p.pon(A,{s:y,w:q,gol:_,j:(y>.75?(y-.75)*2.4:0)*(gt&&A>ht.B("i5")+.8?.35:1),ex:z[1],exu:A-z[0],h:R.habla("SC",A),mx:H[1],my:H[2],gri:st,sir:ut}),p.G.visible=!J,p.Z.visible=J,pt.visible=J,rt.visible=J,J){let G=R.lento(A-R.tB);for(let wt of p.tz){let Zt=wt.p.y+wt.v.y*G-32*G*G,$t=wt.p.x*0-.9+.3*Math.sin(A*1.6+wt.v.x),pe=Zt<$t,ie=pe?(wt.v.y+Math.sqrt(wt.v.y**2+128*(wt.p.y+.9)))/64:G;wt.o.position.set(wt.p.x+wt.v.x*Math.min(G,ie),Math.max(Zt,$t),wt.p.z+wt.v.z*Math.min(G,ie));let Ee=wt.o.position.x,Ae=wt.o.position.z;wt.o.visible=!(pe&&Math.abs(Ee+15)<9&&Ae>7&&Ae<34)&&!(pe&&Math.abs(Ee-8)<6&&Ae>12&&Ae<30),wt.o.rotation.set(wt.w.x*Math.min(G,ie)*1.6,wt.w.y*Math.min(G,ie),wt.w.z*Math.min(G,ie)*1.6)}let dt=12+22*G-32*G*G,At=1.4+.5*Math.sin(A*1.5);pt.position.set(Vt(0,-15,Kt(G*.9)),Math.max(dt,At),Vt(3,9,Kt(G))),pt.rotation.z=dt>At?-G*5.6:.14*Math.sin(A*1.1)+.12,rt.position.set(8,.9+.4*Math.sin(A*2),11),rt.rotation.z=.05*Math.sin(A*1.7)}for(let G of x)G.x.clearRect(0,0,1024,1024),oi(G.x,G.e,{t:A+G.i,u:9,h:0,mx:.35*Math.sin(A*.9+G.i),my:.1,sd:G.i,hal:1}),G.t.needsUpdate=!0;for(let G in f)f[G].pon(A,R.habla(G,A));for(let G in w)w[G].seg.length&&w[G].pon(A,0);for(let G of R.capas){let dt=A>=G.t0&&A<G.t1;G.o&&(G.o.visible=dt),dt&&G.f(A)}g.pon(A,ht.parts);let bt=at(ht.mood,A);d.U.cie.value=bt;let lt=0;for(let[G,dt]of ht.noche)lt=Math.max(lt,ne((A-G)/.5)*ne((dt-A)/.25));d.U.uN.value=lt,d.sol.intensity=2.9*(1-lt*.85)*(bt<1?Vt(1,.75,bt):Vt(.75,.42,bt-1)),d.sol.color.set("#fff1da").lerp(new Jt("#ff9a5a"),bt<1?bt*.7:.7*(2-bt)).lerp(new Jt("#9fb4ff"),bt>1?(bt-1)*.8:0),d.he.intensity=1.25*(1-lt*.75)*(bt<1?1:Vt(1,.7,bt-1)),c.environmentIntensity=.42*(1-lt*.8)*(bt<1?1:Vt(1,.6,bt-1));let ft=new Jt("#c4e6ff").lerp(new Jt("#f0a06a"),Kt(bt)*.8).lerp(new Jt("#3a405c"),Kt(bt-1)).lerp(new Jt("#050814"),lt);c.fog.color.copy(ft),d.fo.material.color.set("#0d5a86").lerp(new Jt("#071428"),lt);let ct=K(A),It=ct.el*Math.PI/180,xt=ct.az*Math.PI/180,zt=Math.min(P,3.4)*ct.d*.0055,Ct=zt*Math.sin(A*71),Yt=zt*Math.sin(A*59+1);l.position.set(ct.x+Math.sin(xt)*Math.cos(It)*ct.d+Ct,Math.max(.8,ct.y+Math.sin(It)*ct.d+Yt),ct.z+Math.cos(xt)*Math.cos(It)*ct.d),l.lookAt(ct.x+Ct,ct.y+Yt,ct.z),l.rotateZ(zt*.0016*Math.sin(A*43)),c.fog.near=ct.d*1.5+60,c.fog.far=ct.d*1.6+560;let B=Kt(ct.d*.62,14,150);d.sol.position.set(ct.x-B*.75,ct.y+B*1.9+20,ct.z+B*1.15),d.sol.target.position.set(ct.x,ct.y*.6,ct.z);let Mt=d.sol.shadow.camera;Mt.left=-B,Mt.right=B,Mt.top=B,Mt.bottom=-B,Mt.near=1,Mt.far=B*5+60,Mt.updateProjectionMatrix(),d.cielo.position.copy(l.position)}return{P:ht,O:R,N:j,TL:r,cam:l,cuadro(A){return Nt(A),o.render(c,l),I.drawImage(o.domElement,0,0),vt(A,l),et},info:()=>({N:j,tris:o.info.render.triangles,calls:o.info.render.calls,nBD:R.nBD})}}window.arranca=async(i,t,e)=>{let n=u=>new Promise((h,d)=>{let p=new Image;p.onload=()=>h(p),p.onerror=()=>d(new Error(u)),p.src=u}),r=async u=>(await fetch(u)).json(),s=new FontFace("Li","url(lilita.ttf)");await s.load(),document.fonts.add(s);let a=await r("geo.json"),o=await r("tl.json"),c={};await Promise.all(Object.keys(a).map(async u=>{c[u]=await n(`fl/${u.toLowerCase()}.jpg`)}));let l={};for(let u of["m0","m1","noche","globo"])l[u]=await n(u+".jpg");return window.E=await uh(t,e,{geo:a,tl:o,im:l,fl:c}),{N:window.E.N}};window.foto=(i,t,e)=>window.E.cuadro(i).toDataURL("image/jpeg",e).slice(23);window.plano=()=>({sir:window.E.P.ov.filter(i=>i[0]=="sir"),cr:window.E.O.tt.filter((i,t)=>t%3==0),sfx:window.E.P.sfx,cam:window.E.P.cam.map(i=>[+i.t.toFixed(2),i.f||0,i.vx||0,i.vd||0,i.vaz||0,+i.d.toFixed(0)]),rot:window.E.P.rot,tB:window.E.O.tB});})();
/*! Bundled license information:

three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2024 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
