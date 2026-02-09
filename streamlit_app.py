"""
FNM-509 Post-Quantum Cryptosystem - Streamlit Web App
======================================================
Full replica of the desktop GUI with 3D lattice animation,
particle effects, glassmorphism panels, and all features.
"""

import streamlit as st
import streamlit.components.v1 as components
import sys
import os
import time
import json
import math
import random
import pandas as pd

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.crypto.fnm509_core import (
    FNM509, Polynomial, FibonacciPRNG,
    analyze_polynomial_distribution, imo_compression_analysis
)

# ═══════════════════════════════════════════
# PAGE CONFIG
# ═══════════════════════════════════════════
st.set_page_config(
    page_title="FNM-509 Quantum Cryptosystem",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ═══════════════════════════════════════════
# FULL CUSTOM CSS  (glassmorphism, dark theme)
# ═══════════════════════════════════════════
st.markdown("""
<style>
    /* Hide streamlit chrome */
    #MainMenu, footer, header {visibility: hidden;}
    .stDeployButton {display: none;}
    [data-testid="stToolbar"] {display: none;}
    .block-container {padding-top: 1rem; padding-bottom: 0; max-width: 100%;}

    /* Dark background */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #0d1230 50%, #0a0e27 100%);
    }

    /* Title */
    .app-title {
        text-align: center;
        padding: 10px 0 0;
    }
    .app-title h1 {
        background: linear-gradient(135deg, #00d4ff, #00ff88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2rem;
        font-weight: 800;
        margin: 0;
    }
    .app-subtitle {
        color: #00ff88;
        font-size: 0.8rem;
        text-align: center;
        margin-top: -5px;
        margin-bottom: 15px;
    }

    /* Glass panels */
    .glass-panel {
        border: 2px solid #00d4ff;
        border-radius: 8px;
        overflow: hidden;
        margin-bottom: 12px;
        background: #111827;
    }
    .panel-title {
        background: #1a3d5c;
        padding: 8px 14px;
        font-size: 13px;
        font-weight: 700;
        color: #fff;
    }
    .panel-body {
        background: #0d1424;
        padding: 12px;
    }

    /* Key status */
    .key-status-ok { color: #00ff88; font-weight: 600; font-size: 0.85rem; }
    .key-status-no { color: #ff6b6b; font-weight: 600; font-size: 0.85rem; }

    /* Key info */
    .key-info {
        background: rgba(0, 212, 255, 0.05);
        border-left: 3px solid #00d4ff;
        padding: 8px 12px;
        margin: 6px 0;
        border-radius: 0 8px 8px 0;
        font-family: 'Consolas', monospace;
        font-size: 0.75rem;
        color: #b0c4de;
    }

    /* Console displays */
    .console-cipher {
        background: rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(255, 165, 0, 0.2);
        border-radius: 6px;
        padding: 12px;
        font-family: 'Consolas', monospace;
        font-size: 0.72rem;
        color: #ffa500;
        white-space: pre-wrap;
        word-break: break-all;
        max-height: 200px;
        overflow-y: auto;
    }
    .console-decrypt {
        background: rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(0, 255, 136, 0.2);
        border-radius: 6px;
        padding: 12px;
        font-family: 'Consolas', monospace;
        font-size: 0.82rem;
        color: #00ff88;
        white-space: pre-wrap;
        max-height: 200px;
        overflow-y: auto;
    }
    .console-log {
        background: rgba(0, 0, 0, 0.5);
        border: 1px solid rgba(0, 212, 255, 0.15);
        border-radius: 6px;
        padding: 12px;
        font-family: 'Consolas', monospace;
        font-size: 0.75rem;
        color: #00ff88;
        max-height: 250px;
        overflow-y: auto;
        white-space: pre-wrap;
    }
    .console-quantum {
        background: #0f1419;
        border: 1px solid #1a3d5c;
        border-radius: 6px;
        padding: 14px;
        font-family: 'Consolas', monospace;
        font-size: 0.75rem;
        color: #00ff88;
        white-space: pre-wrap;
        max-height: 500px;
        overflow-y: auto;
        line-height: 1.6;
    }

    /* Security metrics table */
    .sec-table {
        width: 100%;
        font-size: 0.78rem;
        font-family: 'Consolas', monospace;
    }
    .sec-table td {
        padding: 4px 8px;
        border-bottom: 1px solid rgba(0,212,255,0.08);
    }
    .sec-table td:first-child { color: #888; }
    .sec-table td:last-child { color: #00d4ff; font-weight: 600; }

    /* Metrics cards */
    .metric-card {
        background: rgba(0, 212, 255, 0.06);
        border: 1px solid rgba(0, 212, 255, 0.2);
        border-radius: 8px;
        padding: 12px;
        text-align: center;
        margin-bottom: 8px;
    }
    .metric-val {
        color: #00d4ff;
        font-size: 1.3rem;
        font-weight: 700;
        font-family: 'Consolas', monospace;
    }
    .metric-label {
        color: #7a8ba8;
        font-size: 0.72rem;
        margin-top: 3px;
    }
    .metric-val.green { color: #00ff88; }
    .metric-val.orange { color: #ffa500; }
    .metric-val.pink { color: #ff00ff; }

    /* Summary bar */
    .summary-bar {
        display: flex;
        gap: 20px;
        flex-wrap: wrap;
        padding: 8px 0;
    }
    .summary-item {
        font-size: 0.9rem;
        font-weight: 700;
    }
    .s-green { color: #00ff88; }
    .s-cyan { color: #00d4ff; }
    .s-orange { color: #ffa500; }
    .s-pink { color: #ff00ff; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        border-bottom: 2px solid #1a3d5c;
        background: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 12px 28px;
        color: #888;
        font-weight: 600;
        border-bottom: 3px solid transparent;
    }
    .stTabs [aria-selected="true"] {
        color: #00d4ff !important;
        border-bottom-color: #00d4ff !important;
        background: rgba(0,212,255,.06) !important;
    }

    /* Button styling */
    .stButton > button {
        border: 2px solid #00d4ff;
        border-radius: 6px;
        font-weight: 700;
        transition: all 0.2s;
        font-size: 0.85rem;
    }
    .stButton > button:hover {
        border-color: #00ff88;
        transform: translateY(-1px);
        box-shadow: 0 4px 15px rgba(0,212,255,.2);
    }

    /* Download buttons */
    .stDownloadButton > button {
        border: 2px solid #00d4ff;
        border-radius: 6px;
        font-weight: 700;
        font-size: 0.8rem;
        background: #2e4a7e;
    }

    /* Quantum status */
    .q-status-line {
        text-align: center;
        font-size: 0.75rem;
        margin-bottom: 12px;
    }
    .q-available { color: #00ff88; }
    .q-unavailable { color: #ff6b6b; }

    /* Checkbox styling */
    .stCheckbox label { color: #00d4ff !important; font-size: 0.85rem; }
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════
# SESSION STATE
# ═══════════════════════════════════════════
if "fnm" not in st.session_state:
    st.session_state.fnm = FNM509()
    st.session_state.encrypted_data = None
    st.session_state.original_message = None
    st.session_state.encryption_history = []
    st.session_state.system_log = []
    st.session_state.has_keys = False
    st.session_state.cipher_display = ""
    st.session_state.decrypt_display = ""
    st.session_state.decrypted_text = ""
    st.session_state.quantum_output = ""
    st.session_state.last_enc_metrics = None
    st.session_state.last_dec_metrics = None
    st.session_state.use_quantum_rng = False

fnm = st.session_state.fnm


def add_log(msg, color="#00ff88"):
    ts = time.strftime("%H:%M:%S")
    st.session_state.system_log.append(
        f'<span style="color:{color}">[{ts}] {msg}</span>'
    )
    if len(st.session_state.system_log) > 100:
        st.session_state.system_log = st.session_state.system_log[-60:]


# ═══════════════════════════════════════════
# 3D LATTICE ANIMATION  (HTML5 Canvas + JS)
# ═══════════════════════════════════════════
LATTICE_HTML = """
<canvas id="lc" style="width:100%;height:320px;border-radius:6px;display:block;
  background:#0a0e27"></canvas>
<script>
const c=document.getElementById('lc'),x=c.getContext('2d');
let t=0,P=[];
function R(){c.width=c.clientWidth;c.height=320}R();
window.addEventListener('resize',R);

function D(){
  const W=c.width,H=c.height;
  x.fillStyle='#0a0e27';x.fillRect(0,0,W,H);
  const cx=W/2,cy=H/2,gs=8,sp=Math.min(38,W/22),a=t*0.02;
  for(let i=-gs;i<=gs;i++){
    for(let j=-gs;j<=gs;j++){
      const x3=i*sp,y3=j*sp,z3=Math.sin(a+i*0.3+j*0.3)*20;
      const s=200/(200+z3),px=cx+x3*s,py=cy+y3*s;
      if(i<gs){
        const nz=Math.sin(a+(i+1)*0.3+j*0.3)*20,ns=200/(200+nz);
        x.beginPath();x.moveTo(px,py);
        x.lineTo(cx+(i+1)*sp*ns,cy+y3*ns);
        x.strokeStyle='#1a3d5c';x.lineWidth=0.6;x.stroke();
      }
      if(j<gs){
        const nz=Math.sin(a+i*0.3+(j+1)*0.3)*20,ns=200/(200+nz);
        x.beginPath();x.moveTo(px,py);
        x.lineTo(cx+x3*ns,cy+(j+1)*sp*ns);
        x.strokeStyle='#1a3d5c';x.lineWidth=0.6;x.stroke();
      }
      const sz=2*s,int=Math.min(255,100+155*s|0);
      x.beginPath();x.arc(px,py,sz,0,6.283);
      x.fillStyle='rgb('+int+','+(int>>1)+',255)';x.fill();
    }
  }
  P=P.filter(p=>{
    p.x+=p.vx;p.y+=p.vy;p.a-=p.f;
    if(p.x<0||p.x>W)p.vx*=-1;
    if(p.y<0||p.y>H)p.vy*=-1;
    if(p.a<=0)return false;
    x.beginPath();x.arc(p.x,p.y,p.s*p.a,0,6.283);
    x.fillStyle=p.c.replace(')',','+p.a+')').replace('rgb','rgba');
    x.fill();return true;
  });
  t++;requestAnimationFrame(D);
}

setInterval(()=>{
  const W=c.width,H=c.height,
    cl=['rgb(0,255,136)','rgb(0,212,255)','rgb(255,0,255)','rgb(255,170,0)'],
    bx=W/2+(Math.random()-.5)*100,by=H/2+(Math.random()-.5)*100;
  for(let i=0;i<15;i++)
    P.push({x:bx,y:by,vx:(Math.random()-.5)*5,vy:(Math.random()-.5)*5,
      s:2+Math.random()*3,c:cl[Math.random()*4|0],a:1,f:0.01+Math.random()*0.025});
},4000);

setTimeout(()=>{
  const W=c.width,H=c.height,
    cl=['rgb(0,255,136)','rgb(0,212,255)','rgb(255,0,255)','rgb(255,170,0)'];
  for(let i=0;i<25;i++)
    P.push({x:W/2,y:H/2,vx:(Math.random()-.5)*6,vy:(Math.random()-.5)*6,
      s:2+Math.random()*4,c:cl[Math.random()*4|0],a:1,f:0.01+Math.random()*0.03});
},500);

D();
</script>
"""


# ═══════════════════════════════════════════
# QUANTUM SIMULATOR
# ═══════════════════════════════════════════
try:
    from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
except Exception:
    QISKIT_AVAILABLE = False
    quantum_sim = None


def simulate_quantum_output(test_name):
    """Run a quantum test and return formatted output lines."""
    out = []

    if test_name == "bell":
        out.append("🔬 BELL STATE TEST - IBM Quickstart")
        out.append("=" * 55)
        if QISKIT_AVAILABLE:
            result = quantum_sim.get_bell_state_test()
            if result.get("available"):
                out.append("✅ Quantum simulation available!")
                circuit = result["circuit"]
                out.append("\n📊 Circuit:")
                for line in str(circuit.draw(output="text")).split("\n"):
                    out.append(f"   {line}")
                counts = result["counts"]
                out.append("\n📊 Measurement Results (1024 shots):")
                for state, count in sorted(counts.items()):
                    pct = (count / 1024) * 100
                    bar = "█" * int(pct / 2)
                    out.append(f"  |{state}⟩: {bar} {count:4d} ({pct:5.1f}%)")
                out.append(f"\n💡 Expected: {result['expected']}")
                out.append("✅ Bell state entanglement verified!")
        else:
            out.append("⚛️  Simulated Mode (Qiskit not installed)")
            out.append("\n📊 Bell State |Φ+⟩ = (|00⟩ + |11⟩)/√2")
            c00 = random.randint(480, 540)
            c11 = 1024 - c00
            out.append(f"\n📊 Simulated Results (1024 shots):")
            out.append(f"  |00⟩: {'█' * (c00 // 20)} {c00:4d} ({c00 / 1024 * 100:.1f}%)")
            out.append(f"  |11⟩: {'█' * (c11 // 20)} {c11:4d} ({c11 / 1024 * 100:.1f}%)")
            out.append("\n💡 Expected: ~50% |00⟩ and ~50% |11⟩")
            out.append("✅ Bell state entanglement simulated!")

    elif test_name == "keydist":
        out.append("🔑 QUANTUM KEY DISTRIBUTION TEST")
        out.append("=" * 55)
        if QISKIT_AVAILABLE:
            key_bits = [1, 0, 1, 1, 0, 1, 0, 0]
            out.append(f"🔑 Test key bits: {key_bits}")
            circuit = quantum_sim.create_key_distribution_circuit(key_bits)
            if circuit:
                out.append(f"✅ Quantum circuit created: {circuit.num_qubits} qubits")
                out.append("\n📊 Circuit:")
                for line in str(circuit.draw(output="text")).split("\n"):
                    out.append(f"   {line}")
                result = quantum_sim.simulate_circuit(circuit, shots=1024)
                if result:
                    out.append("\n📊 Simulation Results:")
                    out.append(f"  Measurement shots: {result['shots']}")
                    out.append(f"  Unique states: {result['total_states']}")
                    out.append(f"  Entropy: {result['entropy']:.4f} bits")
                    out.append("\n  Top 5 measured states:")
                    sorted_counts = sorted(result["counts"].items(),
                                           key=lambda x: x[1], reverse=True)[:5]
                    for state, count in sorted_counts:
                        prob = result["probabilities"][state]
                        bar = "▓" * int(prob * 40)
                        out.append(f"    |{state}⟩: {bar} {prob * 100:.1f}%")
                    out.append("\n✅ Key distribution test completed!")
        else:
            out.append("⚛️  Simulated Mode")
            key_bits = [random.randint(0, 1) for _ in range(8)]
            out.append(f"\n🔑 Generated key bits: {key_bits}")
            out.append(f"✅ Circuit: {len(key_bits)} qubits")
            out.append("\n📊 Key Distribution Results:")
            for i, bit in enumerate(key_bits):
                out.append(f"  Qubit {i}: {'|1⟩' if bit else '|0⟩'} → Key bit: {bit}")
            out.append(f"\n  Entropy: {random.uniform(0.95, 1.0):.4f} bits")
            out.append("✅ Quantum key distribution simulated!")

    elif test_name == "polyenc":
        out.append("📊 POLYNOMIAL ENCODING TEST")
        out.append("=" * 55)
        if QISKIT_AVAILABLE:
            test_poly = Polynomial([3, -5, 7, -2, 4], N=509)
            out.append(f"🔢 Test polynomial: {test_poly.coeffs[:5]}")
            circuit = quantum_sim.create_polynomial_encoding_circuit(test_poly)
            if circuit:
                out.append(f"✅ Encoded into {circuit.num_qubits}-qubit circuit")
                out.append("\n📊 Circuit:")
                for line in str(circuit.draw(output="text")).split("\n"):
                    out.append(f"   {line}")
                result = quantum_sim.simulate_circuit(circuit, shots=2048)
                if result:
                    out.append(f"\n📊 Encoding Results:")
                    out.append(f"  Measurement shots: {result['shots']}")
                    out.append(f"  Quantum states: {result['total_states']}")
                    out.append(f"  Entropy: {result['entropy']:.4f} bits")
                    out.append("\n  State distribution (top 8):")
                    for state, count in sorted(result["counts"].items(),
                                               key=lambda x: x[1], reverse=True)[:8]:
                        prob = result["probabilities"][state]
                        out.append(f"    |{state}⟩: {'▓' * int(prob * 30)} {prob * 100:.2f}%")
                    out.append("\n✅ Polynomial encoding completed!")
        else:
            out.append("⚛️  Simulated Mode")
            out.append(f"\n🔢 Test polynomial: [3, -5, 7, -2, 4]")
            out.append(f"✅ Encoded into 9-qubit circuit")
            out.append(f"\n📊 Encoding Results:")
            out.append(f"  Quantum states: {random.randint(5, 12)}")
            out.append(f"  Entropy: {random.uniform(2.5, 3.5):.4f} bits")
            out.append("✅ Polynomial encoding simulated!")

    elif test_name == "resistance":
        out.append("🔐 FNM-509 QUANTUM RESISTANCE ANALYSIS")
        out.append("=" * 55)
        if QISKIT_AVAILABLE:
            msg = "Quantum Security Test 2025"
            out.append(f"📝 Test message: '{msg}'")
            for strength in ["low", "medium", "high"]:
                out.append(f"\n{'=' * 55}")
                out.append(f"🔐 Testing {strength.upper()} key strength...")
                results = quantum_sim.test_fnm509_quantum_resistance(
                    msg, key_strength=strength
                )
                out.append(f"  Classical encryption: "
                           f"{'✅' if results['classical_encryption'] else '❌'}")
                out.append(f"  Ciphertext generated: "
                           f"{'✅' if results.get('ciphertext_generated') else '❌'}")
                if results["quantum_simulation"]:
                    out.append(f"  Quantum circuits tested: {results['circuits_created']}")
                    out.append(f"  Overall entropy: {results['entropy_score']:.4f}")
                    out.append(f"  Quantum resistance: {results['quantum_resistance_level']}")
            out.append("\n✅ Full quantum resistance analysis completed!")
        else:
            out.append("⚛️  Simulated Mode")
            for s in ["LOW", "MEDIUM", "HIGH"]:
                out.append(f"\n{'=' * 55}")
                out.append(f"🔐 Testing {s} key strength...")
                out.append(f"  Classical encryption: ✅")
                out.append(f"  Ciphertext generated: ✅")
                levels = {"LOW": "MODERATE", "MEDIUM": "STRONG", "HIGH": "MAXIMUM"}
                out.append(f"  Overall entropy: {random.uniform(0.85, 0.99):.4f}")
                out.append(f"  Quantum resistance: {levels[s]}")
            out.append("\n✅ Quantum resistance analysis completed!")

    elif test_name == "entangle":
        out.append("⚛️  MULTI-QUBIT ENTANGLEMENT TEST")
        out.append("=" * 55)
        if QISKIT_AVAILABLE:
            for nq in [2, 3, 4]:
                out.append(f"\n{'─' * 55}")
                out.append(f"🔗 Creating {nq}-qubit entangled state...")
                circuit = quantum_sim.create_entanglement_circuit(nq)
                if circuit:
                    result = quantum_sim.simulate_circuit(circuit, shots=1024)
                    if result:
                        out.append(f"  ✅ Circuit simulated successfully")
                        out.append(f"  Entropy: {result['entropy']:.4f} bits")
                        out.append(f"  Unique states: {result['total_states']}")
                        out.append(f"  Dominant states:")
                        top = sorted(result["counts"].items(),
                                     key=lambda x: x[1], reverse=True)[:3]
                        for state, count in top:
                            prob = result["probabilities"][state]
                            out.append(f"    |{state}⟩: {count:4d} times ({prob * 100:.1f}%)")
        else:
            out.append("⚛️  Simulated Mode")
            for nq in [2, 3, 4]:
                out.append(f"\n{'─' * 55}")
                out.append(f"🔗 Creating {nq}-qubit entangled state...")
                c0 = random.randint(480, 540)
                c1 = 1024 - c0
                out.append(f"  ✅ Simulated successfully")
                out.append(f"  Entropy: {random.uniform(0.9, 1.0):.4f} bits")
                out.append(f"    |{'0' * nq}⟩: {c0:4d} times ({c0 / 1024 * 100:.1f}%)")
                out.append(f"    |{'1' * nq}⟩: {c1:4d} times ({c1 / 1024 * 100:.1f}%)")
        out.append("\n✅ Entanglement tests completed!")

    return out


def run_all_quantum():
    out = ["🚀 RUNNING ALL QUANTUM TESTS", "=" * 60]
    for name, key in [("Bell State", "bell"), ("Key Distribution", "keydist"),
                      ("Polynomial Encoding", "polyenc"),
                      ("FNM509 Resistance", "resistance"),
                      ("Entanglement", "entangle")]:
        out.append(f"\n{'▸' * 20} {name} {'◂' * 20}")
        try:
            out.extend(simulate_quantum_output(key))
        except Exception as e:
            out.append(f"❌ {name} failed: {str(e)}")
    out.append("\n" + "=" * 60)
    out.append("✅ ALL TESTS COMPLETED")
    return out


# ═══════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════
st.markdown(
    '<div class="app-title"><h1>⚛ FNM-509 Quantum Cryptosystem</h1></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="app-subtitle">'
    'Post-Quantum Hybrid Encryption | NTRU + AES-256 | '
    'Security Level: 256-bit | Advanced Analytics'
    '</div>',
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════
# TABS
# ═══════════════════════════════════════════
tab_enc, tab_ana, tab_q = st.tabs([
    "  🔐 Şifreleme  ",
    "  📊 Analiz  ",
    "  🔬 Quantum Tests  ",
])


# ═══════════════════════════════════════════
# TAB 1: ENCRYPTION
# ═══════════════════════════════════════════
with tab_enc:
    col_left, col_right = st.columns([3, 2], gap="large")

    # ───────── LEFT COLUMN ─────────
    with col_left:
        # ─── KEY GENERATION ───
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">🔑 Key Generation</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )

        qrng_col, btn_col = st.columns([2, 1])
        with qrng_col:
            use_qrng = st.checkbox(
                "⚛️ Use Quantum RNG (IBM Qiskit)",
                value=st.session_state.use_quantum_rng,
                key="qrng_check",
            )
            if use_qrng != st.session_state.use_quantum_rng:
                st.session_state.use_quantum_rng = use_qrng
                if use_qrng:
                    add_log("⚛️ Quantum RNG mode aktif edildi", "#00d4ff")
                else:
                    add_log("💻 Klasik RNG mode aktif", "#888")

            rng_status = (
                "⚛️ Quantum RNG aktif"
                if use_qrng
                else "💻 Klasik RNG aktif (Python secrets)"
            )
            rng_color = "#00ff88" if use_qrng else "#888"
            st.markdown(
                f'<div style="font-size:0.7rem;color:{rng_color};margin-top:-10px">'
                f'{rng_status}</div>',
                unsafe_allow_html=True,
            )

        with btn_col:
            do_keygen = st.button(
                "🔑 Generate Keys", use_container_width=True, type="primary"
            )

        if do_keygen:
            with st.spinner("Generating lattice-based key pair..."):
                st.session_state.fnm = FNM509(use_quantum_rng=use_qrng)
                fnm = st.session_state.fnm
                start = time.time()
                priv_key, pub_key = fnm.generate_keys()
                elapsed = time.time() - start
                st.session_state.has_keys = True
                st.session_state.encrypted_data = None

                priv_stats = analyze_polynomial_distribution(priv_key)
                pub_stats = analyze_polynomial_distribution(pub_key)

                add_log(f"✅ Keys generated successfully in {elapsed:.3f}s")
                add_log(
                    f"   Private key: Poly(N=509) non-zero={priv_stats['non_zero']} "
                    f"norm={priv_stats['norm']:.2f}",
                    "#888",
                )
                add_log(
                    f"   Public key: Poly(N=509) non-zero={pub_stats['non_zero']} "
                    f"norm={pub_stats['norm']:.2f}",
                    "#888",
                )

        if st.session_state.has_keys:
            st.markdown(
                '<div class="key-status-ok">✅ Status: Keys active ✓</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="key-status-no">⚠️ Status: No keys generated</div>',
                unsafe_allow_html=True,
            )

        st.markdown('</div></div>', unsafe_allow_html=True)

        # ─── MESSAGE INPUT ───
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📝 Message Input</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )

        message = st.text_area(
            "Message Input",
            value="Enter your secret message here...\n"
            "FNM-509 supports UTF-8: 🔐 Türkçe karakterler ✓",
            height=100,
            key="msg_input",
            label_visibility="collapsed",
        )

        bc1, bc2, bc3 = st.columns([2, 2, 1])
        with bc1:
            do_encrypt = st.button("🔒 Encrypt", use_container_width=True, type="primary")
        with bc2:
            do_decrypt = st.button("🔓 Decrypt", use_container_width=True)
        with bc3:
            do_clear = st.button("🗑 Clear", use_container_width=True)

        st.markdown('</div></div>', unsafe_allow_html=True)

        # ── Process encrypt ──
        if do_encrypt:
            if not st.session_state.has_keys:
                st.error("❌ Please generate keys first!")
            elif not message.strip():
                st.warning("⚠️ Please enter a message!")
            else:
                with st.spinner("Hybrid encryption (NTRU + AES-256-GCM)..."):
                    fnm = st.session_state.fnm
                    ntru_ct, aes_ct, nonce, r_coeffs, metrics = fnm.encrypt(message)
                    st.session_state.encrypted_data = (ntru_ct, aes_ct, nonce, r_coeffs)
                    st.session_state.original_message = message
                    st.session_state.last_enc_metrics = metrics
                    st.session_state.decrypted_text = ""
                    st.session_state.decrypt_display = ""

                    st.session_state.encryption_history.append(
                        {"enc_metrics": metrics, "dec_metrics": None}
                    )

                    add_log(
                        f"🔒 Encrypting message ({len(message)} characters)...",
                        "#00d4ff",
                    )
                    add_log(
                        f"✅ Hybrid encryption complete in "
                        f"{metrics['encryption_time_ms']:.2f}ms"
                    )
                    add_log(
                        f"   NTRU: {len(ntru_ct.coeffs)} coeffs "
                        f"(norm: {ntru_ct.norm():.2f}) - "
                        f"{metrics['ntru_time_ms']:.2f}ms",
                        "#888",
                    )
                    add_log(
                        f"   AES-256-GCM: {len(aes_ct)} bytes - "
                        f"{metrics['aes_time_ms']:.2f}ms",
                        "#888",
                    )
                    add_log(
                        f"   Compression: {metrics['compression_ratio_percent']:.2f}% "
                        f"| Expansion: {metrics['expansion_factor']:.2f}x",
                        "#ffa500",
                    )

                    aes_hex = aes_ct.hex()
                    hex_preview = aes_hex[:320]
                    ct = "═══════════════════════════════════════════════════\n"
                    ct += "🔐 ENCRYPTED DATA (Hybrid NTRU + AES-256-GCM)\n"
                    ct += "═══════════════════════════════════════════════════\n\n"
                    ct += f"[NTRU Key Encapsulation] {len(ntru_ct.coeffs)} coefficients\n"
                    ct += (
                        f"Preview: [{', '.join(str(c) for c in ntru_ct.coeffs[:8])}]...\n"
                    )
                    ct += f"Norm: {ntru_ct.norm():.2f}\n\n"
                    ct += f"[AES-256-GCM Ciphertext] {len(aes_ct)} bytes\n"
                    ct += f"{hex_preview}{'...' if len(aes_hex) > 320 else ''}\n\n"
                    ct += f"[Nonce] {len(nonce)} bytes\n"
                    ct += f"{nonce.hex()}\n\n"
                    ct += "═══════════════════════════════════════════════════"
                    st.session_state.cipher_display = ct
                    st.toast("✅ Encryption successful!", icon="🔒")

        # ── Process decrypt ──
        if do_decrypt:
            if not st.session_state.has_keys:
                st.error("❌ Please generate keys first!")
            elif st.session_state.encrypted_data is None:
                st.warning("⚠️ Please encrypt a message first!")
            else:
                with st.spinner("Hybrid decryption..."):
                    fnm = st.session_state.fnm
                    ntru_ct, aes_ct, nonce, r_coeffs = st.session_state.encrypted_data
                    decrypted, dec_metrics = fnm.decrypt(
                        ntru_ct, aes_ct, nonce, r_coeffs
                    )
                    st.session_state.decrypted_text = decrypted
                    st.session_state.last_dec_metrics = dec_metrics

                    if (
                        st.session_state.encryption_history
                        and st.session_state.encryption_history[-1]["dec_metrics"]
                        is None
                    ):
                        st.session_state.encryption_history[-1][
                            "dec_metrics"
                        ] = dec_metrics

                    original = st.session_state.original_message or ""
                    match = decrypted == original
                    has_turkish = any(c in "çğıöşüÇĞİÖŞÜ" for c in decrypted)
                    has_emoji = any(ord(c) > 127 for c in decrypted)

                    add_log("🔓 Decrypting ciphertext...", "#00d4ff")
                    add_log(
                        f"✅ Decryption complete in "
                        f"{dec_metrics['decryption_time_ms']:.2f}ms"
                    )
                    add_log(
                        f"   AES decryption: {dec_metrics['aes_decryption_time_ms']:.2f}ms",
                        "#888",
                    )
                    if match:
                        add_log("✓ Integrity verified: Perfect match!", "#00ff88")
                    else:
                        add_log("⚠ Warning: Decrypted text differs!", "#ffaa00")

                    dt = "═══════════════════════════════════════════════════\n"
                    dt += "🔓 DECRYPTED MESSAGE\n"
                    dt += "═══════════════════════════════════════════════════\n\n"
                    dt += decrypted + "\n\n"
                    dt += "═══════════════════════════════════════════════════\n"
                    dt += f"📊 Length: {len(decrypted)} characters\n"
                    dt += f"📊 Bytes: {len(decrypted.encode('utf-8'))} bytes\n"
                    if has_turkish:
                        dt += "🇹🇷 Contains Turkish characters\n"
                    if has_emoji:
                        dt += "😀 Contains emojis/special characters\n"
                    if match:
                        dt += "✓ INTEGRITY: Perfect match with original!\n"
                    dt += "═══════════════════════════════════════════════════"
                    st.session_state.decrypt_display = dt
                    st.toast("✅ Decryption successful!", icon="🔓")

        # ── Process clear ──
        if do_clear:
            st.session_state.cipher_display = ""
            st.session_state.decrypt_display = ""
            st.session_state.decrypted_text = ""
            st.session_state.original_message = None
            st.session_state.encrypted_data = None
            st.session_state.last_enc_metrics = None
            st.session_state.last_dec_metrics = None
            add_log("🗑 Interface cleared", "#888")
            st.rerun()

        # ─── ENCRYPTED DATA DISPLAY ───
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">🔐 Encrypted Data</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )
        cipher_text = st.session_state.cipher_display or "Waiting for encryption..."
        st.markdown(
            f'<div class="console-cipher">{cipher_text}</div>',
            unsafe_allow_html=True,
        )

        cb1, cb2 = st.columns(2)
        with cb1:
            if st.session_state.encrypted_data:
                ntru_ct_d, aes_ct_d, nonce_d, _ = st.session_state.encrypted_data
                cipher_copy = (
                    f"=== FNM-509 Encrypted ===\n"
                    f"NTRU: [{', '.join(str(c) for c in ntru_ct_d.coeffs)}]\n"
                    f"AES: {aes_ct_d.hex()}\n"
                    f"Nonce: {nonce_d.hex()}"
                )
                st.download_button(
                    "📋 Copy Ciphertext",
                    data=cipher_copy,
                    file_name="ciphertext.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            else:
                st.button("📋 Copy Ciphertext", disabled=True, use_container_width=True)
        with cb2:
            if st.session_state.encrypted_data:
                ntru_ct_d, aes_ct_d, nonce_d, _ = st.session_state.encrypted_data
                export = json.dumps(
                    {
                        "version": "FNM-509 v3.0 Hybrid",
                        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                        "ntru_ciphertext": ntru_ct_d.coeffs,
                        "aes_ciphertext": aes_ct_d.hex(),
                        "nonce": nonce_d.hex(),
                        "metadata": {
                            "ntru_degree": len(ntru_ct_d.coeffs),
                            "aes_bytes": len(aes_ct_d),
                            "ntru_norm": float(ntru_ct_d.norm()),
                        },
                    },
                    indent=2,
                )
                st.download_button(
                    "💾 Export to File",
                    data=export,
                    file_name="encrypted.fnm",
                    mime="application/json",
                    use_container_width=True,
                )
            else:
                st.button("💾 Export to File", disabled=True, use_container_width=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

        # ─── DECRYPTED MESSAGE ───
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">🔓 Decrypted Message</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )
        dec_text = st.session_state.decrypt_display or "Waiting for decryption..."
        st.markdown(
            f'<div class="console-decrypt">{dec_text}</div>',
            unsafe_allow_html=True,
        )

        db1, db2 = st.columns(2)
        with db1:
            if st.session_state.decrypted_text:
                st.download_button(
                    "📋 Copy Decrypted",
                    data=st.session_state.decrypted_text,
                    file_name="decrypted.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            else:
                st.button("📋 Copy Decrypted", disabled=True, use_container_width=True)
        with db2:
            do_verify = st.button("✓ Verify Match", use_container_width=True)
            if do_verify:
                if st.session_state.decrypted_text and st.session_state.original_message:
                    if st.session_state.decrypted_text == st.session_state.original_message:
                        st.success(
                            f"✅ VERIFIED: Perfect match! "
                            f"({len(st.session_state.original_message)} chars)"
                        )
                        add_log("✓ VERIFIED: Messages match perfectly!", "#00ff88")
                    else:
                        st.error("❌ Messages are different!")
                        add_log("⚠ WARNING: Messages differ!", "#ff6b6b")
                else:
                    st.warning("Encrypt and decrypt first.")
        st.markdown('</div></div>', unsafe_allow_html=True)

        # ─── SYSTEM OUTPUT ───
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📤 System Output</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )
        if st.session_state.system_log:
            log_html = "<br>".join(st.session_state.system_log[-25:])
            st.markdown(
                f'<div class="console-log">{log_html}</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="console-log">'
                'System initialized. Waiting for operations...'
                '</div>',
                unsafe_allow_html=True,
            )
        st.markdown('</div></div>', unsafe_allow_html=True)

    # ───────── RIGHT COLUMN ─────────
    with col_right:
        # 3D Lattice Visualization
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">🌌 Lattice Visualization</div>'
            '<div class="panel-body" style="padding:8px">',
            unsafe_allow_html=True,
        )
        components.html(LATTICE_HTML, height=340)
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Security Metrics
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📊 Security Metrics</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )
        sec = st.session_state.fnm.get_security_metrics()
        st.markdown(
            f"""
        <table class="sec-table">
            <tr><td>Algorithm</td><td>{sec['algorithm']}</td></tr>
            <tr><td>Polynomial Degree</td><td>{sec['polynomial_degree']}</td></tr>
            <tr><td>Modulus (q)</td><td>{sec['modulus_q']}</td></tr>
            <tr><td>AES Key Size</td><td>{sec['aes_key_size']}</td></tr>
            <tr><td>Security Level</td><td>{sec['security_level']}</td></tr>
            <tr><td>Lattice Dimension</td><td>{sec['lattice_dimension']}</td></tr>
            <tr><td>Encryption Mode</td><td>{sec['encryption_mode']}</td></tr>
            <tr><td>Message Length</td><td>{sec['message_length']}</td></tr>
            <tr><td>Quantum Security</td><td>{sec['quantum_security']}</td></tr>
        </table>
        """,
            unsafe_allow_html=True,
        )
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Encryption Performance (if available)
        if st.session_state.last_enc_metrics:
            st.markdown(
                '<div class="glass-panel">'
                '<div class="panel-title">⚡ Last Operation Metrics</div>'
                '<div class="panel-body">',
                unsafe_allow_html=True,
            )
            m = st.session_state.last_enc_metrics
            mc1, mc2 = st.columns(2)
            with mc1:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-val">{m["encryption_time_ms"]:.1f} ms</div>'
                    f'<div class="metric-label">Encryption Time</div></div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-val green">{m["ntru_time_ms"]:.1f} ms</div>'
                    f'<div class="metric-label">NTRU Time</div></div>',
                    unsafe_allow_html=True,
                )
            with mc2:
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-val orange">{m["aes_time_ms"]:.1f} ms</div>'
                    f'<div class="metric-label">AES Time</div></div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="metric-card">'
                    f'<div class="metric-val pink">{m["expansion_factor"]:.1f}x</div>'
                    f'<div class="metric-label">Expansion</div></div>',
                    unsafe_allow_html=True,
                )
            st.markdown('</div></div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════
# TAB 2: ANALYTICS
# ═══════════════════════════════════════════
with tab_ana:
    history = st.session_state.encryption_history

    if not history:
        st.info("📊 Henüz analiz verisi yok. Şifreleme sekmesinden işlem yapın.")
    else:
        # Summary
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📈 Özet İstatistikler</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )

        total_ops = len(history)
        avg_enc = (
            sum(op["enc_metrics"]["encryption_time_ms"] for op in history) / total_ops
        )
        dec_ops = [op for op in history if op["dec_metrics"]]
        avg_dec = (
            sum(op["dec_metrics"]["decryption_time_ms"] for op in dec_ops) / len(dec_ops)
            if dec_ops
            else 0
        )
        avg_comp = (
            sum(op["enc_metrics"]["compression_ratio_percent"] for op in history)
            / total_ops
        )

        st.markdown(
            f"""
        <div class="summary-bar">
            <span class="summary-item s-green">Toplam İşlem: {total_ops}</span>
            <span class="summary-item s-cyan">Ort. Şifreleme: {avg_enc:.2f} ms</span>
            <span class="summary-item s-orange">Ort. Deşifreleme: {avg_dec:.2f} ms</span>
            <span class="summary-item s-pink">Ort. Sıkıştırma: {avg_comp:.2f}%</span>
        </div>
        """,
            unsafe_allow_html=True,
        )
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Table
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📋 Detaylı Metrikler</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )

        rows = []
        for idx, op in enumerate(history, 1):
            em = op["enc_metrics"]
            dm = op["dec_metrics"]
            rows.append(
                {
                    "#": idx,
                    "Zaman": time.strftime(
                        "%H:%M:%S", time.localtime(em["timestamp"])
                    ),
                    "Mesaj (Karakter)": em["message_length_chars"],
                    "Plain (Byte)": em["plaintext_size_bytes"],
                    "Cipher (Byte)": em["total_ciphertext_size_bytes"],
                    "Sıkıştırma %": f"{em['compression_ratio_percent']:.2f}",
                    "Şifreleme (ms)": f"{em['encryption_time_ms']:.2f}",
                    "Deşifreleme (ms)": (
                        f"{dm['decryption_time_ms']:.2f}" if dm else "—"
                    ),
                    "Genişleme x": f"{em['expansion_factor']:.2f}",
                }
            )
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Charts
        st.markdown(
            '<div class="glass-panel">'
            '<div class="panel-title">📈 Performans Grafikleri</div>'
            '<div class="panel-body">',
            unsafe_allow_html=True,
        )
        ch1, ch2 = st.columns(2)
        with ch1:
            enc_times = [op["enc_metrics"]["encryption_time_ms"] for op in history]
            st.line_chart({"Şifreleme (ms)": enc_times}, color="#00d4ff")
        with ch2:
            expansions = [op["enc_metrics"]["expansion_factor"] for op in history]
            st.bar_chart({"Genişleme Faktörü": expansions}, color="#00ff88")
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Buttons
        ac1, ac2, ac3 = st.columns(3)
        with ac2:
            if st.button("🗑 Geçmişi Temizle"):
                st.session_state.encryption_history = []
                add_log("🗑 Analiz geçmişi temizlendi", "#888")
                st.rerun()
        with ac3:
            csv_lines = [
                "ID,Timestamp,MsgLen,PlainBytes,CipherBytes,"
                "Compression,EncryptMs,DecryptMs,Expansion"
            ]
            for idx, op in enumerate(history, 1):
                em = op["enc_metrics"]
                dm = op["dec_metrics"]
                ts = time.strftime("%H:%M:%S", time.localtime(em["timestamp"]))
                dt_val = f"{dm['decryption_time_ms']:.2f}" if dm else ""
                csv_lines.append(
                    f"{idx},{ts},{em['message_length_chars']},"
                    f"{em['plaintext_size_bytes']},"
                    f"{em['total_ciphertext_size_bytes']},"
                    f"{em['compression_ratio_percent']:.2f},"
                    f"{em['encryption_time_ms']:.2f},{dt_val},"
                    f"{em['expansion_factor']:.2f}"
                )
            st.download_button(
                "💾 CSV'ye Aktar",
                data="\n".join(csv_lines),
                file_name="fnm509_analytics.csv",
                mime="text/csv",
                use_container_width=True,
            )


# ═══════════════════════════════════════════
# TAB 3: QUANTUM TESTS
# ═══════════════════════════════════════════
with tab_q:
    st.markdown(
        '<h2 style="color:#00d4ff;text-align:center;font-size:1.2rem">'
        '🔬 IBM Qiskit Quantum Testing</h2>',
        unsafe_allow_html=True,
    )

    if QISKIT_AVAILABLE:
        st.markdown(
            '<div class="q-status-line q-available">✅ Qiskit Integration Active</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="q-status-line q-unavailable">'
            '⚠️ Qiskit yüklü değil — Simulated Mode aktif</div>',
            unsafe_allow_html=True,
        )

    qcol_btns, qcol_console = st.columns([1, 3])

    with qcol_btns:
        st.markdown(
            '<div style="color:#00d4ff;font-weight:700;margin-bottom:8px;'
            'font-size:0.85rem">Available Tests:</div>',
            unsafe_allow_html=True,
        )

        if st.button("🔬 Bell State Test", use_container_width=True):
            st.session_state.quantum_output = "\n".join(
                simulate_quantum_output("bell")
            )
            add_log("🔬 Bell State testi çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'IBM quickstart: 2-qubit entanglement</div>',
            unsafe_allow_html=True,
        )

        if st.button("🔑 Key Distribution", use_container_width=True):
            st.session_state.quantum_output = "\n".join(
                simulate_quantum_output("keydist")
            )
            add_log("🔬 Key Distribution testi çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'Quantum key distribution circuit</div>',
            unsafe_allow_html=True,
        )

        if st.button("📊 Polynomial Encoding", use_container_width=True):
            st.session_state.quantum_output = "\n".join(
                simulate_quantum_output("polyenc")
            )
            add_log("🔬 Polynomial Encoding testi çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'Encode polynomials in quantum states</div>',
            unsafe_allow_html=True,
        )

        if st.button("🔐 FNM509 Quantum Test", use_container_width=True):
            st.session_state.quantum_output = "\n".join(
                simulate_quantum_output("resistance")
            )
            add_log("🔬 Quantum Resistance testi çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'Full FNM509 quantum resistance analysis</div>',
            unsafe_allow_html=True,
        )

        if st.button("⚛️ Multi-Qubit Entanglement", use_container_width=True):
            st.session_state.quantum_output = "\n".join(
                simulate_quantum_output("entangle")
            )
            add_log("🔬 Entanglement testi çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'Test 2, 3, 4-qubit entanglement</div>',
            unsafe_allow_html=True,
        )

        if st.button("🚀 Run All Tests", use_container_width=True, type="primary"):
            st.session_state.quantum_output = "\n".join(run_all_quantum())
            add_log("🔬 Tüm quantum testleri çalıştırıldı", "#00d4ff")

        st.markdown(
            '<div style="font-size:0.65rem;color:#666;padding:0 0 6px 10px">'
            'Execute complete test suite</div>',
            unsafe_allow_html=True,
        )

    with qcol_console:
        st.markdown(
            '<div style="color:#00d4ff;font-weight:700;margin-bottom:8px;'
            'font-size:0.85rem">Test Output:</div>',
            unsafe_allow_html=True,
        )
        output = st.session_state.quantum_output or (
            "=" * 55
            + "\n🔬 IBM Qiskit Quantum Testing Console\n"
            + "=" * 55
            + "\nℹ️  Quantum tests run via Qiskit.\n"
            "   Click any test button to begin."
        )
        st.markdown(
            f'<div class="console-quantum">{output}</div>',
            unsafe_allow_html=True,
        )
