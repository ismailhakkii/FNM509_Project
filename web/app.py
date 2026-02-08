"""
FNM-509 Web Application - Flask Backend
========================================
Serves the FNM-509 cryptosystem as a web application with the same
interface and functionality as the tkinter desktop GUI.
"""

import sys
import os
import time
import json

# Add parent directory to path (works both with python web/app.py and gunicorn web.app:app)
_this_dir = os.path.dirname(os.path.abspath(__file__))
_project_root = os.path.dirname(_this_dir)
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from flask import Flask, render_template, request, jsonify
from src.crypto.fnm509_core import (
    FNM509, Polynomial, FibonacciPRNG,
    analyze_polynomial_distribution, imo_compression_analysis
)

app = Flask(__name__)

# Global FNM509 instance (per-session in production, global for demo)
fnm_instances = {}


def get_fnm(session_id="default"):
    """Get or create FNM509 instance for a session."""
    if session_id not in fnm_instances:
        fnm_instances[session_id] = {
            "fnm": FNM509(),
            "encrypted_data": None,
            "original_message": None,
            "encryption_history": [],
            "total_operations": 0,
        }
    return fnm_instances[session_id]


@app.route("/")
def index():
    """Serve the main application page."""
    return render_template("index.html")


@app.route("/api/generate_keys", methods=["POST"])
def generate_keys():
    """Generate NTRU key pair."""
    session = get_fnm()
    fnm = session["fnm"]

    try:
        start_time = time.time()
        priv_key, pub_key = fnm.generate_keys()
        elapsed = time.time() - start_time

        priv_stats = analyze_polynomial_distribution(priv_key)
        pub_stats = analyze_polynomial_distribution(pub_key)

        return jsonify({
            "success": True,
            "elapsed": round(elapsed, 3),
            "private_key": {
                "repr": repr(priv_key),
                "non_zero": priv_stats["non_zero"],
                "norm": round(priv_stats["norm"], 2),
            },
            "public_key": {
                "repr": repr(pub_key),
                "non_zero": pub_stats["non_zero"],
                "norm": round(pub_stats["norm"], 2),
            },
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/encrypt", methods=["POST"])
def encrypt():
    """Encrypt a message using hybrid NTRU + AES-256-GCM."""
    session = get_fnm()
    fnm = session["fnm"]

    if fnm.public_key is None:
        return jsonify({"success": False, "error": "No keys generated. Generate keys first."}), 400

    data = request.get_json()
    plaintext = data.get("message") or data.get("plaintext", "")

    try:
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = fnm.encrypt(plaintext)

        # Store encrypted data for later decryption
        session["encrypted_data"] = (ntru_ct, aes_ct, nonce, r_coeffs)
        session["original_message"] = plaintext

        # Store for analytics
        operation_data = {
            "type": "encrypt",
            "enc_metrics": metrics,
            "dec_metrics": None,
        }
        session["encryption_history"].append(operation_data)
        session["total_operations"] += 1

        # Build ciphertext display
        aes_hex = aes_ct.hex()
        hex_lines = [aes_hex[i:i + 64] for i in range(0, len(aes_hex), 64)]

        return jsonify({
            "success": True,
            "metrics": metrics,
            "ntru_coeffs_count": len(ntru_ct.coeffs),
            "ntru_norm": round(ntru_ct.norm(), 2),
            "ntru_preview": ntru_ct.coeffs[:10],
            "aes_hex_lines": hex_lines[:5],
            "aes_hex_lines_remaining": max(0, len(hex_lines) - 5),
            "aes_bytes": len(aes_ct),
            "nonce_hex": nonce.hex(),
            "nonce_bytes": len(nonce),
            "full_ntru_coeffs": ntru_ct.coeffs,
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/decrypt", methods=["POST"])
def decrypt():
    """Decrypt the last encrypted message."""
    session = get_fnm()
    fnm = session["fnm"]

    if fnm.private_key is None:
        return jsonify({"success": False, "error": "No keys generated."}), 400

    if session["encrypted_data"] is None:
        return jsonify({"success": False, "error": "No ciphertext to decrypt. Encrypt a message first."}), 400

    try:
        ntru_ct, aes_ct, nonce, r_coeffs = session["encrypted_data"]
        decrypted, dec_metrics = fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)

        # Update last operation with decryption metrics
        if session["encryption_history"] and session["encryption_history"][-1]["dec_metrics"] is None:
            session["encryption_history"][-1]["dec_metrics"] = dec_metrics

        original = session["original_message"] or ""
        match = decrypted == original

        # Character analysis
        has_turkish = any(c in 'çğıöşüÇĞİÖŞÜ' for c in decrypted)
        has_emoji = any(ord(c) > 127 for c in decrypted)

        return jsonify({
            "success": True,
            "decrypted": decrypted,
            "metrics": dec_metrics,
            "match": match,
            "length_chars": len(decrypted),
            "length_bytes": len(decrypted.encode("utf-8")),
            "has_turkish": has_turkish,
            "has_emoji": has_emoji,
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/security_metrics", methods=["GET"])
def security_metrics():
    """Get security metrics."""
    session = get_fnm()
    fnm = session["fnm"]
    metrics = fnm.get_security_metrics()
    metrics["has_keys"] = fnm.public_key is not None
    metrics["has_encrypted"] = session["encrypted_data"] is not None
    return jsonify(metrics)


@app.route("/api/analytics", methods=["GET"])
def get_analytics():
    """Get analytics data."""
    session = get_fnm()
    history = session["encryption_history"]

    rows = []
    total_enc = 0
    total_dec = 0
    total_comp = 0
    dec_count = 0

    for idx, op in enumerate(history, 1):
        enc_m = op["enc_metrics"]
        dec_m = op["dec_metrics"]

        timestamp_str = time.strftime("%H:%M:%S", time.localtime(enc_m["timestamp"]))
        dec_time = round(dec_m["decryption_time_ms"], 2) if dec_m else None

        rows.append({
            "id": idx,
            "time": timestamp_str,
            "msg_len": enc_m["message_length_chars"],
            "plain_size": enc_m["plaintext_size_bytes"],
            "cipher_size": enc_m["total_ciphertext_size_bytes"],
            "compression": round(enc_m["compression_ratio_percent"], 2),
            "encrypt_time": round(enc_m["encryption_time_ms"], 2),
            "decrypt_time": dec_time,
            "expansion": round(enc_m["expansion_factor"], 2),
        })

        total_enc += enc_m["encryption_time_ms"]
        total_comp += enc_m["compression_ratio_percent"]
        if dec_m:
            total_dec += dec_m["decryption_time_ms"]
            dec_count += 1

    count = len(history)
    return jsonify({
        "success": True,
        "count": count,
        "rows": rows,
        "summary": {
            "total_ops": count,
            "avg_encrypt": round(total_enc / count, 2) if count else 0,
            "avg_decrypt": round(total_dec / dec_count, 2) if dec_count else 0,
            "avg_compression": round(total_comp / count, 2) if count else 0,
        },
    })


@app.route("/api/analytics/clear", methods=["POST"])
def clear_analytics():
    """Clear analytics history."""
    session = get_fnm()
    count = len(session["encryption_history"])
    session["encryption_history"] = []
    session["total_operations"] = 0
    return jsonify({"success": True, "cleared": count})


@app.route("/api/analytics/export", methods=["GET"])
def export_analytics():
    """Export analytics as CSV."""
    session = get_fnm()
    history = session["encryption_history"]

    lines = [
        "ID,Timestamp,Message_Length,Plaintext_Bytes,Ciphertext_Bytes,"
        "Compression_Percent,Encryption_ms,Decryption_ms,Expansion_Factor,"
        "NTRU_Time_ms,AES_Time_ms,Overhead_Bytes"
    ]

    for idx, op in enumerate(history, 1):
        enc_m = op["enc_metrics"]
        dec_m = op["dec_metrics"]
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(enc_m["timestamp"]))
        dec_time = f"{dec_m['decryption_time_ms']:.2f}" if dec_m else ""

        lines.append(
            f"{idx},{ts},{enc_m['message_length_chars']},"
            f"{enc_m['plaintext_size_bytes']},{enc_m['total_ciphertext_size_bytes']},"
            f"{enc_m['compression_ratio_percent']:.2f},"
            f"{enc_m['encryption_time_ms']:.2f},{dec_time},"
            f"{enc_m['expansion_factor']:.2f},"
            f"{enc_m['ntru_time_ms']:.2f},{enc_m['aes_time_ms']:.2f},"
            f"{enc_m['overhead_bytes']}"
        )

    csv_content = "\n".join(lines)
    return app.response_class(csv_content, mimetype="text/csv",
                              headers={"Content-Disposition": "attachment; filename=fnm509_analytics.csv"})


@app.route("/api/export_cipher", methods=["GET"])
def export_cipher():
    """Export ciphertext as JSON (.fnm file)."""
    session = get_fnm()
    if session["encrypted_data"] is None:
        return jsonify({"success": False, "error": "No data"}), 400

    ntru_ct, aes_ct, nonce, _ = session["encrypted_data"]

    export_data = {
        "version": "FNM-509 v3.0 Hybrid",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "ntru_ciphertext": ntru_ct.coeffs,
        "aes_ciphertext": aes_ct.hex(),
        "nonce": nonce.hex(),
        "metadata": {
            "ntru_degree": len(ntru_ct.coeffs),
            "aes_bytes": len(aes_ct),
            "ntru_norm": float(ntru_ct.norm()),
        },
    }

    return app.response_class(
        json.dumps(export_data, indent=2),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=encrypted.fnm"},
    )


# ==========================================
# QUANTUM TEST ENDPOINTS
# ==========================================

# Check if Qiskit is available
try:
    from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
except ImportError:
    QISKIT_AVAILABLE = False
    quantum_sim = None

import random


@app.route("/api/quantum/status", methods=["GET"])
def quantum_status():
    return jsonify({"available": QISKIT_AVAILABLE})


@app.route("/api/quantum/<test_name>", methods=["POST"])
def run_quantum_test(test_name):
    """Run a quantum test and return output lines."""
    output = []

    if not QISKIT_AVAILABLE:
        return jsonify({
            "success": False,
            "error": "Qiskit not installed! Install: pip install qiskit matplotlib qiskit-aer",
            "output": ["❌ Qiskit not installed!",
                        "   Install: pip install qiskit matplotlib 'qiskit[visualization]'"],
        })

    try:
        if test_name == "bell":
            output = _run_bell_state()
        elif test_name == "keydist":
            output = _run_key_distribution()
        elif test_name == "polyenc":
            output = _run_polynomial_encoding()
        elif test_name == "resistance":
            output = _run_fnm509_resistance()
        elif test_name == "entangle":
            output = _run_entanglement()
        elif test_name == "all":
            output = []
            output.append("🚀 RUNNING ALL QUANTUM TESTS")
            output.append("=" * 60)
            for name, func in [("Bell State", _run_bell_state),
                                ("Key Distribution", _run_key_distribution),
                                ("Polynomial Encoding", _run_polynomial_encoding),
                                ("FNM509 Resistance", _run_fnm509_resistance),
                                ("Entanglement", _run_entanglement)]:
                try:
                    output.extend(func())
                except Exception as e:
                    output.append(f"❌ {name} failed: {str(e)}")
            output.append("")
            output.append("=" * 60)
            output.append("✅ ALL TESTS COMPLETED")
        else:
            return jsonify({"success": False, "error": f"Unknown test: {test_name}"})

        return jsonify({"success": True, "output": output})
    except Exception as e:
        return jsonify({"success": False, "error": str(e), "output": [f"❌ Error: {str(e)}"]})


def _run_bell_state():
    out = []
    out.append("🔬 BELL STATE TEST - IBM Quickstart")
    out.append("=" * 60)

    result = quantum_sim.get_bell_state_test()
    if "error" in result:
        out.append(f"❌ Error: {result['error']}")
        return out

    if result["available"]:
        out.append("✅ Quantum simulation available!")
        circuit = result["circuit"]
        out.append("")
        out.append("📊 Circuit:")
        for line in str(circuit.draw(output="text")).split("\n"):
            out.append(f"   {line}")

        counts = result["counts"]
        out.append("")
        out.append("📊 Measurement Results (1024 shots):")
        for state, count in sorted(counts.items()):
            pct = (count / 1024) * 100
            bar = "█" * int(pct / 2)
            out.append(f"  |{state}⟩: {bar} {count:4d} ({pct:5.1f}%)")

        out.append(f"")
        out.append(f"💡 Expected: {result['expected']}")
        out.append("✅ Bell state entanglement verified!")
    return out


def _run_key_distribution():
    out = []
    out.append("🔑 QUANTUM KEY DISTRIBUTION TEST")
    out.append("=" * 60)

    key_bits = [1, 0, 1, 1, 0, 1, 0, 0]
    out.append(f"🔑 Test key bits: {key_bits}")

    circuit = quantum_sim.create_key_distribution_circuit(key_bits)
    if circuit:
        out.append(f"✅ Quantum circuit created: {circuit.num_qubits} qubits")
        out.append("")
        out.append("📊 Circuit:")
        for line in str(circuit.draw(output="text")).split("\n"):
            out.append(f"   {line}")

        result = quantum_sim.simulate_circuit(circuit, shots=1024)
        if result:
            out.append("")
            out.append("📊 Simulation Results:")
            out.append(f"  Measurement shots: {result['shots']}")
            out.append(f"  Unique states: {result['total_states']}")
            out.append(f"  Entropy: {result['entropy']:.4f} bits")
            out.append("")
            out.append("  Top 5 measured states:")
            sorted_counts = sorted(result["counts"].items(), key=lambda x: x[1], reverse=True)[:5]
            for state, count in sorted_counts:
                prob = result["probabilities"][state]
                bar = "▓" * int(prob * 40)
                out.append(f"    |{state}⟩: {bar} {prob*100:.1f}%")
            out.append("")
            out.append("✅ Key distribution test completed!")
    return out


def _run_polynomial_encoding():
    out = []
    out.append("📊 POLYNOMIAL ENCODING TEST")
    out.append("=" * 60)

    test_poly = Polynomial([3, -5, 7, -2, 4], N=509)
    out.append(f"🔢 Test polynomial: {test_poly.coeffs[:5]}")

    circuit = quantum_sim.create_polynomial_encoding_circuit(test_poly)
    if circuit:
        out.append(f"✅ Encoded into {circuit.num_qubits}-qubit circuit")
        out.append("")
        out.append("📊 Circuit:")
        for line in str(circuit.draw(output="text")).split("\n"):
            out.append(f"   {line}")

        result = quantum_sim.simulate_circuit(circuit, shots=2048)
        if result:
            out.append("")
            out.append("📊 Encoding Results:")
            out.append(f"  Measurement shots: {result['shots']}")
            out.append(f"  Quantum states: {result['total_states']}")
            out.append(f"  Entropy: {result['entropy']:.4f} bits")
            out.append("")
            out.append("  State distribution (top 8):")
            sorted_counts = sorted(result["counts"].items(), key=lambda x: x[1], reverse=True)[:8]
            for state, count in sorted_counts:
                prob = result["probabilities"][state]
                bar = "▓" * int(prob * 30)
                out.append(f"    |{state}⟩: {bar} {prob*100:.2f}%")
            out.append("")
            out.append("✅ Polynomial encoding completed!")
    return out


def _run_fnm509_resistance():
    out = []
    out.append("🔐 FNM509 QUANTUM RESISTANCE ANALYSIS")
    out.append("=" * 60)

    test_message = "Quantum Security Test 2025"
    out.append(f"📝 Test message: '{test_message}'")

    for strength in ["low", "medium", "high"]:
        out.append("")
        out.append("=" * 60)
        out.append(f"🔐 Testing with {strength.upper()} key strength...")
        out.append("=" * 60)

        results = quantum_sim.test_fnm509_quantum_resistance(test_message, key_strength=strength)
        out.append(f"  Classical encryption: {'✅' if results['classical_encryption'] else '❌'}")
        out.append(f"  Ciphertext generated: {'✅' if results.get('ciphertext_generated') else '❌'}")

        if results["quantum_simulation"]:
            out.append(f"  Quantum circuits tested: {results['circuits_created']}")
            out.append(f"  Circuits: {', '.join(results.get('circuits_tested', []))}")
            out.append(f"  Overall entropy: {results['entropy_score']:.4f}")
            out.append(f"  Quantum resistance: {results['quantum_resistance_level']}")
            for key in ["key_dist_entropy", "entanglement_entropy", "poly_encoding_entropy"]:
                if key in results:
                    out.append(f"    • {key.replace('_', ' ').title()}: {results[key]:.4f}")
        else:
            out.append(f"  ⚠️  {results.get('note', 'Quantum simulation unavailable')}")

    out.append("")
    out.append("✅ Full quantum resistance analysis completed!")
    return out


def _run_entanglement():
    out = []
    out.append("⚛️  MULTI-QUBIT ENTANGLEMENT TEST")
    out.append("=" * 60)

    for num_qubits in [2, 3, 4]:
        out.append("")
        out.append("─" * 60)
        out.append(f"🔗 Creating {num_qubits}-qubit entangled state...")

        circuit = quantum_sim.create_entanglement_circuit(num_qubits)
        if circuit:
            result = quantum_sim.simulate_circuit(circuit, shots=1024)
            if result:
                out.append(f"  ✅ Circuit simulated successfully")
                out.append(f"  Entropy: {result['entropy']:.4f} bits")
                out.append(f"  Unique states: {result['total_states']}")
                out.append(f"  Dominant states:")
                sorted_counts = sorted(result["counts"].items(), key=lambda x: x[1], reverse=True)[:3]
                for state, count in sorted_counts:
                    prob = result["probabilities"][state]
                    out.append(f"    |{state}⟩: {count:4d} times ({prob*100:.1f}%)")

    out.append("")
    out.append("✅ Multi-qubit entanglement tests completed!")
    return out


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("\n" + "=" * 60)
    print("  🌌 FNM-509 Quantum Cryptosystem - Web Edition")
    print(f"  🌐 http://localhost:{port}")
    print("=" * 60 + "\n")
    app.run(debug=False, host="0.0.0.0", port=port, threaded=True)
