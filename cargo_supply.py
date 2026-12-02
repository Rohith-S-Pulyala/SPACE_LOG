import secrets
import string

class CargoSupply:
    def __init__(self, category, weight, expiration_date, prefix="SE"):
        self.serial_num = self.gen_serial_num(prefix)
        self.category = category
        self.weight = weight
        self.expiration_date = expiration_date

    def __str__(self):
        return (
            f"Serial #: {self.serial_num} \n"
            f"Category: {self.category} \n" 
            f"Weight: {self.weight} \n" 
            f"Expiration Date: {self.expiration_date}"
        )

    def gen_serial_num(self, prefix="SE"):
        alphabet = string.ascii_uppercase + string.digits

        block1 ="".join(secrets.choice(alphabet) for _ in range(4))
        block2 ="".join(secrets.choice(alphabet) for _ in range(4))

        return f"{prefix}-{block1}-{block2}"

    
