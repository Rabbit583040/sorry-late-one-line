"""Sorry I'm late one-line excuse."""
import os
LINE="Sorry for the late reply — I read it, composed a perfect answer in my head, and then my brain marked the whole task as done."
def main():
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    target=os.path.join(out,"entry.txt")
    with open(target,"w",encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(target,0o644)
if __name__=="__main__":
    main()
