from . import caesar, atbash, rot13, vigenere, railfence



REGISTRY ={
    "caesar": (caesar , "Shift(integer)", "int"),
    "atbash": (atbash , None,None),
    "rot13":  (rot13 , None, None),
    "vigenere": (vigenere, "key(string)", "str"),
    "railfence": (railfence, "key(int)", "int"),
    
    
    
    
    
}

def algorithms():
    
    result = []
    
    for name, (module, key_label, key_type) in REGISTRY.items():
        result.append({
        "id": name,
        "label": name.capitalize(),
        "key_label": key_label,
        "key_type": key_type,
        })
    return result
    
    
    
def process(algorithm,mode,text,key=None):
    
    if algorithm not in REGISTRY:
        raise ValueError(f"Unknown algorithm: {algorithm!r}")
    
    if mode not in ("encrypt", "decrypt"):
        raise ValueError(f"Unknown mode: {mode!r}")
    
    module, _, key_type = REGISTRY[algorithm]
    
    if key_type == "int":
        key = int(key)
    elif key_type == "str":
        key = str(key)
        
        
    fn = getattr(module, mode)
    
    return fn(text, key) if key is not None else fn(text)