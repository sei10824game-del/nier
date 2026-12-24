#version 150
// vanilla particle and effect shaders cut everything below 10% alpha, which gives glows and smoke a hard rim

uniform sampler2D Sampler0;
uniform vec4 ColorModulator;

in vec2 texCoord0;
in vec4 vertexColor;

out vec4 fragColor;

void main() {
    vec4 c = texture(Sampler0, texCoord0) * vertexColor * ColorModulator;
    if (c.a < 0.004) discard;
    fragColor = c;
}
