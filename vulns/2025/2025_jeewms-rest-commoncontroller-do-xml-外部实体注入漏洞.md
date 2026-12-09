---
title: JeeWMS /rest/commonController.do XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: jeewms
product: JeeWMS
published: '2025-07-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cxd8HSeBWiS4jjA1wmaslNPhuRApmzN9wKNxWgBcAthU4USi4uOGbR-UBTpHQEMiBgJY-CuhPptwO9zcUEHWP_Id94lCCK2ptKosi0bjcPQquhjYm4GswA
references:
- https://cn-sec.com/archives/3798173.html
- https://www.cnblogs.com/0neOr2eR0/p/18745926
- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcommonController.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS /rest/commonController.do XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cxd8HSeBWiS4jjA1wmaslNPhuRApmzN9wKNxWgBcAthU4USi4uOGbR-UBTpHQEMiBgJY-CuhPptwO9zcUEHWP_Id94lCCK2ptKosi0bjcPQquhjYm4GswA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：JeeWMS
- **收录日期**：2025-07-28
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业级的仓库管理系统。该漏洞存在于 /rest/commonController.do 接口中，攻击者可以通过上传特制的 XML 文件，利用外部实体注入（XXE）漏洞读取服务器上的敏感文件或发起 SSRF 攻击，可能导致敏感信息泄露或进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3798173.html
- https://www.cnblogs.com/0neOr2eR0/p/18745926
- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcommonController.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
