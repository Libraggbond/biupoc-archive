---
title: 时空智友ERP /formservice updater.getStudioFile 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,AI
vendor: 时空智友
product: 时空智友ERP
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DJ4RF_HEJC_pA_SKVyfMqSfahEa4GPkxuf7NS7NbGncbuFi4-UH1LDF_gDR1k12rfUuPRAXyxbhnTmsnAKes696Ie232GnUvcGEkMt5VnvgXk2lnUEj7ceClNuNdpglk
references:
- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://www.secevery.com/toBugInfo?id=1897122482156781569
- https://cn-sec.com/archives/4010147.html
- https://bdziyi.com/57131/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 时空智友ERP /formservice updater.getStudioFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DJ4RF_HEJC_pA_SKVyfMqSfahEa4GPkxuf7NS7NbGncbuFi4-UH1LDF_gDR1k12rfUuPRAXyxbhnTmsnAKes696Ie232GnUvcGEkMt5VnvgXk2lnUEj7ceClNuNdpglk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,AI
- **影响产品**：时空智友ERP
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

时空智友是一家专注于医药行业信息化解决方案的企业，其ERP系统中存在文件读取漏洞。攻击者可以通过调用 /formservice?service=updater.getStudioFile 接口，利用路径穿越技术读取服务器上的任意文件，从而可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://www.secevery.com/toBugInfo?id=1897122482156781569
- https://cn-sec.com/archives/4010147.html
- https://bdziyi.com/57131/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/Mr-xn/Penetration_Testing_POC
