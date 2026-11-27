def build_price_response(clinic_data, service_name):

    services = clinic_data["services"]

    for service in services:

        if service["name"] == service_name:

            return (
                f"{service['name']} "
                f"{service['price']}."
            )

    return (
        "Bu hizmete ait fiyat bilgisi bulunamadı."
    )
def build_phone_response(clinic_data):

    return (
        f"Telefon numaramız: "
        f"{clinic_data['phone']}"
    )


def build_address_response(clinic_data):

    return (
        f"Adresimiz: "
        f"{clinic_data['address']}"
    )


def build_working_hours_response(clinic_data):

    weekday = clinic_data["working_hours"]["weekday"]
    saturday = clinic_data["working_hours"]["saturday"]

    return (
        f"Hafta içi: {weekday}\n"
        f"Cumartesi: {saturday}"
    )

def build_unknown_service_response():

    return (
        "Bu hizmet kliniğimizde sunulan "
        "hizmetler arasında bulunmamaktadır. "
        "Detaylı bilgi için bizimle iletişime geçebilirsiniz."
    )