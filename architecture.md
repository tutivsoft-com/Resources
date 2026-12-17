# Resources architecture

[tutivsoft-com/Resources](https://github.com/tutivsoft-com/Resources) contains shared data. Each consuming application owns its loader, cache, error handling and user interface.

* Most root `.txt` files contain JSON with active and next encrypted slots. The [offline checker](check_resources.py) verifies the slot mapping, algorithm names, positive iteration counts, Base64 encoding, salt, nonce and tag sizes, nonempty ciphertext and digest syntax. It permits empty string metadata. It cannot authenticate ciphertext or verify the digest against plaintext.
* Two lists hold domain names and labeled identifiers. The checker validates their syntax and rejects duplicate domains or identifiers. Keep individual entries out of test reports.
* [start.sh](start.sh) prints guidance and exits. Run it with Bash. No application build or server is required.

See the [README](README.md) for the local check command.
