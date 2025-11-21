// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title PQKeyStoreHybrid
 * @dev Stockage de clés Post-Quantiques (PQC) avec une vérification hybride.
 * Les clés sont simulées comme étant des clés PQC (ex: Dilithium) plus longues.
 * Le hachage utilise Keccak256, qui est la primitive EVM pour SHA-3 / FIPS 202.
 * 
 * Ce contrat permet aux utilisateurs d'enregistrer leurs clés publiques post-quantiques
 * et de vérifier l'intégrité des données signées via un hash résistant aux attaques quantiques.
 */
contract PQKeyStoreHybrid {
    // Structure pour stocker un enregistrement PQC
    struct PQCRecord {
        uint256 recordId;
        // La clé publique PQC est généralement beaucoup plus longue (ex: 2.4 KB pour Dilithium)
        bytes pqPublicKey; 
        // Hash de résistance quantique (bytes32 pour Keccak256, le "SHA-3 EVM")
        bytes32 quantumResistantHash; 
        address owner;
        uint256 timestamp;
    }

    // Mapping pour lier l'ID à l'enregistrement
    mapping(uint256 => PQCRecord) public keyRecords;
    
    // Mapping pour lier une adresse à ses enregistrements
    mapping(address => uint256[]) public ownerRecords;
    
    uint256 private nextRecordId = 1;

    // Événements d'audit
    event KeyStored(
        uint256 indexed recordId, 
        bytes32 dataHash, 
        address indexed owner,
        uint256 timestamp
    );
    
    event KeyVerified(
        uint256 indexed recordId,
        address indexed verifier,
        bool isValid
    );

    // Taille minimale requise pour une clé publique PQC (arbitraire pour la démo)
    // Dilithium-2: ~1312 bytes, Dilithium-3: ~1952 bytes, Dilithium-5: ~2592 bytes
    uint256 private constant MIN_PQ_KEY_LENGTH = 128; 

    /**
     * @dev Enregistre une clé publique PQC et hache les données de vérification.
     * @param _pqPublicKey La clé publique PQC (simulée).
     * @param _dataToVerify Les données originales à hacher et lier.
     */
    function storeKey(bytes memory _pqPublicKey, bytes memory _dataToVerify) public returns (uint256) {
        // 1. Vérification de la taille (pour simuler la longueur des clés PQC)
        require(_pqPublicKey.length >= MIN_PQ_KEY_LENGTH, "Cle PQC trop courte");

        // 2. Hachage à résistance quantique (Keccak256 est le standard EVM)
        // Utilisation de la primitive EVM, car SHA-3 n'est pas disponible sans precompile.
        bytes32 calculatedHash = keccak256(_dataToVerify);

        // 3. Stockage de l'enregistrement
        keyRecords[nextRecordId] = PQCRecord({
            recordId: nextRecordId,
            pqPublicKey: _pqPublicKey,
            quantumResistantHash: calculatedHash,
            owner: msg.sender,
            timestamp: block.timestamp
        });
        
        // 4. Ajout à la liste des enregistrements du propriétaire
        ownerRecords[msg.sender].push(nextRecordId);

        emit KeyStored(nextRecordId, calculatedHash, msg.sender, block.timestamp);
        
        uint256 currentRecordId = nextRecordId;
        nextRecordId++;
        
        return currentRecordId;
    }

    /**
     * @dev Récupère l'enregistrement et vérifie le hash.
     * @param _recordId L'ID de l'enregistrement.
     * @param _dataPourVerification Les données originales pour recalculer le hash.
     * @return isHashValid True si le hash recalculé correspond au hash stocké.
     */
    function verifyHash(uint256 _recordId, bytes memory _dataPourVerification) 
        public 
        returns (bool isHashValid) 
    {
        PQCRecord memory record = keyRecords[_recordId];
        require(record.recordId != 0, "Enregistrement non trouve");

        // Recalcul du hash
        bytes32 recalculatedHash = keccak256(_dataPourVerification);

        // Comparaison avec le hash stocké
        bool valid = recalculatedHash == record.quantumResistantHash;
        
        emit KeyVerified(_recordId, msg.sender, valid);
        
        return valid;
    }

    /**
     * @dev Récupère la clé publique PQC pour l'utiliser hors chaîne.
     * @param _recordId L'ID de l'enregistrement.
     * @return La clé publique PQC stockée.
     */
    function getPQPublicKey(uint256 _recordId) public view returns (bytes memory) {
        PQCRecord memory record = keyRecords[_recordId];
        require(record.recordId != 0, "Enregistrement non trouve");
        return record.pqPublicKey;
    }
    
    /**
     * @dev Récupère tous les enregistrements d'un propriétaire.
     * @param _owner L'adresse du propriétaire.
     * @return Un tableau d'IDs d'enregistrements.
     */
    function getOwnerRecords(address _owner) public view returns (uint256[] memory) {
        return ownerRecords[_owner];
    }
    
    /**
     * @dev Récupère les détails complets d'un enregistrement.
     * @param _recordId L'ID de l'enregistrement.
     * @return record L'enregistrement PQC complet.
     */
    function getRecord(uint256 _recordId) public view returns (PQCRecord memory) {
        require(keyRecords[_recordId].recordId != 0, "Enregistrement non trouve");
        return keyRecords[_recordId];
    }
    
    /**
     * @dev Retourne le nombre total d'enregistrements.
     * @return Le nombre total d'enregistrements.
     */
    function getTotalRecords() public view returns (uint256) {
        return nextRecordId - 1;
    }
}
