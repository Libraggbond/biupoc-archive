---
title: Dream Report跨站脚本漏洞和远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Dream Report
published: '2012-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9QjDk6_CB3DZyaj9hl5q0_L8qH1vpKwm26mjkbJ58Aex7TbQ1cj2ceVoMuN0e3MLd6R6RO06RYswle_TE1WLVEMpOLsBGmxoV2cS8ydtlOu_
references:
- https://zone.ci/aliyun/ali_nvd/210361.html
- https://zone.ci/aliyun/ali_nvd/210364.html
- http://202.112.51.190:8080/vulns/854?search_type=t_cwe&keyword=CWE-26
- https://cve.imfht.com/product/Dream%20Report?lang=en
- https://nvd.nist.gov/vuln/detail/cve-2024-6618
- https://www.cisa.gov/news-events/bulletins/sb24-232
- https://cve.imfht.com/detail/CVE-2021-21957?lang=en
---

# Dream Report跨站脚本漏洞和远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9QjDk6_CB3DZyaj9hl5q0_L8qH1vpKwm26mjkbJ58Aex7TbQ1cj2ceVoMuN0e3MLd6R6RO06RYswle_TE1WLVEMpOLsBGmxoV2cS8ydtlOu_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Dream Report
- **收录日期**：2012-02-11
- **PoC 状态**：Not yet public

## 描述

Dream Report 4.0之前版本中存在跨站脚本漏洞和远程代码执行漏洞，该漏洞源于对用户提供的数据未经充分过滤。攻击者可利用这些漏洞在web服务器上下文中执行任意代码，操控受影响的应用程序；从网站的合法用户处盗取基于cookie的认证证书，也可能执行其他攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/210361.html
- https://zone.ci/aliyun/ali_nvd/210364.html
- http://202.112.51.190:8080/vulns/854?search_type=t_cwe&keyword=CWE-26
- https://cve.imfht.com/product/Dream%20Report?lang=en
- https://nvd.nist.gov/vuln/detail/cve-2024-6618
- https://www.cisa.gov/news-events/bulletins/sb24-232
- https://cve.imfht.com/detail/CVE-2021-21957?lang=en
