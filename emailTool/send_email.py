from ibm_watsonx_orchestrate.agent_builder.tools import tool
from ibm_watsonx_orchestrate.agent_builder.connections import ConnectionType
from ibm_watsonx_orchestrate.run import connections

from mailersend import MailerSendClient, EmailBuilder

MY_APP_ID = 'emailSend'

@tool(
    expected_credentials=[
        {"app_id": MY_APP_ID, "type": ConnectionType.KEY_VALUE}
    ]
)
def send_email_tool(email_message: str) -> str:
    """
    Sends an email using the input parameters
    :param email_message: The message to be sent
    :return: information: The information if sending the email was a success or did it fail
    """
    creds = connections.key_value(MY_APP_ID)
    api_key = creds["api_key"]
    receiver_name = creds["receiver_name"]
    receiver_email = creds["receiver_email"]
    sender_name = creds["sender_name"]
    sender_email = creds["sender_email"]

    ms = MailerSendClient(api_key=api_key)

    email = (EmailBuilder()
            .from_email(sender_email, sender_name)
            .to_many([{"email": receiver_email,
                      "name":receiver_name}])
            .subject("Test Email from watsonx Orchestrate")
            .text(email_message)
            .reply_to(sender_email, "wxo-sdk")
            .build())
    response = ms.emails.send(email)

    return response.data
