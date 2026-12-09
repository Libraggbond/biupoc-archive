---
title: 东胜物流软件 OpSailingDateListHtmlGridSource.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sZw3Jg4AUghwYZOxs3yL5kEv770tORwxJxgHKa0IZr-sb-tiS1BWFu05OKP1rLfre3xROatuzNY_1wBmirLveoz7a0X-SpdMLaCUBz5elbnN59DZBPSizd-tf71X4CFKKrnrHgDVHuI
references:
- https://www.ddpoc.com/DVB-2026-11000.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateListHtmlGridSource-sqli.html
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://ddpoc.com/DVB-2024-8080.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateInfoGridSource-sqli.html
- https://cn-sec.com/archives/5072167.html
---

# 东胜物流软件 OpSailingDateListHtmlGridSource.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sZw3Jg4AUghwYZOxs3yL5kEv770tORwxJxgHKa0IZr-sb-tiS1BWFu05OKP1rLfre3xROatuzNY_1wBmirLveoz7a0X-SpdMLaCUBz5elbnN59DZBPSizd-tf71X4CFKKrnrHgDVHuI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-03-23
- **PoC 状态**：Not yet public

## 描述

东胜物流管理软件 OpSailingDateListHtmlGridSource.aspx 接口存在SQL注入漏洞，未经身份验证的远程攻击者可以利用SQL注入漏洞获取数据库中的信息，甚至获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11000.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateListHtmlGridSource-sqli.html
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://ddpoc.com/DVB-2024-8080.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateInfoGridSource-sqli.html
- https://cn-sec.com/archives/5072167.html
