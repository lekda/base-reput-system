#########################
# Dict utils
#########################


def subtract_dicts(dict1, dict2):
    """
    Subtracts the values of two dictionaries that share the same keys.

    Args:
        dict1 (dict): The first dictionary.
        dict2 (dict): The second dictionary to subtract from the first.

    Returns:
        dict: A new dictionary with the same keys, containing the differences.
    """
    if dict1.keys() != dict2.keys():
        raise ValueError("Dictionaries must have the same keys")

    return {key: dict1[key] - dict2[key] for key in dict1}
