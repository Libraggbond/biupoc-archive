---
title: X-SpringBoot 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: X-SpringBoot
published: '2025-06-30 00:29:13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UCHPYa4HudNz78HFs5w8KuZlm8dgHhwP5OJx47E6QNtRSg72a-0j3unJUoEuoLclfsv8tU51jEY
references:
- https://www.knowsafe.com/ti/info/0/997886
- https://cve.imfht.com/detail/CVE-2025-6731
- https://cve.imfht.com/product/X-SpringBoot
- https://vulners.com/cve/CVE-2025-6731
---

# X-SpringBoot 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UCHPYa4HudNz78HFs5w8KuZlm8dgHhwP5OJx47E6QNtRSg72a-0j3unJUoEuoLclfsv8tU51jEY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：X-SpringBoot
- **收录日期**：2025-06-30 00:29:13
- **PoC 状态**：Not yet public

## 描述

X-SpringBoot是czx个人开发者的一个轻量级的Java快速开发平台。 X-SpringBoot 5.0及之前版本存在路径遍历漏洞，该漏洞源于对文件/sys/oss/upload/apk中参数File的错误操作,导致路径遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/997886
- https://cve.imfht.com/detail/CVE-2025-6731
- https://cve.imfht.com/product/X-SpringBoot
- https://vulners.com/cve/CVE-2025-6731
