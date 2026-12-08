import * as THREE from './node_modules/three/build/three.module.js';

const width = 540;
const height = 960;
const fps = 24;
const frames = 48;
const canvas = document.querySelector('#stage');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setSize(width, height, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.shadowMap.enabled = true;

const scene = new THREE.Scene();
scene.background = new THREE.Color('#495d65');
const camera = new THREE.PerspectiveCamera(37, width / height, .1, 30);
scene.add(new THREE.HemisphereLight('#ffecda', '#73868d', 1.5));
const key = new THREE.DirectionalLight('#ffe0b8', 2.6);
key.position.set(-3, 5, 4);
key.castShadow = true;
key.shadow.mapSize.set(1024, 1024);
scene.add(key);

const sphere = new THREE.SphereGeometry(1, 32, 24);
const box = new THREE.BoxGeometry(1, 1, 1);
function mesh(parent, geometry, color, x, y, z, sx, sy, sz) {
  const item = new THREE.Mesh(geometry, new THREE.MeshStandardMaterial({ color, roughness: .67 }));
  item.position.set(x, y, z);
  item.scale.set(sx, sy, sz);
  item.castShadow = true;
  item.receiveShadow = true;
  parent.add(item);
  return item;
}

mesh(scene, box, '#879c9b', 0, 0, 0, 8, .1, 8);
mesh(scene, box, '#bc8964', 0, .82, .33, 1.88, .11, .83);
mesh(scene, box, '#ddc8a5', .13, .892, .45, .49, .03, .31).rotation.y = -.17;
mesh(scene, box, '#958365', -.45, .42, .33, .08, .8, .61);
mesh(scene, box, '#958365', .45, .42, .33, .08, .8, .61);
mesh(scene, sphere, '#406678', 0, 1.02, -.23, .34, .47, .22);

const head = new THREE.Group();
head.position.set(0, 1.59, -.16);
scene.add(head);
mesh(head, sphere, '#ddab86', 0, 0, 0, .29, .34, .24);
mesh(head, sphere, '#393337', -.014, .222, -.023, .305, .155, .24).rotation.z = -.14;
mesh(head, sphere, '#d79f7b', 0, -.04, .237, .035, .041, .04);

const eyes = [-1, 1].map(side => {
  const eye = new THREE.Group();
  eye.position.set(side * .112, .031, .205);
  head.add(eye);
  mesh(eye, sphere, '#fff1dc', 0, 0, 0, .058, .049, .029);
  const pupil = mesh(eye, sphere, '#3c3031', 0, 0, .024, .023, .029, .012);
  return { eye, pupil };
});

function renderAt(seconds) {
  const progress = THREE.MathUtils.smoothstep(seconds, .18, 1.55);
  head.rotation.x = .18 - .27 * progress;
  head.rotation.y = -.16 + .27 * progress;
  for (const { eye, pupil } of eyes) {
    const blink = Math.max(.08, Math.min(1, Math.abs(seconds - .85) / .11));
    eye.scale.y = blink;
    pupil.position.x = THREE.MathUtils.lerp(-.014, .010, progress);
  }
  camera.position.set(.54 - .20 * progress, 1.73, 3.1 - .21 * progress);
  camera.lookAt(0, 1.25, 0);
  renderer.render(scene, camera);
}

window.film = { width, height, fps, frames, canvas, renderAt };
renderAt(0);
