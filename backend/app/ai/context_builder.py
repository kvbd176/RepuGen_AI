class ContextBuilder:

    @staticmethod
    def build(chunks):

        if not chunks:
            return ""

        return "\n\n".join(
            chunk.get("text", "")
            for chunk in chunks
        )


    @staticmethod
    def build_with_pages(chunks):

        if not chunks:
            return ""

        return "\n\n".join(
            f"""
Page {chunk.get('page', '-')}

{chunk.get('text', '')}
"""
            for chunk in chunks
        )


    @staticmethod
    def build_with_metadata(chunks):

        if not chunks:
            return ""

        return "\n\n".join(
            f"""
Page: {chunk.get('page', '-')}

Chunk ID:
{chunk.get('chunk_id', '-')}

Confidence:
{chunk.get('confidence', '-')}

Content:
{chunk.get('text', '')}
"""
            for chunk in chunks
        )