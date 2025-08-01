Peers parameters are used to instanciate Peers object with different values.

The different conf files contains a different Peer configuration refer to the `peer.py` file and the `Peer` class documentation for the following parameters explanation :
- transaction_duration
- capacity
- peer_interactions
- breaking_rate

Rules while creating a new peer file :
- the name of the peer is the same as the file name

## Behavior

The **behavior** parameter is a list elements with the format <timestamp>: <success_rate> used to determine the success_rate of a peer.

The following behavior mean that the peer will have 95% success rate starting from the begining and until the end of the simulation.
behavior:
0.0: 0.95

While this one start the same, it success rate drop to 0 at timestamp 6.0 and is back to it's initial value at timestamp 14.0 and until the end of the simulation.
behavior:
0.0: 0.95
6.0: 0.0
14.0: 0.95

### Attacks behavior

One subfolder per abusive attacks behaviors.

```
.
├── badmouthing
├── badmouthing_deceit
└── deceit
```
TODO_coherence : Also leverage subfolders for outage.

```ad-info
Please note that the peer behaviors created here should be correctly referenced in the general config files + in the `simulation\distribution` file.
```
