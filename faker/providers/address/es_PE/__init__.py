from collections import OrderedDict

from ..es import Provider as AddressProvider


class Provider(AddressProvider):
    # Source: https://account.geodir.co/recursos/via-tipo-peru.html
    street_prefixes = (
        "Alameda",
        "Avenida",
        "Bajada",
        "Carretera",
        "Callejón",
        "Calle",
        "Galeria",
        "Jirón",
        "Malecón",
        "Óvalo",
        "Pasaje",
        "Plaza",
        "Parque",
        "Prolongación",
        "Paseo",
        "Plazuela",
        "Camino",
        "Cuesta",
        "Sendero",
        "Puente",
        "Boulevard",
        "Manzana",
        "Lote",
        "Interior",
        "Departamento"
    )
    localization_prefixes = street_prefixes = (
        "Urbanización",
        "Pueblo Joven",
        "Asentamiento Humano",
        "Centro Poblado"
    )
    building_number_formats = ("#####", "####", "###")
    postcode_formats = ("#####")

    departments = {
        "01": "Amazonas",
        "02": "Áncash",
        "03": "Apurímac ",
        "04": "Arequipa",
        "05": "Ayacucho",
        "06": "Cajamarca",
        "07": "Callao",
        "08": "Cusco",
        "09": "Huancavelica ",
        "10": "Huánuco",
        "11": "Ica",
        "12": "Junín",
        "13": "La Libertad",
        "14": "Lambayeque",
        "15": "Lima",
        "16": "Loreto",
        "17": "Madre de Dios",
        "18": "Moquegua",
        "19": "Pasco",
        "20": "Piura",
        "21": "Puno",
        "22": "San Martín",
        "23": "Tacna",
        "24": "Tumbes",
        "25": "Ucayali"
    }

    city_formats = (
        "{{city_adjective}} {{country}}",
        "San {{first_name}} {{city_suffix}}",
    )
    street_name_formats = (
        "{{street_prefix}} {{last_name}}",
        "{{street_prefix}} {{country}}",
        "{{street_prefix}} {{state}}",
        "{{street_prefix}} {{city_prefix}} {{last_name}}",
    )
    street_address_formats = ("{{street_name}} {{secondary_address}}",)
    address_formats = ("{{street_address}}\n{{city}}, {{state_abbr}} {{postcode}}",)
    secondary_address_formats = (
        "### ###",
        "### Interior ###",
        "### Edif. ### , Depto. ###",
    )

    def city_prefix(self) -> str:
        return self.random_element(self.city_prefixes)

    def city_suffix(self) -> str:
        return self.random_element(self.city_suffixes)

    def city_adjective(self) -> str:
        return self.random_element(self.city_adjectives)

    def street_prefix(self) -> str:
        """
        :example 'Avenida'
        """
        return self.random_element(self.street_prefixes)

    def secondary_address(self) -> str:
        """
        :example '020 Interior 999'
        """
        return self.numerify(self.random_element(self.secondary_address_formats))

    def administrative_unit(self) -> str:
        """
        example: u'Guerrero'
        """
        return self.random_element(self.states)[1]  # type: ignore

    state = administrative_unit

    def state_abbr(self) -> str:
        """
        example: u'GRO'
        """
        return self.random_element(self.states)[0]  # type: ignore
