---
title: Spring Cloud Data Flow 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: spring
product: Spring Cloud Data Flow
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xCP155Nhf0ejPrMh-na8_kZOExGqdZS_pjELXnoPHF4kNNbkY9TLE0eyuRpvg6d8LePYnqoViOuQWiCHR0D9Aum7hg8-W1bUU4Y
references:
- https://spring.io/security/cve-2024-37084
- https://www.venustech.com.cn/new_type/aqtg/20240725/27759.html
- https://cn-sec.com/archives/3000529.html
- https://blog.securelayer7.net/spring-cloud-data-flow-exploit/
- https://spring.io/security/cve-2024-22263
- https://github.com/advisories/GHSA-p528-3mvf-gr87
- https://zhi.oscs1024.com/42938.html
- https://cloud.tencent.com/developer/article/2428577
- https://securityonline.info/cve-2024-37084-cvss-9-8-remote-code-execution-in-spring-cloud-data-flow/
- https://www.secevery.com/toBugInfo?id=1816656656109576194
---

# Spring Cloud Data Flow 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xCP155Nhf0ejPrMh-na8_kZOExGqdZS_pjELXnoPHF4kNNbkY9TLE0eyuRpvg6d8LePYnqoViOuQWiCHR0D9Aum7hg8-W1bUU4Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Spring Cloud Data Flow
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

VMware Spring Cloud Data Flow是美国威睿（VMware）公司的一款用于微服务中流式处理和批处理数据的代码库。 VMware Spring Cloud Data Flow 2.11.0版本至2.11.3版本存在安全漏洞，该漏洞源于有权访问服务器API的恶意用户可以使用特制请求将任意文件写入文件系统上的任何位置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://spring.io/security/cve-2024-37084
- https://www.venustech.com.cn/new_type/aqtg/20240725/27759.html
- https://cn-sec.com/archives/3000529.html
- https://blog.securelayer7.net/spring-cloud-data-flow-exploit/
- https://spring.io/security/cve-2024-22263
- https://github.com/advisories/GHSA-p528-3mvf-gr87
- https://zhi.oscs1024.com/42938.html
- https://cloud.tencent.com/developer/article/2428577
- https://securityonline.info/cve-2024-37084-cvss-9-8-remote-code-execution-in-spring-cloud-data-flow/
- https://www.secevery.com/toBugInfo?id=1816656656109576194
