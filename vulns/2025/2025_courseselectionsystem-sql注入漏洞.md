---
title: CourseSelectionSystem SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: CourseSelectionSystem
published: '2025-10-01 00:05:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mcdygCskdLi4eu_kgKQs5fqnFE1MrtWGq29G8c8XdPyfh0fxMGHXT-du9GqtGyOTeXBmPWXQHUW3fubeZ5M
references:
- https://github.com/evilthan9/cve/issues/2
- https://radar.offseq.com/threat/cve-2025-11032-sql-injection-in-kidaze-courseselec-02b5df58
- https://vuldb.com/?submit.651941
- https://cve.imfht.com/ti_screenshot/2025-09-27/webpage-2025-09-27T16-32-28.415Z-a48bc40661aefc86489b.pdf
- https://cve.imfht.com/ti_screenshot/2025-09-27/webpage-2025-09-27T16-32-23.286Z-3890f97f2ff04da7d040.pdf
- https://vuldb.com/?submit.649316
- https://github.com/limingserverll-wq/cve/issues/3
- https://cve.imfht.com/ti_screenshot/2025-09-28/webpage-2025-09-28T16-33-06.446Z-3d62506423abae2e85ee.pdf
---

# CourseSelectionSystem SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mcdygCskdLi4eu_kgKQs5fqnFE1MrtWGq29G8c8XdPyfh0fxMGHXT-du9GqtGyOTeXBmPWXQHUW3fubeZ5M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CourseSelectionSystem
- **收录日期**：2025-10-01 00:05:07
- **PoC 状态**：Not yet public

## 描述

CourseSelectionSystem是kidaze个人开发者的一个简易网上选课系统。 CourseSelectionSystem存在SQL注入漏洞，该漏洞源于对文件/Profilers/PriProfile/COUNT3s4.php中参数cbranch的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/evilthan9/cve/issues/2
- https://radar.offseq.com/threat/cve-2025-11032-sql-injection-in-kidaze-courseselec-02b5df58
- https://vuldb.com/?submit.651941
- https://cve.imfht.com/ti_screenshot/2025-09-27/webpage-2025-09-27T16-32-28.415Z-a48bc40661aefc86489b.pdf
- https://cve.imfht.com/ti_screenshot/2025-09-27/webpage-2025-09-27T16-32-23.286Z-3890f97f2ff04da7d040.pdf
- https://vuldb.com/?submit.649316
- https://github.com/limingserverll-wq/cve/issues/3
- https://cve.imfht.com/ti_screenshot/2025-09-28/webpage-2025-09-28T16-33-06.446Z-3d62506423abae2e85ee.pdf
