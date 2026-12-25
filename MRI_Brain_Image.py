#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np
import nibabel as nib
from nilearn import datasets,plotting
import matplotlib.pyplot as plt


# In[3]:


img = datasets.load_mni152_template(resolution=2)   # a Nifti1Image object
print(type(img))
print("Shape:",img.shape) 


# In[4]:


print("Voxel size (mm):", img.header.get_zooms())
print("Data type:", img.get_data_dtype())
print("Affine:\n", img.affine)
print("Orientation:", nib.aff2axcodes(img.affine)) 


# In[5]:


data = img.get_fdata()
print(data.shape,data.dtype)
print("Min/Max intensity:",data.min(),data.max())
print("Value at one voxel:",data[50,60,40])


# In[7]:


i, j, k = [s // 2 for s in data.shape]  

fig, axes = plt.subplots(1, 3, figsize=(12, 4))
axes[0].imshow(np.rot90(data[:, :, k]), cmap="gray")   # axial
axes[0].set_title("Axial")
axes[1].imshow(np.rot90(data[:, j, :]), cmap="gray")   # coronal
axes[1].set_title("Coronal")
axes[2].imshow(np.rot90(data[i, :, :]), cmap="gray")   # sagittal
axes[2].set_title("Sagittal")
for ax in axes:
    ax.axis("off")
plt.tight_layout()
plt.show()


# In[8]:


from nibabel.affines import apply_affine
import numpy as np 


# In[9]:


voxel = [50, 60, 40]
world = apply_affine(img.affine, voxel)
print("Voxel", voxel, "-> world (mm):", world) 

# And back again, using the matrix inverse
back = apply_affine(np.linalg.inv(img.affine), world)
print("Back to voxel:", np.round(back))


# In[10]:


nonzero = data[data > 0] 


# In[12]:


plt.hist(nonzero.ravel(), bins=60)
plt.xlabel("Intensity")
plt.ylabel("Number of voxels")
plt.title("Intensity Distribution (Non-Zero Voxels)")
plt.show() 


# In[13]:


brain_mask = data > 0
print("Voxels in mask:", brain_mask.sum()) 


# In[15]:


voxel_volume = np.prod(img.header.get_zooms()) 
brain_volume_ml = brain_mask.sum() * voxel_volume / 1000

print(f"Voxel volume: {voxel_volume:.1f} mm³")
print(f"Masked volume: {brain_volume_ml:.0f} mL") 


# In[16]:


plotting.plot_anat(img,title="MNI152 template") 
plotting.plot_anat(img,cut_coords=(0,-20,10), display_mode="ortho") 
plotting.show()


# In[17]:


mask_img = nib.Nifti1Image(brain_mask.astype(np.uint8), img.affine)
nib.save(mask_img,"brain_mask.nii.gz") 

