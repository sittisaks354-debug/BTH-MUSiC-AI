import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Easing,
  interpolate,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import TL from "./timeline.json";

const FPS = 30;
const FONT = "'Noto Sans Thai', Waree, sans-serif";
const sec = (s: number) => Math.round(s * FPS);
const L = TL.lines;
const CD0 = TL.cd0;
const ANSWER = L[2].start;
const END = L[3].start - 0.3;

export const MyComposition = () => (
  <Composition
    id="RiddleDemo"
    component={RiddleDemo}
    durationInFrames={sec(TL.total)}
    fps={FPS}
    width={1080}
    height={1920}
  />
);

/* ---------- helpers ---------- */
const useSpring = (delay: number, damping = 12, stiffness = 140) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - sec(delay), fps, config: { damping, stiffness } });
};
const talking = (f: number, i: number) => {
  const t = f / FPS;
  return t >= L[i].start && t <= L[i].start + L[i].dur;
};

/* ---------- background: rotating light rays + bokeh ---------- */
const Rays: React.FC<{ hue: number }> = ({ hue }) => {
  const f = useCurrentFrame();
  const rays = Array.from({ length: 16 });
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at 50% 42%, hsl(${hue} 90% 62%), hsl(${hue + 25} 80% 28%) 70%)`,
        overflow: "hidden",
      }}
    >
      <svg
        width={2400}
        height={2400}
        viewBox="-1200 -1200 2400 2400"
        style={{ position: "absolute", left: -660, top: -400, transform: `rotate(${f * 0.4}deg)` }}
      >
        {rays.map((_, i) => (
          <path
            key={i}
            d="M0 0 L-120 -1200 L120 -1200 Z"
            fill="white"
            opacity={0.07}
            transform={`rotate(${(360 / rays.length) * i})`}
          />
        ))}
      </svg>
      {Array.from({ length: 14 }).map((_, i) => {
        const x = (i * 271) % 1080;
        const y = (1920 + ((i * 433) % 1920) - f * (1.2 + (i % 4) * 0.6)) % 1920;
        const r = 10 + (i % 5) * 8;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: r * 2,
              height: r * 2,
              borderRadius: r,
              background: "white",
              opacity: 0.12,
              filter: "blur(3px)",
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

/* ---------- stick figure with squash & stretch ---------- */
const Stick: React.FC<{
  x: number;
  color: string;
  talk: boolean;
  mood: "happy" | "shock" | "proud";
  flip?: boolean;
  mic?: boolean;
  enter: number;
}> = ({ x, color, talk, mood, flip, mic, enter }) => {
  const f = useCurrentFrame();
  const s = useSpring(enter, 9, 160);
  const bob = talk ? Math.sin(f * 0.9) * 10 : Math.sin(f * 0.12) * 4;
  const squash = talk ? 1 + Math.sin(f * 0.9) * 0.04 : 1;
  const mouthOpen = talk ? 6 + Math.abs(Math.sin(f * 1.3)) * 18 : 4;
  const armWave = talk ? Math.sin(f * 0.5) * 22 : 0;
  if (f < sec(enter)) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: x - 170,
        top: 1180 + (1 - s) * 700,
        width: 340,
        height: 620,
        transform: `scaleX(${flip ? -1 : 1}) translateY(${-bob}px) scaleY(${squash})`,
        transformOrigin: "50% 100%",
        filter: "drop-shadow(0 18px 0 rgba(0,0,0,0.25))",
      }}
    >
      <svg width={340} height={620} viewBox="0 0 340 620">
        <ellipse cx={170} cy={604} rx={110} ry={14} fill="rgba(0,0,0,0.25)" />
        <g stroke="#1b1b2f" strokeWidth={16} strokeLinecap="round" fill="none">
          <path d="M170 330 L120 590" />
          <path d="M170 330 L220 590" />
        </g>
        <rect x={120} y={210} width={100} height={140} rx={40} fill={color} stroke="#1b1b2f" strokeWidth={10} />
        <g stroke="#1b1b2f" strokeWidth={16} strokeLinecap="round" fill="none">
          <path d={`M135 240 Q80 ${300 - armWave} 60 ${330 - armWave * 2}`} />
          <path d={mic ? "M205 240 Q250 220 250 175" : `M205 240 Q260 ${290 + armWave} 280 ${320 + armWave}`} />
        </g>
        {mic ? (
          <g>
            <rect x={238} y={128} width={24} height={52} rx={8} fill="#333" />
            <circle cx={250} cy={122} r={20} fill="#888" stroke="#1b1b2f" strokeWidth={6} />
          </g>
        ) : null}
        <circle cx={170} cy={120} r={92} fill="#fff6e8" stroke="#1b1b2f" strokeWidth={10} />
        {mood === "shock" ? (
          <>
            <circle cx={140} cy={108} r={16} fill="white" stroke="#1b1b2f" strokeWidth={6} />
            <circle cx={200} cy={108} r={16} fill="white" stroke="#1b1b2f" strokeWidth={6} />
            <circle cx={140} cy={108} r={5} fill="#1b1b2f" />
            <circle cx={200} cy={108} r={5} fill="#1b1b2f" />
          </>
        ) : (
          <>
            <ellipse cx={140} cy={108} rx={9} ry={mood === "proud" ? 4 : 13} fill="#1b1b2f" />
            <ellipse cx={200} cy={108} rx={9} ry={mood === "proud" ? 4 : 13} fill="#1b1b2f" />
            <circle cx={136} cy={102} r={4} fill="white" />
            <circle cx={196} cy={102} r={4} fill="white" />
          </>
        )}
        <circle cx={118} cy={140} r={14} fill="#ff8fa3" opacity={0.6} />
        <circle cx={222} cy={140} r={14} fill="#ff8fa3" opacity={0.6} />
        <ellipse cx={170} cy={158} rx={mood === "shock" ? 18 : 26} ry={mouthOpen / 2 + 3} fill="#7a1f2b" stroke="#1b1b2f" strokeWidth={5} />
      </svg>
    </div>
  );
};

/* ---------- word-by-word pop caption ---------- */
const PopWords: React.FC<{ words: string[]; start: number; dur: number; size: number; color?: string; hi?: number }> = ({
  words,
  start,
  dur,
  size,
  color = "white",
  hi = -1,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const step = dur / words.length;
  return (
    <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 18, padding: "0 80px" }}>
      {words.map((w, i) => {
        const p = spring({ frame: f - sec(start + i * step), fps, config: { damping: 10, stiffness: 200 } });
        return (
          <span
            key={i}
            style={{
              fontFamily: FONT,
              fontWeight: 700,
              fontSize: size,
              color: i === hi ? "#ffe14d" : color,
              transform: `scale(${p}) translateY(${(1 - p) * 40}px)`,
              opacity: Math.min(1, p * 2),
              display: "inline-block",
              WebkitTextStroke: "10px #1b1b2f",
              paintOrder: "stroke fill",
              textShadow: "0 10px 0 rgba(0,0,0,0.3)",
              lineHeight: 1.35,
            }}
          >
            {w}
          </span>
        );
      })}
    </div>
  );
};

/* ---------- scenes ---------- */
const TitleSlam: React.FC = () => {
  const s = useSpring(0.15, 8, 220);
  const b = useSpring(0.55, 10, 180);
  const f = useCurrentFrame();
  const out = interpolate(f, [sec(1.0), sec(1.25)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: out }}>
      <div
        style={{
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 170,
          color: "#ffe14d",
          WebkitTextStroke: "16px #1b1b2f",
          paintOrder: "stroke fill",
          transform: `scale(${s * 1.0}) rotate(${(1 - s) * -20}deg)`,
          textShadow: "0 16px 0 rgba(0,0,0,0.35)",
        }}
      >
        ปัญหาเชาว์!
      </div>
      <div
        style={{
          marginTop: 20,
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 64,
          color: "white",
          background: "#ff3d6e",
          padding: "8px 40px",
          borderRadius: 60,
          border: "8px solid #1b1b2f",
          transform: `scale(${b})`,
        }}
      >
        ตอบทันไหม?
      </div>
    </AbsoluteFill>
  );
};

const QuestionCard: React.FC = () => {
  const f = useCurrentFrame();
  const enter = useSpring(1.1, 12, 150);
  const toTop = interpolate(f, [sec(CD0 - 0.2), sec(CD0 + 0.3)], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.cubic),
  });
  const leave = interpolate(f, [sec(ANSWER + 0.9), sec(ANSWER + 1.2)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div
      style={{
        position: "absolute",
        left: 70,
        right: 70,
        top: interpolate(toTop, [0, 1], [430, 170]),
        transform: `scale(${enter * interpolate(toTop, [0, 1], [1, 0.82])})`,
        opacity: leave,
        background: "rgba(255,255,255,0.14)",
        border: "6px solid rgba(255,255,255,0.5)",
        borderRadius: 50,
        padding: "40px 0 50px",
        backdropFilter: "blur(6px)",
      }}
    >
      <div style={{ textAlign: "center", fontFamily: FONT, fontWeight: 700, fontSize: 54, color: "#ffe14d", marginBottom: 10 }}>
        ข้อ 1
      </div>
      <PopWords words={["อะไรเอ่ย", "ยิ่งเอาออก", "ยิ่งใหญ่?"]} start={L[0].start} dur={L[0].dur} size={104} hi={2} />
    </div>
  );
};

const Countdown: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS - CD0;
  if (t < 0 || t > 5.2) return null;
  const n = Math.max(1, 5 - Math.floor(t));
  const frac = t - Math.floor(t);
  const pulse = 1 + 0.25 * Math.exp(-frac * 8);
  const prog = Math.min(1, t / 5);
  const R = 150;
  const C = 2 * Math.PI * R;
  const col = n <= 2 ? "#ff3d6e" : "#ffe14d";
  const fadeOut = interpolate(t, [5, 5.2], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 540 - 190, top: 700, width: 380, height: 380, opacity: fadeOut, transform: `scale(${pulse})` }}>
      <svg width={380} height={380} viewBox="0 0 380 380">
        <circle cx={190} cy={190} r={R + 20} fill="#1b1b2f" opacity={0.85} />
        <circle cx={190} cy={190} r={R} stroke="rgba(255,255,255,0.2)" strokeWidth={26} fill="none" />
        <circle
          cx={190}
          cy={190}
          r={R}
          stroke={col}
          strokeWidth={26}
          fill="none"
          strokeLinecap="round"
          strokeDasharray={C}
          strokeDashoffset={C * prog}
          transform="rotate(-90 190 190)"
        />
      </svg>
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 190,
          color: col,
        }}
      >
        {n}
      </div>
    </div>
  );
};

const Bubble: React.FC<{ text: string; at: number; until: number; left: number; top: number; tailLeft: boolean }> = ({
  text,
  at,
  until,
  left,
  top,
  tailLeft,
}) => {
  const f = useCurrentFrame();
  const s = useSpring(at, 9, 200);
  const out = interpolate(f, [sec(until - 0.2), sec(until)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (f < sec(at)) return null;
  return (
    <div
      style={{
        position: "absolute",
        left,
        top,
        transform: `scale(${s * out})`,
        transformOrigin: tailLeft ? "10% 100%" : "90% 100%",
        background: "white",
        border: "8px solid #1b1b2f",
        borderRadius: 50,
        padding: "26px 44px",
        fontFamily: FONT,
        fontWeight: 700,
        fontSize: 62,
        color: "#1b1b2f",
        boxShadow: "0 14px 0 rgba(0,0,0,0.25)",
        maxWidth: 760,
        textAlign: "center",
      }}
    >
      {text}
      <div
        style={{
          position: "absolute",
          bottom: -44,
          [tailLeft ? "left" : "right"]: 70,
          width: 0,
          height: 0,
          borderLeft: "26px solid transparent",
          borderRight: "26px solid transparent",
          borderTop: "44px solid #1b1b2f",
        } as React.CSSProperties}
      />
    </div>
  );
};

const WrongStamp: React.FC = () => {
  const s = useSpring(ANSWER, 7, 260);
  const f = useCurrentFrame();
  const out = interpolate(f, [sec(ANSWER + 1.0), sec(ANSWER + 1.3)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (f < sec(ANSWER)) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: out }}>
      <div
        style={{
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 210,
          color: "#ff3d6e",
          WebkitTextStroke: "18px #1b1b2f",
          paintOrder: "stroke fill",
          transform: `scale(${3 - 2 * s}) rotate(-12deg)`,
          opacity: Math.min(1, s * 3),
        }}
      >
        ✘ ผิด!
      </div>
    </AbsoluteFill>
  );
};

const AnswerFlip: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const at = ANSWER + 1.2;
  const p = spring({ frame: f - sec(at), fps, config: { damping: 14, stiffness: 90 } });
  const leave = interpolate(f, [sec(END - 0.3), sec(END)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (f < sec(at)) return null;
  const angle = interpolate(p, [0, 1], [180, 0]);
  const showFront = angle < 90;
  return (
    <div style={{ position: "absolute", left: 140, top: 420, width: 800, height: 560, perspective: 1600, opacity: leave }}>
      <div
        style={{
          width: "100%",
          height: "100%",
          transform: `rotateY(${angle}deg) scale(${0.7 + 0.3 * p})`,
          borderRadius: 50,
          border: "10px solid #1b1b2f",
          background: showFront ? "linear-gradient(160deg,#fff7c2,#ffd23f)" : "linear-gradient(160deg,#6c5ce7,#341f97)",
          boxShadow: "0 24px 0 rgba(0,0,0,0.3)",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {showFront ? (
          <>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 52, color: "#8a5a00" }}>คำตอบคือ</div>
            <svg width={300} height={170} viewBox="0 0 300 170">
              <ellipse cx={150} cy={110} rx={140} ry={50} fill="#7b4a1e" />
              <ellipse cx={150} cy={104} rx={110} ry={34} fill="#2a160a" />
              <path d="M235 20 L190 95" stroke="#555" strokeWidth={12} strokeLinecap="round" />
              <path d="M178 88 L206 104 L190 126 L166 110 Z" fill="#aaa" stroke="#1b1b2f" strokeWidth={5} />
            </svg>
            <div
              style={{
                fontFamily: FONT,
                fontWeight: 700,
                fontSize: 150,
                color: "#1b1b2f",
                lineHeight: 1.1,
              }}
            >
              หลุม
            </div>
          </>
        ) : (
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 200, color: "white" }}>?</div>
        )}
      </div>
    </div>
  );
};

const Confetti: React.FC<{ at: number }> = ({ at }) => {
  const f = useCurrentFrame();
  const t = f / FPS - at;
  if (t < 0 || t > 3) return null;
  const cols = ["#ffe14d", "#ff3d6e", "#4dd8ff", "#7cff6b", "#ffffff"];
  return (
    <AbsoluteFill>
      {Array.from({ length: 70 }).map((_, i) => {
        const a = (i * 137.5 * Math.PI) / 180;
        const v = 900 + (i % 7) * 160;
        const x = 540 + Math.cos(a) * v * t;
        const y = 700 + Math.sin(a) * v * t * 0.8 + 1400 * t * t;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: 22,
              height: 34,
              background: cols[i % cols.length],
              transform: `rotate(${i * 40 + t * 720}deg)`,
              borderRadius: 4,
              opacity: 1 - t / 3,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

const EndCard: React.FC = () => {
  const s = useSpring(END, 10, 160);
  const f = useCurrentFrame();
  if (f < sec(END)) return null;
  const pulse = 1 + Math.sin(f * 0.35) * 0.05;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 330 }}>
      <div style={{ transform: `scale(${s})` }}>
        <PopWords words={["ตอบถูกกี่ข้อ?"]} start={END + 0.1} dur={0.3} size={130} color="#ffe14d" />
        <div
          style={{
            margin: "50px auto 0",
            width: 640,
            textAlign: "center",
            fontFamily: FONT,
            fontWeight: 700,
            fontSize: 72,
            color: "white",
            background: "#ff3d6e",
            border: "10px solid #1b1b2f",
            borderRadius: 80,
            padding: "18px 0",
            transform: `scale(${pulse})`,
            boxShadow: "0 16px 0 rgba(0,0,0,0.3)",
          }}
        >
          💬 คอมเมนต์เลย!
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- camera punch-in ---------- */
const useCamera = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const shake = t > ANSWER && t < ANSWER + 0.35 ? Math.sin(f * 3) * 14 : 0;
  const zoom = interpolate(t, [CD0, CD0 + 5], [1, 1.08], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const zoom2 = t > CD0 + 5 ? interpolate(t, [CD0 + 5, CD0 + 5.4], [1.08, 1], { extrapolateRight: "clamp" }) : zoom;
  return { transform: `translateX(${shake}px) scale(${zoom2})` };
};

export const RiddleDemo: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const hue = t < ANSWER ? 265 : t < END ? 30 : 330;
  const cam = useCamera();
  return (
    <AbsoluteFill>
      <Audio src={staticFile("demo_mix.wav")} />
      <Rays hue={hue} />
      <AbsoluteFill style={cam}>
        <Sequence durationInFrames={sec(1.3)}>
          <TitleSlam />
        </Sequence>
        <QuestionCard />
        <Countdown />
        <Stick x={250} color="#4d7cff" talk={talking(f, 0) || talking(f, 2)} mood="proud" mic enter={0.9} />
        <Stick
          x={830}
          color="#ff9f1c"
          talk={talking(f, 1)}
          mood={t > ANSWER ? "shock" : "happy"}
          flip
          enter={CD0 + 0.4}
        />
        <Bubble text="หนี้ครับ! ยิ่งจ่ายยิ่งงอก!" at={L[1].start} until={ANSWER} left={300} top={760} tailLeft={false} />
        <WrongStamp />
        <AnswerFlip />
        <Confetti at={ANSWER + 1.3} />
        <EndCard />
        {t > END ? <Stick x={540} color="#ff5fa2" talk={talking(f, 3)} mood="happy" enter={END + 0.1} /> : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
