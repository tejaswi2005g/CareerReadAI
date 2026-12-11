import streamlit.components.v1 as components


def liquid_chrome(
    height=900,
    base_color=(0.075, 0.055, 0.18),
    speed=0.30,
    amplitude=0.30,
    frequency_x=3.0,
    frequency_y=3.0,
    interactive=True,
):

    r, g, b = base_color

    interaction = "true" if interactive else "false"

    html = f"""
<!DOCTYPE html>
<html>

<head>

<meta charset="UTF-8">

<style>

* {{
    box-sizing: border-box;
}}

html,
body {{
    margin: 0;
    padding: 0;

    width: 100%;
    height: 100%;

    overflow: hidden;

    background: #070613;
}}

#liquid-container {{

    position: relative;

    width: 100%;
    height: {height}px;

    overflow: hidden;

    background: #070613;

    border-radius: 0;
}}

canvas {{

    position: absolute;

    inset: 0;

    width: 100%;
    height: 100%;

    display: block;
}}


/* =========================================================
   VIGNETTE
   ========================================================= */

.vignette {{

    position: absolute;

    inset: 0;

    pointer-events: none;

    background:
        radial-gradient(
            ellipse at center,
            transparent 38%,
            rgba(3, 2, 10, 0.28) 100%
        );

    z-index: 2;
}}


/* =========================================================
   NAVBAR
   ========================================================= */

.navbar {{

    position: absolute;

    z-index: 10;

    top: 22px;

    left: 4%;
    right: 4%;

    height: 58px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    padding: 0 20px;

    border-radius: 16px;

    border:
        1px solid
        rgba(255,255,255,0.15);

    background:
        rgba(8,7,18,0.38);

    backdrop-filter:
        blur(18px);

    -webkit-backdrop-filter:
        blur(18px);
}}


.logo {{

    display: flex;

    align-items: center;

    gap: 9px;

    color: white;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;

    font-size: 17px;

    font-weight: 600;
}}


.logo-star {{

    color: #b36cff;

    font-size: 22px;
}}


.nav-links {{

    display: flex;

    gap: 28px;

    color:
        rgba(255,255,255,0.68);

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;

    font-size: 14px;
}}


/* =========================================================
   HERO CONTENT
   ========================================================= */

.hero {{

    position: absolute;

    z-index: 10;

    top: 51%;
    left: 50%;

    transform:
        translate(-50%, -50%);

    width: 90%;

    max-width: 1000px;

    text-align: center;

    color: white;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;
}}


/* =========================================================
   BADGE
   ========================================================= */

.badge {{

    display: inline-flex;

    align-items: center;

    gap: 7px;

    padding:
        8px 15px;

    margin-bottom: 24px;

    border-radius: 50px;

    border:
        1px solid
        rgba(170,110,255,0.48);

    background:
        rgba(90,50,180,0.12);

    color:
        rgba(224,205,255,0.90);

    font-size: 13px;

    backdrop-filter:
        blur(10px);
}}


/* =========================================================
   TITLE
   ========================================================= */

.title {{

    margin: 0;

    font-size:
        clamp(58px, 7vw, 100px);

    line-height: 0.95;

    letter-spacing: -5px;

    font-weight: 750;

    color: white;

    text-shadow:
        0 5px 40px
        rgba(0,0,0,0.45);
}}


.title-gradient {{

    background:
        linear-gradient(
            90deg,
            #ffffff 0%,
            #d5b7ff 50%,
            #ffffff 100%
        );

    background-size:
        200% auto;

    -webkit-background-clip:
        text;

    -webkit-text-fill-color:
        transparent;

    animation:
        title-shimmer 5s linear infinite;
}}


@keyframes title-shimmer {{

    0% {{
        background-position: 0% center;
    }}

    100% {{
        background-position: 200% center;
    }}

}}


/* =========================================================
   DESCRIPTION
   ========================================================= */

.description {{

    margin:
        28px auto 0;

    max-width: 700px;

    color:
        rgba(255,255,255,0.75);

    font-size: 18px;

    line-height: 1.6;
}}


/* =========================================================
   BUTTON
   ========================================================= */

.cta {{

    display: inline-flex;

    align-items: center;

    justify-content: center;

    margin-top: 34px;

    padding:
        14px 25px;

    border-radius: 12px;

    border:
        1px solid
        rgba(255,255,255,0.15);

    background:
        linear-gradient(
            135deg,
            #7540d8,
            #b86cff
        );

    color: white;

    text-decoration: none;

    font-size: 15px;

    font-weight: 600;

    box-shadow:
        0 0 30px
        rgba(145,75,255,0.32);

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease;
}}


.cta:hover {{

    transform:
        translateY(-3px);

    box-shadow:
        0 0 45px
        rgba(145,75,255,0.60);
}}


@media (max-width: 700px) {{

    .nav-links {{
        display: none;
    }}

    .title {{
        font-size: 52px;
        letter-spacing: -3px;
    }}

    .description {{
        font-size: 16px;
    }}

}}


</style>

</head>


<body>


<div id="liquid-container">

    <canvas id="canvas"></canvas>

    <div class="vignette"></div>


    <!-- NAVBAR -->

    <div class="navbar">

        <div class="logo">

            <span class="logo-star">
                ✦
            </span>

            CareerReadAI

        </div>


        <div class="nav-links">

            <span>
                How it works
            </span>

            <span>
                About
            </span>

        </div>

    </div>


    <!-- HERO -->

    <div class="hero">

        <div class="badge">
            ✦ AI-Powered Career Analysis
        </div>


        <h1 class="title">

            <span class="title-gradient">
                CareerReadAI
            </span>

        </h1>


        <p class="description">

            Know where you stand.
            Discover the skills that can
            take your career further.

        </p>


        <a
            href="javascript:void(0)"
            class="cta"
            onclick="window.parent.document.getElementById('resume')?.scrollIntoView({{behavior: 'smooth', block: 'start'}});"
        >

            Analyze My Resume
            &nbsp; →

        </a>


    </div>


</div>


<script>

/* =========================================================
   CANVAS
   ========================================================= */

const canvas =
    document.getElementById("canvas");


const container =
    document.getElementById("liquid-container");


const gl =
    canvas.getContext(
        "webgl",
        {{
            antialias: true,
            alpha: false
        }}
    );


if (!gl) {{

    document.body.innerHTML = `
        <div style="
            color:white;
            font-family:Arial;
            padding:40px;
        ">
            WebGL is not supported.
        </div>
    `;

}} else {{


/* =========================================================
   VERTEX SHADER
   ========================================================= */

const vertexShaderSource = `

attribute vec2 position;
attribute vec2 uv;

varying vec2 vUv;

void main() {{

    vUv = uv;

    gl_Position =
        vec4(
            position,
            0.0,
            1.0
        );
}}

`;


/* =========================================================
   FRAGMENT SHADER
   ========================================================= */

const fragmentShaderSource = `

precision highp float;

uniform float uTime;
uniform vec2 uResolution;
uniform vec3 uBaseColor;

uniform float uAmplitude;
uniform float uFrequencyX;
uniform float uFrequencyY;

uniform vec2 uMouse;

varying vec2 vUv;


vec4 renderImage(
    vec2 uvCoord
) {{

    vec2 fragCoord =
        uvCoord *
        uResolution;

    vec2 uv =
        (
            2.0 *
            fragCoord -
            uResolution
        )
        /
        min(
            uResolution.x,
            uResolution.y
        );


    for (
        float i = 1.0;
        i < 10.0;
        i++
    ) {{

        uv.x +=
            uAmplitude /
            i *
            cos(
                i *
                uFrequencyX *
                uv.y +
                uTime +
                uMouse.x *
                3.14159
            );


        uv.y +=
            uAmplitude /
            i *
            cos(
                i *
                uFrequencyY *
                uv.x +
                uTime +
                uMouse.y *
                3.14159
            );

    }}


    vec2 diff =
        uvCoord -
        uMouse;


    float dist =
        length(diff);


    float falloff =
        exp(
            -dist *
            20.0
        );


    float ripple =
        sin(
            10.0 *
            dist -
            uTime *
            2.0
        )
        *
        0.03;


    uv +=
        (
            diff /
            (
                dist +
                0.0001
            )
        )
        *
        ripple
        *
        falloff;


    float chrome =
        abs(
            sin(
                uTime -
                uv.y -
                uv.x
            )
        );


    chrome =
        max(
            chrome,
            0.015
        );


    vec3 color =
        uBaseColor /
        chrome;


    return vec4(
        color,
        1.0
    );
}}


void main() {{

    vec4 col =
        vec4(0.0);

    int samples = 0;


    for (
        int i = -1;
        i <= 1;
        i++
    ) {{

        for (
            int j = -1;
            j <= 1;
            j++
        ) {{

            vec2 offset =
                vec2(
                    float(i),
                    float(j)
                )
                *
                (
                    1.0 /
                    min(
                        uResolution.x,
                        uResolution.y
                    )
                );


            col +=
                renderImage(
                    vUv +
                    offset
                );

            samples++;

        }}

    }}


    gl_FragColor =
        col /
        float(samples);

}}

`;


/* =========================================================
   SHADER CREATION
   ========================================================= */

function createShader(
    type,
    source
) {{

    const shader =
        gl.createShader(type);

    gl.shaderSource(
        shader,
        source
    );

    gl.compileShader(
        shader
    );


    if (
        !gl.getShaderParameter(
            shader,
            gl.COMPILE_STATUS
        )
    ) {{

        console.error(
            gl.getShaderInfoLog(
                shader
            )
        );

        return null;
    }}


    return shader;
}}


/* =========================================================
   CREATE PROGRAM
   ========================================================= */

const vertexShader =
    createShader(
        gl.VERTEX_SHADER,
        vertexShaderSource
    );


const fragmentShader =
    createShader(
        gl.FRAGMENT_SHADER,
        fragmentShaderSource
    );


const program =
    gl.createProgram();


gl.attachShader(
    program,
    vertexShader
);


gl.attachShader(
    program,
    fragmentShader
);


gl.linkProgram(
    program
);


gl.useProgram(
    program
);


/* =========================================================
   FULL SCREEN TRIANGLE
   ========================================================= */

const vertexData =
    new Float32Array([

        -1.0, -1.0,
         0.0,  0.0,

         3.0, -1.0,
         2.0,  0.0,

        -1.0,  3.0,
         0.0,  2.0

    ]);


const buffer =
    gl.createBuffer();


gl.bindBuffer(
    gl.ARRAY_BUFFER,
    buffer
);


gl.bufferData(
    gl.ARRAY_BUFFER,
    vertexData,
    gl.STATIC_DRAW
);


/* =========================================================
   ATTRIBUTES
   ========================================================= */

const positionLocation =
    gl.getAttribLocation(
        program,
        "position"
    );


gl.enableVertexAttribArray(
    positionLocation
);


gl.vertexAttribPointer(
    positionLocation,
    2,
    gl.FLOAT,
    false,
    16,
    0
);


const uvLocation =
    gl.getAttribLocation(
        program,
        "uv"
    );


gl.enableVertexAttribArray(
    uvLocation
);


gl.vertexAttribPointer(
    uvLocation,
    2,
    gl.FLOAT,
    false,
    16,
    8
);


/* =========================================================
   UNIFORMS
   ========================================================= */

const timeLocation =
    gl.getUniformLocation(
        program,
        "uTime"
    );


const resolutionLocation =
    gl.getUniformLocation(
        program,
        "uResolution"
    );


const baseColorLocation =
    gl.getUniformLocation(
        program,
        "uBaseColor"
    );


const amplitudeLocation =
    gl.getUniformLocation(
        program,
        "uAmplitude"
    );


const frequencyXLocation =
    gl.getUniformLocation(
        program,
        "uFrequencyX"
    );


const frequencyYLocation =
    gl.getUniformLocation(
        program,
        "uFrequencyY"
    );


const mouseLocation =
    gl.getUniformLocation(
        program,
        "uMouse"
    );


/* =========================================================
   STATIC VALUES
   ========================================================= */

gl.uniform3f(
    baseColorLocation,
    {r},
    {g},
    {b}
);


gl.uniform1f(
    amplitudeLocation,
    {amplitude}
);


gl.uniform1f(
    frequencyXLocation,
    {frequency_x}
);


gl.uniform1f(
    frequencyYLocation,
    {frequency_y}
);


/* =========================================================
   MOUSE
   ========================================================= */

let mouseX = 0.5;
let mouseY = 0.5;


if ({interaction}) {{

    container.addEventListener(
        "mousemove",
        function(event) {{

            const rect =
                container.getBoundingClientRect();


            mouseX =
                (
                    event.clientX -
                    rect.left
                )
                /
                rect.width;


            mouseY =
                1.0 -
                (
                    (
                        event.clientY -
                        rect.top
                    )
                    /
                    rect.height
                );

        }}
    );

}}


/* =========================================================
   RESIZE
   ========================================================= */

function resize() {{

    const dpr =
        Math.min(
            window.devicePixelRatio || 1,
            2
        );


    const width =
        container.clientWidth;


    const height =
        container.clientHeight;


    canvas.width =
        width * dpr;


    canvas.height =
        height * dpr;


    canvas.style.width =
        width + "px";


    canvas.style.height =
        height + "px";


    gl.viewport(
        0,
        0,
        canvas.width,
        canvas.height
    );

}}


window.addEventListener(
    "resize",
    resize
);


resize();


/* =========================================================
   ANIMATION
   ========================================================= */

function animate(timestamp) {{

    const time =
        timestamp *
        0.001 *
        {speed};


    gl.useProgram(
        program
    );


    gl.uniform1f(
        timeLocation,
        time
    );


    gl.uniform2f(
        resolutionLocation,
        canvas.width,
        canvas.height
    );


    gl.uniform2f(
        mouseLocation,
        mouseX,
        mouseY
    );


    gl.drawArrays(
        gl.TRIANGLES,
        0,
        3
    );


    requestAnimationFrame(
        animate
    );

}}


requestAnimationFrame(
    animate
);

}}

</script>

</body>

</html>
"""

    components.html(
        html,
        height=height,
        scrolling=False,
    )