# 1688 API

[English](#english) · [中文](#中文)

## English

This repo reads public 1688 data with Python or curl. You can search wholesale products by keyword and read a product's details, tiered prices, and buyer reviews. You need one EveryInfra API key. You do not need a 1688 account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 3 capabilities cost $2.44 to $5.56 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra 1688 API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/alibaba1688-api.git
cd alibaba1688-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 保温杯 --out products.csv
python main.py product "<product url>" --out product.json
python main.py reviews "<product url>" --out reviews.csv
```

- For `product` and `reviews`, pass a detail.1688.com product link or a numeric offerId; use the `url` from a `search` result. Shop pages and search pages are rejected.
- If a product has been taken down, `product` returns an empty result and is not charged.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"alibaba1688","action":"search","params":{"keyword":"保温杯"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `product_detail` and `reviews` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $2.78 |
| `product_detail` | $2.44 |
| `reviews` | $5.56 |

- Billing is per call, about $0.0024 to $0.0056 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `search` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- Each page fetched with `--pages` counts as one call.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_pricing>
- Prices for the 1 other 1688 capability are on the platform page: <https://everyinfra.com/en/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_pricing>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price_min` | Lower bound of the price range. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `order_count` | Order count. |
| `repurchase_rate` | Repurchase rate. **One of the firmest signals of supplier quality on 1688.** |
| `city` | City name in the platform's language, not normalized. |
| `province` | Province where the supplier is based. |
| `supplier_name` | Supplier name. |
| `images` | Main product image links in page order; in product_detail some listings also include variant (SKU) images, and description-area images are in description_images. |
| `supplier_type` | Supplier business mode (e.g. manufacturer, wholesaler). |
| `supplier_years` | Years the supplier has been on the 1688 platform. |
| `supplier_shop_url` | Supplier shop link. |
| `supplier_composite_score` | Supplier composite service score (1-5). |
| `sold_count_text` | Sales as originally displayed on search rows (Chinese source text, e.g. 100+ sold network-wide). |
| `service_tags` | Service label list on search rows. |
| `product_badges` | Product badge list on search rows (e.g. 7×24H response). |
| `winport_url` | Supplier's 1688 storefront link. |
| `supplier_scores` | Supplier sub-scores for service (1-5; items without a score are omitted): goods (products), logistics, consultation, dispute, return (returns and exchanges). |
| `supplier_inspection_report_url` | Link to the audit report page for the seller's plant or business. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `min_order_quantity` | Minimum order quantity (MOQ). **The first threshold in 1688 wholesale buying: check it before anything else.** |
| `unit` | Pricing unit (piece, item, carton and so on); in reviews, the unit of the quantity bought, as 1688 writes it in Chinese. |
| `price_tiers` | Tiered prices: the unit price falls as the order quantity rises. |

All parameters and fields: <https://everyinfra.com/en/alibaba1688-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_fields_search>

#### `product_detail` (product details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price_min` | Lower bound of the price range. |
| `price_max` | Upper bound of the price range. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `min_order_quantity` | Minimum order quantity (MOQ). **The first threshold in 1688 wholesale buying: check it before anything else.** |
| `stock` | Stock. |
| `sold_count` | Units sold. |
| `unit` | Pricing unit (piece, item, carton and so on); in reviews, the unit of the quantity bought, as 1688 writes it in Chinese. |
| `supplier_name` | Supplier name. |
| `is_out_of_stock` | Whether the product is out of stock. |
| `skus` | Variant details where available. |
| `images` | Main product image links in page order; in product_detail some listings also include variant (SKU) images, and description-area images are in description_images. |
| `video_url` | Product video URL, when the listing has one. |
| `specs` | Product specification table: list of {name, value} pairs (e.g. Material: TPU). |
| `services` | Listing service labels (e.g. free return shipping, late-delivery compensation). |
| `winport_url` | Supplier's 1688 storefront link. |
| `service_details` | Service guarantee details: code (service code), name, description (the rule), rule_url (rule page). services / service_tags give names only. |
| `mix_wholesale` | Mixed wholesale conditions: min_amount (minimum amount for a mixed wholesale order, in yuan) and min_varieties (minimum number of items). |
| `supports_mix` | Whether the listing accepts mixed orders (combining different styles to meet the minimum order quantity). |
| `shipping` | Logistics (only sub-keys that have a value): carrier (common courier), logistics_text (logistics description, as shown on the page), dispatch_hours / dispatch_text (estimated dispatch time and description), delivery_days / delivery_hours (estimated delivery time), fee (shipping fee, in yuan), is_free_shipping (whether shipping is free), ship_from (place of dispatch), ship_from_code (administrative division code of the place of dispatch) and fee_note (shipping fee note). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/alibaba1688-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_fields_product_detail>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `item_id` | 1688 offerId of the product the review is on (reviews). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Overall product rating (1-5). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `sku` | Variant bought, as text (reviews), written as name: value pairs separated by commas, such as color then size, with the Chinese option names and values from the 1688 page; several variants in one order are separated by " \/ ". |
| `sku_specs` | Variant bought, split into objects (reviews): one object per variant, {option name: option value}, keyed by the Chinese option names on the 1688 page. |
| `author_name` | Author's display name. |
| `position` | Position of the review in the product's review list, starting at 1 and counting on across pages (reviews). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `next_page_token` | Page token (reviews): pass it back unchanged as page_token, with the other parameters the same, to fetch the next page; valid for 24 hours and only for the same product. |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/alibaba1688-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_fields_reviews>

### FAQ

**Do I need a 1688 account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $2.44 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_faq>

**Can I connect the 1688 API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_faq>.

**What legal points apply when I use 1688 data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which 1688 data can I get?**

The EveryInfra 1688 API has 4 capabilities:

- keyword search
- product details
- in-platform product image search
- reviews

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=en_faq>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 保温杯 --out products.csv` | 2026-12-06 00:32 | 20 | $0.002778 |
| `python main.py product "<product url>" --out product.json` | 2026-12-06 00:32 | 1 | $0.002444 |
| `python main.py reviews "<product url>" --out reviews.csv` | 2026-12-06 00:33 | 20 | $0.005556 |

## 中文

本仓库用 Python 或 curl 读 1688 公开数据：按关键词搜批发商品，读商品详情、阶梯价和买家评价。只需一把 EveryInfra API Key，不用 1688 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 3 个能力每千次 $2.44 到 $5.56，失败和空结果不收费。1688 共 4 个能力：<https://everyinfra.com/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/alibaba1688-api.git
cd alibaba1688-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 保温杯 --out products.csv
python main.py product "<商品链接>" --out product.json
python main.py reviews "<商品链接>" --out reviews.csv
```

- `product` 和 `reviews` 传 detail.1688.com 商品链接或纯数字 offerId，用 `search` 结果里的 `url`；店铺首页和搜索页会被拒。
- 商品已下架时 `product` 返回空结果、不扣费。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"alibaba1688","action":"search","params":{"keyword":"保温杯"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`product_detail`、`reviews` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $2.78 |
| 商品详情 | `product_detail` | $2.44 |
| 评价 | `reviews` | $5.56 |

- 按调用次数计费，每次约 $0.0024 到 $0.0056；失败、空结果、参数错误和鉴权失败都不收费。
- `search` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `--pages` 翻的每一页算一次调用。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_pricing>
- 1688 其他 1 个能力的单价见平台页 <https://everyinfra.com/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_pricing>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price_min` | 价格区间下限。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `order_count` | 订单数。 |
| `repurchase_rate` | 复购率。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `province` | 商家所在省份。 |
| `supplier_name` | 商家名称。 |
| `images` | 商品主图链接，按页面顺序；product_detail 里有的商品还带规格图，详情区的图在 description_images。 |
| `supplier_type` | 商家经营模式（如 生产加工、经销批发）。 |
| `supplier_years` | 商家在 1688 平台的年数。 |
| `supplier_shop_url` | 商家店铺链接。 |
| `supplier_composite_score` | 商家综合服务分（1-5）。 |
| `sold_count_text` | 销量的原文展示（搜索行，如 全网100+件）。 |
| `service_tags` | 服务标签列表（搜索行）。 |
| `product_badges` | 商品徽章列表（搜索行，如 7×24H响应、先采后付）。 |
| `winport_url` | 商家 1688 诚信通店铺链接。 |
| `supplier_scores` | 商家分项服务分（1-5，没有评分的项不给）：goods（商品）、logistics（物流）、consultation（咨询）、dispute（纠纷）、return（退换货）；综合分见 supplier_composite_score。 |
| `supplier_inspection_report_url` | 验厂/验商报告页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `min_order_quantity` | 最小起订量(MOQ)。 |
| `unit` | 计价单位（个/件/箱）；reviews 里是这条评价买的数量 quantity 的单位。 |
| `price_tiers` | 阶梯价（买得越多单价越低）：[{min_quantity, max_quantity, price}]，max_quantity 是该档上限（最后一档没有）。 |

完整参数和字段：<https://everyinfra.com/alibaba1688-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_fields_search>

#### `product_detail`（商品详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price_min` | 价格区间下限。 |
| `price_max` | 价格区间上限。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `min_order_quantity` | 最小起订量(MOQ)。 |
| `stock` | 库存。 |
| `sold_count` | 销量（数字）；只有约数（如 10万+）时缺省，原文见 sold_display。 |
| `unit` | 计价单位（个/件/箱）；reviews 里是这条评价买的数量 quantity 的单位。 |
| `supplier_name` | 商家名称。 |
| `is_out_of_stock` | 是否缺货。 |
| `skus` | 可获取的规格明细；每行的选项、价格、库存和可售状态仅在平台数据明确给出时返回，缺失不等于无货。 |
| `images` | 商品主图链接，按页面顺序；product_detail 里有的商品还带规格图，详情区的图在 description_images。 |
| `video_url` | 商品视频链接（如有）。 |
| `specs` | 商品参数/规格表：[{name, value}] 键值对列表（如 材质: TPU）。 |
| `services` | 商品服务标签列表（如 退货包运费、晚发即赔）。 |
| `winport_url` | 商家 1688 诚信通店铺链接。 |
| `service_details` | 服务保障明细：code（服务代码）、name、description（规则说明）、rule_url（规则页）。 |
| `mix_wholesale` | 混批条件：min_amount（混批起批金额，元）、min_varieties（最少款数）。 |
| `supports_mix` | 是否支持混批（不同款式凑单起批）。 |
| `shipping` | 物流（只含有值的子键）：carrier（常用快递）、logistics_text（物流说明原文）、dispatch_hours / dispatch_text（预计发货时长与说明）、delivery_days / delivery_hours（预计送达时长）、fee（运费，元）、is_free_shipping（是否包邮）、ship_from（发货地）、ship_from_code（发货地行政区划代码）、fee_note（运费说明）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/alibaba1688-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_fields_product_detail>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `item_id` | 评价所属商品的 1688 offerId（reviews）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 商品综合评分（1-5）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `sku` | 买家买的规格原文（reviews），写法「颜色: 冰丝, 尺码: L」，一单买了几个规格时用「 \/ 」隔开；拆好的见 sku_specs。 |
| `sku_specs` | 买的规格拆成对象（reviews）：一个规格一项，{规格名: 选项}，键是 1688 页面上的中文规格名。 |
| `author_name` | 作者昵称（显示名）。 |
| `position` | 这条评价在这件商品评价列表里的序号，从 1 开始，翻页接着往下数（reviews）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `next_page_token` | 翻页令牌（reviews）：作为下一次请求的 page_token 原样传回取下一页（其余参数不变，24 小时内有效，只能用于同一个商品）；同一页每行的值相同，响应顶层也有同一个 next_page_token。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/alibaba1688-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_fields_reviews>

### 常见问题

**调用时要不要提供 1688 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $2.44 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_faq>

**能把 1688 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_faq>。

**用 1688 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 1688 的哪些数据？**

1688 有 4 个能力：关键词搜索、商品详情、平台内商品图搜、评价。每个能力的参数和返回字段见平台页 <https://everyinfra.com/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=alibaba1688-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 保温杯 --out products.csv` | 2026-12-06 00:32 | 20 | $0.002778 |
| `python main.py product "<商品链接>" --out product.json` | 2026-12-06 00:32 | 1 | $0.002444 |
| `python main.py reviews "<商品链接>" --out reviews.csv` | 2026-12-06 00:33 | 20 | $0.005556 |

`product_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "674035283676",
  "title": "跨境750ml大容量小口瓶304不锈钢保温杯户外运动车载便携磨砂水杯",
  "currency": "CNY",
  "sold_count": 83543
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
