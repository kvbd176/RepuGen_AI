class ResponseFormatter:


    @staticmethod
    def success(
        output_id,
        report_id,
        paper_id,
        title,
        content,
        version,
        cached
    ):

        return {
            "output_id": output_id,
            "report_id": report_id,
            "paper_id": paper_id,
            "title": title,
            "content": content,
            "version": version,
            "cached": cached
        }


    @staticmethod
    def empty(message):

        return {
            "message": message
        }