class Listing:

    def _init_(self, address: str, price: float, bedrooms: int, bathrooms: int, room_area: float):

        self.address = address

        self.price = price

        self.bedrooms = bedrooms

        self.bathrooms = bathrooms

        self.room_area = room_area



        #for address 

        @property

        def address(self):

            return self._address

        

        @address.setter

        def address(self, value):

            if not isinstance(value, str) or not value.strip():

                raise ValueError("Address must be a non-empty string.")

            self._address = value.strip()



        #for price

        @property

        def price(self):

            return self._price

        

        @price.setter

        def price(self, value):

            if not isinstance(value, (int, float)) or value < 0:

                raise ValueError("Price must be a non-negative number.")

            self._price = float(value)



    def _str_(self):

        return (f"Address: {self.address}\n"

                f"Price: â¬ {self.price:,.2f}\n"

                f"Bedrooms: {self.bedrooms}\n"

                f"Bathrooms: {self.bathrooms}\n"

                f"Square meter: {self.room_area:,.0f}")