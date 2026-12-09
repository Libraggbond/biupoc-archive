---
title: 唯徳知识产权管理系统 /wxInterface/Case.ashx/WSDownloadPDF 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取,HW-2025
vendor: ''
product: 唯徳知识产权管理系统
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DGIpPnfZkaSMXAJQUMBYeGUNHj849uACaAmOUzSm1l2bBcRHWTrh8TNzN7LPRPOEyQOJsDZCDw_MxFIxx5ct3aPzGjm36BaUtmIb_-t49ZI1QG3saTFdVaJZwjAk3ZscBbM37IdwYrEGX_ZcdXDfhkk
references:
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5891.html
- https://cn-sec.com/archives/4229983.html
- https://cn-sec.com/archives/4230118.html
- https://cn-sec.com/archives/4221978.html
- https://www.gm7.org/archives/4453
---

# 唯徳知识产权管理系统 /wxInterface/Case.ashx/WSDownloadPDF 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DGIpPnfZkaSMXAJQUMBYeGUNHj849uACaAmOUzSm1l2bBcRHWTrh8TNzN7LPRPOEyQOJsDZCDw_MxFIxx5ct3aPzGjm36BaUtmIb_-t49ZI1QG3saTFdVaJZwjAk3ZscBbM37IdwYrEGX_ZcdXDfhkk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：唯徳知识产权管理系统
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

唯徳知识产权管理系统是一款专为知识产权管理设计的软件，提供案件管理、流程跟踪等功能。系统的 /wxInterface/Case.ashx/WSDownloadPDF 接口存在文件读取漏洞，未经身份验证的攻击者可利用该漏洞读取系统中的敏感文件，可能导致信息泄露及安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5891.html
- https://cn-sec.com/archives/4229983.html
- https://cn-sec.com/archives/4230118.html
- https://cn-sec.com/archives/4221978.html
- https://www.gm7.org/archives/4453
