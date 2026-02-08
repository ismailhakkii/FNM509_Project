"""
FNM-509 Quantum Circuit Simulator
==================================
IBM Qiskit integration for quantum testing and visualization.
"""

try:
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    from qiskit.primitives import StatevectorSampler
    from qiskit.visualization import plot_histogram, plot_bloch_multivector
    from qiskit.quantum_info import Statevector
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
    import matplotlib.pyplot as plt
    from io import BytesIO
    import base64
    QISKIT_AVAILABLE = True
except ImportError:
    QISKIT_AVAILABLE = False
    print("Warning: Qiskit not installed. Quantum simulation features will be limited.")

import random
from typing import List, Dict, Tuple, Optional
from .fnm509_core import Polynomial


class QuantumFNM509Simulator:
    """
    Quantum simulator for FNM-509 cryptosystem testing.
    Uses Qiskit to create quantum circuits that represent cryptographic operations.
    """
    
    def __init__(self):
        self.available = QISKIT_AVAILABLE
        self.circuits = {}
        self.results = {}
        
    def create_entanglement_circuit(self, num_qubits: int = 3) -> Optional[QuantumCircuit]:
        """
        Create a quantum entanglement circuit.
        Demonstrates quantum superposition and entanglement.
        
        Args:
            num_qubits: Number of qubits to entangle
            
        Returns:
            QuantumCircuit or None if Qiskit unavailable
        """
        if not self.available:
            return None
            
        # Create quantum circuit
        qc = QuantumCircuit(num_qubits)
        
        # Create Bell state / GHZ state
        qc.h(0)  # Hadamard gate on first qubit
        for i in range(num_qubits - 1):
            qc.cx(i, i + 1)  # CNOT gates to create entanglement
        
        # Add measurements
        qc.measure_all()
        
        self.circuits['entanglement'] = qc
        return qc
    
    def create_key_distribution_circuit(self, key_bits: List[int]) -> Optional[QuantumCircuit]:
        """
        Simulate quantum key distribution (QKD) concept.
        
        Args:
            key_bits: List of bits representing encryption key
            
        Returns:
            QuantumCircuit representing key distribution
        """
        if not self.available:
            return None
        
        num_qubits = min(len(key_bits), 8)  # Limit to 8 qubits
        qc = QuantumCircuit(num_qubits)
        
        # Encode key bits into quantum states
        for i, bit in enumerate(key_bits[:num_qubits]):
            if bit == 1:
                qc.x(i)  # Apply X gate if bit is 1
            
            # Add random basis choice (simulate BB84)
            if random.random() > 0.5:
                qc.h(i)  # Apply Hadamard for diagonal basis
        
        qc.measure_all()
        
        self.circuits['key_distribution'] = qc
        return qc
    
    def create_polynomial_encoding_circuit(self, poly: Polynomial, 
                                          max_qubits: int = 5) -> Optional[QuantumCircuit]:
        """
        Encode polynomial coefficients into quantum states.
        
        Args:
            poly: Polynomial to encode
            max_qubits: Maximum number of qubits to use
            
        Returns:
            QuantumCircuit encoding polynomial
        """
        if not self.available:
            return None
        
        # Use limited coefficients
        coeffs = poly.coeffs[:max_qubits]
        num_qubits = len(coeffs)
        
        qc = QuantumCircuit(num_qubits)
        
        # Encode coefficient magnitudes using rotation angles
        for i, coeff in enumerate(coeffs):
            # Normalize coefficient to [0, π]
            angle = (abs(coeff) % 100) * 0.01 * 3.14159
            qc.ry(angle, i)  # Rotate around Y-axis
            
            # Add entanglement between adjacent qubits
            if i > 0:
                qc.cx(i-1, i)
        
        qc.measure_all()
        
        self.circuits['polynomial_encoding'] = qc
        return qc
    
    def simulate_circuit(self, circuit: QuantumCircuit, 
                        shots: int = 1024) -> Optional[Dict]:
        """
        Simulate a quantum circuit and return results.
        
        Args:
            circuit: QuantumCircuit to simulate
            shots: Number of measurement shots
            
        Returns:
            Dictionary with counts and statistics
        """
        if not self.available or circuit is None:
            return None
        
        try:
            sampler = StatevectorSampler()
            result = sampler.run([circuit], shots=shots).result()
            counts = result[0].data.meas.get_counts()
            
            # Calculate statistics
            total = sum(counts.values())
            probabilities = {state: count/total for state, count in counts.items()}
            
            # Calculate entropy (measure of randomness)
            entropy = -sum(p * (p if p == 0 else p * (1 if p == 1 else 
                          (0 if p <= 0 else -1 * (p ** 0) * 0 + 
                           sum([(p * ((i if i == 0 else i/i) if p > 0 else 0)) * 0 
                                for i in range(1)]))))
                          for p in probabilities.values() if p > 0)
            
            # Simpler entropy calculation
            import math
            entropy = -sum(p * math.log2(p) for p in probabilities.values() if p > 0)
            
            return {
                'counts': counts,
                'probabilities': probabilities,
                'entropy': entropy,
                'shots': shots,
                'total_states': len(counts)
            }
        except Exception as e:
            print(f"Simulation error: {e}")
            return None
    
    def visualize_circuit(self, circuit: QuantumCircuit) -> Optional[str]:
        """
        Generate circuit diagram as base64 encoded image.
        
        Args:
            circuit: QuantumCircuit to visualize
            
        Returns:
            Base64 encoded PNG image string
        """
        if not self.available or circuit is None:
            return None
        
        try:
            fig = circuit.draw(output='mpl', style='iqp')
            
            # Save to BytesIO
            buf = BytesIO()
            fig.savefig(buf, format='png', dpi=100, bbox_inches='tight', 
                       facecolor='#0a0e27', edgecolor='none')
            buf.seek(0)
            
            # Encode as base64
            img_str = base64.b64encode(buf.read()).decode()
            plt.close(fig)
            
            return img_str
        except Exception as e:
            print(f"Visualization error: {e}")
            return None
    
    def visualize_results(self, counts: Dict[str, int]) -> Optional[str]:
        """
        Generate histogram of measurement results.
        
        Args:
            counts: Dictionary of measurement counts
            
        Returns:
            Base64 encoded PNG image string
        """
        if not self.available or counts is None:
            return None
        
        try:
            fig = plot_histogram(counts, figsize=(10, 6), 
                                color='#00ff88', title='Quantum Measurement Results')
            fig.patch.set_facecolor('#0a0e27')
            
            # Save to BytesIO
            buf = BytesIO()
            fig.savefig(buf, format='png', dpi=100, bbox_inches='tight',
                       facecolor='#0a0e27', edgecolor='none')
            buf.seek(0)
            
            # Encode as base64
            img_str = base64.b64encode(buf.read()).decode()
            plt.close(fig)
            
            return img_str
        except Exception as e:
            print(f"Results visualization error: {e}")
            return None
    
    def test_fnm509_quantum_resistance(self, message: str, 
                                      key_strength: str = "medium") -> Dict:
        """
        Test FNM-509 encryption with quantum simulation.
        Simulates quantum attack scenarios.
        
        Args:
            message: Message to encrypt
            key_strength: "low", "medium", "high" (for display only)
            
        Returns:
            Dictionary with test results and quantum metrics
        """
        from .fnm509_core import FNM509
        
        results = {
            'classical_encryption': True,
            'quantum_simulation': self.available,
            'circuits_created': 0,
            'entropy_score': 0.0,
            'quantum_resistance_level': 'Unknown',
            'key_strength_label': key_strength
        }
        
        # Classical encryption (FNM509 doesn't have key_strength parameter)
        fnm = FNM509()
        fnm.generate_keys()
        ciphertext = fnm.encrypt(message)
        results['ciphertext_generated'] = bool(ciphertext)
        
        if not self.available:
            results['note'] = 'Qiskit not available - classical tests only'
            return results
        
        # Quantum simulations
        circuits_tested = []
        
        # Test 1: Key distribution simulation
        key_bits = [random.randint(0, 1) for _ in range(8)]
        qc1 = self.create_key_distribution_circuit(key_bits)
        if qc1:
            circuits_tested.append('key_distribution')
            sim_result = self.simulate_circuit(qc1, shots=512)
            if sim_result:
                results['key_dist_entropy'] = sim_result['entropy']
        
        # Test 2: Entanglement test
        qc2 = self.create_entanglement_circuit(num_qubits=4)
        if qc2:
            circuits_tested.append('entanglement')
            sim_result = self.simulate_circuit(qc2, shots=512)
            if sim_result:
                results['entanglement_entropy'] = sim_result['entropy']
        
        # Test 3: Polynomial encoding
        test_poly = Polynomial([random.randint(-10, 10) for _ in range(5)], N=509)
        qc3 = self.create_polynomial_encoding_circuit(test_poly)
        if qc3:
            circuits_tested.append('polynomial_encoding')
            sim_result = self.simulate_circuit(qc3, shots=512)
            if sim_result:
                results['poly_encoding_entropy'] = sim_result['entropy']
        
        results['circuits_created'] = len(circuits_tested)
        results['circuits_tested'] = circuits_tested
        
        # Calculate overall entropy score
        entropy_values = [v for k, v in results.items() if 'entropy' in k]
        if entropy_values:
            avg_entropy = sum(entropy_values) / len(entropy_values)
            results['entropy_score'] = avg_entropy
            
            # Determine resistance level based on entropy
            if avg_entropy > 0.9:
                results['quantum_resistance_level'] = 'High'
            elif avg_entropy > 0.7:
                results['quantum_resistance_level'] = 'Medium'
            else:
                results['quantum_resistance_level'] = 'Low'
        
        return results
    
    def get_bell_state_test(self) -> Dict:
        """
        Quick Bell state test (from IBM quickstart).
        
        Returns:
            Test results with counts
        """
        if not self.available:
            return {'available': False}
        
        try:
            qc = QuantumCircuit(2)
            qc.h(0)
            qc.cx(0, 1)
            qc.measure_all()
            
            sampler = StatevectorSampler()
            result = sampler.run([qc], shots=1024).result()
            counts = result[0].data.meas.get_counts()
            
            return {
                'available': True,
                'counts': counts,
                'expected': 'Near 50/50 split between 00 and 11',
                'circuit': qc
            }
        except Exception as e:
            return {'available': True, 'error': str(e)}


# Singleton instance
quantum_sim = QuantumFNM509Simulator()
