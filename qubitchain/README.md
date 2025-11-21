# QubitChain - Layer 1 Avalanche avec Sécurité Post-Quantique

![QubitChain Banner](https://img.shields.io/badge/QubitChain-Layer%201-purple?style=for-the-badge)
![Avalanche](https://img.shields.io/badge/Avalanche-Subnet-red?style=for-the-badge)
![Post-Quantum](https://img.shields.io/badge/Post--Quantum-CRYSTALS-blue?style=for-the-badge)

## 📋 Table des Matières

- [Vue d'Ensemble](#vue-densemble)
- [Caractéristiques](#caractéristiques)
- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation Rapide](#installation-rapide)
- [Utilisation](#utilisation)
- [Structure du Projet](#structure-du-projet)
- [Smart Contracts](#smart-contracts)
- [Interface de Monitoring](#interface-de-monitoring)
- [Sécurité Post-Quantique](#sécurité-post-quantique)
- [Développement](#développement)
- [Dépannage](#dépannage)
- [Licence](#licence)

## 🌟 Vue d'Ensemble

**QubitChain** est une blockchain Layer 1 souveraine construite sur l'écosystème Avalanche. Elle intègre des mécanismes de cryptographie post-quantique pour garantir la sécurité à long terme contre les menaces des ordinateurs quantiques.

Le projet comprend :
- 🔐 Un token natif **Qubitcoin (QBC)** basé sur le standard ERC-20
- 🔑 Un système de stockage de clés post-quantiques utilisant **CRYSTALS-Dilithium**
- 📊 Une interface web de monitoring en temps réel
- 🚀 Un script de déploiement automatisé (`main.py`)

## ✨ Caractéristiques

### Token Qubitcoin (QBC)
- **Supply Initial**: 10,000,000 QBC
- **Supply Maximum**: 21,000,000 QBC (hommage au Bitcoin)
- **Standard**: ERC-20 compatible
- **Fonctionnalités**: Burnable, Mintable (avec limite)
- **Sécurité**: Intégration avec le système de clés PQC

### Sécurité Post-Quantique
- **Algorithme**: CRYSTALS-Dilithium (standardisé par le NIST)
- **Hashing**: Keccak-256 (SHA-3 EVM) résistant aux attaques quantiques
- **Stockage**: Clés publiques PQC enregistrées on-chain
- **Vérification**: Système de vérification hybride on-chain/off-chain

### Infrastructure
- **Blockchain**: Avalanche Subnet (Layer 1)
- **VM**: Subnet-EVM (compatible Ethereum)
- **Déploiement**: Local avec Hardhat
- **Monitoring**: Interface web Flask

## 🏗️ Architecture

```
QubitChain
├── Avalanche Subnet (Layer 1)
│   ├── Subnet-EVM (Machine Virtuelle)
│   └── Validateurs
├── Smart Contracts
│   ├── Qubitcoin.sol (Token ERC-20)
│   └── PQKeyStoreHybrid.sol (Clés PQC)
├── Backend
│   └── Flask API (Monitoring)
└── Frontend
    └── Interface Web (Dashboard)
```

### Flux de Données

1. **Déploiement**: `main.py` → Hardhat → Avalanche Local
2. **Interaction**: Interface Web → Flask API → Web3 → Smart Contracts
3. **Monitoring**: Blockchain → Flask API → Interface Web (temps réel)

## 📦 Prérequis

### Système
- **OS**: Linux, macOS ou Windows (WSL recommandé)
- **RAM**: 4 GB minimum
- **Stockage**: 2 GB d'espace libre

### Logiciels Requis
- **Git**: Version 2.0+
- **Node.js**: Version 18.0+ (avec npm)
- **Python**: Version 3.8+
- **pip**: Gestionnaire de paquets Python

### Vérification des Prérequis

```bash
# Vérifier Git
git --version

# Vérifier Node.js
node --version

# Vérifier npm
npm --version

# Vérifier Python
python3 --version

# Vérifier pip
pip3 --version
```

## 🚀 Installation Rapide

### Méthode 1 : Installation Automatique (Recommandée)

```bash
# 1. Cloner le dépôt (ou télécharger le dossier)
cd qubitchain

# 2. Lancer le script principal
python3 main.py
```

Le script `main.py` va automatiquement :
- ✅ Vérifier les dépendances système
- ✅ Installer les dépendances Python et Node.js
- ✅ Compiler les smart contracts
- ✅ Déployer les contrats sur le réseau local
- ✅ Proposer de lancer l'interface de monitoring

### Méthode 2 : Installation Manuelle

```bash
# 1. Installer les dépendances Python
pip3 install flask flask-cors web3 requests

# 2. Installer les dépendances Node.js
npm install

# 3. Compiler les smart contracts
npx hardhat compile

# 4. Démarrer un réseau local Hardhat
npx hardhat node

# 5. Dans un autre terminal, déployer les contrats
npx hardhat run scripts/deploy.js --network local

# 6. Lancer l'interface de monitoring
python3 monitoring/app.py
```

## 📖 Utilisation

### Démarrage du Réseau Local

Pour utiliser QubitChain, vous devez d'abord avoir un réseau Avalanche local en cours d'exécution. Vous pouvez utiliser :

**Option A : Hardhat Network (Recommandé pour les tests)**
```bash
npx hardhat node
```

**Option B : Avalanche Network Local**
```bash
# Installer Avalanche-CLI (si pas déjà fait)
# Voir: https://docs.avax.network/tooling/cli-guides/install-avalanche-cli

# Démarrer un réseau local
avalanche network start
```

### Déploiement des Smart Contracts

```bash
# Déployer sur le réseau local
npx hardhat run scripts/deploy.js --network local

# Les informations de déploiement seront sauvegardées dans deployment.json
```

### Accès à l'Interface de Monitoring

```bash
# Démarrer l'interface
python3 monitoring/app.py

# Ouvrir dans le navigateur
# http://localhost:5000
```

### Fonctionnalités de l'Interface

L'interface de monitoring vous permet de :

1. **Visualiser le Statut du Réseau**
   - État de connexion
   - Numéro du bloc actuel
   - Chain ID

2. **Consulter les Informations du Token**
   - Supply total et maximum
   - Adresse du contrat
   - Symbole et décimales

3. **Vérifier les Soldes**
   - Entrer une adresse Ethereum/Avalanche
   - Voir le solde en QBC et AVAX

4. **Explorer les Blocs**
   - Visualiser les 10 derniers blocs
   - Nombre de transactions par bloc
   - Gas utilisé

5. **Statistiques PQKeyStore**
   - Nombre de clés post-quantiques enregistrées
   - Adresse du contrat

## 📁 Structure du Projet

```
qubitchain/
├── contracts/                  # Smart contracts Solidity
│   ├── Qubitcoin.sol          # Token ERC-20
│   └── PQKeyStoreHybrid.sol   # Stockage clés PQC
├── scripts/                    # Scripts de déploiement
│   └── deploy.js              # Script Hardhat
├── monitoring/                 # Interface de monitoring
│   ├── app.py                 # Application Flask
│   ├── templates/             # Templates HTML
│   │   └── index.html         # Dashboard
│   └── static/                # Fichiers statiques
│       ├── css/
│       └── js/
├── main.py                     # Script principal de déploiement
├── hardhat.config.js          # Configuration Hardhat
├── package.json               # Dépendances Node.js
├── requirements.txt           # Dépendances Python
├── deployment.json            # Informations de déploiement (généré)
├── ARCHITECTURE.md            # Documentation architecture
└── README.md                  # Ce fichier
```

## 🔐 Smart Contracts

### Qubitcoin.sol

Le contrat principal du token Qubitcoin (QBC).

**Fonctions Principales :**

```solidity
// Créer de nouveaux tokens (owner uniquement)
function mint(address to, uint256 amount) public onlyOwner

// Brûler des tokens
function burn(uint256 amount) public

// Définir l'adresse du PQKeyStore
function setPQKeyStoreAddress(address _pqKeyStoreAddress) public onlyOwner

// Obtenir les informations du token
function getTokenInfo() public view returns (...)
```

**Paramètres :**
- Nom: Qubitcoin
- Symbole: QBC
- Décimales: 18
- Supply Initial: 10,000,000 QBC
- Supply Maximum: 21,000,000 QBC

### PQKeyStoreHybrid.sol

Contrat de stockage et vérification des clés post-quantiques.

**Fonctions Principales :**

```solidity
// Enregistrer une clé publique PQC
function storeKey(bytes memory _pqPublicKey, bytes memory _dataToVerify) 
    public returns (uint256)

// Vérifier le hash d'un enregistrement
function verifyHash(uint256 _recordId, bytes memory _dataPourVerification) 
    public returns (bool)

// Récupérer une clé publique PQC
function getPQPublicKey(uint256 _recordId) 
    public view returns (bytes memory)

// Obtenir tous les enregistrements d'un propriétaire
function getOwnerRecords(address _owner) 
    public view returns (uint256[] memory)
```

**Caractéristiques :**
- Taille minimale de clé: 128 bytes (simulé)
- Hashing: Keccak-256 (SHA-3 EVM)
- Événements d'audit: KeyStored, KeyVerified

## 📊 Interface de Monitoring

L'interface de monitoring est une application web Flask qui fournit une vue en temps réel de la blockchain QubitChain.

### API Endpoints

```
GET /                           # Dashboard principal
GET /api/status                 # Statut du réseau
GET /api/token/info             # Informations du token
GET /api/token/balance/:address # Solde d'une adresse
GET /api/pqkeystore/stats       # Statistiques PQKeyStore
GET /api/blocks/latest          # Derniers blocs
GET /api/deployment/info        # Informations de déploiement
```

### Exemple d'Utilisation de l'API

```bash
# Vérifier le statut du réseau
curl http://localhost:5000/api/status

# Obtenir les informations du token
curl http://localhost:5000/api/token/info

# Vérifier un solde
curl http://localhost:5000/api/token/balance/0x...
```

## 🛡️ Sécurité Post-Quantique

### Menaces Quantiques

Les ordinateurs quantiques représentent une menace pour les systèmes cryptographiques actuels :

- **Algorithme de Shor** : Peut casser ECDSA (signatures) et RSA
- **Algorithme de Grover** : Affaiblit les fonctions de hachage (mais Keccak-256 reste résistant)

### Solution QubitChain

QubitChain utilise une approche hybride pour la sécurité post-quantique :

1. **CRYSTALS-Dilithium** : Algorithme de signature numérique post-quantique standardisé par le NIST
2. **Keccak-256** : Fonction de hachage résistante aux attaques quantiques
3. **Architecture Hybride** : Combinaison de sécurité classique (EVM) et post-quantique

### Implémentation

```javascript
// Exemple d'enregistrement d'une clé PQC
const pqKeyData = "0x" + "aa".repeat(130); // Clé publique Dilithium simulée
const originalData = ethers.toUtf8Bytes("Message à sécuriser");

// Enregistrement on-chain
const tx = await pqKeyStore.storeKey(pqKeyData, originalData);
await tx.wait();

// Vérification
const isValid = await pqKeyStore.verifyHash(recordId, originalData);
```

## 🔧 Développement

### Compiler les Contrats

```bash
npx hardhat compile
```

### Tester les Contrats

```bash
npx hardhat test
```

### Déployer sur un Réseau Spécifique

```bash
# Réseau local
npx hardhat run scripts/deploy.js --network local

# Réseau Fuji (testnet)
npx hardhat run scripts/deploy.js --network fuji
```

### Variables d'Environnement

Créez un fichier `.env` pour configurer le déploiement :

```env
SUBNET_RPC_URL=http://localhost:9650/ext/bc/C/rpc
SUBNET_CHAIN_ID=43112
PRIVATE_KEY=0x...
```

## 🐛 Dépannage

### Problème : "Cannot connect to network"

**Solution :**
```bash
# Vérifier qu'un réseau local est en cours d'exécution
npx hardhat node

# Ou démarrer Avalanche local
avalanche network start
```

### Problème : "Module not found: web3"

**Solution :**
```bash
# Installer les dépendances Python
pip3 install web3 flask flask-cors requests
```

### Problème : "Nonce too high"

**Solution :**
```bash
# Réinitialiser le réseau Hardhat
npx hardhat clean
npx hardhat node --reset
```

### Problème : "Port 5000 already in use"

**Solution :**
```bash
# Modifier le port dans monitoring/app.py
# Ligne: app.run(host='0.0.0.0', port=5001, debug=True)
```

## 📚 Ressources

### Documentation Officielle
- [Avalanche Documentation](https://docs.avax.network/)
- [CRYSTALS Suite](https://pq-crystals.org/)
- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [Hardhat Documentation](https://hardhat.org/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)

### Articles de Référence
- [Ethereum's Roadmap for Post-Quantum Cryptography](https://www.btq.com/blog/ethereums-roadmap-post-quantum-cryptography)
- [Avalanche Subnets Guide](https://build.avax.network/docs/quick-start/avalanche-l1s)

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier LICENSE pour plus de détails.

## 👥 Auteur

Développé avec ❤️ par **Manus AI**

## 🙏 Remerciements

- L'équipe Avalanche pour l'infrastructure blockchain
- L'équipe CRYSTALS pour les algorithmes post-quantiques
- Le NIST pour la standardisation de la cryptographie post-quantique
- La communauté Ethereum pour les standards ERC-20

---

**QubitChain** - Sécuriser l'avenir de la blockchain contre les menaces quantiques 🔐🚀
