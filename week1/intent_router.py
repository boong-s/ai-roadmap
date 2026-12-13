def ploai (text):
    if "tóm tắt" in text or "tom tat" in text or "summary" in text or "summarize" in text:
        return "tóm tắt"
    elif "code" in text or "python" in text or "lập trình" in text or "hàm" in text or "lỗi" in text or "bug" in text:
        return "lập trình"
    elif any(kw in text for kw in ("dịch", "dịch thuật", "translate", "translation")):
        return "dịch"  
    else:
        return "trò chuyện"
def main():
    text = " ".join(input("Hello! what can I help you with? ").split()).lower()
    
    print("You are asking about: ", ploai(text))

main() 