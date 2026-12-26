import sys, json
ARCHIVE=[{"tool":"cli-coding-agent","model":"generic","note":"acts as a terminal helper"},{"tool":"chat-assistant","model":"generic","note":"concise Q&A assistant"},{"tool":"code-reviewer","model":"generic","note":"reviews diffs for bugs"}]
def main():
    a=sys.argv[1:]; q=(a[1] if len(a)>1 else a[0] if a else "").lower()
    rs=[x for x in ARCHIVE if q in json.dumps(x).lower()] or ARCHIVE
    print(json.dumps(rs, ensure_ascii=False, indent=1))
if __name__=="__main__": main()
