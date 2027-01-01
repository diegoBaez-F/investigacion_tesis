import pandas as pd, glob, os
d = "/home/dbaez/.gemini/antigravity-cli/brain/f317b448-8257-4c45-9088-0e268df64e6f/scratch/e12_out"
for f in sorted(glob.glob(d + "/firms_*30km.tsv")):
    x = pd.read_csv(f, sep="\t")
    print("\n", os.path.basename(f), len(x), list(x.columns))
    if "acq_time" in x:
        x["hhmm"] = x["acq_time"].astype(int).astype(str).str.zfill(4)
        x["utc"] = pd.to_datetime(x["acq_date"] + " " + x["hhmm"].str[:2] + ":" + x["hhmm"].str[2:])
        x["loc"] = x["utc"] - pd.Timedelta(hours=4)
        x["fu"] = x["utc"].dt.strftime("%d/%m"); x["fl"] = x["loc"].dt.strftime("%d/%m")
        print(x.groupby(["fu", "hhmm"]).agg(n=("frp", "size"), frp=("frp", "sum"), dmin=("dist_km", "min")).round(1).to_string())
        print("por dia local:", x.groupby("fl").agg(n=("frp", "size"), frp=("frp", "sum")).round(1).to_dict())
        print("confianza:", x["confidence"].value_counts().to_dict(), "| tipo:", x["type"].value_counts().to_dict() if "type" in x else "-")
