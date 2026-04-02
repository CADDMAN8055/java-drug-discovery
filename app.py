"""
JAVA-BASED COMPUTATIONAL DRUG DISCOVERY PLATFORM
Spring Boot + JavaScript Interactive Platform

For GM sir - Java Implementation
"""
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Java Computational Drug Discovery",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Java-themed dark aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Inter:wght@300;400;500;600;700&display=swap');
    
    :root {
        --java-red: #e76f00;
        --java-orange: #f89820;
        --java-brown: #5382a1;
        --bg-primary: #1a1a1a;
        --bg-secondary: #252525;
        --bg-card: rgba(40, 40, 40, 0.8);
        --accent-gradient: linear-gradient(135deg, #e76f00, #f89820);
        --text-primary: #f0f0f0;
        --text-secondary: #a0a0a0;
        --text-muted: #707070;
    }
    
    * { font-family: 'Inter', -apple-system, sans-serif; }
    .stApp { background: var(--bg-primary); color: var(--text-primary); }
    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: var(--bg-primary); }
    ::-webkit-scrollbar-thumb { background: var(--java-red); border-radius: 4px; }
    
    .java-header {
        background: var(--accent-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        font-weight: 800;
        text-align: center;
        padding: 1.5rem 0;
    }
    
    .section-title {
        color: var(--java-orange);
        font-size: 1.6rem;
        font-weight: 700;
        padding: 1rem 0 0.5rem;
        border-bottom: 3px solid var(--java-red);
    }
    
    .java-card {
        background: var(--bg-card);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(231, 111, 0, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.75rem 0;
        transition: all 0.3s ease;
    }
    
    .java-card:hover {
        transform: translateY(-3px);
        border-color: var(--java-orange);
        box-shadow: 0 15px 40px rgba(231, 111, 0, 0.15);
    }
    
    .tool-box {
        background: linear-gradient(145deg, #2a2a2a, #1f1f1f);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 4px solid var(--java-red);
    }
    
    .code-java {
        background: rgba(0, 0, 0, 0.6);
        border-radius: 10px;
        padding: 1rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
        color: #a8b5c4;
        border: 1px solid rgba(83, 130, 161, 0.3);
    }
    
    .badge-java {
        background: var(--accent-gradient);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    
    .feature-tag {
        background: rgba(231, 111, 0, 0.15);
        color: var(--java-orange);
        padding: 0.2rem 0.6rem;
        border-radius: 8px;
        font-size: 0.75rem;
        margin: 0.15rem;
        display: inline-block;
        border: 1px solid rgba(231, 111, 0, 0.3);
    }
    
    .stSidebar { background: var(--bg-secondary) !important; }
    
    .footer {
        text-align: center;
        padding: 2rem;
        color: var(--text-muted);
        border-top: 1px solid rgba(231, 111, 0, 0.2);
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="java-header">☕ JAVA COMPUTATIONAL DRUG DISCOVERY</h1>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 1rem;">
    <span style="color: var(--java-orange); font-size: 1.1rem;">
        Spring Boot + Maven + JavaScript | Enterprise-Grade Drug Discovery Tools
    </span>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #e76f00, #f89820); border-radius: 16px; margin-bottom: 1rem;">
    <h2 style="color: white; margin: 0;">☕ JAVA TOOLS</h2>
</div>
""", unsafe_allow_html=True)

modules = [
    "1️⃣ CDK (Chemistry Development Kit)",
    "2️⃣ CDK Molecular Descriptors",
    "3️⃣ CDK Fingerprints & Similarity",
    "4️⃣ DeepLearning4j QSAR",
    "5️⃣ Spring Boot REST API",
    "6️⃣ NGL.js Molecular Viewer",
    "7️⃣ Complete Projects",
]

selected = st.sidebar.radio("Select Module:", modules)

# Module content definitions
CDK_DESCRIPTORS = '''
// CDK Molecular Descriptor Calculator
import org.openscience.cdk.*;
import org.openscience.cdk.qsar.descriptors.molecular.*;
import org.openscience.cdk.smiles.*;

public class DescriptorDemo {
    public static void main(String[] args) throws Exception {
        SmilesParser sp = new SmilesParser(
            DefaultChemObjectBuilder.getInstance()
        );
        
        // Parse Aspirin
        IAtomContainer mol = sp.parseSmiles("CC(=O)Oc1ccccc1C(=O)O");
        
        // Calculate descriptors
        MolecularWeightDescriptor mw = new MolecularWeightDescriptor();
        System.out.println("MW: " + mw.calculate(mol).getValue(0));
        
        XLogPDescriptor xlogp = new XLogPDescriptor();
        System.out.println("XLogP: " + xlogp.calculate(mol).getValue(0));
        
        TPSADescriptor tpsa = new TPSADescriptor();
        System.out.println("TPSA: " + tpsa.calculate(mol).getValue(0));
        
        HydrogenBondAcceptorDescriptor hba = new HydrogenBondAcceptorDescriptor();
        System.out.println("HBA: " + hba.calculate(mol).getValue(0));
        
        HydrogenBondDonorDescriptor hbd = new HydrogenBondDonorDescriptor();
        System.out.println("HBD: " + hbd.calculate(mol).getValue(0));
        
        RotatableBondsDescriptor rot = new RotatableBondsDescriptor();
        System.out.println("Rotatable Bonds: " + rot.calculate(mol).getValue(0));
    }
}'''

CDK_FINGERPRINTS = '''
// CDK Fingerprint & Similarity Search
import org.openscience.cdk.fingerprint.*;
import org.openscience.cdk.sim.distance.*;

public class FingerprintDemo {
    public static void main(String[] args) throws Exception {
        // Create fingerprints
        IBitSet fp1 = Fingerprinter.getFingerprint(mol1);
        IBitSet fp2 = Fingerprinter.getFingerprint(mol2);
        
        // Tanimoto similarity
        double tanimoto = calculateTanimoto(fp1, fp2);
        
        // Dice similarity
        double dice = calculateDice(fp1, fp2);
        
        // Tversky similarity
        double tversky = calculateTversky(fp1, fp2);
    }
}'''

DL4J_QSAR = '''
// DeepLearning4j QSAR Model
import org.deeplearning4j.nn.conf.*;
import org.deeplearning4j.nn.layers.*;
import org.nd4j.linalg.api.ndarray.*;
import org.nd4j.linalg.factory.*;

public class QSARModel {
    public static void main(String[] args) {
        // Build neural network
        MultiLayerConfiguration conf = new NeuralNetConfiguration.Builder()
            .seed(42)
            .weightInit(WeightInit.XAVIER)
            .updater(new Adam(0.001))
            .list()
            .layer(new DenseLayer.Builder().nIn(2048).nOut(512).build())
            .layer(new DenseLayer.Builder().nIn(512).nOut(256).build())
            .layer(new OutputLayer.Builder().nIn(256).nOut(1).build())
            .build();
        
        MultiLayerNetwork model = new MultiLayerNetwork(conf);
        model.init();
        
        // Train with Morgan fingerprints
        INDArray X = Nd4j.create(numSamples, 2048);
        INDArray Y = Nd4j.create(numSamples, 1);
        model.fit(new DataSet(X, Y));
    }
}'''

SPRING_API = '''
// Spring Boot REST Controller
@RestController
@RequestMapping("/api/v1")
public class MoleculeController {
    
    @GetMapping("/descriptor")
    public Map<String, Object> getDescriptor(@RequestParam String smiles) {
        IAtomContainer mol = parser.parseSmiles(smiles);
        return Map.of(
            "smiles", smiles,
            "mw", calculateMW(mol),
            "atoms", mol.getAtomCount()
        );
    }
    
    @GetMapping("/similarity")
    public Map<String, Object> getSimilarity(
        @RequestParam String smiles1,
        @RequestParam String smiles2
    ) {
        double sim = calculateTanimoto(smiles1, smiles2);
        return Map.of("similarity", sim);
    }
}'''

NGL_VIEWER = '''
// NGL.js Web Molecular Viewer
<!DOCTYPE html>
<html>
<head>
    <title>NGL Molecular Viewer</title>
    <script src="https://unpkg.com/ngl@2.0.0/dist/ngl.js"></script>
</head>
<body>
    <div id="viewport" style="width:100vw;height:100vh;background:#1a1a1a;"></div>
    <div style="position:absolute;top:20px;left:20px;background:rgba(40,40,40,0.9);padding:20px;border-radius:12px;">
        <input type="text" id="smiles" value="CC(=O)Oc1ccccc1C(=O)O">
        <button onclick="loadMolecule()">Load</button>
        <button onclick="setStyle('cartoon')">Cartoon</button>
        <button onclick="setStyle('stick')">Stick</button>
        <button onclick="setStyle('ball+stick')">Ball&Stick</button>
    </div>
    <script>
        let stage = new NGL.Stage("viewport", {backgroundColor: 0x1a1a1a});
        
        async function loadMolecule() {
            let smiles = document.getElementById("smiles").value;
            // Use RDKit.js to convert SMILES
            // Then load with stage.loadFile()
        }
        
        function setStyle(style) {
            stage.removeAllComponents();
            stage.addRepresentation(style);
        }
    </script>
</body>
</html>'''

MAVEN_PROJECT = '''
// Complete Maven Project Structure
drug-discovery-qsar/
├── pom.xml
├── src/main/java/com/drugdiscovery/
│   ├── App.java
│   ├── DescriptorCalculator.java
│   └── QSARModel.java
└── src/main/resources/
    └── molecules.sdf

// pom.xml
<?xml version="1.0" encoding="UTF-8"?>
<project>
    <modelVersion>4.0.0</modelVersion>
    <groupId>com.drugdiscovery</groupId>
    <artifactId>qsar-toolkit</artifactId>
    <version>1.0.0</version>
    
    <dependencies>
        <dependency>
            <groupId>org.openscience</groupId>
            <artifactId>cdk-bundle</artifactId>
            <version>2.9</version>
        </dependency>
        <dependency>
            <groupId>org.deeplearning4j</groupId>
            <artifactId>deeplearning4j-core</artifactId>
            <version>1.0.0-beta7</version>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
            <version>3.2.0</version>
        </dependency>
    </dependencies>
</project>

// Build & Run
mvn clean package
java -jar target/qsar-toolkit-1.0.0.jar'''

# Module display
if selected == "1️⃣ CDK (Chemistry Development Kit)":
    st.markdown("## ☕ CDK - Chemistry Development Kit", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">What is CDK?</h3>
        <p style="color: var(--text-secondary);">
            <strong>CDK (Chemistry Development Kit)</strong> is a Java library for chemoinformatics and computational chemistry. 
            It provides functionality for parsing, manipulating, and analyzing chemical structures, with over 150,000 lines of code.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">📦 Maven Dependency</h4>
            <pre class="code-java">&lt;dependency&gt;
  &lt;groupId&gt;org.openscience&lt;/groupId&gt;
  &lt;artifactId&gt;cdk-bundle&lt;/artifactId&gt;
  &lt;version&gt;2.9&lt;/version&gt;
&lt;/dependency&gt;</pre>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">✨ Key Features</h4>
            <span class="feature-tag">SMILES Parsing</span>
            <span class="feature-tag">SDF/MOL Reading</span>
            <span class="feature-tag">Fingerprint Generation</span>
            <span class="feature-tag">Substructure Search</span>
            <span class="feature-tag">Reaction SMARTS</span>
            <span class="feature-tag">Molecule Standardization</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 CDK Basic Example")
    st.code('''// CDK Basic Structure Manipulation
import org.openscience.cdk.*;
import org.openscience.cdk.interfaces.*;
import org.openscience.cdk.smiles.*;
import org.openscience.cdk.io.*;

public class CDKDemo {
    public static void main(String[] args) throws Exception {
        // Parse SMILES
        SmilesParser parser = new SmilesParser(
            DefaultChemObjectBuilder.getInstance()
        );
        
        // Aspirin
        IAtomContainer mol = parser.parseSmiles("CC(=O)Oc1ccccc1C(=O)O");
        
        // Get molecule info
        System.out.println("Atoms: " + mol.getAtomCount());
        System.out.println("Bonds: " + mol.getBondCount());
        
        // Iterate over atoms
        for (IAtom atom : mol.atoms()) {
            System.out.println("Element: " + atom.getSymbol());
        }
        
        // Write to SDF
        MDLV2000Writer writer = new MDLV2000Writer(
            new FileWriter("aspirin.sdf")
        );
        writer.write(mol);
        writer.close();
    }
}''', language="java")

elif selected == "2️⃣ CDK Molecular Descriptors":
    st.markdown("## 📊 CDK Molecular Descriptors", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">Molecular Descriptor Calculation</h3>
        <p style="color: var(--text-secondary);">CDK provides 30+ molecular descriptors including Lipinski's Rule of 5 properties.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📜 Descriptor Calculation Code")
    st.code(CDK_DESCRIPTORS, language="java")
    
    st.markdown("---")
    st.markdown("### 📋 Common Descriptors")
    
    desc_data = [
        {"Name": "Molecular Weight", "Class": "MolecularWeightDescriptor", "Returns": "Double"},
        {"Name": "XLogP", "Class": "XLogPDescriptor", "Returns": "Double"},
        {"Name": "TPSA", "Class": "TPSADescriptor", "Returns": "Double"},
        {"Name": "HBA", "Class": "HydrogenBondAcceptorDescriptor", "Returns": "Integer"},
        {"Name": "HBD", "Class": "HydrogenBondDonorDescriptor", "Returns": "Integer"},
        {"Name": "Rotatable Bonds", "Class": "RotatableBondsDescriptor", "Returns": "Integer"},
        {"Name": "Aromatic Atoms", "Class": "AromaticAtomsCountDescriptor", "Returns": "Integer"},
        {"Name": "Heavy Atoms", "Class": "HeavyAtomCountDescriptor", "Returns": "Integer"},
    ]
    
    df = pd.DataFrame(desc_data)
    st.table(df)

elif selected == "3️⃣ CDK Fingerprints & Similarity":
    st.markdown("## 🔍 CDK Fingerprints & Similarity", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">Molecular Fingerprinting & Similarity Search</h3>
        <p style="color: var(--text-secondary);">Generate various fingerprints and calculate similarity between molecules.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">Fingerprint Types</h4>
            <ul style="color: var(--text-secondary);">
                <li><strong>Daylight</strong> - 1024/2048 bit fingerprints</li>
                <li><strong>Extended</strong> - ECP4-like fingerprints</li>
                <li><strong>MACCS</strong> - 166-bit structural keys</li>
                <li><strong>PubChem</strong> - 881-bit fingerprints</li>
                <li><strong>Estate</strong> - Electronic topologically</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">Similarity Metrics</h4>
            <ul style="color: var(--text-secondary);">
                <li><strong>Tanimoto</strong> - Jaccard index</li>
                <li><strong>Dice</strong> - Coefficient</li>
                <li><strong>Tversky</strong> - Asymmetric</li>
                <li><strong>Cosine</strong> - Angle similarity</li>
                <li><strong>Euclidean</strong> - Distance</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 Fingerprint Code")
    st.code(CDK_FINGERPRINTS, language="java")

elif selected == "4️⃣ DeepLearning4j QSAR":
    st.markdown("## 🤖 DeepLearning4j QSAR Model", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">Neural Networks for Drug Discovery</h3>
        <p style="color: var(--text-secondary);">Build QSAR models using DeepLearning4j - the Java equivalent of TensorFlow/Keras.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">📦 Maven Dependencies</h4>
            <pre class="code-java">&lt;dependency&gt;
  &lt;groupId&gt;org.deeplearning4j&lt;/groupId&gt;
  &lt;artifactId&gt;deeplearning4j-core&lt;/artifactId&gt;
  &lt;version&gt;1.0.0-beta7&lt;/version&gt;
&lt;/dependency&gt;
&lt;dependency&gt;
  &lt;groupId&gt;org.nd4j&lt;/groupId&gt;
  &lt;artifactId&gt;nd4j-native-platform&lt;/artifactId&gt;
  &lt;version&gt;1.0.0-beta7&lt;/version&gt;
&lt;/dependency&gt;</pre>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">✨ Features</h4>
            <span class="feature-tag">Multi-layer Networks</span>
            <span class="feature-tag">CNN for Images</span>
            <span class="feature-tag">LSTM/Sequence</span>
            <span class="feature-tag">GPU Support</span>
            <span class="feature-tag">Model Zoo</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 QSAR Model Code")
    st.code(DL4J_QSAR, language="java")

elif selected == "5️⃣ Spring Boot REST API":
    st.markdown("## 🌐 Spring Boot REST API", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">Enterprise Drug Discovery API</h3>
        <p style="color: var(--text-secondary);">Build production-ready REST APIs with Spring Boot for molecular calculations.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">API Endpoints</h4>
            <ul style="color: var(--text-secondary);">
                <li><code>GET /api/v1/descriptor</code></li>
                <li><code>GET /api/v1/similarity</code></li>
                <li><code>POST /api/v1/batch</code></li>
                <li><code>GET /api/v1/search</code></li>
                <li><code>GET /api/v1/convert</code></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">Tech Stack</h4>
            <span class="feature-tag">Spring Boot 3.2</span>
            <span class="feature-tag">CDK 2.9</span>
            <span class="feature-tag">Swagger</span>
            <span class="feature-tag">JWT Auth</span>
            <span class="feature-tag">Docker</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 Spring Controller Code")
    st.code(SPRING_API, language="java")

elif selected == "6️⃣ NGL.js Molecular Viewer":
    st.markdown("## 🌐 NGL.js Web Molecular Viewer", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card">
        <h3 style="color: var(--java-orange);">Interactive 3D Molecular Visualization</h3>
        <p style="color: var(--text-secondary);">JavaScript-based molecular viewer for web browsers - no installation required!</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">Representation Styles</h4>
            <ul style="color: var(--text-secondary);">
                <li>Cartoon/Secondary structure</li>
                <li>Stick</li>
                <li>Ball and stick</li>
                <li>Spacefill (CPK)</li>
                <li>Surface (SES/SAS)</li>
                <li>Ribbon</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="tool-box">
            <h4 style="color: var(--java-orange);">Features</h4>
            <span class="feature-tag">PDB Loading</span>
            <span class="feature-tag">SMILES Input</span>
            <span class="feature-tag">Click Interactions</span>
            <span class="feature-tag">Animation</span>
            <span class="feature-tag">Screenshots</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📜 NGL.js HTML/JavaScript Code")
    st.code(NGL_VIEWER, language="html")

elif selected == "7️⃣ Complete Projects":
    st.markdown("## 📁 COMPLETE JAVA PROJECTS", unsafe_allow_html=False)
    st.markdown("---")
    
    st.markdown("""
    <div class="java-card" style="text-align: center; border: 2px solid var(--java-orange);">
        <h2 style="color: var(--java-orange);">☕ Ready-to-Use Maven Projects</h2>
        <p style="color: var(--text-secondary);">Complete project templates with all dependencies and source code</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📜 Complete Project Structure & pom.xml")
    st.code(MAVEN_PROJECT, language="bash")
    
    st.markdown("---")
    st.markdown("""
    <div class="java-card" style="border: 2px solid var(--java-red); margin-top: 1rem;">
        <h3 style="color: var(--java-orange);">🎯 Quick Start Commands</h3>
        <pre class="code-java">
# Clone or create project
mkdir drug-discovery-qsar && cd drug-discovery-qsar

# Create directory structure
mkdir -p src/main/java/com/drugdiscovery
mkdir -p src/main/resources

# Copy pom.xml content and create files

# Build
mvn clean package

# Run
java -jar target/qsar-toolkit-1.0.0.jar

# Run Spring Boot (if Spring project)
mvn spring-boot:run

# Run tests
mvn test
        </pre>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p style="font-size: 1.2rem;">☕ <strong>Java Computational Drug Discovery Platform</strong></p>
    <p style="font-size: 0.9rem;">CDK | DeepLearning4j | Spring Boot | NGL.js</p>
    <p style="font-size: 0.75rem; color: #707070;">For GM sir | Enterprise-grade drug discovery tools in Java</p>
</div>
""", unsafe_allow_html=True)