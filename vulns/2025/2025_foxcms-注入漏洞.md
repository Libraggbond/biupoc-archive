---
title: FoxCMS 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: FoxCMS
published: '2025-06-19 00:18:05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BexKLQa7ihZAxzPFh_CzIITB6FAmiSUXuZ2DZPIIt8kvTqA3sU01smij0BY
references:
- https://github.com/somatrasss/CVE-2025-29306
- https://cloud.tencent.com/developer/article/2612899
- https://www.hws.com/help/tech/1914.html
- https://avd.aliyun.com/detail?id=AVD-2025-29180
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-09239
- https://avd.aliyun.com/detail?id=AVD-2025-29306
- https://www.knowsafe.com/ti/info/0/995623
- https://cn-sec.com/archives/3888400.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-29181
- https://github.com/advisories/GHSA-q2jr-xg6p-fr64
---

# FoxCMS 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BexKLQa7ihZAxzPFh_CzIITB6FAmiSUXuZ2DZPIIt8kvTqA3sU01smij0BY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：FoxCMS
- **收录日期**：2025-06-19 00:18:05
- **PoC 状态**：Not yet public

## 描述

FoxCMS是中国黔狐（FoxCMS）公司的一套可免费商用开源的内容管理系统。 FoxCMS 1.2.5及之前版本存在注入漏洞，该漏洞源于文件app/admin/controller/Download.php中参数ids的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/somatrasss/CVE-2025-29306
- https://cloud.tencent.com/developer/article/2612899
- https://www.hws.com/help/tech/1914.html
- https://avd.aliyun.com/detail?id=AVD-2025-29180
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-09239
- https://avd.aliyun.com/detail?id=AVD-2025-29306
- https://www.knowsafe.com/ti/info/0/995623
- https://cn-sec.com/archives/3888400.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-29181
- https://github.com/advisories/GHSA-q2jr-xg6p-fr64
