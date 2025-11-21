#!/usr/bin/env python3
"""
QubitChain - Main Deployment Script
====================================

Ce script orchestre le déploiement complet du Layer 1 QubitChain sur Avalanche.
Il gère l'installation des dépendances, la configuration du réseau Avalanche,
le déploiement des smart contracts et le lancement de l'interface de monitoring.

Auteur: Manus AI
Version: 2.0.0 - Avalanche Edition
"""

import os
import sys
import subprocess
import json
import time
import platform
import shutil
from pathlib import Path

# Couleurs pour l'affichage terminal
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RED = '\033[91m'

def print_header(text):
    """Affiche un en-tête formaté."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(70)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")

def print_step(text):
    """Affiche une étape formatée."""
    print(f"{Colors.OKCYAN}{Colors.BOLD}▶ {text}{Colors.ENDC}")

def print_success(text):
    """Affiche un message de succès."""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_warning(text):
    """Affiche un avertissement."""
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text):
    """Affiche une erreur."""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def run_command(cmd, cwd=None, shell=False, check=True, capture_output=False):
    """Exécute une commande shell."""
    try:
        if capture_output:
            result = subprocess.run(
                cmd if shell else cmd.split(),
                cwd=cwd,
                shell=shell,
                check=check,
                capture_output=True,
                text=True
            )
            return result.stdout.strip()
        else:
            subprocess.run(
                cmd if shell else cmd.split(),
                cwd=cwd,
                shell=shell,
                check=check
            )
            return None
    except subprocess.CalledProcessError as e:
        if check:
            print_error(f"Erreur lors de l'exécution de la commande: {cmd}")
            if capture_output and e.stderr:
                print_error(f"Détails: {e.stderr}")
            raise
        return None

def check_command_exists(command):
    """Vérifie si une commande existe."""
    return shutil.which(command) is not None

def check_dependencies():
    """Vérifie les dépendances système."""
    print_step("Vérification des dépendances système...")
    
    dependencies = {
        "git": "Git",
        "node": "Node.js",
        "npm": "NPM",
        "python3": "Python 3"
    }
    
    missing = []
    for cmd, name in dependencies.items():
        if check_command_exists(cmd):
            print_success(f"{name} est installé")
        else:
            print_error(f"{name} n'est pas installé")
            missing.append(name)
    
    if missing:
        print_error(f"Dépendances manquantes: {', '.join(missing)}")
        print_warning("Veuillez installer les dépendances manquantes avant de continuer.")
        sys.exit(1)
    
    print_success("Toutes les dépendances système sont installées\n")

def install_python_dependencies():
    """Installe les dépendances Python."""
    print_step("Installation des dépendances Python...")
    
    requirements = [
        "flask>=3.0.0",
        "flask-cors>=4.0.0",
        "web3>=6.0.0",
        "requests>=2.31.0",
        "python-dotenv>=1.0.0"
    ]
    
    # Créer le fichier requirements.txt
    with open("requirements.txt", "w") as f:
        f.write("\n".join(requirements))
    
    try:
        run_command(f"{sys.executable} -m pip install -q -r requirements.txt")
        print_success("Dépendances Python installées\n")
    except Exception as e:
        print_error(f"Erreur lors de l'installation des dépendances Python: {e}")
        sys.exit(1)

def install_node_dependencies():
    """Installe les dépendances Node.js."""
    print_step("Installation des dépendances Node.js...")
    
    if not os.path.exists("package.json"):
        print_error("package.json introuvable!")
        sys.exit(1)
    
    try:
        run_command("npm install --silent", cwd=".", shell=True)
        print_success("Dépendances Node.js installées\n")
    except Exception as e:
        print_error(f"Erreur lors de l'installation des dépendances Node.js: {e}")
        sys.exit(1)

def setup_env_file():
    """Configure le fichier .env pour Avalanche."""
    print_step("Configuration du fichier .env...")
    
    if os.path.exists(".env"):
        print_warning("Le fichier .env existe déjà. Voulez-vous le reconfigurer? (o/n): ")
        response = input().strip().lower()
        if response != 'o':
            print_success("Configuration existante conservée\n")
            return
    
    print("\n" + Colors.BOLD + "Configuration du réseau Avalanche" + Colors.ENDC)
    print("=" * 50)
    print("\n1. Fuji Testnet (recommandé pour les tests)")
    print("2. Mainnet (production - nécessite des AVAX réels)")
    print("3. Local (réseau Avalanche local)")
    
    choice = input("\nChoisissez le réseau (1/2/3) [1]: ").strip() or "1"
    
    network_configs = {
        "1": {
            "name": "fuji",
            "rpc": "https://api.avax-test.network/ext/bc/C/rpc",
            "chain_id": "43113",
            "explorer": "https://testnet.snowtrace.io"
        },
        "2": {
            "name": "mainnet",
            "rpc": "https://api.avax.network/ext/bc/C/rpc",
            "chain_id": "43114",
            "explorer": "https://snowtrace.io"
        },
        "3": {
            "name": "local",
            "rpc": "http://localhost:9650/ext/bc/C/rpc",
            "chain_id": "43112",
            "explorer": "http://localhost:8080"
        }
    }
    
    config = network_configs.get(choice, network_configs["1"])
    
    print(f"\n{Colors.OKGREEN}Réseau sélectionné: {config['name'].upper()}{Colors.ENDC}")
    print(f"RPC: {config['rpc']}")
    print(f"Chain ID: {config['chain_id']}")
    
    # Demander la clé privée
    print(f"\n{Colors.WARNING}IMPORTANT: Clé Privée{Colors.ENDC}")
    print("Entrez votre clé privée (format: 0x...)")
    
    if choice == "1":  # Fuji
        print(f"{Colors.OKCYAN}Pour obtenir des AVAX de test:{Colors.ENDC}")
        print("1. Créez un wallet sur https://core.app")
        print("2. Obtenez des AVAX gratuits sur https://faucet.avax.network")
    
    private_key = input("\nClé privée: ").strip()
    
    if not private_key.startswith("0x"):
        private_key = "0x" + private_key
    
    if len(private_key) != 66:
        print_warning("La clé privée semble invalide (doit faire 64 caractères + 0x)")
        print_warning("Continuez quand même? (o/n): ")
        if input().strip().lower() != 'o':
            sys.exit(1)
    
    # Créer le fichier .env
    env_content = f"""# Configuration Avalanche QubitChain
NETWORK={config['name']}
RPC_URL={config['rpc']}
CHAIN_ID={config['chain_id']}
PRIVATE_KEY={private_key}
EXPLORER_URL={config['explorer']}

# Configuration de l'interface de monitoring
FLASK_PORT=5000
FLASK_DEBUG=True
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print_success("Fichier .env créé avec succès\n")
    
    # Sauvegarder la configuration pour le monitoring
    config_data = {
        "network": config['name'],
        "rpc_url": config['rpc'],
        "chain_id": config['chain_id'],
        "explorer_url": config['explorer']
    }
    
    with open("network_config.json", "w") as f:
        json.dump(config_data, f, indent=2)
    
    return config['name']

def compile_contracts():
    """Compile les smart contracts."""
    print_step("Compilation des smart contracts...")
    
    try:
        run_command("npx hardhat compile", shell=True)
        print_success("Smart contracts compilés\n")
        return True
    except Exception as e:
        print_error(f"Erreur lors de la compilation: {e}")
        return False

def deploy_contracts(network="fuji"):
    """Déploie les smart contracts sur le réseau spécifié."""
    print_step(f"Déploiement des smart contracts sur {network.upper()}...")
    
    try:
        print(f"{Colors.OKCYAN}Connexion au réseau {network.upper()}...{Colors.ENDC}")
        run_command(f"npx hardhat run scripts/deploy.js --network {network}", shell=True)
        print_success(f"Smart contracts déployés sur {network.upper()}\n")
        return True
    except Exception as e:
        print_error(f"Erreur lors du déploiement: {e}")
        
        if network == "local":
            print_warning("Le déploiement nécessite un réseau Avalanche local en cours d'exécution.")
            print_warning("Vous pouvez démarrer un réseau local avec: npx hardhat node")
        elif network == "fuji":
            print_warning("Vérifiez que:")
            print_warning("1. Votre clé privée est correcte")
            print_warning("2. Votre wallet a des AVAX de test (https://faucet.avax.network)")
            print_warning("3. Votre connexion internet fonctionne")
        
        return False

def start_monitoring_interface():
    """Démarre l'interface de monitoring."""
    print_header("INTERFACE DE MONITORING")
    
    response = input("Voulez-vous démarrer l'interface de monitoring? (o/n): ").strip().lower()
    
    if response == 'o':
        print_step("Démarrage de l'interface de monitoring...")
        
        try:
            # Lancer l'interface dans un processus séparé
            monitoring_script = os.path.join("monitoring", "app.py")
            
            if not os.path.exists(monitoring_script):
                print_error("Script de monitoring introuvable!")
                return
            
            print_success("Interface de monitoring démarrée!")
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}🌐 Interface accessible sur: http://localhost:5000{Colors.ENDC}")
            print(f"{Colors.OKCYAN}📊 API disponible sur: http://localhost:5000/api/status{Colors.ENDC}\n")
            
            # Lancer le serveur Flask
            subprocess.run([sys.executable, monitoring_script])
            
        except KeyboardInterrupt:
            print(f"\n{Colors.WARNING}Interface de monitoring arrêtée.{Colors.ENDC}")
        except Exception as e:
            print_error(f"Erreur lors du démarrage de l'interface: {e}")
    else:
        print_success("Déploiement terminé!")
        print_warning("Pour démarrer l'interface plus tard, exécutez: python3 monitoring/app.py")

def display_deployment_info():
    """Affiche les informations de déploiement."""
    if os.path.exists("deployment.json"):
        try:
            with open("deployment.json", "r") as f:
                deployment = json.load(f)
            
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}📋 INFORMATIONS DE DÉPLOIEMENT{Colors.ENDC}")
            print("=" * 70)
            print(f"\n{Colors.BOLD}Réseau:{Colors.ENDC} {deployment.get('network', 'N/A')}")
            print(f"{Colors.BOLD}Chain ID:{Colors.ENDC} {deployment.get('chainId', 'N/A')}")
            
            if 'contracts' in deployment:
                print(f"\n{Colors.BOLD}Contrats Déployés:{Colors.ENDC}")
                for name, address in deployment['contracts'].items():
                    print(f"  • {name}: {address}")
            
            if 'explorerUrl' in deployment:
                print(f"\n{Colors.BOLD}Explorateur:{Colors.ENDC} {deployment['explorerUrl']}")
            
            print("\n" + "=" * 70 + "\n")
        except Exception as e:
            print_warning(f"Impossible de lire les informations de déploiement: {e}")

def main():
    """Fonction principale."""
    print_header("QUBITCHAIN - DÉPLOIEMENT AUTOMATIQUE")
    print(f"{Colors.BOLD}Layer 1 Avalanche avec Sécurité Post-Quantique{Colors.ENDC}\n")
    
    # Vérifier les dépendances
    check_dependencies()
    
    # Installer les dépendances Python
    install_python_dependencies()
    
    # Installer les dépendances Node.js
    install_node_dependencies()
    
    # Configurer le fichier .env
    network = setup_env_file()
    
    # Compiler les smart contracts
    if not compile_contracts():
        print_error("La compilation a échoué. Arrêt du déploiement.")
        sys.exit(1)
    
    # Déployer les smart contracts
    if deploy_contracts(network):
        display_deployment_info()
    else:
        print_warning("Le déploiement a échoué, mais vous pouvez réessayer plus tard.")
        print_warning(f"Pour redéployer: npx hardhat run scripts/deploy.js --network {network}")
    
    # Démarrer l'interface de monitoring
    start_monitoring_interface()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Déploiement interrompu par l'utilisateur.{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"Erreur inattendue: {e}")
        sys.exit(1)
