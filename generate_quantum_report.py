"""
FNM-509 Quantum Test Report Generator
======================================
Generates visual test reports with charts, tables, and statistics.
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
from src.crypto.fnm509_core import Polynomial
import json

# Set style
plt.style.use('dark_background')


class QuantumTestReport:
    """Generate comprehensive test reports with visualizations."""
    
    def __init__(self, output_dir="test_reports"):
        self.output_dir = output_dir
        self.test_results = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
    
    def run_all_tests(self):
        """Tüm quantum testlerini çalıştır ve sonuçları topla."""
        print("🔬 Kapsamlı Quantum Test Paketi Çalıştırılıyor...")
        print("=" * 70)
        
        if not QISKIT_AVAILABLE:
            print("❌ Qiskit yüklü değil!")
            return False
        
        # Test 1: Bell State
        print("\n1️⃣  Bell State Testi Çalıştırılıyor...")
        bell_result = quantum_sim.get_bell_state_test()
        if bell_result and 'counts' in bell_result:
            self.test_results.append({
                'name': 'Bell Durumu',
                'type': 'dolanıklık',
                'qubits': 2,
                'shots': 1024,
                'counts': bell_result['counts'],
                'success': True
            })
            print("   ✅ Tamamlandı")
        else:
            print("   ❌ Başarısız")
        
        # Test 2: Key Distribution (multiple runs)
        print("\n2️⃣  Anahtar Dağıtım Testleri Çalıştırılıyor...")
        for i, key_bits in enumerate([[1,0,1,1,0,1,0,0], [0,1,0,1,1,0,1,1]], 1):
            circuit = quantum_sim.create_key_distribution_circuit(key_bits)
            if circuit:
                result = quantum_sim.simulate_circuit(circuit, shots=1024)
                if result:
                    self.test_results.append({
                        'name': f'Anahtar Dağıtımı #{i}',
                        'type': 'anahtar_dağıtımı',
                        'qubits': len(key_bits),
                        'shots': result['shots'],
                        'counts': result['counts'],
                        'entropy': result['entropy'],
                        'success': True
                    })
                    print(f"   ✅ Test #{i} tamamlandı (entropi: {result['entropy']:.4f})")
        
        # Test 3: Polynomial Encoding (different polynomials)
        print("\n3️⃣  Polinom Kodlama Testleri Çalıştırılıyor...")
        test_polys = [
            [3, -5, 7, -2, 4],
            [8, -3, 5, -7, 2],
            [1, 1, -1, -1, 0]
        ]
        for i, coeffs in enumerate(test_polys, 1):
            poly = Polynomial(coeffs, N=509)
            circuit = quantum_sim.create_polynomial_encoding_circuit(poly)
            if circuit:
                result = quantum_sim.simulate_circuit(circuit, shots=2048)
                if result:
                    self.test_results.append({
                        'name': f'Polinom Kodlama #{i}',
                        'type': 'polinom',
                        'qubits': len(coeffs),
                        'shots': result['shots'],
                        'counts': result['counts'],
                        'entropy': result['entropy'],
                        'coefficients': coeffs,
                        'success': True
                    })
                    print(f"   ✅ Test #{i} tamamlandı (entropi: {result['entropy']:.4f})")
        
        # Test 4: Multi-qubit Entanglement
        print("\n4️⃣  Çoklu-Qubit Dolanıklık Testleri Çalıştırılıyor...")
        for num_qubits in [2, 3, 4, 5]:
            circuit = quantum_sim.create_entanglement_circuit(num_qubits)
            if circuit:
                result = quantum_sim.simulate_circuit(circuit, shots=1024)
                if result:
                    self.test_results.append({
                        'name': f'{num_qubits}-Qubit Dolanıklık',
                        'type': 'dolanıklık',
                        'qubits': num_qubits,
                        'shots': result['shots'],
                        'counts': result['counts'],
                        'entropy': result['entropy'],
                        'unique_states': result['total_states'],
                        'success': True
                    })
                    print(f"   ✅ {num_qubits}-qubit testi tamamlandı (entropi: {result['entropy']:.4f})")
        
        # Test 5: FNM509 Quantum Resistance
        print("\n5️⃣  FNM509 Quantum Dayanıklılık Analizi Çalıştırılıyor...")
        test_message = "Quantum Güvenlik Testi 2025"
        for strength in ['low', 'medium', 'high']:
            result = quantum_sim.test_fnm509_quantum_resistance(test_message, strength)
            if result:
                strength_tr = {'low': 'DÜŞÜK', 'medium': 'ORTA', 'high': 'YÜKSEK'}[strength]
                self.test_results.append({
                    'name': f'FNM509 ({strength_tr})',
                    'type': 'fnm509_dayanıklılık',
                    'key_strength': strength_tr,
                    'entropy_score': result.get('entropy_score', 0),
                    'resistance_level': result.get('quantum_resistance_level', 'Bilinmiyor'),
                    'circuits_tested': result.get('circuits_created', 0),
                    'success': result.get('classical_encryption', False)
                })
                resistance_tr = {'High': 'Yüksek', 'Medium': 'Orta', 'Low': 'Düşük', 'Unknown': 'Bilinmiyor'}.get(
                    result.get('quantum_resistance_level', 'Unknown'), 'Bilinmiyor'
                )
                print(f"   ✅ {strength_tr} testi tamamlandı (dayanıklılık: {resistance_tr})")
        
        print("\n✅ Tüm testler tamamlandı!")
        print(f"📊 Toplam test: {len(self.test_results)}")
        return True
    
    def generate_entropy_comparison_chart(self):
        """Entropi karşılaştırma bar grafiği oluştur."""
        # Extract entropy data
        entropy_tests = [t for t in self.test_results if 'entropy' in t]
        
        if not entropy_tests:
            return None
        
        names = [t['name'] for t in entropy_tests]
        entropies = [t['entropy'] for t in entropy_tests]
        colors = ['#00ff88' if e > 0.9 else '#ffa500' if e > 0.7 else '#ff6b6b' 
                  for e in entropies]
        
        fig, ax = plt.subplots(figsize=(14, 8))
        bars = ax.barh(names, entropies, color=colors, edgecolor='white', linewidth=1.5)
        
        # Add value labels
        for i, (bar, val) in enumerate(zip(bars, entropies)):
            ax.text(val + 0.02, i, f'{val:.4f}', va='center', fontsize=10, fontweight='bold')
        
        ax.set_xlabel('Entropi (bit)', fontsize=12, fontweight='bold')
        ax.set_title('Quantum Test Entropi Karşılaştırması', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlim(0, 1.1)
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        
        # Add legend
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='#00ff88', label='Yüksek (>0.9)'),
            Patch(facecolor='#ffa500', label='Orta (0.7-0.9)'),
            Patch(facecolor='#ff6b6b', label='Düşük (<0.7)')
        ]
        ax.legend(handles=legend_elements, loc='lower right', fontsize=10)
        
        plt.tight_layout()
        filename = f"{self.output_dir}/entropi_karsilastirma_{self.timestamp}.png"
        plt.savefig(filename, dpi=300, facecolor='#0a0e27', edgecolor='none')
        plt.close()
        
        print(f"📊 Oluşturuldu: {filename}")
        return filename
    
    def generate_state_distribution_charts(self):
        """Durum dağılım pasta grafikleri oluştur."""
        charts = []
        
        # Select interesting tests with limited states
        interesting_tests = [t for t in self.test_results 
                            if 'counts' in t and 'dolanıklık' in t['type']][:4]
        
        if not interesting_tests:
            return []
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 14))
        axes = axes.flatten()
        
        for idx, test in enumerate(interesting_tests):
            if idx >= 4:
                break
            
            ax = axes[idx]
            counts = test['counts']
            
            # Get top states
            sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:8]
            states = [s for s, _ in sorted_counts]
            values = [c for _, c in sorted_counts]
            
            # Create pie chart
            colors = plt.cm.plasma(np.linspace(0.2, 0.9, len(states)))
            wedges, texts, autotexts = ax.pie(values, labels=states, autopct='%1.1f%%',
                                               colors=colors, startangle=90,
                                               textprops={'fontsize': 10, 'fontweight': 'bold'})
            
            ax.set_title(f"{test['name']}\n({test['qubits']} qubit, {test['shots']} ölçüm)", 
                        fontsize=12, fontweight='bold', pad=15)
        
        plt.suptitle('Quantum Durum Dağılımı Analizi', 
                     fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout()
        
        filename = f"{self.output_dir}/durum_dagilimi_{self.timestamp}.png"
        plt.savefig(filename, dpi=300, facecolor='#0a0e27', edgecolor='none')
        plt.close()
        
        print(f"📊 Oluşturuldu: {filename}")
        return [filename]
    
    def generate_entanglement_scaling_chart(self):
        """Dolanıklık ölçekleme grafiği oluştur."""
        entangle_tests = [t for t in self.test_results 
                         if 'dolanıklık' in t['type'] and 'unique_states' in t]
        
        if not entangle_tests:
            return None
        
        # Sort by qubits
        entangle_tests.sort(key=lambda x: x['qubits'])
        
        qubits = [t['qubits'] for t in entangle_tests]
        unique_states = [t['unique_states'] for t in entangle_tests]
        entropies = [t['entropy'] for t in entangle_tests]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Plot 1: Unique states vs qubits
        ax1.plot(qubits, unique_states, 'o-', color='#00ff88', linewidth=3, 
                markersize=12, markeredgecolor='white', markeredgewidth=2)
        ax1.set_xlabel('Qubit Sayısı', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Benzersiz Durumlar', fontsize=12, fontweight='bold')
        ax1.set_title('Dolanıklık Ölçekleme: Durum Uzayı Büyümesi', 
                     fontsize=14, fontweight='bold', pad=15)
        ax1.grid(alpha=0.3, linestyle='--')
        
        # Add theoretical limit
        theoretical = [2**q for q in qubits]
        ax1.plot(qubits, theoretical, '--', color='#ff6b6b', linewidth=2, 
                label='Teorik Maksimum (2^n)', alpha=0.7)
        ax1.legend(fontsize=10)
        
        # Plot 2: Entropy vs qubits
        ax2.plot(qubits, entropies, 's-', color='#ffa500', linewidth=3,
                markersize=12, markeredgecolor='white', markeredgewidth=2)
        ax2.set_xlabel('Qubit Sayısı', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Entropi (bit)', fontsize=12, fontweight='bold')
        ax2.set_title('Dolanıklık Ölçekleme: Entropi Analizi', 
                     fontsize=14, fontweight='bold', pad=15)
        ax2.grid(alpha=0.3, linestyle='--')
        ax2.set_ylim(0, 1.1)
        
        plt.tight_layout()
        filename = f"{self.output_dir}/dolaniklik_olcekleme_{self.timestamp}.png"
        plt.savefig(filename, dpi=300, facecolor='#0a0e27', edgecolor='none')
        plt.close()
        
        print(f"📊 Oluşturuldu: {filename}")
        return filename
    
    def generate_fnm509_resistance_chart(self):
        """FNM509 dayanıklılık karşılaştırma grafiği oluştur."""
        fnm_tests = [t for t in self.test_results if 'fnm509' in t['type']]
        
        if not fnm_tests:
            return None
        
        strengths = [t['key_strength'] for t in fnm_tests]
        entropies = [t['entropy_score'] for t in fnm_tests]
        circuits = [t['circuits_tested'] for t in fnm_tests]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Plot 1: Entropy scores
        colors = ['#ff6b6b', '#ffa500', '#00ff88']
        bars1 = ax1.bar(strengths, entropies, color=colors, edgecolor='white', linewidth=2)
        ax1.set_ylabel('Entropi Skoru', fontsize=12, fontweight='bold')
        ax1.set_title('FNM509 Quantum Dayanıklılık: Entropi Skorları', 
                     fontsize=14, fontweight='bold', pad=15)
        ax1.set_ylim(0, 1.1)
        ax1.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels
        for bar, val in zip(bars1, entropies):
            ax1.text(bar.get_x() + bar.get_width()/2, val + 0.02, 
                    f'{val:.4f}', ha='center', fontsize=11, fontweight='bold')
        
        # Plot 2: Circuits tested
        bars2 = ax2.bar(strengths, circuits, color='#00d4ff', edgecolor='white', linewidth=2)
        ax2.set_ylabel('Test Edilen Devre Sayısı', fontsize=12, fontweight='bold')
        ax2.set_title('FNM509: Quantum Test Kapsamı', 
                     fontsize=14, fontweight='bold', pad=15)
        ax2.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels
        for bar, val in zip(bars2, circuits):
            ax2.text(bar.get_x() + bar.get_width()/2, val + 0.1, 
                    str(val), ha='center', fontsize=11, fontweight='bold')
        
        plt.tight_layout()
        filename = f"{self.output_dir}/fnm509_dayaniklilik_{self.timestamp}.png"
        plt.savefig(filename, dpi=300, facecolor='#0a0e27', edgecolor='none')
        plt.close()
        
        print(f"📊 Oluşturuldu: {filename}")
        return filename
    
    def generate_summary_table(self):
        """Generate HTML summary table."""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>FNM-509 Quantum Test Raporu</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0a0e27 0%, #1a1e3a 100%);
            color: #ffffff;
            padding: 30px;
            margin: 0;
        }}
        .header {{
            text-align: center;
            margin-bottom: 40px;
            padding: 30px;
            background: rgba(0, 212, 255, 0.1);
            border-radius: 15px;
            border: 2px solid #00d4ff;
        }}
        .header h1 {{
            color: #00ff88;
            font-size: 36px;
            margin: 0;
            text-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        }}
        .timestamp {{
            color: #00d4ff;
            font-size: 14px;
            margin-top: 10px;
        }}
        .summary-stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        .stat-card {{
            background: rgba(26, 61, 92, 0.5);
            padding: 25px;
            border-radius: 12px;
            border: 2px solid #00d4ff;
            text-align: center;
        }}
        .stat-value {{
            font-size: 42px;
            font-weight: bold;
            color: #00ff88;
            margin: 10px 0;
            text-shadow: 0 0 15px rgba(0, 255, 136, 0.5);
        }}
        .stat-label {{
            font-size: 14px;
            color: #888;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 30px 0;
            background: rgba(13, 20, 36, 0.8);
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
        }}
        th {{
            background: linear-gradient(135deg, #1a3d5c 0%, #2a5d8c 100%);
            color: #00ff88;
            padding: 18px;
            text-align: left;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-size: 13px;
        }}
        td {{
            padding: 15px 18px;
            border-bottom: 1px solid rgba(0, 212, 255, 0.2);
        }}
        tr:hover {{
            background: rgba(0, 212, 255, 0.1);
        }}
        .success {{
            color: #00ff88;
            font-weight: bold;
        }}
        .medium {{
            color: #ffa500;
            font-weight: bold;
        }}
        .low {{
            color: #ff6b6b;
            font-weight: bold;
        }}
        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: bold;
            text-transform: uppercase;
        }}
        .badge-success {{
            background: rgba(0, 255, 136, 0.2);
            color: #00ff88;
            border: 1px solid #00ff88;
        }}
        .badge-warning {{
            background: rgba(255, 165, 0, 0.2);
            color: #ffa500;
            border: 1px solid #ffa500;
        }}
        .badge-info {{
            background: rgba(0, 212, 255, 0.2);
            color: #00d4ff;
            border: 1px solid #00d4ff;
        }}
        .images {{
            margin: 40px 0;
        }}
        .images img {{
            width: 100%;
            max-width: 100%;
            border-radius: 12px;
            margin: 20px 0;
            border: 2px solid #00d4ff;
            box-shadow: 0 8px 32px rgba(0, 212, 255, 0.3);
        }}
        .section-title {{
            font-size: 28px;
            color: #00d4ff;
            margin: 40px 0 20px 0;
            padding-bottom: 10px;
            border-bottom: 2px solid #00d4ff;
            text-shadow: 0 0 15px rgba(0, 212, 255, 0.5);
        }}
        .footer {{
            text-align: center;
            margin-top: 60px;
            padding: 30px;
            background: rgba(0, 212, 255, 0.1);
            border-radius: 15px;
            border: 2px solid #00d4ff;
            color: #888;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🔬 FNM-509 Quantum Test Raporu</h1>
        <div class="timestamp">Oluşturulma: {datetime.now().strftime("%d.%m.%Y %H:%M:%S")}</div>
    </div>
    
    <div class="summary-stats">
        <div class="stat-card">
            <div class="stat-label">Toplam Test</div>
            <div class="stat-value">{len(self.test_results)}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Başarı Oranı</div>
            <div class="stat-value">{len([t for t in self.test_results if t.get('success', False)])}/{len(self.test_results)}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Ort. Entropi</div>
            <div class="stat-value">{np.mean([t['entropy'] for t in self.test_results if 'entropy' in t]):.3f}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Toplam Ölçüm</div>
            <div class="stat-value">{sum([t.get('shots', 0) for t in self.test_results]):,}</div>
        </div>
    </div>
    
    <h2 class="section-title">📊 Test Sonuçları</h2>
    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>Test Adı</th>
                <th>Tip</th>
                <th>Qubit</th>
                <th>Ölçüm</th>
                <th>Entropi</th>
                <th>Durum</th>
            </tr>
        </thead>
        <tbody>
"""
        
        for idx, test in enumerate(self.test_results, 1):
            entropy_val = test.get('entropy', test.get('entropy_score', 0))
            entropy_class = 'success' if entropy_val > 0.9 else 'medium' if entropy_val > 0.7 else 'low'
            entropy_display = f"{entropy_val:.4f}" if entropy_val > 0 else "N/A"
            
            status_badge = '<span class="badge badge-success">✓ Başarılı</span>' if test.get('success', False) else '<span class="badge badge-warning">⚠ Başarısız</span>'
            
            html += f"""
            <tr>
                <td>{idx}</td>
                <td><strong>{test['name']}</strong></td>
                <td><span class="badge badge-info">{test['type']}</span></td>
                <td>{test.get('qubits', 'N/A')}</td>
                <td>{test.get('shots', 'N/A')}</td>
                <td class="{entropy_class}">{entropy_display}</td>
                <td>{status_badge}</td>
            </tr>
"""
        
        html += """
        </tbody>
    </table>
    
    <h2 class="section-title">📈 Görsel Analiz</h2>
    <div class="images">
"""
        
        # Add image placeholders
        image_files = [
            f"entropi_karsilastirma_{self.timestamp}.png",
            f"durum_dagilimi_{self.timestamp}.png",
            f"dolaniklik_olcekleme_{self.timestamp}.png",
            f"fnm509_dayaniklilik_{self.timestamp}.png"
        ]
        
        for img in image_files:
            html += f'        <img src="{img}" alt="Test Visualization">\n'
        
        html += """
    </div>
    
    <div class="footer">
        <p><strong>FNM-509 Post-Quantum Kriptosistem</strong></p>
        <p>IBM Qiskit Entegrasyonu • Quantum Devre Testleri • Güvenlik Analizi</p>
        <p style="margin-top: 15px; font-size: 12px;">
            Bu rapor FNM-509 quantum test paketi tarafından otomatik olarak oluşturulmuştur.
        </p>
    </div>
</body>
</html>
"""
        
        filename = f"{self.output_dir}/test_raporu_{self.timestamp}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"📄 Oluşturuldu: {filename}")
        return filename
    
    def save_json_results(self):
        """Save raw results as JSON."""
        filename = f"{self.output_dir}/test_results_{self.timestamp}.json"
        
        # Convert counts to serializable format
        serializable_results = []
        for test in self.test_results:
            test_copy = test.copy()
            if 'counts' in test_copy:
                test_copy['counts'] = dict(test_copy['counts'])
            serializable_results.append(test_copy)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'tests': serializable_results,
                'summary': {
                    'total_tests': len(self.test_results),
                    'successful': len([t for t in self.test_results if t.get('success', False)]),
                    'total_shots': sum([t.get('shots', 0) for t in self.test_results]),
                    'avg_entropy': float(np.mean([t['entropy'] for t in self.test_results if 'entropy' in t]))
                }
            }, f, indent=2)
        
        print(f"💾 Oluşturuldu: {filename}")
        return filename
    
    def generate_full_report(self):
        """Tam test raporu oluştur."""
        print("\n" + "=" * 70)
        print("📊 KAPSAMLI TEST RAPORU OLUŞTURULUYOR")
        print("=" * 70)
        
        # Run tests
        if not self.run_all_tests():
            print("❌ Test çalıştırma başarısız!")
            return False
        
        print("\n" + "=" * 70)
        print("📈 GÖRSELLEŞTİRMELER OLUŞTURULUYOR")
        print("=" * 70 + "\n")
        
        # Generate all charts
        self.generate_entropy_comparison_chart()
        self.generate_state_distribution_charts()
        self.generate_entanglement_scaling_chart()
        self.generate_fnm509_resistance_chart()
        
        print("\n" + "=" * 70)
        print("📄 RAPOR DOSYALARI OLUŞTURULUYOR")
        print("=" * 70 + "\n")
        
        # Generate reports
        html_file = self.generate_summary_table()
        json_file = self.save_json_results()
        
        print("\n" + "=" * 70)
        print("✅ RAPOR OLUŞTURMA TAMAMLANDI!")
        print("=" * 70)
        print(f"\n📁 Çıktı dizini: {os.path.abspath(self.output_dir)}/")
        print(f"\n🌐 Raporu aç: {html_file}")
        print(f"💾 Ham veri: {json_file}")
        print("\n💡 İpucu: HTML dosyasını tarayıcıda açın!")
        
        return True


def main():
    """Ana giriş noktası."""
    print("\n" + "🔬" * 35)
    print("FNM-509 QUANTUM TEST RAPOR OLUŞTURUCU")
    print("🔬" * 35 + "\n")
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit yüklü değil!")
        print("   Kurulum: pip install qiskit matplotlib qiskit-aer")
        return
    
    reporter = QuantumTestReport()
    reporter.generate_full_report()


if __name__ == "__main__":
    main()
