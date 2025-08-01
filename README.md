# Fuzzy reputation for 5G
This repository contains the code used as a demonstrator for a fuzzy reputation system in 5G network services sharing. 

## Install the project
Poetry is used for package dependency.
Use `poetry install` to install the necessary python packages. 

## Results and analysis 
All the graphs that make it into the paper are located in the notebook located in `./plotter/paper_graphs.ipynb`. 
The cell can be ran individually 

## Re-run the tests

### Running the manuscript tests

#### Similarity 
The parameter to add or remove similarity is: 
- `simulation.similarity` which is set at True by default. 
The behaviors concerned by this scenario are mostly the lying behaviors refered in: 
- `./config/peers/deceit/*`
- `./config/peers/badmouthing/*`
The peer can emit unfair recommendations independently from the quality of the services he provide, to match this several distribution matching different behaviors are used:  
- `good_lie.yaml`: unfair recommendations but good services
- `slightly_bad_lie.yaml`: unfair recommendations and slightly less good services
- `bad_lie.yaml`: unfair recommendations and bad services

##### Runs launched 
    Single run of peers comiting deceit with a normal behavior. 
    ```
    poetry run python3 -m reput --config-name similarity_attack_config simulation/distribution=deceit/good_lie
    ```
    To remove the similarity, add `simulation.similarity=False` to the command line: 
    ```
    poetry run python3 -m reput --config-name similarity_attack_config simulation/distribution=deceit/good_lie simulation.similarity=False
    ```
    To run the experiment on multiple seeds add `--multirun` as an option and add a parameter sweeper such as : 
    ```
    poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/good_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86
    ```
Quels résultats et quels fichiers pour l'analyse des résultats ? 

## Hydra usage
Run the project as a python module :
`python -m reput`
`python -m reput --config-name fuzzy_config`

## Repository structure
```
.
├── conf # Hydra configuration files used for the experiments. 
│   ├── peers
│   ├── reputation
│   ├── simulation
│   └── topology
├── plotter # Graph used for the papers and code necessary to diggest the json files into those graphs. 
│   ├── fuzzy # Output containing the different pdf graphs.
│   └── test
│   ├── paper_graphs.ipynb # All the graphs that make it into the paper are in this notebook. 
├── reput # Code used for runing the experiment 
│   ├── tests
│   └── utils
└── results # Row json results that the graph are used from with hydra config files containing parameters used for the run.    
    ├── decay_results
    ├── fuzzy
    ├── no_reput
    ├── reput
    └── reput_no_random
```