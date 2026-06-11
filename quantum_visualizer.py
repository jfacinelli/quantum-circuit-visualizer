from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
from io import BytesIO

class QuantumVisualizer:
    def __init__(self):
        self.simulator = AerSimulator()
        self.circuits = {}

    def add_circuit(self, name, qc, description):
        self.circuits[name] = {'circuit': qc, 'desc': description}

    def run_and_plot(self, name, shots=1024):
        qc = self.circuits[name]['circuit'].copy()
        qc.measure_all()
        job = self.simulator.run(qc, shots=shots)
        counts = job.result().get_counts()

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 4))

        # Render circuit to an in-memory buffer and display as image
        circuit_fig = self.circuits[name]['circuit'].draw(output='mpl')
        buf = BytesIO()
        circuit_fig.savefig(buf, format='png', bbox_inches='tight')
        buf.seek(0)
        circuit_img = plt.imread(buf)
        plt.close(circuit_fig)

        ax1.imshow(circuit_img)
        ax1.axis('off')
        ax1.set_title('Circuit')

        # Plot histogram on the right
        plot_histogram(counts, ax=ax2)
        ax2.set_title(self.circuits[name]['desc'])

        fig.suptitle(name, fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f"figures/{name.replace(' ', '_')}.png", dpi=150)
        return counts