import uproot
import awkward as ak
import matplotlib.pyplot as plt
import numpy as np
import vector
from main import branch_select, kinematics, lepton_types, vector_computer

signal_file = uproot.open("root://eospublic.cern.ch//eos/opendata/cms/mc/RunIISummer20UL16NanoAODv9/GluGluHToZZTo4L_M125_CP5TuneDown_13TeV_powheg2_JHUGenV7011_pythia8/NANOAODSIM/106X_mcRun2_asymptotic_v17-v2/2540000/17C2B325-DBA6-8145-9237-5A1859E9C2BA.root")
tree = signal_file["Events;1"]

#creating branches corresponding to lepton combinations


# background_file = uproot.open("root://eospublic.cern.ch//eos/opendata/cms/mc/RunIISummer20UL16NanoAODv9/ZZto4L_EWK_PolarizedZ0Z0_TuneCP5_13TeV-madgraph-pythia8/NANOAODSIM/106X_mcRun2_asymptotic_v17-v2/2550000/26A3DE6B-7295-F241-A2A7-54C94DCD1926.root")

# tree = background_file["Events;1"]

#creating branches corresponding to lepton combinations

electrons = branch_select(signal_file, "Electron")

muons = branch_select(signal_file, "Muon")

gen_weight = tree.arrays(["Generator_weight"], library="ak")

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
good_muonelectron_m = filt_muon[muonelec_mask]


electrons_mass = vector_computer(good_elec, "Electron")
muons_mass = vector_computer(good_muons, "Muon")




muonelectron_p = vector.zip({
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



lepton_mass = ak.concatenate([
    electrons_mass,
    muons_mass,
    muon_electron_mass
], axis=0)



elec_weights = gen_weight[elec_mask]
muon_weights = gen_weight[muon_mask]
muonelec_weights = gen_weight[muonelec_mask]



lepton_weights = ak.concatenate([
    elec_weights,
    muon_weights,
    muonelec_weights
], axis=0)
