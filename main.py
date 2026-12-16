import awkward as ak
import matplotlib.pyplot as plt
import vector

# Loading files

#URL is obtained via DOI:

# cernopendata-client get-file-locations --doi insertdoi --protocol xrootdl
#75579 10.7483/OPENDATA.CMS.DXGP.LYO9 zzto4l

#37720 10.7483/OPENDATA.CMS.KW1G.2Z6J Main
# cernopendata-client get-file-locations --doi #37720 10.7483/OPENDATA.CMS.KW1G.2Z6J --protocol xrootdl

def branch_select(file, lep_type): # Function defined for easily creating branches
    properties = ["pt", "eta", "phi", "mass", "charge"]
    concat = [f"{lep_type}_{i}" for i in properties]
    return file["Events;1"].arrays(concat, library = "ak")



def kinematics(branch, lep_type): # Kinematic cuts
    return branch[(abs(branch[f"{lep_type}_eta"]) < 2.4) & (branch[f"{lep_type}_pt"] > 5)]



def lepton_types(branch, lep_type, n): # Filters specific lepton requirements
    return (ak.num(branch[f"{lep_type}_pt"]) == n) & (ak.sum(branch[f"{lep_type}_charge"], axis=1) == 0)



def vector_computer(branch, lep_type): # Computes invariant mass
    zipped_lepton = vector.zip({
        "pt": branch[f"{lep_type}_pt"],
        "eta": branch[f"{lep_type}_eta"],
        "phi": branch[f"{lep_type}_phi"],
        "mass": branch[f"{lep_type}_mass"]})
    return (zipped_lepton[:,0] + zipped_lepton[:,1] + zipped_lepton[:,2] + zipped_lepton[:,3]).mass