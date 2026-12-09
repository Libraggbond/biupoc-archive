---
title: 大华DSS综合管理平台 TollgateService XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: 大华
product: 大华DSS综合管理平台
published: '2025-01-23 18:27:44'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BJsKlKhyLUmrRQEh2_4McJRERk1RnEZDRe0ST2d_viHLc4kcR8mVNK4XEXam7Ip5z8Gp49SamDDSAzIAfnAIYMog3ghup9tvNFP4PgyTXpw
references:
- https://github.com/MInggongK/dahuaExploitGUI
- https://x.threatbook.com/v5/article?threatInfoID=46450
- https://blog.nsfocus.net/dahua/
- https://www.cnvd.org.cn/flaw/flawListByManu/69140?max=20&offset=120
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0pageJson%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-47767
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
---

# 大华DSS综合管理平台 TollgateService XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BJsKlKhyLUmrRQEh2_4McJRERk1RnEZDRe0ST2d_viHLc4kcR8mVNK4XEXam7Ip5z8Gp49SamDDSAzIAfnAIYMog3ghup9tvNFP4PgyTXpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2025-01-23 18:27:44
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/MInggongK/dahuaExploitGUI
- https://x.threatbook.com/v5/article?threatInfoID=46450
- https://blog.nsfocus.net/dahua/
- https://www.cnvd.org.cn/flaw/flawListByManu/69140?max=20&offset=120
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0pageJson%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-47767
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
