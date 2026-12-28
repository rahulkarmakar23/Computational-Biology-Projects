# Computational biology practice projects
Three beginner projects in neuroimaging and cancer genomics that were built while learning Python and data analysis. Each one is an exploratory analysis, so the results are descriptive and shouldn't be read as actual clinical findings.

 
## 1. Brain Volume and Dementia
 
**Script:** `Oasis_Exploratory_Analysis_Project.py`
 
**Data:** The Open Access Series of Imaging Studies (OASIS) is a public research dataset of brain scans and health information. This project uses the OASIS-1 cross-sectional data, limited to adults aged 60 and older who have a Clinical Dementia Rating (CDR). The CDR is a clinician-assigned score of dementia severity. A CDR above 0 counts as dementia.
 
**Question:** Do older adults with dementia have lower brain volume and lower scores on a memory and thinking test?
 
**Measures used:**
- Normalized whole-brain volume (nWBV): brain volume as a share of head size. Lower values mean more brain tissue loss.
- Mini-Mental State Examination (MMSE): a 30-point test of memory and thinking. Lower scores mean more impairment.
 
**Findings:**
 
| | No dementia | Dementia |
|---|---|---|
| Average nWBV | 0.752 | 0.722 |
| Average MMSE score | 29.0 | 24.3 |
 
nWBV and MMSE were moderately correlated (Pearson correlation coefficient, r = 0.40). The value of r runs from -1 to 1, where 0 means no relationship and 1 means a perfect one. Here, people with higher brain volume tended to score higher on the test.
 
**Limits:** This is exploratory. I didn't run statistical significance testing (checking whether a difference could be due to chance) and I didn't adjust for age, which matters because brain volume drops with age on its own.
 
**Next step:** Add a statistical test and compare the groups within age bands.
 
**To run it:** The data file isn't included. Request it at [oasis-brains.org](https://www.oasis-brains.org) and save it as `neuroinformatics/data/raw/oasis_cross-sectional.csv` (a comma-separated values, or CSV, file).
 
---
 
## 2. Exploring a Brain Image Template
 
**Script:** `MRI_Brain_Image.py`
 
**Data:** None to download. This uses the Montreal Neurological Institute 152 (MNI152) template, a standard "average" brain image built from the magnetic resonance imaging (MRI) scans of many people, so it isn't any one person's brain. The template is provided through Nilearn.
 
**What it does:**
- Reads the image's basic properties: its shape, its voxel size (a voxel is a three-dimensional pixel), its orientation, and its affine (a matrix that converts positions in the image grid to real-world positions in millimeters, or mm)
- Shows the brain in three views: axial (top-down), coronal (front), and sagittal (side)
- Converts between voxel coordinates and real-world (mm) coordinates
- Plots an intensity histogram (how bright the voxels are) and builds a simple threshold mask that marks every voxel with a value above 0 as brain
- Estimates the mask's volume, calculated as the number of voxels × the volume of one voxel
- Saves the mask as a Neuroimaging Informatics Technology Initiative (NIfTI) file called `brain_mask.nii.gz`
 
The plots are displayed when you run it (inline in a Jupyter notebook), and the mask file is saved in the folder you run it from.
 
**Limits:** This is a template, not a real person's scan, so there's no medical result. The threshold mask also includes some tissue that isn't brain, so the volume is a learning exercise, not an accurate brain volume.
 
---
 
## 3. Breast Cancer Gene Expression
 
**Script:** `cancer_genomics_analysis.py`
 
**Data:** The Cancer Genome Atlas (TCGA) is a large public cancer research project. This project uses its Breast Invasive Carcinoma (BRCA) data, known as TCGA-BRCA, accessed through the University of California, Santa Cruz (UCSC) Xena website (dataset `TCGA.BRCA.sampleMap/HiSeqV2`). I kept only two genes that are linked to breast cancer: breast cancer gene 1 (BRCA1) and erb-b2 receptor tyrosine kinase 2 (ERBB2). Gene expression is the process by which the information in a gene is converted into a functional product, such as a protein. It starts with copying the DNA into mRNA which is then translated into a protein. Here it is measured as the amount of mRNA made from each gene in a tissue sample using RNA sequencing.
 
**Question:** Are BRCA1 and ERBB2 expressed at higher levels in breast tumors than in normal breast tissue?
 
**Samples used:**
 
| Group | Samples |
|-------|---------|
| Primary tumor | 1,097 |
| Normal tissue | 114 |
 
Samples with missing expression values were dropped (29 in total) and metastatic samples (7) were left out.
 
**Findings:** Both genes had higher average expression in tumors. Values are on a log2 scale, where higher means more mRNA made from the gene.
 
| Gene | Normal (mean) | Tumor (mean) |
|------|---------------|--------------|
| BRCA1 | 7.62 | 8.40 |
| ERBB2 | 11.86 | 12.98 |
 
Tumor values were also more spread out than normal values, especially for BRCA1.
 
**Limits:** This is descriptive only, with no statistical significance testing. The two groups are very different sizes (about 1,100 tumor samples vs. 114 normal samples), which is worth keeping in mind.
 
**Next step:** Add a statistical test and look/test more genes.
 
**To run it:** The data file isn't included. Get it from UCSC Xena, keep the BRCA1 and ERBB2 columns, and save it as `TCGA_dataset.tsv` in the same folder as the script.
 
---
 
## Setup
 
```
pip install -r requirements.txt
python Oasis_Exploratory_Analysis_Project.py
python MRI_Brain_Image.py
python cancer_genomics_analysis.py
```
 
Each script looks for its data file at the path given in its section above, relative to the folder you run it from.
 
---
 
## Data sources
- **OASIS:** Data were provided by OASIS-1: Cross-Sectional (Principal Investigators: D. Marcus, R. Buckner, J. Csernansky, J. Morris; P50 AG05681, P01 AG03991, P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382). Marcus et al. (2007), *Journal of Cognitive Neuroscience*, 19(9), 1498-1507.
- **Gene expression:** TCGA Breast Invasive Carcinoma (BRCA), generated by the TCGA Research Network and accessed through UCSC Xena (`TCGA.BRCA.sampleMap/HiSeqV2`). Goldman et al. (2020), *Nature Biotechnology*.
- **Brain template:** MNI152 (International Consortium for Brain Mapping, or ICBM, 152 template, 2009 release a, asymmetric), loaded through Nilearn. Fonov et al. (2011), *NeuroImage*, 54(1), 313-327.
 
Code was developed with help from Claude (Anthropic) while learning neuroimaging and data analysis in Python.
 
