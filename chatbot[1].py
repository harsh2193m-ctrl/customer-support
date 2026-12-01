def get_response(message):
    message = message.lower().strip()

    if any(w in message for w in ["hello", "hi", "hey", "namaste"]):
        return "Hello! Welcome to Customer Support. How can I help you?"
    elif "order" in message and any(w in message for w in ["track", "status", "where"]):
        return "Please check your order status using the tracking link sent to your email or phone."
    elif any(w in message for w in ["return", "replace", "exchange"]):
        return "You can request a return or exchange within 7 days of delivery."
    elif any(w in message for w in ["refund", "money back"]):
        return "After approval, the refund is usually processed within 5-7 working days."
    elif any(w in message for w in ["payment", "paid", "transaction"]):
        return "If money was deducted but the order was not confirmed, check your order history after a few minutes."
    elif any(w in message for w in ["delivery", "shipping", "delivered"]):
        return "Standard delivery usually takes 3-5 working days."
    elif any(w in message for w in ["cancel", "cancellation"]):
        return "You can cancel an order before dispatch from the My Orders section."
    elif any(w in message for w in ["contact", "human", "agent", "support"]):
        return "Please contact our support team at support@example.com."
    elif any(w in message for w in ["thank", "thanks"]):
        return "You're welcome! Is there anything else I can help you with?"
    elif message in ["bye", "goodbye", "exit"]:
        return "Thank you for contacting Customer Support. Have a great day!"
    else:
        return "Sorry, I did not understand. Ask about orders, returns, refunds, payments or delivery."


def main():
    print("=" * 50)
    print("       CUSTOMER SERVICE CHATBOT")
    print("=" * 50)
    print("Bot: Welcome to Customer Support!")
    print("Bot: Type 'bye' to end the chat.\n")

    while True:
        user_message = input("You: ").strip()
        if not user_message:
            print("Bot: Please enter a message.")
            continue
        print("Bot:", get_response(user_message))
        if user_message.lower().strip() in ["bye", "goodbye", "exit"]:
            break


if __name__ == "__main__":
    main()
