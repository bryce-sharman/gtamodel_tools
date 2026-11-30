


def scale_network_auto_volumes(network, scale_factor):
    """ 
    Scale the auto volumes in the given network by the specified scale factor.
    """
    for link in network.links:
        if link.mode == 'auto':
            link.volume *= scale_factor
    