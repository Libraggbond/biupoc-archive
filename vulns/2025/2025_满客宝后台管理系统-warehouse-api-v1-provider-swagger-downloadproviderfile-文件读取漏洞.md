---
title: 满客宝后台管理系统 /warehouse/api/v1/provider/swagger/../downloadProviderFile 文件读取漏洞
cve: ''
severity: 高危
type: HW-2025,文件读取
vendor: ''
product: 满客宝后台管理系统
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MYceQIJJqISBqDcC2g_MG89szm80-DrFQ0O68KyayivRrSftjDR6J-Vbfn_aC7VOl5CW8_6Z7P8yTFpLLQfBqoWbqmYFlq148epUY-WQcTiMvsoKvDBcrT92L0haVKX_YuGQJhvgvoGvAd2W_y438LH6V6QoxpsbmTIEHKW2yg
references:
- https://www.ddpoc.com/DVB-2025-6979.html
- https://nosec.org/m/share/5899.html
- https://cn-sec.com/archives/4277116.html
- https://www.h3c.com/cn/d_202507/2601672_30003_0.htm
- https://www.gm7.org/archives/32778
---

# 满客宝后台管理系统 /warehouse/api/v1/provider/swagger/../downloadProviderFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MYceQIJJqISBqDcC2g_MG89szm80-DrFQ0O68KyayivRrSftjDR6J-Vbfn_aC7VOl5CW8_6Z7P8yTFpLLQfBqoWbqmYFlq148epUY-WQcTiMvsoKvDBcrT92L0haVKX_YuGQJhvgvoGvAd2W_y438LH6V6QoxpsbmTIEHKW2yg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,文件读取
- **影响产品**：满客宝后台管理系统
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

满客宝后台管理系统的 /warehouse/api/v1/provider/swagger/../downloadProviderFile 接口存在文件读取漏洞，攻击者可以通过发送特制的 GET 请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-6979.html
- https://nosec.org/m/share/5899.html
- https://cn-sec.com/archives/4277116.html
- https://www.h3c.com/cn/d_202507/2601672_30003_0.htm
- https://www.gm7.org/archives/32778
