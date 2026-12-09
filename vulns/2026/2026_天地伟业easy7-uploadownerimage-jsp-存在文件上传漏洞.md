---
title: 天地伟业Easy7 UploadOwnerImage.jsp 存在文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 天地伟业
product: 天地伟业Easy7
published: '2026-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FiCBi_1cpnmhM8rEgCFdo_S-J0m5RVjuslP_mpZB3Jf17V9iIXR1wspJ3HYEwQb8h6mWNF-7j--ATAcnMLB9gW00_TMjKweJBB7M4jWd1yafIsB8yxSnp57B
references:
- https://mrxn.net/jswz/easy7-apps-WebService-UploadOwnerImage-rce.html
- https://www.gm7.org/archives/94430
- https://www.ddpoc.com/DVB-2026-11104.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
---

# 天地伟业Easy7 UploadOwnerImage.jsp 存在文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FiCBi_1cpnmhM8rEgCFdo_S-J0m5RVjuslP_mpZB3Jf17V9iIXR1wspJ3HYEwQb8h6mWNF-7j--ATAcnMLB9gW00_TMjKweJBB7M4jWd1yafIsB8yxSnp57B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：天地伟业Easy7
- **收录日期**：2026-04-16
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7 UploadOwnerImage接口中未校验文件后缀导致webshell上传，攻击者可以利用该漏洞控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-apps-WebService-UploadOwnerImage-rce.html
- https://www.gm7.org/archives/94430
- https://www.ddpoc.com/DVB-2026-11104.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
