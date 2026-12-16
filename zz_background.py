import uproot
import awkward as ak
import vector
from main import branch_select, kinematics, lepton_types, vector_computer

# Goals: isolate lepton pairs to be plotted on the histogram.

# file is loaded and tree is created

background_file = uproot.open("root://eospublic.cern.ch//eos/opendata/cms/mc/RunIISummer20UL16NanoAODv9/ZZto4L_EWK_PolarizedZ0Z0_TuneCP5_13TeV-madgraph-pythia8/NANOAODSIM/106X_mcRun2_asymptotic_v17-v2/2550000/26A3DE6B-7295-F241-A2A7-54C94DCD1926.root")
tree = background_file["Events;1"]

#creating branches corresponding to lepton combinations

electrons = branch_select(background_file, "Electron")
muons = branch_select(background_file, "Muon") # Branches are loaded to be analysed

gen_weight = tree.arrays(["Generator_weight"], library="ak") # Respective event weights are loaded

filt_elec = kinematics(electrons, "Electron")
filt_muon = kinematics(muons, "Muon")

elec_mask = lepton_types(filt_elec, "Electron", 4)
muon_mask = lepton_types(filt_muon, "Muon", 4) 

muonelec_mask = (
    lepton_types(filt_elec, "Electron", 2) & lepton_types(filt_muon, "Muon", 2)
)

good_elec = filt_elec[elec_mask]
good_muons = filt_muon[muon_mask]

good_muonelectron_e = filt_elec[muonelec_mask]
good_muonelectron_m = filt_muon[muonelec_mask] # Masks are constructed and applied


electrons_mass = vector_computer(good_elec, "Electron")
muons_mass = vector_computer(good_muons, "Muon") # Invariant mass is computed




muonelectron_p = vector.zip({ # As two separate data types are used, the vector_computer function can't be used
    "pt": ak.concatenate([
        good_muonelectron_m["Muon_pt"],
        good_muonelectron_e["Electron_pt"]
    ], axis=1),

    "eta": ak.concatenate([
        good_muonelectron_m["Muon_eta"],
        good_muonelectron_e["Electron_eta"]
    ], axis=1),

    "phi": ak.concatenate([
        good_muonelectron_m["Muon_phi"],
        good_muonelectron_e["Electron_phi"]
    ], axis=1),

    "mass": ak.concatenate([
        good_muonelectron_m["Muon_mass"],
        good_muonelectron_e["Electron_mass"]
    ], axis=1)
})



muon_electron_mass = (
    muonelectron_p[:,0] + muonelectron_p[:,1]
    + muonelectron_p[:,2] + muonelectron_p[:,3]
).mass


lepton_mass = ak.concatenate([ # Masses are computed 
    electrons_mass,
    muons_mass,
    muon_electron_mass
], axis=0)



elec_weights = gen_weight[elec_mask]
muon_weights = gen_weight[muon_mask]
muonelec_weights = gen_weight[muonelec_mask]



lepton_weights = ak.concatenate([ # Weights are computed
    elec_weights,
    muon_weights,
    muonelec_weights
], axis=0)
