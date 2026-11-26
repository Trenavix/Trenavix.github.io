Snake3D WebGL2 port
Serve this folder over HTTP (fetch() does not work from file://), e.g.:
  python3 -m http.server 8000    then open http://localhost:8000/
Layout: index.html, shaders/shader.vert + shader.frag, scenes/scene0.scene, models/*.mesh32
Edit scenes/scene0.scene to change the level. The Load button can override files at runtime.
