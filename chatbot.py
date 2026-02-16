print("🤖 Health Care Chatbot")
print("Note: Ye doctor nahi hai, sirf basic salah deta hai\n")

while True:
    user = input("Aapko kya problem hai? (fever/cough/headache/exit): ").lower()

    if user == "fever":
        print("🤒 Salah:")
        print("- Pani zyada piyo")
        print("- Rest karo")
        print("- Agar fever 2 din se zyada ho to doctor ko dikhao\n")

    elif user == "cough":
        print("😷 Salah:")
        print("- Garam pani piyo")
        print("- Thandi cheeze avoid karo")
        print("- Agar cough zyada ho to doctor se milo\n")

    elif user == "headache":
        print("🤕 Salah:")
        print("- Aaram karo")
        print("- Mobile kam use karo")
        print("- Pani piyo\n")

    elif user == "exit":
        print("👋 Dhyan rakho, bye!")
        break

    else:
        print("❌ Maaf kijiye, main is problem ko samajh nahi paya\n")
