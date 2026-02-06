


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    output = []
    for block in blocks:
        block = block.strip()
        if len(block) > 0:
            output.append(block)
    return output
