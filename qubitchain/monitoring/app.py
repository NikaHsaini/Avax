#!/usr/bin/env python3
"""
QubitChain Monitoring Interface
================================

Interface web de monitoring pour la blockchain QubitChain.
Permet de visualiser l'état du réseau, les transactions et les soldes de tokens.

Auteur: Manus AI
Version: 1.0.0
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import json
import os
from pathlib import Path
from web3 import Web3
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration
BASE_DIR = Path(__file__).parent.parent.absolute()
DEPLOYMENT_FILE = BASE_DIR / "deployment.json"
NETWORK_CONFIG_FILE = BASE_DIR / "network_config.json"

# Charger la configuration réseau
def load_network_config():
    """Charge la configuration réseau depuis network_config.json."""
    if NETWORK_CONFIG_FILE.exists():
        with open(NETWORK_CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {
        "network": "local",
        "rpc_url": "http://localhost:9650/ext/bc/C/rpc",
        "chain_id": "43112",
        "explorer_url": "http://localhost:8080"
    }

# Charger les informations de déploiement
def load_deployment_info():
    """Charge les informations de déploiement depuis deployment.json."""
    if DEPLOYMENT_FILE.exists():
        with open(DEPLOYMENT_FILE, 'r') as f:
            return json.load(f)
    return None

# Initialiser Web3
def get_web3():
    """Retourne une instance Web3 connectée au réseau configuré."""
    network_config = load_network_config()
    rpc_url = network_config.get('rpc_url', 'http://localhost:9650/ext/bc/C/rpc')
    
    try:
        w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={'timeout': 30}))
        return w3 if w3.is_connected() else None
    except Exception as e:
        print(f"Erreur de connexion Web3: {e}")
        return None

# ABIs des contrats (simplifiés)
QUBITCOIN_ABI = [
    {
        "inputs": [{"internalType": "address", "name": "account", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "totalSupply",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "getTokenInfo",
        "outputs": [
            {"internalType": "string", "name": "name", "type": "string"},
            {"internalType": "string", "name": "symbol", "type": "string"},
            {"internalType": "uint8", "name": "decimals", "type": "uint8"},
            {"internalType": "uint256", "name": "totalSupply", "type": "uint256"},
            {"internalType": "uint256", "name": "maxSupply", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    }
]

PQKEYSTORE_ABI = [
    {
        "inputs": [],
        "name": "getTotalRecords",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [{"internalType": "uint256", "name": "_recordId", "type": "uint256"}],
        "name": "getRecord",
        "outputs": [
            {
                "components": [
                    {"internalType": "uint256", "name": "recordId", "type": "uint256"},
                    {"internalType": "bytes", "name": "pqPublicKey", "type": "bytes"},
                    {"internalType": "bytes32", "name": "quantumResistantHash", "type": "bytes32"},
                    {"internalType": "address", "name": "owner", "type": "address"},
                    {"internalType": "uint256", "name": "timestamp", "type": "uint256"}
                ],
                "internalType": "struct PQKeyStoreHybrid.PQCRecord",
                "name": "",
                "type": "tuple"
            }
        ],
        "stateMutability": "view",
        "type": "function"
    }
]

@app.route('/')
def index():
    """Page d'accueil."""
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    """Retourne le statut du réseau."""
    w3 = get_web3()
    deployment_info = load_deployment_info()
    
    if not w3:
        return jsonify({
            'connected': False,
            'error': 'Impossible de se connecter au réseau'
        })
    
    try:
        block_number = w3.eth.block_number
        chain_id = w3.eth.chain_id
        
        status = {
            'connected': True,
            'blockNumber': block_number,
            'chainId': chain_id,
            'timestamp': datetime.now().isoformat()
        }
        
        if deployment_info:
            status['network'] = deployment_info.get('network', {})
            status['contracts'] = deployment_info.get('contracts', {})
        
        return jsonify(status)
    except Exception as e:
        return jsonify({
            'connected': False,
            'error': str(e)
        })

@app.route('/api/token/info')
def get_token_info():
    """Retourne les informations du token Qubitcoin."""
    w3 = get_web3()
    deployment_info = load_deployment_info()
    
    if not w3 or not deployment_info:
        return jsonify({'error': 'Service non disponible'})
    
    try:
        contract_address = deployment_info['contracts']['Qubitcoin']
        contract = w3.eth.contract(address=contract_address, abi=QUBITCOIN_ABI)
        
        token_info = contract.functions.getTokenInfo().call()
        
        return jsonify({
            'name': token_info[0],
            'symbol': token_info[1],
            'decimals': token_info[2],
            'totalSupply': w3.from_wei(token_info[3], 'ether'),
            'maxSupply': w3.from_wei(token_info[4], 'ether'),
            'contractAddress': contract_address
        })
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/token/balance/<address>')
def get_balance(address):
    """Retourne le solde d'une adresse."""
    w3 = get_web3()
    deployment_info = load_deployment_info()
    
    if not w3 or not deployment_info:
        return jsonify({'error': 'Service non disponible'})
    
    try:
        if not w3.is_address(address):
            return jsonify({'error': 'Adresse invalide'})
        
        contract_address = deployment_info['contracts']['Qubitcoin']
        contract = w3.eth.contract(address=contract_address, abi=QUBITCOIN_ABI)
        
        balance = contract.functions.balanceOf(address).call()
        eth_balance = w3.eth.get_balance(address)
        
        return jsonify({
            'address': address,
            'qbcBalance': w3.from_wei(balance, 'ether'),
            'avaxBalance': w3.from_wei(eth_balance, 'ether')
        })
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/pqkeystore/stats')
def get_pqkeystore_stats():
    """Retourne les statistiques du PQKeyStore."""
    w3 = get_web3()
    deployment_info = load_deployment_info()
    
    if not w3 or not deployment_info:
        return jsonify({'error': 'Service non disponible'})
    
    try:
        contract_address = deployment_info['contracts']['PQKeyStoreHybrid']
        contract = w3.eth.contract(address=contract_address, abi=PQKEYSTORE_ABI)
        
        total_records = contract.functions.getTotalRecords().call()
        
        return jsonify({
            'totalRecords': total_records,
            'contractAddress': contract_address
        })
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/blocks/latest')
def get_latest_blocks():
    """Retourne les derniers blocs."""
    w3 = get_web3()
    
    if not w3:
        return jsonify({'error': 'Service non disponible'})
    
    try:
        current_block = w3.eth.block_number
        blocks = []
        
        # Récupérer les 10 derniers blocs
        for i in range(min(10, current_block + 1)):
            block_number = current_block - i
            block = w3.eth.get_block(block_number)
            
            blocks.append({
                'number': block.number,
                'hash': block.hash.hex(),
                'timestamp': block.timestamp,
                'transactions': len(block.transactions),
                'gasUsed': block.gasUsed,
                'gasLimit': block.gasLimit
            })
        
        return jsonify({'blocks': blocks})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/deployment/info')
def get_deployment_info():
    """Retourne les informations de déploiement."""
    deployment_info = load_deployment_info()
    
    if deployment_info:
        return jsonify(deployment_info)
    else:
        return jsonify({'error': 'Aucune information de déploiement disponible'})

if __name__ == '__main__':
    print("=" * 70)
    print("QubitChain Monitoring Interface".center(70))
    print("=" * 70)
    print(f"\n🌐 Interface accessible sur: http://localhost:5000")
    print(f"📊 API disponible sur: http://localhost:5000/api/status\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
