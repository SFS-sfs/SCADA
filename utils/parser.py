def parse_asdu(asdu):
    type_id = asdu.type_id
    ioa = asdu.ioa
    value = asdu.value

    # Example: Print analog/digital data
    if type_id in [1, 3]:
        return {'type': 'digital', 'ioa': ioa, 'value': value}
    elif type_id in [9, 11, 13]:
        return {'type': 'analog', 'ioa': ioa, 'value': value}
    return None
