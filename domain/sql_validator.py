class SQLValidator:

    def validate(self, sql: str):

        sql_upper = sql.upper()

        forbidden = [
            "DELETE",
            "DROP",
            "UPDATE",
            "INSERT",
            "ALTER",
            "TRUNCATE"
        ]

        for word in forbidden:
            if word in sql_upper:
                raise Exception(f"Blocked unsafe SQL: {word}")

        if "SELECT" not in sql_upper:
            raise Exception("Only SELECT queries allowed")

        if ";" in sql.strip()[:-1]:
            raise Exception("Multiple statements not allowed")

        return True