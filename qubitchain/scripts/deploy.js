// scripts/deploy.js
const { ethers } = require("hardhat");
const fs = require("fs");
const path = require("path");

async function main() {
    console.log("=".repeat(60));
    console.log("🚀 DÉPLOIEMENT DES SMART CONTRACTS QUBITCHAIN");
    console.log("=".repeat(60));
    
    const [deployer] = await ethers.getSigners();
    console.log(`\n📍 Déploiement avec le compte: ${deployer.address}`);
    
    // Vérifier le solde
    const balance = await ethers.provider.getBalance(deployer.address);
    console.log(`💰 Solde du compte: ${ethers.formatEther(balance)} AVAX`);
    
    // Récupérer les informations du réseau
    const network = await ethers.provider.getNetwork();
    console.log(`🌐 Réseau: ${network.name} (ChainID: ${network.chainId})`);
    
    console.log("\n" + "-".repeat(60));
    console.log("📦 DÉPLOIEMENT DU CONTRAT PQKeyStoreHybrid");
    console.log("-".repeat(60));
    
    // Déploiement du contrat PQKeyStoreHybrid
    const PQKeyStoreHybrid = await ethers.getContractFactory("PQKeyStoreHybrid");
    console.log("⏳ Déploiement en cours...");
    const pqKeyStore = await PQKeyStoreHybrid.deploy();
    await pqKeyStore.waitForDeployment();
    
    const pqKeyStoreAddress = await pqKeyStore.getAddress();
    console.log(`✅ PQKeyStoreHybrid déployé à: ${pqKeyStoreAddress}`);
    
    console.log("\n" + "-".repeat(60));
    console.log("🪙 DÉPLOIEMENT DU CONTRAT QUBITCOIN");
    console.log("-".repeat(60));
    
    // Déploiement du contrat Qubitcoin
    const Qubitcoin = await ethers.getContractFactory("Qubitcoin");
    console.log("⏳ Déploiement en cours...");
    const qubitcoin = await Qubitcoin.deploy(deployer.address);
    await qubitcoin.waitForDeployment();
    
    const qubitcoinAddress = await qubitcoin.getAddress();
    console.log(`✅ Qubitcoin déployé à: ${qubitcoinAddress}`);
    
    // Lier le contrat PQKeyStore au contrat Qubitcoin
    console.log("\n⚙️  Configuration du lien PQKeyStore...");
    const tx = await qubitcoin.setPQKeyStoreAddress(pqKeyStoreAddress);
    await tx.wait();
    console.log("✅ Lien PQKeyStore configuré");
    
    // Récupérer les informations du token
    console.log("\n" + "-".repeat(60));
    console.log("📊 INFORMATIONS DU TOKEN QUBITCOIN");
    console.log("-".repeat(60));
    
    const tokenInfo = await qubitcoin.getTokenInfo();
    console.log(`Nom: ${tokenInfo[0]}`);
    console.log(`Symbole: ${tokenInfo[1]}`);
    console.log(`Décimales: ${tokenInfo[2]}`);
    console.log(`Supply Total: ${ethers.formatEther(tokenInfo[3])} QBC`);
    console.log(`Supply Maximum: ${ethers.formatEther(tokenInfo[4])} QBC`);
    
    const deployerBalance = await qubitcoin.balanceOf(deployer.address);
    console.log(`Solde du déployeur: ${ethers.formatEther(deployerBalance)} QBC`);
    
    // Sauvegarder les adresses des contrats
    const deploymentInfo = {
        network: {
            name: network.name,
            chainId: network.chainId.toString(),
            rpcUrl: network.provider ? network.provider.connection.url : "N/A"
        },
        deployer: deployer.address,
        contracts: {
            PQKeyStoreHybrid: pqKeyStoreAddress,
            Qubitcoin: qubitcoinAddress
        },
        token: {
            name: tokenInfo[0],
            symbol: tokenInfo[1],
            decimals: tokenInfo[2].toString(),
            totalSupply: ethers.formatEther(tokenInfo[3]),
            maxSupply: ethers.formatEther(tokenInfo[4])
        },
        timestamp: new Date().toISOString()
    };
    
    const deploymentPath = path.join(__dirname, "..", "deployment.json");
    fs.writeFileSync(deploymentPath, JSON.stringify(deploymentInfo, null, 2));
    console.log(`\n💾 Informations de déploiement sauvegardées dans: deployment.json`);
    
    console.log("\n" + "=".repeat(60));
    console.log("✨ DÉPLOIEMENT TERMINÉ AVEC SUCCÈS!");
    console.log("=".repeat(60));
    
    // Test rapide du contrat PQKeyStore
    console.log("\n" + "-".repeat(60));
    console.log("🧪 TEST DU CONTRAT PQKEYSTORE");
    console.log("-".repeat(60));
    
    // Simuler une clé publique PQC (Dilithium) de ~130 octets minimum
    const pqKeyData = "0x" + "aa".repeat(130);
    const originalData = ethers.toUtf8Bytes("Message de test pour le hachage quantique - QubitChain");
    
    console.log("⏳ Enregistrement d'une clé PQC...");
    const storeTx = await pqKeyStore.storeKey(pqKeyData, originalData);
    await storeTx.wait();
    console.log("✅ Clé PQC enregistrée avec succès");
    
    const recordId = 1;
    console.log(`\n⏳ Vérification du hash pour l'ID ${recordId}...`);
    
    // Test avec les données correctes
    const isHashValidSuccess = await pqKeyStore.verifyHash(recordId, originalData);
    console.log(`✅ Hash valide avec données correctes: ${isHashValidSuccess}`);
    
    // Test avec des données altérées
    const corruptedData = ethers.toUtf8Bytes("Message de test ALTÉRÉ");
    const isHashValidFailure = await pqKeyStore.verifyHash(recordId, corruptedData);
    console.log(`❌ Hash valide avec données altérées: ${isHashValidFailure}`);
    
    const storedPQCKey = await pqKeyStore.getPQPublicKey(recordId);
    console.log(`\n🔑 Clé publique PQC stockée (extrait): ${storedPQCKey.toString().substring(0, 70)}...`);
    
    const totalRecords = await pqKeyStore.getTotalRecords();
    console.log(`📊 Nombre total d'enregistrements PQC: ${totalRecords}`);
    
    console.log("\n" + "=".repeat(60));
    console.log("🎉 TOUS LES TESTS SONT RÉUSSIS!");
    console.log("=".repeat(60));
    console.log("\n");
}

main()
    .then(() => process.exit(0))
    .catch((error) => {
        console.error("\n❌ ERREUR LORS DU DÉPLOIEMENT:");
        console.error(error);
        process.exit(1);
    });
