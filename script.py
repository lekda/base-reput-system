import os
import subprocess

deceit = "similarity/deceit/"
deceit_run = {
    f"{deceit}bad_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/bad_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{deceit}bad_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/bad_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{deceit}slightly_bad_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/slightly_bad_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{deceit}slightly_bad_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/slightly_bad_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{deceit}good_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/good_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{deceit}good_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=deceit/good_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
}
badmouthing = "similarity/badmouthing/"
badmouthing_run = {
    f"{badmouthing}bad_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/bad_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{badmouthing}bad_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/bad_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{badmouthing}slightly_bad_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/slightly_bad_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{badmouthing}slightly_bad_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/slightly_bad_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{badmouthing}good_lie/yes": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/good_lie simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{badmouthing}good_lie/no": "poetry run python3 -m reput --config-name similarity_attack_config --multirun simulation/distribution=badmouthing/good_lie simulation.similarity=False simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
}


outage = "decay/outage/"
outage_run = {
    f"{outage}/simple/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=simple_window simulation/distribution=outage simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{outage}/double/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=double_window simulation/distribution=outage simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{outage}/exponential/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=exponential simulation/distribution=outage simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{outage}/no_decay/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=exponential_full simulation/distribution=outage simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
}

oscillatory = "decay/oscillatory/"
oscillatory_run = {
    f"{oscillatory}/simple/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=simple_window simulation/distribution=oscillating simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{oscillatory}/double/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=double_window simulation/distribution=oscillating simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{oscillatory}/exponential/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=exponential simulation/distribution=oscillating simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
    f"{oscillatory}/no_decay/": "poetry run python3 -m reput --config-name decay_attack_config --multirun reputation/decay=exponential_full simulation/distribution=oscillating simulation.seed=56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86",
}

# runs = deceit_run | badmouthing_run
runs = outage_run | oscillatory_run

for name, config in runs.items():
    # run config
    # command = f"{config} hydra.run.dir=results/run/{name}"
    # multirun config
    command = f"{config} hydra.sweep.dir=results/multirun/{name}"
    print(f"Launching \n {command}")
    subprocess.run(command, shell=True, check=True)  # Exécute la commande

print("Tous les multiruns ont été exécutés.")
