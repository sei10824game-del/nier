// Native helpers for tools/mesh/kit.py: BVH ambient occlusion, UV-space rasteriser, preview renderer.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct { float lo[3], hi[3]; int a, b; } Node;           // leaf when b < 0: tris [a, a - b)
static const float *PV; static const int *PT; static int *ord; static Node *nod; static int nn; static float *cen;
static int cax; static int cmp(const void *x, const void *y) { float a = cen[*(int*)x * 3 + cax], b = cen[*(int*)y * 3 + cax]; return (a > b) - (a < b); }
static int build(int lo, int hi) {
    int id = nn++; float mn[3] = {1e9,1e9,1e9}, mx[3] = {-1e9,-1e9,-1e9};
    for (int i = lo; i < hi; i++) for (int k = 0; k < 3; k++) for (int d = 0; d < 3; d++) { float v = PV[PT[ord[i] * 3 + k] * 3 + d]; if (v < mn[d]) mn[d] = v; if (v > mx[d]) mx[d] = v; }
    memcpy(nod[id].lo, mn, 12); memcpy(nod[id].hi, mx, 12);
    if (hi - lo <= 4) { nod[id].a = lo; nod[id].b = -(hi - lo); return id; }
    cax = 0; if (mx[1] - mn[1] > mx[cax] - mn[cax]) cax = 1; if (mx[2] - mn[2] > mx[cax] - mn[cax]) cax = 2;
    qsort(ord + lo, hi - lo, sizeof(int), cmp); int m = (lo + hi) / 2;
    int a = build(lo, m), b = build(m, hi); nod[id].a = a; nod[id].b = b; return id;
}
static float trace(const float *o, const float *d, float tmax, int grp, const int *tg) {
    float inv[3]; for (int k = 0; k < 3; k++) inv[k] = 1.f / (fabsf(d[k]) < 1e-7f ? 1e-7f : d[k]);
    int st[64], sp = 0; st[sp++] = 0; float best = tmax;
    while (sp) { Node *n = &nod[st[--sp]]; float t0 = 0, t1 = best;
        for (int k = 0; k < 3; k++) { float a = (n->lo[k] - o[k]) * inv[k], b = (n->hi[k] - o[k]) * inv[k]; if (a > b) { float c = a; a = b; b = c; } if (a > t0) t0 = a; if (b < t1) t1 = b; }
        if (t0 > t1) continue;
        if (n->b >= 0) { st[sp++] = n->a; st[sp++] = n->b; continue; }
        for (int i = n->a; i < n->a - n->b; i++) { int t = ord[i]; if (tg[t] != 0 && tg[t] != grp) continue;    // solo groups only see themselves + group 0
            const float *a = PV + PT[t*3]*3, *b = PV + PT[t*3+1]*3, *c = PV + PT[t*3+2]*3; float e1[3], e2[3], p[3], q[3], s[3];
            for (int k = 0; k < 3; k++) { e1[k] = b[k]-a[k]; e2[k] = c[k]-a[k]; s[k] = o[k]-a[k]; }
            p[0] = d[1]*e2[2]-d[2]*e2[1]; p[1] = d[2]*e2[0]-d[0]*e2[2]; p[2] = d[0]*e2[1]-d[1]*e2[0];
            float det = e1[0]*p[0]+e1[1]*p[1]+e1[2]*p[2]; if (fabsf(det) < 1e-9f) continue; float f = 1/det;
            float u = f*(s[0]*p[0]+s[1]*p[1]+s[2]*p[2]); if (u < 0 || u > 1) continue;
            q[0] = s[1]*e1[2]-s[2]*e1[1]; q[1] = s[2]*e1[0]-s[0]*e1[2]; q[2] = s[0]*e1[1]-s[1]*e1[0];
            float v = f*(d[0]*q[0]+d[1]*q[1]+d[2]*q[2]); if (v < 0 || u+v > 1) continue;
            float r = f*(e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2]); if (r > 1e-3f && r < best) best = r; }
    }
    return best;
}
/* ao[i] in 0..1 for points P with normals N (group g[i]); tris T over verts V, group tg per tri (0 = everyone sees it, -1 = never occludes) */
void bake_ao(int np, const float *P, const float *N, const int *g, int nv, const float *V, int nt, const int *T, const int *tg, int rays, float dist, float *ao) {
    PV = V; PT = T; ord = malloc(nt * 4); nod = malloc(sizeof(Node) * (2 * nt + 2)); cen = malloc(nt * 12); nn = 0;
    for (int i = 0; i < nt; i++) { ord[i] = i; for (int k = 0; k < 3; k++) cen[i*3+k] = V[T[i*3]*3+k] + V[T[i*3+1]*3+k] + V[T[i*3+2]*3+k]; }
    build(0, nt);
    for (int i = 0; i < np; i++) { const float *n = N + i*3; float o[3], t[3], b[3]; float h = fabsf(n[0]) > .7f;
        for (int k = 0; k < 3; k++) o[k] = P[i*3+k] + n[k] * 0.04f;
        t[0] = h ? -n[2] : 0; t[1] = h ? 0 : n[2]; t[2] = h ? n[0] : -n[1]; float l = sqrtf(t[0]*t[0]+t[1]*t[1]+t[2]*t[2]) + 1e-9f; for (int k = 0; k < 3; k++) t[k] /= l;
        b[0] = n[1]*t[2]-n[2]*t[1]; b[1] = n[2]*t[0]-n[0]*t[2]; b[2] = n[0]*t[1]-n[1]*t[0]; float s = 0;
        for (int r = 0; r < rays; r++) { float u = (r + .5f) / rays, a = r * 2.399963f, z = sqrtf(1 - u), q = sqrtf(u), d[3];
            for (int k = 0; k < 3; k++) d[k] = t[k]*q*cosf(a) + b[k]*q*sinf(a) + n[k]*z;
            float x = trace(o, d, dist, g[i], tg); s += sqrtf(x / dist); }
        ao[i] = s / rays; }
    free(ord); free(nod); free(cen);
}
/* Rasterise triangles in texture space. attr: nc floats per corner; out[H*W*nc], id[H*W] = tri+1. Conservative by half a texel. */
void raster_uv(int nt, const float *uv, const float *attr, int nc, int W, int H, float *out, int *id) {
    for (int t = 0; t < nt; t++) { const float *p = uv + t*6; float x0=p[0],y0=p[1],x1=p[2],y1=p[3],x2=p[4],y2=p[5];
        float ar = (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0); if (fabsf(ar) < 1e-6f) continue;
        int a = floorf(fminf(x0,fminf(x1,x2))-1), b = ceilf(fmaxf(x0,fmaxf(x1,x2))+1), c = floorf(fminf(y0,fminf(y1,y2))-1), d = ceilf(fmaxf(y0,fmaxf(y1,y2))+1);
        if (a<0)a=0; if (c<0)c=0; if (b>W)b=W; if (d>H)d=H;
        float ex = 0.75f*(fabsf(x1-x0)+fabsf(x2-x1)+fabsf(x0-x2)+fabsf(y1-y0)+fabsf(y2-y1)+fabsf(y0-y2))*.34f/fabsf(ar);
        for (int y = c; y < d; y++) for (int x = a; x < b; x++) { float px = x+.5f, py = y+.5f;
            float w1 = ((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/ar, w2 = ((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/ar, w0 = 1-w1-w2, m = fminf(w0,fminf(w1,w2));
            int inside = m >= -1e-5f, k = y*W+x; if (!inside && (m < -ex || id[k])) continue; if (inside && id[k] > 0) continue;
            const float *q = attr + t*3*nc; for (int i = 0; i < nc; i++) out[k*nc+i] = w0*q[i]+w1*q[nc+i]+w2*q[2*nc+i];
            id[k] = inside ? t+1 : -(t+1); } }
}
/* Preview: perspective-free z-buffer with nearest texture and Minecraft entity lighting. sc: per-corner x,y,z,u,v,nx,ny,nz ; tex/glow RGBA8 */
void render(int nt, const float *c, int TW, int TH, const unsigned char *tex, const unsigned char *glow, int W, int H, float *z, unsigned char *img) {
    static const float L[2][3] = {{.1617f,.8085f,-.5659f},{-.1617f,.8085f,.5659f}};
    for (int t = 0; t < nt; t++) { const float *a = c+t*24, *b = a+8, *d = a+16; float ar = (b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1]); if (fabsf(ar) < 1e-7f) continue;
        int x0 = floorf(fminf(a[0],fminf(b[0],d[0]))), x1 = ceilf(fmaxf(a[0],fmaxf(b[0],d[0]))), y0 = floorf(fminf(a[1],fminf(b[1],d[1]))), y1 = ceilf(fmaxf(a[1],fmaxf(b[1],d[1])));
        if (x0<0)x0=0; if (y0<0)y0=0; if (x1>W)x1=W; if (y1>H)y1=H;
        for (int y = y0; y < y1; y++) for (int x = x0; x < x1; x++) { float px=x+.5f, py=y+.5f;
            float w1 = ((px-a[0])*(d[1]-a[1])-(d[0]-a[0])*(py-a[1]))/ar, w2 = ((b[0]-a[0])*(py-a[1])-(px-a[0])*(b[1]-a[1]))/ar, w0 = 1-w1-w2;
            if (w0 < 0 || w1 < 0 || w2 < 0) continue; float zz = w0*a[2]+w1*b[2]+w2*d[2]; int k = y*W+x; if (zz >= z[k]) continue;
            float v[5]; for (int i = 0; i < 5; i++) v[i] = w0*a[3+i]+w1*b[3+i]+w2*d[3+i];
            int u = v[0]*TW, w = v[1]*TH; u = u<0?0:u>=TW?TW-1:u; w = w<0?0:w>=TH?TH-1:w; const unsigned char *p = tex+(w*TW+u)*4, *g = glow+(w*TW+u)*4; if (p[3] < 26) continue;
            float l = 0, nl = sqrtf(v[2]*v[2]+v[3]*v[3]+v[4]*v[4])+1e-9f; for (int i = 0; i < 2; i++) { float q = (v[2]*L[i][0]+v[3]*L[i][1]+v[4]*L[i][2])/nl; if (q > 0) l += q; }
            l = l*.6f+.4f; if (l > 1) l = 1; z[k] = zz;
            for (int i = 0; i < 3; i++) { float s = p[i]*l + g[i]*(g[3]/255.f); img[k*3+i] = s > 255 ? 255 : s; } } }
}
