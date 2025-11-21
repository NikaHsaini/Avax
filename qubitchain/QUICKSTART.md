# 🚀 Guide de Démarrage Rapide - QubitChain

Ce guide vous permettra de lancer QubitChain en quelques minutes.

## ⚡ Installation en 3 Étapes

### Étape 1 : Vérifier les Prérequis

Assurez-vous d'avoir installé :
- Git
- Node.js (v18+)
- Python 3 (v3.8+)

```bash
# Vérification rapide
git --version && node --version && python3 --version
```

### Étape 2 : Lancer le Déploiement

```bash
# Naviguer dans le dossier du projet
cd qubitchain

# Lancer le script principal
python3 main.py
```

Le script va automatiquement :
- ✅ Installer toutes les dépendances
- ✅ Compiler les smart contracts
- ✅ Déployer sur le réseau local
- ✅ Vous proposer de lancer l'interface

### Étape 3 : Accéder à l'Interface

Une fois le déploiement terminé, répondez "oui" pour lancer l'interface, puis :

```
Ouvrez votre navigateur sur : http://localhost:5000
```

## 🎯 Que Faire Ensuite ?

### 1. Explorer l'Interface de Monitoring

L'interface vous permet de :
- Voir le statut du réseau en temps réel
- Consulter les informations du token Qubitcoin
- Vérifier les soldes d'adresses
- Explorer les derniers blocs

### 2. Tester le Token Qubitcoin

```bash
# Ouvrir la console Hardhat
npx hardhat console --network local

# Interagir avec le contrat
const Qubitcoin = await ethers.getContractFactory("Qubitcoin");
const qubitcoin = await Qubitcoin.attach("ADRESSE_DU_CONTRAT");
const balance = await qubitcoin.balanceOf("VOTRE_ADRESSE");
console.log(ethers.formatEther(balance));
```

### 3. Tester le Système PQC

```bash
# Utiliser le contrat PQKeyStore
const PQKeyStore = await ethers.getContractFactory("PQKeyStoreHybrid");
const pqKeyStore = await PQKeyStore.attach("ADRESSE_DU_CONTRAT");

// Enregistrer une clé
const pqKey = "0x" + "aa".repeat(130);
const data = ethers.toUtf8Bytes("Mon message secret");
const tx = await pqKeyStore.storeKey(pqKey, data);
await tx.wait();
```

## 🔧 Commandes Utiles

```bash
# Démarrer un nouveau réseau local
npx hardhat node

# Recompiler les contrats
npx hardhat compile

# Redéployer les contrats
npx hardhat run scripts/deploy.js --network local

# Lancer uniquement l'interface
python3 monitoring/app.py
```

## ❓ Problèmes Courants

### Le réseau ne se connecte pas
```bash
# Solution : Démarrer un réseau Hardhat
npx hardhat node
```

### L'interface ne charge pas les données
```bash
# Solution : Vérifier que les contrats sont déployés
cat deployment.json
```

### Port 5000 déjà utilisé
```bash
# Solution : Modifier le port dans monitoring/app.py
# Ligne finale : app.run(host='0.0.0.0', port=5001)
```

## 📚 Documentation Complète

Pour plus d'informations, consultez :
- [README.md](README.md) - Documentation complète
- [ARCHITECTURE.md](ARCHITECTURE.md) - Architecture du projet

## 🆘 Besoin d'Aide ?

Si vous rencontrez des problèmes :
1. Consultez la section [Dépannage](README.md#dépannage) du README
2. Vérifiez que toutes les dépendances sont installées
3. Assurez-vous qu'un réseau local est en cours d'exécution

---

**Bon développement avec QubitChain ! 🔐🚀**
