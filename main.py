# main.py
from checker import check_label, summarize
from report import save_report

def print_result(results, summary):

    print("\n" + "="*65)
    print(f"{'INGREDIENT':<25} {'STATUS':<18} {'CATEGORY':<20}")
    print("="*65)

    for r in results:
        # Color coding in terminal
        status = r["status"]
        if status == "BANNED":
            flag = "!!! BANNED !!!"
        elif status == "RESTRICTED":
            flag = "* RESTRICTED"
        elif status == "PERMITTED":
            flag = "OK"
        else:
            flag = "? NOT FOUND"

        print(f"{r['ingredient']:<25} {flag:<18} {r['category']:<20}")
        print(f"  Limit : {r['limit']}")
        print(f"  Risk  : {r['risk']}")
        print("-"*65)

    print("\nSUMMARY")
    print(f"  Banned        : {summary['BANNED']}")
    print(f"  Restricted    : {summary['RESTRICTED']}")
    print(f"  Permitted     : {summary['PERMITTED']}")
    print(f"  Not in DB     : {summary['NOT IN DATABASE']}")
    print("="*65)


def main():
    print("\n========================================")
    print("   FSSAI FOOD LABEL CHECKER")
    print("   Based on Food Safety Standards India")
    print("========================================\n")

    product_name = input("Enter product name: ").strip()
    print("Enter ingredients separated by commas:")
    ingredients_input = input("> ").strip()

    results = check_label(ingredients_input)
    summary = summarize(results)

    print_result(results, summary)

    save = input("\nSave report to CSV? (y/n): ").strip().lower()
    if save == "y":
        save_report(product_name, results, summary)


if __name__ == "__main__":
    main()