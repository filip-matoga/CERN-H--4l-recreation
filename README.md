# CERN-H--4l-recreation


## Project overview 

This project cleans a dataset taken from the CERN Open Data dataset, filters high quality collision events which could
stem from a H –> ZZ* –> 4l decay, and plots an invariant mass distribution. The histogram visualisation that is displayed when the program is run, shows a sharp signal at 125GeV, showing signs of the Higgs decay chain from the data file used.



The background file represents collision events which closely resemble the H –> ZZ* –> 4l decay, but are misleading and different. The primary decays from this file are ZZ –> 4l decays, which have been visualised on the distribution too. 
The distinction between these two decay chains is the need for one of the Z bosons to be virtual in the original decay chain to conserve energy, but the ZZ –> 4l decay chain contains two ordinary Z bosons. The invariant mass of a Z* boson is around ~ 30 GeV, compared to the invariant mass of a Z boson which is around ~ 90 GeV.


![Four-lepton invariant mass distribution](Images/Figure_1-%20Higgs%20decay%20project.png)



# Data used:



For the primary signal, data from record 37720 was extracted using the CERN Open Data client, specifically, the NANOAODSIM format to enable data manipulation using Uproot. This particular record contains the Higgs "Golden channel" of decay, making it appropriate for the purposes of this analysis project.

For the background signal, data from record 75579 was extracted using the CERN Open Data client, also in the NANOAODSIM format. While this record uses a different decay channel to the primary signal, it is appropriate for this project as it is the same decay channel as the background decay as previously mentioned, and is from the same phase (13TeV) as the primary file. This means the LHC was operated at the same energy for both files, simplifying the statistical weighting element of the analysis.



# Methodology:

The Uproot and Awkward Array libraries were used in particular for data handling and analysis purposes. The Awkward Array was particularly useful, as it allowed the variable-length array data format of the files to be manipulated, using analysis techniques such as cuts. The data in the file is of this format, as the collision events of the CERN Open Data dataset involve numerous decay chains after the particles are colliding. 

This analysis focuses on the H –> ZZ* –> 4l decay chain, and so the data was filtered to only include collision events with 4 particles for both the files used. Next, quality decay candidates were selected through two measures: pseudorapidity and momentum. Particles with a momentum of above 5 GeV were selected: particles of a low momentum are unlikely to stem from the golden channel decay as the Higgs Boson has a very high mass. In addition to this, particles with a pseudorapidity of above 2.4 were eliminated. Pseudorapidity is a measure of the angle at which the particles are travelling upon collision with the detector. The particles eliminated had a high pseudorapidity which indicates they collided with the detector at a small angle, making them low quality candidates for this selection process. 

After these cuts, the relevant leptons were selected. The golden channel decay chain ends with 4 leptons, of which two are of interest: muons and electrons. Both of these leptons are almost identical, with the difference being the muon is of a higher mass. The Higgs boson has a neutral charge, and as charge is conserved, the 4 constituent leptons must preserve this quantity giving rise to the following possible combinations: 4 electrons, 4 muons or 2 electrons and 2 muons. The constituent lepton pairs must be of opposite charge, so then the total charge will be conserved. Respective masks were created to cut the particles which did not match these conditions, and they were applied. 

As energy is conserved in the decay, the mass of the Higgs boson is equal to the total mass of its' constituent 4 daughter leptons. This was computed using the vector library, by zipping together the attributes of interest. Once this was completed, 4-momentum vectors for each lepton were summed, and by taking the .mass attribute of this result, the invariant mass of the Higgs boson was computed. This same process was repeated for the background signal file. The equation below shows the calculation of the invariant mass m
$$ E^2 = p^2c^2 + m^2c^4 $$

$$ m = \sqrt{E^2 - p^2} $$

Where p is the total momentum of the particle, and E is it's total energy.


The data used originated from a Monte Carlo simulation computed at CERN, so the Monte Carlo weighting formula was used to weight the analysed data.

$$ w_{\text{signal}} = \frac{\mathcal{L} \cdot c_H \cdot w_{\text{gen}}}{\sum w_{\text{gen}}}, \qquad w_{\text{ZZ}} = \frac{\mathcal{L} \cdot c_ZZ \cdot w_{\text{gen}}}{\sum w_{\text{gen}}} $$

Where $\mathcal{L}$ is the integrated luminosity, $\sigma$ is the cross section, and $w_{\text{gen}}$ is the weighting of each collision event. The weighting factor was a column in the dataset which was extracted before the analysis of the data, and the integrated luminosity ($\mathcal{L}$) and cross section ($\sigma$) were values from the internet. If the product of the cross section and luminosity ($\mathcal{L} \cdot \sigma$) is equal to the number of expected collision events, dividing by the sum of the generator weights ($\sum w_{\text{gen}}$) normalises this to suit the real collision data.

# Visualisation

Finally, the statistical weighting was applied to the analysed version of each file, and the respective sums of the invariant masses from each file were labelled and visualised using matplotlib.

# Future improvements and limitations:






##### change c_1 c_2 etc