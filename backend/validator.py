def validate_architecture(config):

    layers = config.get("layers", [])

    if not layers:
        return False, "Please add at least one layer."

    for index, layer in enumerate(layers):

        layer_type = layer.get("type")

        if layer_type == "Conv2D":

            in_channels = layer.get("in_channels")
            out_channels = layer.get("out_channels")
            kernel_size = layer.get("kernel_size")

            if not all(
                isinstance(value, int) and value > 0
                for value in [
                    in_channels,
                    out_channels,
                    kernel_size
                ]
            ):
                return (
                    False,
                    f"Layer {index + 1}: Conv2D parameters must be positive integers."
                )

        elif layer_type == "MaxPool2D":

            kernel_size = layer.get("kernel_size")

            if not isinstance(kernel_size, int) or kernel_size <= 0:
                return (
                    False,
                    f"Layer {index + 1}: Pooling kernel size must be positive."
                )

        elif layer_type == "Linear":

            in_features = layer.get("in_features")
            out_features = layer.get("out_features")

            if not all(
                isinstance(value, int) and value > 0
                for value in [
                    in_features,
                    out_features
                ]
            ):
                return (
                    False,
                    f"Layer {index + 1}: Linear parameters must be positive integers."
                )

        elif layer_type == "Flatten":
            pass

        else:
            return (
                False,
                f"Layer {index + 1}: Unsupported layer type '{layer_type}'."
            )

    return True, "Architecture is valid."