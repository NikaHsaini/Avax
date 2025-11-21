# Architecture du Projet QubitChain

## 1. Vue d'Ensemble

Le projet QubitChain vise à créer une blockchain Layer 1 souveraine sur l'écosystème Avalanche, nommée **QubitChain**. Cette blockchain intègrera des mécanismes de cryptographie post-quantique pour garantir sa sécurité à long terme contre les menaces des ordinateurs quantiques. Le projet comprendra également un token natif, le **Qubitcoin (QBC)**, et une interface graphique pour le monitoring du réseau.

L'architecture s'articule autour des composants suivants :

- **Infrastructure Avalanche**: Utilisation d'une Subnet Avalanche pour créer le Layer 1 QubitChain.
- **Smart Contracts**: Développement d'un contrat pour le token Qubitcoin (QBC) en Solidity, intégrant une couche de sécurité post-quantique.
- **Sécurité Post-Quantique**: Implémentation de l'algorithme de signature **CRYSTALS-Dilithium** pour la validation des transactions ou la gestion d'identités sécurisées.
- **Script de Déploiement**: Un script `main.py` qui automatisera l'installation des dépendances, la configuration de l'environnement local et le lancement du réseau.
- **Interface de Monitoring**: Une application web locale pour visualiser l'état de la blockchain, les transactions et les soldes de tokens.

## 2. Architecture du Layer 1 QubitChain

QubitChain sera implémenté comme une **Subnet Avalanche**. Cela nous permet de définir nos propres règles de réseau, notre modèle économique de token et d'isoler les performances de notre blockchain.

- **Machine Virtuelle (VM)**: Nous utiliserons la **Subnet-EVM** par défaut. C'est un fork de `go-ethereum` qui est entièrement compatible avec l'EVM d'Ethereum, ce qui nous permet de déployer des smart contracts écrits en Solidity.
- **Déploiement Local**: Pour le développement et les tests, nous déploierons un réseau Avalanche local à l'aide de l'outil **Avalanche-CLI**. Cela nous permettra de simuler un environnement multi-nœuds sur une seule machine.
- **Configuration du Genesis**: Le fichier `genesis.json` de la Subnet sera configuré pour pré-allouer des tokens Qubitcoin à une adresse de déploiement et pour définir les paramètres initiaux du réseau.

## 3. Smart Contract du Token Qubitcoin (QBC)

Le Qubitcoin sera un token fongible dont le contrat sera déployé sur la QubitChain. Nous nous baserons sur un standard de token comme l'ERC-20, mais avec des fonctionnalités étendues pour la sécurité post-quantique.

- **Standard**: ERC-20 de base pour la fongibilité, avec des fonctions comme `transfer`, `approve`, `balanceOf`, etc.
- **Sécurité Post-Quantique**: Le contrat ne gèrera pas directement les signatures post-quantiques on-chain, car cela serait trop coûteux en gaz. À la place, nous adopterons une approche hybride inspirée du document fourni :
    1.  **Enregistrement de Clé Publique**: Les utilisateurs pourront enregistrer leur clé publique post-quantique (Dilithium) dans un smart contract dédié (un `PQKeyStore`).
    2.  **Vérification Off-Chain, Preuve On-Chain**: Les transactions pourront être signées off-chain avec une clé privée Dilithium. La transaction soumise à la blockchain inclura la signature et un message. Un validateur ou un autre service off-chain pourra vérifier la signature. La preuve de cette vérification (par exemple, un hash) sera enregistrée on-chain.
    3.  **Contrat `PQKeyStoreHybrid.sol`**: Nous nous inspirerons du contrat fourni pour stocker le hash de la clé publique PQC et permettre une vérification.

## 4. Script de Déploiement `main.py`

Le fichier `main.py` sera le point d'entrée pour lancer l'ensemble du projet en local. Il orchestrera les étapes suivantes à l'aide de sous-processus et de scripts shell :

1.  **Vérification des Dépendances**: Le script vérifiera la présence des outils requis (`git`, `npm`, `node`, `go`, `python3`, `pip3`, `avalanche-cli`). Si un outil est manquant, il guidera l'utilisateur pour l'installation.
2.  **Installation des Paquets**: Il installera les paquets `npm` pour le projet Hardhat et les paquets `pip` pour les scripts Python (par exemple, `pqcrypto`).
3.  **Lancement du Réseau Avalanche Local**: Le script utilisera `avalanche-cli` pour démarrer un réseau local et créer la Subnet QubitChain.
4.  **Déploiement des Smart Contracts**: Il utilisera `hardhat` pour compiler et déployer les smart contracts (Qubitcoin, PQKeyStore) sur la Subnet locale.
5.  **Lancement de l'Interface Graphique**: Une fois le backend prêt, il lancera l'application web de monitoring.

## 5. Interface Graphique de Monitoring

L'interface graphique sera une application web simple, développée avec des technologies modernes, pour fournir une vue d'ensemble de la QubitChain locale.

- **Technologie**: Nous utiliserons **Flask** ou **FastAPI** pour le backend Python, qui servira une interface frontend simple en HTML/CSS/JavaScript (potentiellement avec un framework comme **Vue.js** ou **React** pour la réactivité).
- **Fonctionnalités**:
    - **Statut du Réseau**: Affichage de l'URL RPC, du ChainID et du statut des nœuds locaux.
    - **Explorateur de Blocs Simplifié**: Visualisation des derniers blocs et transactions.
    - **Portefeuille (Wallet)**: Une interface pour consulter le solde de Qubitcoin d'une adresse donnée.
    - **Interaction Post-Quantique**: Une section pour générer une paire de clés Dilithium (via un appel au backend Python), enregistrer la clé publique sur la blockchain et signer un message de test.

Ce design modulaire permettra de développer et de tester chaque composant de manière indépendante avant de les intégrer dans le produit final.
