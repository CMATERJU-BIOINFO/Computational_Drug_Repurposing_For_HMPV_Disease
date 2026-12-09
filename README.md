# Can MD simulation of protein-ligand docking identify potential targets for HMPV drug repurposing?

# Abstract
<p align="justify">
Human Metapneumovirus (HMPV), a widespread respiratory virus, remains a considerable public health concern, particularly among infants, older adults, and immunocompromised individuals. Currently, treatment is primarily supportive, as no licensed antiviral therapy specifically targeting HMPV is available. This paper introduces a computational method to identify major regulatory proteins, referred to as spreader nodes, within the HMPV-human Pathogen-Host Interaction Network (PHIN). Based on the premise that pathogen (HMPV)-host (human) interactions significantly affect disease progression, a quantitative measure known as the Spreadability Index is employed, incorporating topological characteristics such as Edge Ratio, Neighborhood Diversity, and Node Weight. This metric enables the identification of key host spreader proteins that may contribute to infection dissemination. A drug repurposing study using spreader-node signatures identifies two Food and Drug Administration (FDA)-approved drugs, Fostamatinib (DrugBank ID: DB12010) and Pseudoephedrine (DrugBank ID: DB00852), as prospective candidates for further investigation. To investigate their structural interactions with HMPV-related targets, molecular docking is performed using AutoDock Vina on available viral-host protein complexes involving three HMPV Fusion (F) protein conformations (PDB IDs: 5WB0 and 5L1X) and the host spreader proteins MARK3 and ATF1. The docking results indicate favourable interactions of Fostamatinib with the HMPV-F-containing virus-host protein complexes, suggesting its potential to influence HMPV-related virus-host dynamics, which is further supported by molecular dynamics (MD) simulations.
</p>

# Computational Model

<!--<img width="1712" height="974" alt="image" src="https://github.com/user-attachments/assets/23be795e-1742-49aa-9f8d-cec3e6f082af"/> -->
<img width="1069" height="601" alt="image" src="https://github.com/user-attachments/assets/69c251bd-4a18-47fb-9c90-b0b1fd0a62d3" />

# Files to run:
<p align="justify">
1. <b>Detection of Spreader Nodes:</b> Run Spreader_Node_Selection.py --> Input/Output Folder: Final outputs
</p> 
<p align="justify">
2. <b>Mapping of Spreaders to Drugs in DrugBank:</b> Run Drug_Drugbank_Selection.py --> Input/Output Folder: Spreader Node Detection & Gene-Drug Mapping (DrugBank & DGIDB).
</p> 
<p align="justify">
3. <b>Mapping of Spreaders to Drugs in DGIdb:</b> Run Spreader_Drug_Mapping_DgiDB.py --> Input/Output Folder: Spreader Node Detection & Gene-Drug Mapping (DrugBank & DGIDB).
</p> 

# Docking

<p align="justify">
<b>Software used : </b>
</p>
<p align="justify">
  1. AutoDock Tool version 1.5.7 
</p>
<p align="justify">
  2. BIOVIA Discovery Studio 2020
</p>
<p align="justify">
  The pdb files for the protein and ligands structures are present in the "Docking_files.zip" folder. The files generated post docking are also present in the respective ligand folders.
</p>
