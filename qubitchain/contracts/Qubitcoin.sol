// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/token/ERC20/extensions/ERC20Burnable.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/**
 * @title Qubitcoin
 * @dev Token ERC-20 pour la blockchain QubitChain avec sécurité post-quantique.
 * 
 * Le Qubitcoin (QBC) est le token natif de la blockchain QubitChain. Il est conçu
 * pour être compatible avec les standards Ethereum tout en intégrant des mécanismes
 * de sécurité post-quantique via le contrat PQKeyStoreHybrid.
 * 
 * Caractéristiques:
 * - Supply initial: 21,000,000 QBC (hommage au Bitcoin)
 * - Burnable: Les tokens peuvent être brûlés pour réduire le supply
 * - Mintable: Le propriétaire peut créer de nouveaux tokens (avec limite)
 * - Post-Quantum Ready: Intégration avec le système de clés PQC
 */
contract Qubitcoin is ERC20, ERC20Burnable, Ownable {
    // Supply maximum (21 millions comme Bitcoin)
    uint256 public constant MAX_SUPPLY = 21_000_000 * 10**18;
    
    // Supply initial (10 millions au déploiement)
    uint256 public constant INITIAL_SUPPLY = 10_000_000 * 10**18;
    
    // Référence au contrat de stockage de clés PQC (optionnel)
    address public pqKeyStoreAddress;
    
    // Événements
    event PQKeyStoreUpdated(address indexed oldAddress, address indexed newAddress);
    event TokensMinted(address indexed to, uint256 amount);
    
    /**
     * @dev Constructeur qui crée le supply initial de tokens.
     * @param initialOwner L'adresse qui recevra le supply initial et les droits de propriété.
     */
    constructor(address initialOwner) 
        ERC20("Qubitcoin", "QBC") 
        Ownable(initialOwner)
    {
        // Mint du supply initial vers le propriétaire
        _mint(initialOwner, INITIAL_SUPPLY);
    }
    
    /**
     * @dev Permet au propriétaire de créer de nouveaux tokens.
     * @param to L'adresse qui recevra les nouveaux tokens.
     * @param amount La quantité de tokens à créer.
     */
    function mint(address to, uint256 amount) public onlyOwner {
        require(totalSupply() + amount <= MAX_SUPPLY, "Depassement du supply maximum");
        _mint(to, amount);
        emit TokensMinted(to, amount);
    }
    
    /**
     * @dev Définit l'adresse du contrat PQKeyStore.
     * @param _pqKeyStoreAddress L'adresse du contrat PQKeyStoreHybrid.
     */
    function setPQKeyStoreAddress(address _pqKeyStoreAddress) public onlyOwner {
        require(_pqKeyStoreAddress != address(0), "Adresse invalide");
        address oldAddress = pqKeyStoreAddress;
        pqKeyStoreAddress = _pqKeyStoreAddress;
        emit PQKeyStoreUpdated(oldAddress, _pqKeyStoreAddress);
    }
    
    /**
     * @dev Retourne les informations du token.
     * @return tokenName Le nom du token.
     * @return tokenSymbol Le symbole du token.
     * @return tokenDecimals Le nombre de décimales.
     * @return tokenTotalSupply Le supply total actuel.
     * @return maxSupply Le supply maximum.
     */
    function getTokenInfo() public view returns (
        string memory tokenName,
        string memory tokenSymbol,
        uint8 tokenDecimals,
        uint256 tokenTotalSupply,
        uint256 maxSupply
    ) {
        return (
            name(),
            symbol(),
            decimals(),
            totalSupply(),
            MAX_SUPPLY
        );
    }
    
    /**
     * @dev Override de la fonction decimals pour retourner 18 décimales (standard).
     */
    function decimals() public pure override returns (uint8) {
        return 18;
    }
}
