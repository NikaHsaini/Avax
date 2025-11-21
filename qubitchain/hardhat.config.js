require("@nomicfoundation/hardhat-toolbox");
require("dotenv").config();

// Configuration des réseaux Avalanche
// IMPORTANT: Définissez votre clé privée dans le fichier .env
const PRIVATE_KEY = process.env.PRIVATE_KEY || "0x0000000000000000000000000000000000000000000000000000000000000000";

/** @type import('hardhat/config').HardhatUserConfig */
module.exports = {
  solidity: {
    version: "0.8.20",
    settings: {
      optimizer: {
        enabled: true,
        runs: 200
      }
    }
  },
  networks: {
    // Avalanche Fuji Testnet (C-Chain)
    fuji: {
      url: "https://api.avax-test.network/ext/bc/C/rpc",
      chainId: 43113,
      accounts: [PRIVATE_KEY],
      timeout: 60000,
      gasPrice: 25000000000 // 25 gwei
    },
    // Avalanche Mainnet (C-Chain)
    mainnet: {
      url: "https://api.avax.network/ext/bc/C/rpc",
      chainId: 43114,
      accounts: [PRIVATE_KEY],
      timeout: 60000,
      gasPrice: 25000000000 // 25 gwei
    },
    // Réseau local Avalanche (pour développement)
    local: {
      url: "http://localhost:9650/ext/bc/C/rpc",
      chainId: 43112,
      accounts: [PRIVATE_KEY],
      timeout: 60000
    },
    // Hardhat Network (pour tests)
    hardhat: {
      chainId: 31337,
      accounts: {
        mnemonic: "test test test test test test test test test test test junk",
        count: 10
      }
    }
  },
  paths: {
    sources: "./contracts",
    tests: "./test",
    cache: "./cache",
    artifacts: "./artifacts"
  }
};
