"""1688 API 示例（1688 API in Python）。

  python main.py search 保温杯 --out products.csv        # 搜商品 / search products
  python main.py product "<商品链接>" --out product.json # 商品详情 / product detail
  python main.py reviews "<商品链接>" --out reviews.csv  # 商品评价 / reviews
"""
import argparse

from everyinfra import fetch, report

SORTS = ["popular", "price_asc", "price_desc", "relevance"]
FILTERS = ["all", "negative", "neutral", "positive", "with_photos", "with_text"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜商品 / search products")
    s.add_argument("keyword")
    s.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    pr = sub.add_parser("product", help="商品详情 / one product")
    pr.add_argument("url")
    r = sub.add_parser("reviews", help="商品评价 / product reviews")
    r.add_argument("url")
    r.add_argument("--filter", choices=FILTERS, help="只要某一类评价 / review filter")
    r.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (s, pr, r):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "product":
        rows, charged = fetch("product_detail", {"url": a.url})
    else:
        params = {"url": a.url, **({"filter": a.filter} if a.filter else {})}
        rows, charged = fetch("reviews", params, a.pages)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
