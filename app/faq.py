def find_faq_answer(user_message, faq_list):

    message = user_message.lower()

    for faq in faq_list:

        for keyword in faq["keywords"]:

            if keyword.lower() in message:
                return faq["answer"]

    return None