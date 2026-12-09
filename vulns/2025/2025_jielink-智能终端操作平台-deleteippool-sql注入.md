---
title: JieLink+智能终端操作平台 DeleteIpPool SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: JieLink+智能终端操作平台
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F1QRVZDh6TNFZ5xk4KfpTVQCzTYHUGegiiOz-8BQJvk0wGzLfIIGy9Ao8XDDa9BnLR9hkB9yYBp_AlwRPT9mTbLaR_3YZuiSnQzQHjFtAKKcUQ
references:
- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/4223838.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3571.html
- https://wiki.tntsec.com/docs/bug/webapp/JieLink/JieLink_%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0GetVoucherDelaySummary%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/tag/jielink
- https://starmap.dbappsecurity.com.cn/info/6410
---

# JieLink+智能终端操作平台 DeleteIpPool SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F1QRVZDh6TNFZ5xk4KfpTVQCzTYHUGegiiOz-8BQJvk0wGzLfIIGy9Ao8XDDa9BnLR9hkB9yYBp_AlwRPT9mTbLaR_3YZuiSnQzQHjFtAKKcUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JieLink+智能终端操作平台
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

JieLink+ 智能终端操作平台 /DeleteIpPool接口存在sql注入，未经授权的攻击者可通过接口获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/4223838.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3571.html
- https://wiki.tntsec.com/docs/bug/webapp/JieLink/JieLink_%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0GetVoucherDelaySummary%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/tag/jielink
- https://starmap.dbappsecurity.com.cn/info/6410
