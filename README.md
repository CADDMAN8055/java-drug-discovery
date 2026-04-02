# ☕ Java Computational Drug Discovery Platform

## Enterprise-Grade Drug Discovery Tools in Java

---

## 🎯 WHAT THIS PLATFORM OFFERS

### Java-Based Computational Tools:

| Module | Technology | Description |
|--------|------------|-------------|
| **CDK (Chemistry Development Kit)** | Java | Full chemoinformatics toolkit |
| **Molecular Descriptors** | CDK | 30+ descriptor calculations |
| **Fingerprints & Similarity** | CDK | Tanimoto, Dice, Tversky |
| **DeepLearning4j QSAR** | Java DL | Neural networks for drug discovery |
| **Spring Boot REST API** | Spring Boot | Production-ready APIs |
| **NGL.js Viewer** | JavaScript | Web-based 3D molecular visualization |

---

## 🧪 FEATURES

### 📊 CDK Molecular Descriptors
- Molecular Weight
- XLogP (lipophilicity)
- TPSA (topological polar surface area)
- HBA/HBD (hydrogen bond acceptor/donor)
- Rotatable bonds
- Aromatic atom count

### 🔍 Fingerprint & Similarity
- Daylight fingerprints
- Extended connectivity (ECFP4)
- MACCS keys (166-bit)
- PubChem fingerprints
- Tanimoto/Dice/Cosine similarity

### 🤖 DeepLearning4j QSAR
- Multi-layer neural networks
- Morgan fingerprint input (2048 bits)
- Binary classification
- Regression models

### 🌐 Spring Boot APIs
- REST endpoints for molecular calculations
- Batch processing
- Swagger documentation
- JWT authentication

### 🌐 NGL.js Molecular Viewer
- 3D interactive visualization
- Multiple representation styles
- PDB and SMILES input
- No installation required

---

## 📦 MAVEN DEPENDENCIES

```xml
<!-- CDK - Chemistry Development Kit -->
<dependency>
    <groupId>org.openscience</groupId>
    <artifactId>cdk-bundle</artifactId>
    <version>2.9</version>
</dependency>

<!-- DeepLearning4j -->
<dependency>
    <groupId>org.deeplearning4j</groupId>
    <artifactId>deeplearning4j-core</artifactId>
    <version>1.0.0-beta7</version>
</dependency>

<!-- Spring Boot -->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
    <version>3.2.0</version>
</dependency>
```

---

## 🚀 QUICK START

### Build & Run

```bash
# Clone the project
git clone https://github.com/CADDMAN8055/java-drug-discovery.git
cd java-drug-discovery

# Build with Maven
mvn clean package

# Run the JAR
java -jar target/qsar-toolkit-1.0.0.jar

# For Spring Boot API
mvn spring-boot:run
```

### Run the Streamlit Visualizer

```bash
cd java_drug_tools
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 PROJECT STRUCTURE

```
java-drug-discovery/
├── src/
│   └── main/
│       └── java/
│           └── com/
│               └── drugdiscovery/
│                   ├── CDKDemo.java
│                   ├── DescriptorDemo.java
│                   ├── FingerprintDemo.java
│                   ├── QSARModel.java
│                   └── MoleculeController.java
├── pom.xml
└── README.md
```

---

## 🎓 LEARNING PATH

1. **CDK Basics** - Parse SMILES, read SDF files, manipulate molecules
2. **Molecular Descriptors** - Calculate drug-likeness properties
3. **Fingerprints & Similarity** - Search databases by similarity
4. **DeepLearning4j** - Build neural network QSAR models
5. **Spring Boot** - Create REST APIs for drug discovery
6. **NGL.js** - Build web-based molecular viewers

---

## 🔧 TOOLS & TECHNOLOGIES

| Category | Tool |
|----------|------|
| **Cheminformatics** | CDK 2.9 |
| **Deep Learning** | DeepLearning4j 1.0.0-beta7 |
| **Web Framework** | Spring Boot 3.2.0 |
| **Visualization** | NGL.js 2.0 |
| **Build Tool** | Maven 3.x |
| **Language** | Java 17+ |

---

## 👤 FOR

Built for GM sir - Pharmaceutical AI Platform
Java Implementation for Enterprise Drug Discovery

---

## 📄 LICENSE

MIT License